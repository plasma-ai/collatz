"""Solver-free arbitrary-integer replay of the 127-body finite subcone."""
from pathlib import Path
import json,sys
from collections import Counter
import flint
D=Path(__file__).resolve().parents[1] / 'assets'
OUT=D.parent/'output'
OUT.mkdir(exist_ok=True)
ROOT=Path(__file__).resolve().parents[6]
sys.path.insert(0,str(ROOT/'wiki/theory/models_computation/L10953_correlated_joint_bank_certificates/evidence/util'))
from replay import raw,S,literal_rows
from polynomial_classification import representation, polynomial
x=json.loads((D/'polynomial_pool.json').read_text());rows=json.loads((ROOT/'wiki/theory/models_computation/L10953_correlated_joint_bank_certificates/evidence/assets/joint_rows.json').read_text());literal_rows(rows)
keep=x['polynomial_indices'];pool=[tuple(p) for p in x['pool']];dual=x['result']['dual'];ep=Counter();mass=0
for i,w in zip(dual['support'],map(int,dual['weights'])):
    if w<0:raise ValueError('negative dual weight')
    r=rows[i];ep[r['source']]+=w;ep[r['target']]-=w;mass+=w*r['margin']
original=json.loads((ROOT/'wiki/theory/models_computation/L10953_correlated_joint_bank_certificates/evidence/assets/open_subjects.json').read_text())['pool']
if [list(nm) for nm in pool] != original:raise ValueError('unchanged full raw pool')
actual=[j for j,nm in enumerate(pool) if polynomial(representation(nm))]
if keep!=actual or len(keep)!=127:raise ValueError('polynomial classification')
if len(dual['support'])!=len(dual['weights']) or len(set(dual['support']))!=len(dual['support']):raise ValueError('dual coverage')
eps=[(n,w) for n,w in ep.items() if w];p=len(keep)
for nm in pool:
    a,b,c=representation(nm)
    for n,w in eps:
        if n==1:continue
        v=a.copy()
        for bit in bin(n)[2:][::-1]:v=v@b[int(bit)]
        if int(v@c)!=raw(n,nm):raise ValueError(('representation mismatch',nm,n))
q=[[raw(n,pool[j]) for j in keep] for n,w in eps];rr=[[raw(S(n),pool[j]) for j in keep] for n,w in eps]
base=[sum(w*row[j] for (n,w),row in zip(eps,q)) for j in range(p)]
a=flint.fmpz_mat(p,len(eps),[eps[i][1]*q[i][j] for j in range(p) for i in range(len(eps))]);b=flint.fmpz_mat(len(eps),p,[v for row in rr for v in row]);prod=a*b
prices=base+[int(prod[i,j]) for i in range(p) for j in range(p)]
if not mass>0 or str(mass)!=dual['margin_mass']:raise ValueError('margin mass')
if not max(prices)<=0 or str(max(prices))!=dual['maximum_price']:raise ValueError('dual prices')
if sum(z==0 for z in prices)!=dual['zero_prices']:raise ValueError('zero prices')
maxprod=max(max(rowq)*max(rowr) for rowq,rowr in zip(q,rr))
report={'bodies':p,'columns':len(prices),'support':len(dual['support']),'maximum_price':max(prices),'zero_prices':sum(z==0 for z in prices),'margin_mass':str(mass),'max_product_on_dual_endpoints':str(maxprod)}
print({k:v for k,v in report.items() if k!='margin_mass'})
(OUT/'polynomial_replay.json').write_text(json.dumps(report,indent=2)+'\n')
