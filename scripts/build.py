#!/usr/bin/env python3
"""Build the published catalog: one zip per template and templates.json.

Usage: build.py <output folder>
"""
import hashlib, json, pathlib, sys, urllib.parse, zipfile

root = pathlib.Path(__file__).resolve().parent.parent
out = pathlib.Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)

catalog = []
for folder in sorted(p for p in (root / 'templates').iterdir() if p.is_dir()):
    meta = json.loads((folder / 'template.json').read_text())
    archive = out / f'{folder.name}.zip'
    with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED) as z:
        for f in sorted(folder.iterdir()):
            # A fixed timestamp keeps the checksum the same until a file changes.
            info = zipfile.ZipInfo(f.name, (2020, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, f.read_bytes())
    data = archive.read_bytes()
    catalog.append({
        'id': folder.name,
        **{k: meta[k] for k in ('title', 'description', 'author', 'license')},
        'tags': meta.get('tags', []),
        'webDataHosts': sorted({urllib.parse.urlsplit(w['url']).hostname for w in meta.get('webData', [])}),
        'zip': archive.name,
        'size': len(data),
        'sha256': hashlib.sha256(data).hexdigest(),
    })

(out / 'templates.json').write_text(json.dumps({'version': 1, 'templates': catalog}, indent=2) + '\n')
print(f'{len(catalog)} template(s) written to {out}')
