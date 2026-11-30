// NTE 0.5.2 API. OBJ geometry and UVs are reused without editing the assets.
// C919_CONFIG is supplied by script_texts before this file is evaluated.
var c919Body = c919Load(C919_CONFIG.body, false);
var c919Cabin = c919Load(C919_CONFIG.cabin, true);

function c919Load(location, cabin) {
    var raw = ModelManager.loadPartedRawModel(Resources.manager(), Resources.id(location), null);
    var result = {};
    for (var it = raw.entrySet().iterator(); it.hasNext();) {
        var entry = it.next();
        var name = String(entry.getKey());
        var model = entry.getValue();
        // NTE caches uploads by sourceLocation. Give each repaint its own key.
        model.sourceLocation = Resources.id('c919:nte_cache/' + C919_CONFIG.texture.replace(':', '/') + '/' + location.replace(':', '/') + '/' + name);
        model.applyUVMirror(false, true);
        // NTE's car origin is 1 metre above the rail; our OBJ tyre datum is 0.
        model.applyTranslation(0, -1, 0);
        model.replaceAllTexture(Resources.id(C919_CONFIG.texture));
        if (name === 'glass') model.setAllRenderType('exteriortranslucent');
        else if (name === 'lights' || name === 'beacon' || name === 'cabin_lights') model.setAllRenderType('light');
        else if (cabin) model.setAllRenderType('interior');
        else model.setAllRenderType('exterior');
        if (name === 'glass') model = c919GlassWithoutDepth(model);
        result[name] = ModelManager.uploadVertArrays(model);
    }
    return result;
}

function c919GlassWithoutDepth(model) {
    // NTE draws optimized models before terrain water. Translucent glass must
    // test existing depth but must not occlude the water pass by writing depth.
    // Rebuild the map: MaterialProp includes writeDepthBuf in its hash code.
    var result = new RawModel();
    result.sourceLocation = Resources.id(String(model.sourceLocation) + '/no_depth_v1');
    for (var meshes = model.meshList.values().iterator(); meshes.hasNext();) {
        var mesh = meshes.next().copyForMaterialChanges();
        mesh.materialProp.writeDepthBuf = false;
        result.append(mesh);
    }
    return result;
}

function c919Ease(a, b, start, end, value) {
    if (value <= start) return a;
    if (value >= end) return b;
    return a + (b - a) * (1 - Math.cos(Math.PI * (value - start) / (end - start))) / 2;
}

function c919Door(ctx, train, car, side, end) {
    // NTE calls X+ left. The source asset names its X+ groups "right".
    var positiveX = side === 'right';
    var enabled = positiveX ? train.doorLeftOpen[car] : train.doorRightOpen[car];
    var value = enabled ? Math.max(0, Math.min(1, train.doorValue())) : 0;
    // Same outboard and forward envelopes as the MTR4 configuration.
    var outboard = value === 0 ? 0 : c919Ease(0.003125, 0.52, 0, 0.1, value);
    var forward = c919Ease(0, end === 'front' ? 0.88 : 0.98, 0.05, 0.5, value);
    var pose = new Matrices();
    pose.translate(positiveX ? outboard : -outboard, 0, forward);
    ctx.drawCarModel(c919Body['door_' + side + '_' + end], car, pose);
}

function create(ctx, state, train) {}

function render(ctx, state, train) {
    var doors = train.doorValue() > 0;
    // MTR3 exposes route state, not MTR4's AT_DEPOT condition.
    // Retain the original parked/open-door gear policy; no altitude guessing.
    var gearDown = !train.isOnRoute() || doors;
    var beaconOn = Date.now() % 1500 < 500;
    for (var car = 0; car < train.trainCars(); car++) {
        ctx.drawCarModel(c919Body.exterior, car, null);
        ctx.drawCarModel(c919Body.glass, car, null);
        ctx.drawCarModel(c919Body.lights, car, null);
        if (beaconOn) ctx.drawCarModel(c919Body.beacon, car, null);
        if (gearDown) ctx.drawCarModel(c919Body.gear, car, null);
        ctx.drawCarModel(c919Cabin.interior, car, null);
        ctx.drawCarModel(c919Cabin.cabin_lights, car, null);
        c919Door(ctx, train, car, 'left', 'front');
        c919Door(ctx, train, car, 'left', 'aft');
        c919Door(ctx, train, car, 'right', 'front');
        c919Door(ctx, train, car, 'right', 'aft');
    }
}

function dispose(ctx, state, train) {
    // Shared uploaded models are owned by NTE and reused by other aircraft.
}
