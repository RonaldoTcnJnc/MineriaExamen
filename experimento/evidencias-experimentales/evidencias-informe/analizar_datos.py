import csv
import hashlib
import glob
import os

from pathlib import Path

root = Path(__file__).resolve().parents[3]
out = Path(__file__).resolve().parent

dataset_files = sorted(glob.glob(str(root / 'datasets/*.csv')))
a_files = [root / f'experimento/a{i}.csv' for i in range(1, 5)]

def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()

def analyze(path):
    path = Path(path)
    header = None
    rows = 0
    patients = set()
    dates = []
    wrong_period = 0
    field_counts = {}
    constant = {}
    out_of_period = []

    period_expected = None
    name = path.name
    for y in range(2019, 2024):
        if str(y) in name:
            period_expected = y
            break

    with open(path, 'r', encoding='utf-8-sig', newline='') as f:
        reader = csv.reader(f, delimiter=';', quotechar='"')
        header = next(reader)
        constant = {h: None for h in header}
        constant_first = {h: True for h in header}
        for row in reader:
            rows += 1
            field_counts[len(row)] = field_counts.get(len(row), 0) + 1
            if len(row) != len(header):
                continue
            record = dict(zip(header, row))
            if record.get('DOCUMENTO_ANONIMIZADO'):
                patients.add(record['DOCUMENTO_ANONIMIZADO'])
            date_value = record.get('FECHA_ATENCION', '')[:10]
            if date_value:
                dates.append(date_value)
            if period_expected:
                try:
                    actual_year = int(date_value[:4])
                    if actual_year != period_expected:
                        wrong_period += 1
                        if len(out_of_period) < 5:
                            out_of_period.append(date_value)
                except Exception:
                    pass
            for h, value in record.items():
                if constant_first[h]:
                    constant[h] = value
                    constant_first[h] = False
                elif constant[h] != value:
                    constant[h] = '<VARIABLE>'

    constant_columns = [h for h, v in constant.items() if v != '<VARIABLE>']
    return {
        'path': str(path),
        'size': path.stat().st_size,
        'sha256': sha256(path),
        'columns': len(header),
        'header': header,
        'rows': rows,
        'patients': len(patients),
        'date_min': min(dates) if dates else '',
        'date_max': max(dates) if dates else '',
        'wrong_period': wrong_period,
        'out_of_period_examples': out_of_period,
        'field_counts': field_counts,
        'constant_columns': constant_columns,
    }

results = {}
for p in dataset_files + [str(p) for p in a_files]:
    results[p] = analyze(p)

lines = []
lines.append('EVIDENCIA DE DATOS Y PERIODOS')
lines.append('===============================')
lines.append('')
lines.append('Archivos de periodos del directorio datasets/')
for p in dataset_files:
    r = results[p]
    lines.append(f"- {Path(p).name}")
    lines.append(f"  Filas: {r['rows']}")
    lines.append(f"  Pacientes distintos: {r['patients']}")
    lines.append(f"  Fecha: {r['date_min']} -> {r['date_max']}")
    lines.append(f"  Tamaño: {r['size']} bytes")
    lines.append(f"  SHA-256: {r['sha256']}")
    lines.append(f"  Columnas: {r['columns']}")
    lines.append(f"  Conteo por número de campos: {r['field_counts']}")
    lines.append(f"  Filas fuera del periodo: {r['wrong_period']}")
    if r['out_of_period_examples']:
        lines.append(f"  Fechas de ejemplo fuera del periodo: {r['out_of_period_examples']}")

lines.append('')
lines.append('Archivos usados por los experimentos a1.csv-a4.csv')
for p in [str(p) for p in a_files]:
    r = results[p]
    lines.append(f"- {Path(p).name}: filas={r['rows']}, pacientes={r['patients']}, rango={r['date_min']}->{r['date_max']}, tamaño={r['size']}, sha256={r['sha256']}")

lines.append('')
lines.append('Correspondencia por tamaño y SHA-256 con datasets/')
for ap in [str(p) for p in a_files]:
    ar = results[ap]
    matches = [Path(dp).name for dp in dataset_files if results[dp]['sha256'] == ar['sha256']]
    lines.append(f"- {Path(ap).name}: {matches if matches else 'SIN COINCIDENCIA EXACTA'}")

# Patients appearing in more than one experiment file
sets = []
for ap in [str(p) for p in a_files]:
    s = set()
    with open(ap, 'r', encoding='utf-8-sig', newline='') as f:
        reader = csv.reader(f, delimiter=';', quotechar='"')
        header = next(reader)
        idx = header.index('DOCUMENTO_ANONIMIZADO')
        for row in reader:
            if len(row) == len(header):
                s.add(row[idx])
    sets.append(s)

lines.append('')
lines.append('Pacientes en más de un archivo a1.csv-a4.csv')
appear = {}
for i, s in enumerate(sets, 1):
    for doc in s:
        appear.setdefault(doc, []).append(i)
more_than_one = {doc: inds for doc, inds in appear.items() if len(inds) > 1}
lines.append(f"Pacientes presentes en al menos 2 archivos: {len(more_than_one)}")
lines.append('Identificadores de pacientes omitidos por privacidad.')

# Constant columns and field counts for a1 and period 2019
p = str(a_files[0])
r = results[p]
lines.append('')
lines.append('Comprobacion de formato del archivo a1.csv')
lines.append(f"Conteo por número de campos: {r['field_counts']}")
lines.append(f"Columnas con el mismo valor en todas las filas: {r['constant_columns']}")

(out / 'datos-estadisticas.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8')
print((out / 'datos-estadisticas.txt'))
