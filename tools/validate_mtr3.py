"""Validate archive integrity, references and byte-identical asset reuse."""
import hashlib
import json
import pathlib
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
PACK = ROOT / 'mtr3'
read = lambda p: json.loads(p.read_text(encoding='utf8'))
provenance = read(PACK / 'ASSET_PROVENANCE.json')['files']
for file, expected in provenance.items():
    assert hashlib.sha256((PACK / file).read_bytes()).hexdigest() == expected
    assert (PACK / file).read_bytes() == (ROOT / file).read_bytes()
trains = read(PACK / 'assets/mtr/mtr_custom_resources.json')['custom_trains']
assert len(trains) == 8
assert set(trains) == {v['id'] for v in read(ROOT / 'assets/mtr/mtr_custom_resources.json')['vehicles']}
for train in trains.values():
    assert train['base_type'] == 'airplane_39_3'
    assert 1 + train['rider_offset'] == 3.45
    for resource in train['script_files']:
        assert (PACK / 'assets' / resource.replace(':', '/')).is_file()
    config = json.loads(train['script_texts'][0].split(' = ', 1)[1].rstrip(';'))
    for resource in config.values():
        assert (PACK / 'assets' / resource.replace(':', '/')).is_file()
assert not (PACK / 'README.md').exists(), 'Maintain only the root README'
assert read(ROOT / 'pack.mcmeta')['pack']['supported_formats'] == {'min_inclusive': 6, 'max_inclusive': 46}
assert read(PACK / 'pack.mcmeta')['pack']['supported_formats'] == {'min_inclusive': 6, 'max_inclusive': 15}
archives = []
for file in sorted((ROOT / 'dist').glob('C919-*.zip')):
    with zipfile.ZipFile(file) as z:
        assert z.testzip() is None
        assert len(z.namelist()) == len(set(z.namelist()))
        assert 'pack.mcmeta' in z.namelist()
        assert all(name in ['pack.mcmeta', 'pack.png'] or name.startswith('assets/') for name in z.namelist())
        assert not any(name.lower().endswith('.md') for name in z.namelist())
        manifest = read(ROOT / 'source/release_manifests' / (file.stem + '.json'))
        assert set(z.namelist()) == set(manifest)
        for name, meta in manifest.items():
            data = z.read(name)
            assert len(data) == meta['bytes'], (file.name, name)
            assert hashlib.sha256(data).hexdigest() == meta['sha256'], (file.name, name)
        if 'MTR3' in file.name:
            for p in PACK.rglob('*'):
                relative = p.relative_to(PACK).as_posix()
                if p.is_file() and p.suffix.lower() != '.md' and (relative in ['pack.mcmeta', 'pack.png'] or relative.startswith('assets/')):
                    assert z.read(relative) == p.read_bytes()
        else:
            assert z.read('pack.mcmeta') == (ROOT / 'pack.mcmeta').read_bytes()
        archives.append(file.name)
report = {'status': 'PASS', 'scope': 'Offline validation; no MTR3 client/OpenGL test', 'liveries': 8,
          'byte_identical_assets': len(provenance), 'archives': archives,
          'mtr3_mc': ['1.17.1', '1.18.2', '1.19.2', '1.19.3', '1.19.4', '1.20.1']}
(ROOT / 'source/mtr3_validation.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf8')
print(json.dumps(report, ensure_ascii=False))
