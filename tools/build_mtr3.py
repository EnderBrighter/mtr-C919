"""Repackage existing assets for MTR 3 + NTE; never rebuild the MTR4 model."""
import hashlib
import json
import pathlib
import shutil
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / 'mtr3'


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf8')


def build():
    vehicles = json.loads((ROOT / 'assets/mtr/mtr_custom_resources.json').read_text(encoding='utf8'))['vehicles']
    trains = {}
    copied = {}
    for vehicle in vehicles:
        body, cabin = vehicle['models'][:2]
        for model in [body, cabin]:
            for field in ['modelResource', 'textureResource']:
                ns, relative = model[field].split(':')
                path = pathlib.Path('assets') / ns / relative
                copied[path.as_posix()] = ROOT / path
                if path.suffix == '.obj':
                    for line in (ROOT / path).read_text(encoding='utf8').splitlines():
                        if line.startswith('mtllib '):
                            mtl = path.parent / line.split()[1]
                            copied[mtl.as_posix()] = ROOT / mtl
        trains[vehicle['id']] = {
            'name': vehicle['name'], 'color': vehicle['color'],
            'description': vehicle['description'] + ' MTR3 + NTE 0.5.2。',
            # Old MTR uses integer dimensions and adds 1 m to length for spacing.
            'base_type': 'airplane_39_3', 'rider_offset': 2.45,
            'has_gangway_connection': False, 'bogie_position': 0,
            'script_texts': ['var C919_CONFIG = ' + json.dumps({
                'body': body['modelResource'], 'cabin': cabin['modelResource'],
                'texture': body['textureResource'],
            }) + ';'],
            'script_files': ['c919:scripts/main.js'],
        }
    for relative, source in copied.items():
        target = OUT / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
    # Keep the MTL's fallback texture resolvable, even before scripted repaint.
    shutil.copy2(ROOT / 'assets/c919/models/cea.png', OUT / 'assets/c919/models/default.png')
    shutil.copy2(ROOT / 'pack.png', OUT / 'pack.png')
    write(OUT / 'assets/mtr/mtr_custom_resources.json', {'custom_trains': trains})
    write(OUT / 'pack.mcmeta', {'pack': {
        'pack_format': 15, 'supported_formats': {'min_inclusive': 6, 'max_inclusive': 15},
        'description': 'COMAC C919 / MTR 3.2.2 + NTE 0.5.2 / 8 liveries',
    }})
    write(OUT / 'ASSET_PROVENANCE.json', {
        'description': 'Byte-identical copies of MTR4 models, MTLs and livery textures.',
        'files': {p: hashlib.sha256(f.read_bytes()).hexdigest() for p, f in sorted(copied.items())},
    })
    dist = ROOT / 'dist'
    dist.mkdir(exist_ok=True)
    archive = dist / 'C919-MTR3-NTE.zip'
    manifest = {}
    files = [p for p in OUT.rglob('*') if p.is_file() and p.suffix.lower() != '.md'
             and (p.relative_to(OUT).as_posix() in ['pack.mcmeta', 'pack.png']
                  or p.relative_to(OUT).parts[0] == 'assets')]
    with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for file in sorted(files):
            relative = file.relative_to(OUT).as_posix()
            z.write(file, relative)
            manifest[relative] = {'bytes': file.stat().st_size, 'sha256': hashlib.sha256(file.read_bytes()).hexdigest()}
    write(ROOT / 'source/release_manifests' / (archive.stem + '.json'), manifest)
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        for p, m in manifest.items():
            assert hashlib.sha256(z.read(p)).hexdigest() == m['sha256']
    (dist / 'SHA256.txt').write_text(''.join(
        hashlib.sha256(p.read_bytes()).hexdigest() + '  ' + p.name + '\n'
        for p in sorted(dist.glob('*.zip'))), encoding='utf8')
    print(f'{archive.name}: {archive.stat().st_size} bytes, {len(manifest)} files; CRC and SHA256 PASS')


if __name__ == '__main__':
    build()
