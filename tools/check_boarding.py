"""Regression for MTR 4.0.5 threshold height and doorway-to-deck movement.

The local JAR bytecode audit is in source/boarding_*bytecode.txt. This is a
limited reproduction of its unrotated Blockbench box conversion, boxContains,
bestPosition and four-corner clampPosition, not an in-game integration test.
"""
import hashlib
import json
import math
import pathlib

R = pathlib.Path(__file__).resolve().parents[1]


def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def resource(value):
    namespace, path = value.split(':', 1)
    return R / 'assets' / namespace / path


def bounds(element):
    # BlockbenchElement.setModelPart rounds cube sizes to whole pixels.
    # ModelPropertiesPart.addBox reverses Z again for an unflipped position.
    assert element['rotation'] == element['origin'] == [0, 0, 0]
    lo, hi = element['from'], element['to']
    size = [math.floor(b - a + .5) for a, b in zip(lo, hi)]
    return ([(hi[0] - size[0]) / 16, (hi[1] - size[1]) / 16, lo[2] / 16],
            [hi[0] / 16, hi[1] / 16, (lo[2] + size[2]) / 16])


def contains(box, x, y, z):
    lo, hi = box
    return lo[0] <= x <= hi[0] and lo[1] - .75 <= y <= hi[1] + .75 and lo[2] <= z <= hi[2]


def step(boxes, x, y, z):
    positions = []
    for dx, dz in [(-.3, -.3), (.3, -.3), (.3, .3), (-.3, .3)]:
        px, pz = x + dx, z + dz
        candidates = [b for b in boxes if contains(b[0], px, y, pz)]
        if candidates:
            box, floor = max(candidates, key=lambda b: b[0][1][1])
        else:
            candidates = [b for b in boxes if abs(b[0][1][1] - y) <= 1]
            if not candidates:
                continue
            def distance(b):
                lo, hi = b[0]
                return max(lo[0] - px, 0, px - hi[0]) + max(lo[2] - pz, 0, pz - hi[2])
            box, floor = min(candidates, key=distance)
        lo, hi = box
        if floor:
            positions.append((max(lo[0], min(hi[0], px)) - px, hi[1],
                              max(lo[2], min(hi[2], pz)) - pz))
        elif contains(box, px, y, pz):
            positions.append((0, hi[1], 0))
    if not positions:
        return None
    return (x + max(positions, key=lambda p: abs(p[0]))[0],
            max(p[1] for p in positions), z + max(positions, key=lambda p: abs(p[2]))[2])


vehicles = read(R / 'assets/mtr/mtr_custom_resources.json')['vehicles']
checks = []
for vehicle in vehicles:
    model = next(m for m in vehicle['models'] if m['modelResource'].endswith('collision.bbmodel'))
    properties = read(resource(model['modelPropertiesResource']))
    assert properties['modelYOffset'] == 0
    positions = read(resource(model['positionDefinitionsResource']))
    assert positions['positionDefinitions'] == [{'name': 'main', 'positions': [{}]}]
    parts = {name: p['type'] for p in properties['parts'] for name in p['names']}
    elements = read(resource(model['modelResource']))['elements']
    boxes = [(bounds(e), parts[e['name']] == 'FLOOR') for e in elements]
    doors = [e for e in elements if parts[e['name']] == 'DOORWAY']
    assert len(doors) == 4 and sum(floor for _, floor in boxes) == 29
    assert all(abs(box[1][1] - 3.45) < 1e-6 for box, _ in boxes)
    for door in doors:
        box = bounds(door)
        side = -1 if box[1][0] < 0 else 1
        z = sum(b[2] for b in box) / 2
        assert contains(box, side * 2.0, 3.0, z), door['name']
        # Walk from the 3-block platform through each threshold into the cabin.
        y = 3.0
        for i in range(28):
            result = step(boxes, side * (2.05 - i * .05), y, z)
            assert result is not None, (vehicle['id'], door['name'], i)
            _, y, _ = result
            assert abs(y - 3.45) < 1e-6, (vehicle['id'], door['name'], y)
        # Negative control: old full-height door produces the reported lift,
        # then loses contact once all four corners leave the doorway.
        old = [dict(e) for e in elements]
        for e in old:
            if parts[e['name']] == 'DOORWAY':
                old_side = -1 if e['to'][0] < 0 else 1
                old_lo, old_hi = sorted([old_side * 1.65, old_side * 2.14])
                e['from'] = [old_lo * 16, 3.45 * 16, e['from'][2]]
                e['to'] = [old_hi * 16, 5.50 * 16, e['to'][2]]
        old_boxes = [(bounds(e), parts[e['name']] == 'FLOOR') for e in old]
        lifted = step(old_boxes, side * 2.05, 3.0, z)
        assert lifted is not None and lifted[1] == 5.50
        assert step(old_boxes, side * 1.0, lifted[1], z) is None
    checks.append({'vehicle': vehicle['id'], 'doors': 4, 'platform_y': 3.0,
                   'feet_y_after_boarding': 3.45, 'old_lift_and_loss_reproduced': True})

assert len(checks) == 8
report = {'status': 'PASS', 'scope': 'Local MTR 4.0.5 bytecode audit and movement regression; in-game retest pending',
          'doorway_checks': 32, 'vehicles': checks,
          'collision_sha256': hashlib.sha256(resource(model['modelResource']).read_bytes()).hexdigest()}
(R / 'source/boarding_checks.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf8')
print('Boarding regression PASS: 8 vehicles / 32 doorways; 3-block platform -> 3.45 m deck; old lift/drop reproduced')
