"""Exact first test: pay a large canonical binary content inside its support."""
import json
from itertools import product
import gmpy2 as g
from gmpy2 import mpz
from window_probe import ASSETS, OUTPUT, build, triangle, val, need

original=json.loads((ASSETS/'word_15601_1.json').read_text())
K,E=len(original),sum(original)
mc=(K-1)//2-(E-(E%6 or 6))//6
base=[1,1,1,3]*mc+original[4*mc:]
D,n,hs=build(base)
m=95
labs=[0,4*m,8*m]
vec,_=triangle(n,hs,labs)
d=hs[labs[1]]-hs[labs[0]]
need(d==32 and hs[labs[2]]-hs[labs[1]]==d,'fixed equal-height-gap canonical source')
cs=dict(vec)
need(cs[labs[2]]%(1<<18)==0,'last coefficient disappears modulo tested precision')

# Backward affine transport of the first label to the middle label.
modulus=1<<18
inv3=pow(3,-1,modulus)
p,c=1,0
for a in reversed(base[:labs[1]]):
    p=p*(1<<a)*inv3%modulus
    c=((1<<a)*c-1)*inv3%modulus
linear=(cs[labs[0]]*p+cs[labs[1]])%modulus
constant=cs[labs[0]]*c%modulus
need(linear%2==1,'transported first pair has a unit coefficient')

blocks=[[1,1,1,3],[1,1,3,1],[1,3,1,1],[3,1,1,1]]
rows=[]
for choices in product(range(4),repeat=3):
    w=base.copy()
    for j,ch in enumerate(choices):
        w[labs[1]+4*j:labs[1]+4*j+4]=blocks[ch]
    DD,nn,hh=build(w)
    need(DD==D,'same literal closing denominator')
    z=sum(coef*nn[t] for t,coef in vec)
    residue=int(nn[labs[1]]%modulus)*pow(int(D%modulus),-1,modulus)%modulus
    actual=int(z%modulus)*pow(int(D%modulus),-1,modulus)%modulus
    need(actual==(linear*residue+constant)%modulus,'fixed target including cyclic closure')
    newvec,_=triangle(nn,hh,labs)
    rows.append(dict(choices=choices,middle_residue=residue,form_residue=actual,
                     valuation=val(z,2),canonical_same=newvec==vec or tuple((t,-cc) for t,cc in newvec)==vec))
need(len({r['middle_residue'] for r in rows})==64,'three literal climb blocks give distinct 18-bit residues')
counts={str(r):sum(x['form_residue']%(1<<r)==0 for x in rows) for r in (6,12,18)}
need(counts=={'6':16,'12':4,'18':1},'single internal congruence costs the actual independent blocks')
out=dict(source='all climb blocks 1113; input-1 descent and closing',K=K,E=E,m=m,height_gap=d,
         vector=vec,precision=18,linear=linear,constant=constant,counts=counts,
         canonical_completions=sum(x['canonical_same'] for x in rows),rows=rows)
(OUTPUT/'binary_cylinder.json').write_text(json.dumps(out,indent=1))
print(json.dumps({k:v for k,v in out.items() if k!='rows'}),flush=True)
