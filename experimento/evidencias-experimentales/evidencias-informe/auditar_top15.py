import re
from pathlib import Path

base=Path('/home/ronal/Documentos/MineriaExamen/experimento/evidencias-experimentales')

def top_rules(path):
    text=path.read_text(errors='replace')
    rs=[]
    for line in text.splitlines():
        m=re.match(r'^([^\s].*?)\s+->\s+(.*?)\s+([0-9.]+)\s+([0-9.]+)\s+([0-9.]+)\s*$',line)
        if m:
            rs.append((m.group(1).strip(),m.group(2).strip(),m.group(3),m.group(4),m.group(5)))
    return rs

local=top_rules(base/'local-N16.log')[:15]
a=top_rules(base/'escenario-A/fusion.log')[:15]
b=top_rules(base/'escenario-B/fusion-sim.log')[:15]
print('A shared',len(set((x,y) for x,y,*rest in local)&set((x,y) for x,y,*rest in a)))
print('A only vs local',[r for r in local if (r[0],r[1]) not in {(x,y) for x,y,*rest in a}])
print('A top',[r for r in a])
print('B equals local',[(x,y,s,c,l) for x,y,s,c,l in b]==[(x,y,s,c,l) for x,y,s,c,l in local])
