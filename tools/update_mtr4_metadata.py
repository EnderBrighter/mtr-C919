"""Update runtime metadata; keep documentation outside release ZIPs."""
import hashlib
import json
import pathlib
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
for archive in (ROOT / 'dist').glob('C919-MTR4*.zip'):
    target = archive.with_suffix('.zip.tmp')
    manifest = {}
    with zipfile.ZipFile(archive) as src, zipfile.ZipFile(target, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as dst:
        for entry in src.infolist():
            name = entry.filename
            if name not in ['pack.mcmeta', 'pack.png'] and not name.startswith('assets/'):
                continue
            if name.lower().endswith('.md'):
                continue
            data = (ROOT / 'pack.mcmeta').read_bytes() if name == 'pack.mcmeta' else src.read(name)
            dst.writestr(entry, data)
            manifest[name] = {'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}
    with zipfile.ZipFile(archive) as src, zipfile.ZipFile(target) as dst:
        assert dst.testzip() is None
        for name in dst.namelist():
            if name != 'pack.mcmeta':
                assert src.read(name) == dst.read(name), name
    target.replace(archive)
    manifest_path = ROOT / 'source/release_manifests' / (archive.stem + '.json')
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf8')
    print(archive.name + ': runtime metadata updated; documents excluded')
(ROOT / 'dist/SHA256.txt').write_text(''.join(
    hashlib.sha256(p.read_bytes()).hexdigest() + '  ' + p.name + chr(10)
    for p in sorted((ROOT / 'dist').glob('*.zip'))), encoding='utf8')
