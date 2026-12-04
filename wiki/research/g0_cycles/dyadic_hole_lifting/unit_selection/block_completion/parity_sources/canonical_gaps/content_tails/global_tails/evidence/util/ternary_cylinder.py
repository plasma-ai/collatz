"""Exact first test of the internal past-cylinder layout for canonical content."""
import json
from itertools import product
from window_probe import ASSETS,OUTPUT,build,triangle,need,val

w=json.loads((ASSETS/'word_15601_1.json').read_text())
D,n,h=build(w)
K,E=len(w),sum(w)
mc=(K-1)//2-(E-(E%6 or 6))//6
choice=None
for f in range(4*mc-200):
    j=f+1
    if w[f]!=3 or h[f]!=h[j]+1:
        continue
    ls=[l for l in range(((j+15)//4)*4,4*mc,4) if h[l]==h[j]+16]
    if ls:
        choice=(f,j,ls[0])
        break
need(choice is not None,'literal 16,1,0 height-pattern recipe exists')
f,j,l=choice
vec,_=triangle(n,h,choice)
cs=dict(vec)
need(abs(cs[f])==65535 and abs(cs[j])==32767 and abs(cs[l])==32768,'primitive canonical coefficients')
H=8*cs[f]+3*cs[j]
need(H and val(H,3)==5 and cs[l]%3!=0,'nonconstant initial pair with five ternary digits of content')
precision=5
modulus=3**precision
constant=cs[j]*pow(8,-1,modulus)%modulus
target=-constant*pow(cs[l],-1,modulus)%modulus
blocks=[[1,1,1,3],[1,1,3,1],[1,3,1,1],[3,1,1,1]]
rows=[]
for a,b in product(range(4),repeat=2):
    ww=w.copy()
    ww[l-8:l-4]=blocks[a]
    ww[l-4:l]=blocks[b]
    DD,nn,hh=build(ww)
    need(DD==D,'fixed literal denominator')
    xl=int(nn[l]%modulus)*pow(int(D%modulus),-1,modulus)%modulus
    z=sum(c*nn[t] for t,c in vec)
    actual=int(z%modulus)*pow(int(D%modulus),-1,modulus)%modulus
    need(actual==(constant+cs[l]*xl)%modulus,'initial pair disappears and whole constant remains')
    rows.append(dict(choices=[a,b],state_residue=xl,form_residue=actual,valuation=val(z,3)))
out=dict(K=K,E=E,input=1,labels=choice,vector=vec,initial_leading_integer=H,precision=precision,
         target=target,completions=len(rows),distinct_state_residues=len({r['state_residue'] for r in rows}),
         max_atom=max(sum(t['state_residue']==r['state_residue'] for t in rows) for r in rows),
         hits=sum(r['form_residue']==0 for r in rows),rows=rows)
need(out['distinct_state_residues']==4 and out['max_atom']==4,'five ternary digits expose one complete climb block; the extra digit is fixed')
(OUTPUT/'ternary_cylinder.json').write_text(json.dumps(out,indent=1))
print(json.dumps({k:v for k,v in out.items() if k!='rows'}),flush=True)
