from pathlib import Path
import hashlib
base = Path(__file__).resolve().parent
rows = (base / 'SHA256SUMS').read_text(encoding='utf-8').splitlines()
for row in rows:
    expected, filename = row.split('  ', 1)
    if hashlib.sha256((base / filename).read_bytes()).hexdigest() != expected:
        raise SystemExit(f'Checksum mismatch for {filename}')
print(f'PASS — {len(rows)} files verified.')
