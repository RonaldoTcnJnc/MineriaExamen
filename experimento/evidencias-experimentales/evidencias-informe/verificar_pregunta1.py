import csv
import glob
import os

outputs=[]
for path in sorted(glob.glob('datasets/*.csv')):
    rows=0
    fields20=0
    with_quote=0
    semicolon_inside_fields=0
    with open(path,'r',encoding='utf-8-sig',newline='') as f:
        reader=csv.reader(f,delimiter=';',quotechar='"')
        header=next(reader)
        for row in reader:
            rows+=1
            if len(row)==20:
                fields20+=1
            if any('"' in value for value in row):
                with_quote+=1
            if any(';' in value for value in row):
                semicolon_inside_fields+=1
    outputs.append(f"{os.path.basename(path)}: filas={rows}; campos20={fields20}; filas_con_comillas={with_quote}; campos_con_punto_y_coma={semicolon_inside_fields}")

print('\n'.join(outputs))
