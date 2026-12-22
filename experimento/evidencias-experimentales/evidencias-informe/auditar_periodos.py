import re
from pathlib import Path

base = Path('/home/ronal/Documentos/MineriaExamen/experimento/evidencias-experimentales/evidencias-informe')
rules = {}

for year in range(2019, 2024):
    text = (base / f'periodo-{year}.log').read_text(errors='replace')
    found = set()
    for line in text.splitlines():
        m = re.match(r'^([^\s].*?)\s+->\s+(.*?)\s+([0-9.]+)\s+([0-9.]+)\s+([0-9.]+)\s*$', line)
        if m:
            found.add((m.group(1).strip(), m.group(2).strip(), m.group(3), m.group(4), m.group(5)))
    rules[year] = found

pairs = {y: {(a, b) for a, b, *_ in rs} for y, rs in rules.items()}
print('common_2019_2023', len(set.intersection(*(pairs[y] for y in range(2019, 2024)))))
print('common_2020_2023', len(set.intersection(*(pairs[y] for y in range(2020, 2024)))))

for y in range(2019, 2024):
    print(y, len(rules[y]), 'rules')

for target in [('G:PROSTATA', 'SEXO:M'), ('EDAD<18', 'S:HOSP')]:
    print(target)
    for y in range(2019, 2024):
        found = [r for r in rules[y] if r[0] == target[0] and r[1] == target[1]]
        print(y, found)
