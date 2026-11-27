"""Exact contact-image directions and the high-degree local index collapse."""
from math import gcd
from pathlib import Path

OUTPUT=Path(__file__).resolve().parents[1]/'output'
OUTPUT.mkdir(exist_ok=True)
import json
import sys

ROOT=next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
sys.path.insert(0,str(ROOT/'wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/full_word_contact/evidence'))
from util.contact import word,data,evaluate
from util.quotient import space,image_basis

checks=0


def require(ok,why):
    global checks
    checks+=1
    if not ok:
        raise AssertionError(why)


def remove(n,p):
    e=0
    while n%p==0:
        n//=p;e+=1
    return n,e


def test(name,i,h,H):
    ds,gaps=word(name,i+2*H+8)
    f=data(ds,gaps)
    vs,d,eq=space(f,i,H,h,h)
    images=[evaluate(f,i,H,d,v)[0] for v in vs]
    lifts,basis=image_basis(vs,images)
    (A,B),(_,C)=basis
    det=A*C
    detall=2**(d+f['N'][i])*3**f['S'][i]
    require(det%detall==0,'contact image is a sublattice of the unconstrained image')
    relative=det//detall
    exotic,e2=remove(relative,2)
    exotic,e3=remove(exotic,3)
    # Any integer direction has a literal integral coefficient lift after
    # multiplying by the image determinant. Full primitive division returns it.
    directions=[(1,0),(0,1),(2,3),(-3,5),(1,-f['M']),
                (1,2**(f['N'][i]+7)-f['M'])]
    for x,y in directions:
        g=gcd(x,y);x//=g;y//=g
        p=C*x;q=A*y-B*x
        v=[p*u+q*w for u,w in zip(*lifts)]
        actual=evaluate(f,i,H,d,v)[0]
        require(actual==(det*x,det*y),'adjugate gives the exact integer lift')
        require(gcd(*actual)==det,'full primitive direction independent of image index')
        require(all(sum(a*b for a,b in zip(r,v))==0 for r in eq),
                'all original contact constraints retained')
    if H>=2*h:
        a=[0]*(2*(H+1));a[h]=1
        b=[0]*(2*(H+1));b[H+1+h]=1
        for v in (a,b):
            require(all(sum(x*y for x,y in zip(r,v))==0 for r in eq),
                    'middle monomial has both complete contacts')
        multiplier=2**(h*d)*3**((H-h)*d)
        pure=[evaluate(f,i,H,d,v)[0] for v in (a,b)]
        require(pure==[(multiplier*2**d*3**f['S'][i],multiplier*2**d*f['B'][i]),
                       (0,multiplier*2**f['N'][i])],
                'middle monomial retains exact original clearing')
        require(multiplier*multiplier%relative==0,'relative index divides middle-monomial index')
        require(exotic==1,'every relative prime away from two and three disappears')
    return dict(name=name,i=i,h=h,H=H,rank=len(vs),relative_index_v2=e2,
                relative_index_v3=e3,relative_exotic=str(exotic),
                pure_midpoint=H>=2*h,basis=[[str(x) for x in row] for row in basis])


def main():
    rows=[]
    for name in ('ramp','thue','irregular'):
        for h in (2,3,4):
            for H in sorted({h,h+1,2*h}):
                row=test(name,8,h,H);rows.append(row)
                print(json.dumps({k:v for k,v in row.items() if k!='basis'}),flush=True)
    # The canonical fixed-source flag is the sharp second-direction control.
    flags=[]
    for M in (1,7,27,101):
        for V in (8,16,32):
            modulus=2**V
            residue=M%modulus
            root=(1,-M)
            require((root[0]*residue+root[1])%modulus==0,'ordinary root is retained at every precision')
            q,r=divmod(modulus,M)
            nonroot=(q,r)
            require(nonroot[0]*M+nonroot[1]==modulus,'one integer nonroot value')
            require(sum(map(abs,nonroot))<=modulus/M+M,'source-only upper norm')
            require(sum(map(abs,nonroot))*M>=modulus,'source-only lower norm')
            flags.append(dict(M=M,V=V,root=root,nonroot=nonroot))
    (OUTPUT/(Path(__file__).stem+'.json')).write_text(json.dumps(dict(checks=checks,rows=rows,flags=flags),indent=2)+'\n')
    print('PASS',checks,flush=True)


if __name__=='__main__':main()
