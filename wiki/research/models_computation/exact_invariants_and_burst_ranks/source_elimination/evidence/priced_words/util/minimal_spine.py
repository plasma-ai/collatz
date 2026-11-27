"""Exact minimal odd-predecessor spine, with the original affine price."""
import json
from pathlib import Path

B = Path(__file__).resolve().parents[1] / 'output'
d0=json.loads((Path(__file__).resolve().parents[2] / 'late_boundary/assets/fixed_source.json').read_text())


CHECK_COUNT = 0


def need(ok, label):
    global CHECK_COUNT
    CHECK_COUNT += 1
    if not ok:
        raise RuntimeError(label)


def spine(j,cap=8):
    N=d0['N0']+d0['P']*j
    D=3**23;C0=452462283127
    mod=3**(cap+64)
    residue=(4*pow(2,N,mod)-5)%mod
    p,c,d=4,5,1
    rows=[]
    for r in range(cap+1):
        z=residue+1;v=0
        while z%3==0:
            v+=1;z//=3
        need(3**v<mod,'enough native residue precision')
        a=(3**v)*d
        L=a*2**36-D*(2**v)*p
        K=a*(D-C0)-D*(2**v)*(d-c)
        need(N>abs(K).bit_length(),'exact leading price dominates constant')
        need(N>c.bit_length(),'positive ordinary ancestor')
        sign=(L>0)-(L<0) if L else (K>0)-(K<0)
        rows.append({'r':r,'v3_shift':v,'x_mod3':residue%3,'p':str(p),'c':str(c),'d':str(d),
                     'price_leading':str(L),'price_constant':str(K),'payer':sign>0})
        if sign>0:
            reason='payer';break
        if residue%3==0:
            reason='odd-predecessor trap';break
        if r==cap:
            reason='finite cap';break
        s=1 if residue%3==2 else 2
        num=(2**s)*residue-1
        need(num%3==0,'native inverse odd step')
        mod//=3
        residue=(num//3)%mod
        p,c,d=(2**s)*p,(2**s)*c+d,3*d
    return {'j':str(j),'N':str(N),'reason':reason,'rows':rows}


rows=[spine(j) for j in [0,7,25,156,900244454,d0['j'],d0['j']+2**256,d0['j']+2**1160]]
need(pow(2,d0['P'],729)==1,'uniform j period')
need(pow(2,d0['N0'],729)==649,'fixed native residue')
need((256*649-661)%729==0,'uniform terminal ternary trap')
need(d0['N0']%54==0 and (d0['N0']//27)%3!=0,'v3(N0)=3 and even N0')
need(d0['P']%81==0 and d0['P']%2==0,'unchanged v3 and parity')
need(64*(3**23)-81*(2**36)>0,'Q0 original price leading')
need(81*452462283127-145*(3**23)>0,'Q0 original price constant')
x=111
word=''
for _ in range(10):
    bit=x&1;word+='O' if bit else 'E'
    x=(3*x+1)//2 if bit else x//2
need(x==719 and word=='OOOOEOOEOO','R320 numerical nonpower donor')
(B/'greedy_numeric.json').write_text(json.dumps(rows,indent=2)+'\n')
print(json.dumps([{'j_suffix':r['j'][-12:],'reason':r['reason'],'odd_steps':len(r['rows'])-1,'last':r['rows'][-1]} for r in rows],indent=2))
print('pre-boundary final price coefficients',64*(3**23)-81*(2**36),81*452462283127-145*(3**23))
