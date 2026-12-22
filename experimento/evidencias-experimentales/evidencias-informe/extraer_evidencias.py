import re
from pathlib import Path

base = Path(__file__).resolve().parent

period_rules = {}
period_summary = []

for year in range(2019, 2024):
    p = base / f'periodo-{year}.log'
    text = p.read_text(encoding='utf-8', errors='replace')
    first = text.splitlines()[0]
    residency = re.search(r'(\d[\d,]*) bytes maximum residency', text)
    elapsed = re.search(r'Total\s+time.*\(\s*([0-9.]+)s elapsed\)', text)
    allocated = re.search(r'([\d,]+) bytes allocated in the heap', text)
    productivity = re.search(r'Productivity\s+.*\(([^)]+) elapsed\)', text)

    rules = []
    for line in text.splitlines():
        m = re.match(r'^([^\s].*?)\s+->\s+(.*?)\s+([01]\.[0-9]+|[0-9]+\.[0-9]+)\s+([01]\.[0-9]+|[0-9]+\.[0-9]+)\s+([0-9]+\.[0-9]+)\s*$', line)
        if m:
            rules.append((m.group(1).strip(), m.group(2).strip(), m.group(3), m.group(4), m.group(5)))
    period_rules[year] = set((a, b) for a, b, *_ in rules)
    period_summary.append(
        f"{year}: {first} | elapsed={elapsed.group(1) if elapsed else 'N/D'} s | "
        f"maximum residency={residency.group(1) if residency else 'N/D'} bytes | "
        f"allocated={allocated.group(1) if allocated else 'N/D'} bytes | reglas={len(rules)}"
    )

common = set.intersection(*(period_rules[y] for y in range(2019, 2024)))

# 15 top rules of full local run
local = base.parent / 'local-N16.log'
text = local.read_text(encoding='utf-8', errors='replace')
top_rules = []
for line in text.splitlines():
    m = re.match(r'^([^\s].*?)\s+->\s+(.*?)\s+([01]\.[0-9]+|[0-9]+\.[0-9]+)\s+([01]\.[0-9]+|[0-9]+\.[0-9]+)\s+([0-9]+\.[0-9]+)\s*$', line)
    if m:
        top_rules.append((m.group(1).strip(), m.group(2).strip(), m.group(3), m.group(4), m.group(5)))

def write_top_rules(path):
    lines = ['15 reglas con mayor lift en local-N16', '===================================', '']
    for i, (a, b, support, confidence, lift) in enumerate(top_rules[:15], 1):
        lines.append(f"{i}. {a} -> {b} | soporte={support} | confianza={confidence} | lift={lift}")
    path.write_text('\n'.join(lines) + '\n', encoding='utf-8')

write_top_rules(base / '15-reglas-mayor-lift.txt')

speedup16 = 2.640 / 1.600
speedup24 = 2.640 / 1.630
p16 = (1 - 1/speedup16) / (1 - 1/16)
p24 = (1 - 1/speedup24) / (1 - 1/24)

report = []
report.append('EVIDENCIA LOCAL POR PERIODOS Y TOP-15')
report.append('====================================')
report.append('')
report.extend(period_summary)
report.append('')
report.append(f'Reglas presentes en los cinco periodos (pares X -> Y): {len(common)}')
for rule in sorted(common):
    report.append(f'{rule[0]} -> {rule[1]}')
report.append('')
report.append('Amilistad de desempeño local')
report.append(f'N1 elapsed=2.640 s; N16 elapsed=1.600 s; speedup_16={speedup16:.4f}x')
report.append(f'N24 elapsed=1.630 s; speedup_24={speedup24:.4f}x')
report.append(f'Estimación Amdahl con N16: P={p16:.6f} ({p16*100:.2f}% paralelizable); S_teorica_16={1/((1-p16)+p16/16):.4f}x')
report.append(f'Estimación Amdahl con N24: P={p24:.6f} ({p24*100:.2f}% paralelizable); S_teorica_24={1/((1-p24)+p24/24):.4f}x')

(base / 'periodos-resumen.txt').write_text('\n'.join(report) + '\n', encoding='utf-8')
print(base / 'periodos-resumen.txt')
print(base / '15-reglas-mayor-lift.txt')
