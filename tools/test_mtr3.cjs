// Behavior tests with mocked rendering; no claim of an OpenGL/game test.
const fs = require('fs');
const vm = require('vm');
const assert = require('assert/strict');
const path = require('path');
const root = path.resolve(__dirname, '..');
const pack = path.join(root, 'mtr3');
const trains = JSON.parse(fs.readFileSync(path.join(pack, 'assets/mtr/mtr_custom_resources.json'))).custom_trains;
const script = fs.readFileSync(path.join(pack, 'assets/c919/scripts/main.js'), 'utf8');
const uploads = new Map();
let cases = 0;
function iterator(values) {
    let i = 0;
    return {hasNext: () => i < values.length, next: () => values[i++]};
}
function makeMesh(name, resource, materialProp) {
    return {name, resource, materialProp,
        copyForMaterialChanges() {return makeMesh(name, resource, {...this.materialProp});}};
}
for (const [id, trainConfig] of Object.entries(trains)) {
    const context = {
        RawModel: class {
            constructor() {
                this.meshes = [];
                this.meshList = {values: () => ({iterator: () => iterator(this.meshes)})};
            }
            append(mesh) {
                this.meshes.push(mesh);
                this.name = mesh.name;
                this.resource = mesh.resource;
                this.texture = mesh.materialProp.texture;
                this.stage = mesh.materialProp.stage;
            }
        },
        Resources: {manager: () => null, id: x => x},
        Date: {now: () => 0},
        Matrices: class {constructor() {this.offset = [0, 0, 0];} translate(...v) {this.offset = v;}},
        ModelManager: {
            loadPartedRawModel: (_, resource) => {
                const filename = path.join(pack, 'assets', resource.replace(':', '/'));
                const groups = [...fs.readFileSync(filename, 'utf8').matchAll(/^g (.+)$/gm)].map(x => x[1].trim());
                assert(groups.length > 0);
                const entries = [...new Set(groups)].map(name => {
                    const material = {writeDepthBuf: true, translucent: false};
                    const mesh = makeMesh(name, resource, material);
                    const model = {name, resource,
                        meshList: {values: () => ({iterator: () => iterator([mesh])})},
                        applyUVMirror(u, v) {assert.equal(u, false); assert.equal(v, true);},
                        applyTranslation(x, y, z) {assert.deepEqual([x, y, z], [0, -1, 0]);},
                        replaceAllTexture(texture) {this.texture = material.texture = texture;},
                        setAllRenderType(stage) {
                            this.stage = material.stage = stage;
                            material.translucent = stage === 'exteriortranslucent';
                            material.shaderName = material.translucent ? 'rendertype_entity_translucent_cull' : 'rendertype_entity_cutout';
                        }};
                    return {getKey: () => name, getValue: () => model};
                });
                return {entrySet: () => ({iterator: () => {let i = 0; return {hasNext: () => i < entries.length, next: () => entries[i++]};}})};
            },
            uploadVertArrays(model) {
                assert(model.sourceLocation);
                const meshes = model.meshList.values().iterator();
                while (meshes.hasNext()) {
                    const material = meshes.next().materialProp;
                    assert.equal(material.writeDepthBuf, model.name !== 'glass');
                    if (model.name === 'glass') {
                        assert.equal(material.translucent, true);
                        assert.equal(material.shaderName, 'rendertype_entity_translucent_cull');
                        // Pane z=2 must not reject later water z=10 under LEQUAL.
                        const depthAfterGlass = material.writeDepthBuf ? 2 : Infinity;
                        assert(10 <= depthAfterGlass, 'Water behind the pane must pass depth testing');
                    }
                }
                if (uploads.has(model.sourceLocation)) assert.equal(uploads.get(model.sourceLocation).texture, model.texture);
                uploads.set(model.sourceLocation, model);
                return model;
            }
        }
    };
    vm.createContext(context);
    vm.runInContext(trainConfig.script_texts.join('\n'), context);
    vm.runInContext(script, context);
    assert.equal(context.c919Body.glass.stage, 'exteriortranslucent');
    assert.equal(context.c919Cabin.interior.stage, 'interior');
    assert.equal(context.c919Cabin.cabin_lights.stage, 'light');
    assert.equal(context.c919Body.exterior.texture, context.C919_CONFIG.texture);
    for (const onRoute of [true, false]) for (const left of [true, false]) for (const right of [true, false]) {
        for (const value of [0, .05, .1, .25, .5, 1]) {
            const draws = [];
            const train = {isOnRoute: () => onRoute, doorValue: () => value, trainCars: () => 1, doorLeftOpen: [left], doorRightOpen: [right]};
            context.render({drawCarModel(model, car, matrix) {assert(model, id); assert.equal(car, 0); draws.push({model, offset: matrix ? Array.from(matrix.offset) : null});}}, {}, train);
            assert.equal(draws.some(x => x.model.name === 'gear'), !onRoute || value > 0);
            assert.equal(draws.filter(x => x.model.name.startsWith('door_')).length, 4);
            for (const draw of draws.filter(x => x.model.name.startsWith('door_'))) {
                const positive = draw.model.name.includes('_right_');
                const enabled = positive ? left : right;
                const [x, y, z] = draw.offset;
                assert.equal(y, 0);
                assert(Math.abs(x) <= .520001 && z >= 0 && z <= .980001);
                if (!enabled || value === 0) assert.deepEqual([Math.abs(x), y, z], [0, 0, 0]);
                else assert(positive ? x > 0 : x < 0);
                if (enabled && value === 1) {
                    assert(Math.abs(Math.abs(x) - .52) < 1e-9);
                    assert(Math.abs(z - (draw.model.name.endsWith('front') ? .88 : .98)) < 1e-9);
                }
            }
            assert(draws.some(x => x.model.name === 'beacon'));
            context.Date.now = () => 900;
            const off = [];
            context.render({drawCarModel(m) {off.push(m.name);}}, {}, train);
            assert(!off.includes('beacon'));
            context.Date.now = () => 0;
            cases++;
        }
    }
}
console.log(`PASS: ${Object.keys(trains).length} liveries, ${cases} door/route states, UV/origin, paint cache, glass-only no-depth water regression, render stages and beacon logic (mock rendering).`);
