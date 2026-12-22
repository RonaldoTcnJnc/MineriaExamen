from collections import defaultdict
from itertools import combinations

rows = [
('686706','HUANUCO','LEUCEMIA','M',14,'Consulta externa'),
('575824','CUSCO','LEUCEMIA','F',36,'Internamiento sin intervención'),
('575824','CUSCO','LEUCEMIA','F',36,'Consulta externa'),
('698353','MOQUEGUA','LEUCEMIA','F',7,'Consulta externa'),
('698353','MOQUEGUA','LEUCEMIA','F',7,'Consulta externa'),
('100639','LIMA METROP.','MAMA','F',56,'Consulta externa'),
('100639','LIMA METROP.','MAMA','F',56,'Apoyo al diagnóstico'),
('686706','HUANUCO','LEUCEMIA','M',14,'Internamiento sin intervención'),
('234938','CAJAMARCA','CUELLO UTERINO','F',49,'Consulta externa'),
('409548','HUANUCO','MAMA','F',62,'Internamiento sin intervención'),
('234938','CAJAMARCA','CUELLO UTERINO','F',49,'Interv. quirúrgica ambulatoria'),
('409548','HUANUCO','MAMA','F',62,'Consulta externa'),
('686706','HUANUCO','LEUCEMIA','M',14,'Internamiento sin intervención'),
('10005F','LIMA METROP.','PROSTATA','M',70,'Consulta externa'),
('772251','LIMA METROP.','LEUCEMIA','M',6,'Consulta externa'),
('772251','LIMA METROP.','LEUCEMIA','M',6,'Apoyo al diagnóstico'),
('772251','LIMA METROP.','LEUCEMIA','M',6,'Internamiento sin intervención'),
]

service = {
'Consulta externa':'S:CE',
'Internamiento sin intervención':'S:HOSP',
'Apoyo al diagnóstico':'S:DX',
'Interv. quirúrgica ambulatoria':'S:QX_AMB',
}
cancer = {
'LEUCEMIA':'G:LEUCEMIA','MAMA':'G:MAMA','PROSTATA':'G:PROSTATA','CUELLO UTERINO':'G:CUELLO_UTERINO'
}

def age(e):
    if e < 18: return 'EDAD<18'
    if e < 40: return 'EDAD18-39'
    if e < 60: return 'EDAD40-59'
    return 'EDAD60+'

baskets = {}
for doc, region, group, sex, agev, srv in rows:
    items = {service[srv], cancer[group], 'SEXO:' + sex, age(agev)}
    baskets.setdefault(doc, [agev, set()])[1].update(items)
    baskets[doc][0] = min(baskets[doc][0], agev)

# rebuild age item using minimum age, as Canasta <> does
transactions=[]
for doc,(minimum,items) in baskets.items():
    items=items-{x for x in items if x.startswith('EDAD')}
    items.add(age(minimum))
    transactions.append(items)

item_count=defaultdict(int)
pair_count=defaultdict(int)
for items in transactions:
    for x in items: item_count[x]+=1
    for x,y in combinations(sorted(items),2): pair_count[(x,y)]+=1

N=len(transactions)
frequent={x:n for x,n in item_count.items() if n/N>=3/8}
frequent_pairs={(x,y):n for (x,y),n in pair_count.items() if n/N>=3/8}

print('N',N)
print('items_without_region',sorted(set().union(*transactions)))
print('item_count',dict(sorted(item_count.items())))
print('frequent',dict(sorted(frequent.items())))
print('frequent_pairs',dict(sorted(frequent_pairs.items())))
print('pairs_containing_infrequent',sum(1 for p,n in pair_count.items() if p[0] not in frequent or p[1] not in frequent))

for x,y in [('EDAD<18','G:LEUCEMIA'),('G:LEUCEMIA','S:HOSP'),('SEXO:F','S:HOSP'),('G:PROSTATA','SEXO:M')]:
    pair=item_count[x] if x=='EDAD<18' and y=='G:LEUCEMIA' else None
    support=pair_count.get(tuple(sorted((x,y))),0)/N
    confidence=support*N/item_count[x]
    consequent_support=item_count[y]/N
    lift=confidence/consequent_support
    print(x,'->',y,'support',support,'confidence',confidence,'lift',lift)
