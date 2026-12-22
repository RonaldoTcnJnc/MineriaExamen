from pathlib import Path

base = Path('/home/ronal/Documentos/MineriaExamen/experimento/evidencias-experimentales/escenario-B')

def read_cnt(path):
    n = 0
    items = {}
    pairs = {}
    for line in path.read_text(errors='replace').splitlines():
        parts = line.split(';')
        if parts[0] == 'N':
            n = int(parts[1])
        elif parts[0] == '1':
            items[parts[1]] = int(parts[2])
        elif parts[0] == '2':
            pairs[(parts[1], parts[2])] = int(parts[3])
    return n, items, pairs

antecedents = ['G:ESTOMAGO', 'EDAD<18']
consequents = ['EDAD60+', 'S:QX_AMB']

for i in range(1,5):
    n, items, pairs = read_cnt(base/f'nodo{i}.cnt')
    print('Nodo',i,'N',n)
    for x,y in zip(antecedents,consequents):
        print(x,'antecedente',items.get(x), y,'par',pairs.get(tuple(sorted((x,y))),0),
              'confidence',pairs.get(tuple(sorted((x,y))),0)/items[x] if items.get(x) else None)

# global
N=0; items={}; pairs={}
for i in range(1,5):
    ni,ai,pi=read_cnt(base/f'nodo{i}.cnt')
    N+=ni
    for k,v in ai.items(): items[k]=items.get(k,0)+v
    for k,v in pi.items(): pairs[k]=pairs.get(k,0)+v
print('GLOBAL N',N)
for x,y in zip(antecedents,consequents):
    k=tuple(sorted((x,y)))
    print(x,y,'antecedente',items.get(x),'par',pairs.get(k,0),'confidence',pairs.get(k,0)/items[x])
print('G:ESTOMAGO support-confidence-lift', pairs.get(('EDAD60+','G:ESTOMAGO'),0)/N,
      pairs.get(('EDAD60+','G:ESTOMAGO'),0)/items['G:ESTOMAGO'],
      (pairs.get(('EDAD60+','G:ESTOMAGO'),0)/items['G:ESTOMAGO'])/(items['EDAD60+']/N))
