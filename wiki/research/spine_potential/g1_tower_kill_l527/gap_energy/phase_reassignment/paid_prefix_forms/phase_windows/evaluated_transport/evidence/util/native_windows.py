"""Two simultaneous cancellation windows on complete native row chains.

The polynomial is shared, but each window uses its own actual coefficients.
This tests a replacement for extracting a stair grammar from general H1.
"""
from fractions import Fraction as F
from pathlib import Path
import itertools
import json
import math
import sys
from flint import fmpz_mat

HERE = Path(__file__).resolve().parent
from support import OUTPUT, FIXTURES, need
sys.path.insert(0,str(HERE))
sys.path.insert(0, str(HERE.parents[2] / 'evidence/util'))
import word_forms
import stair_phase_pair as sp

pc=word_forms.pc


def run(name,rows,n,r,m,q=3,sign=1,offset=2):
    N=m+r
    need((m>=n and len(rows)>=offset+N), 'check: m >= n and len(rows) >= offset + N')
    u0=int(rows[0]['u'])
    Ptot=Ktot=carry=0
    for i,row in enumerate(rows):
        u,v,C=int(row['u']),int(row['v']),int(row['C'])
        need((q**row['D']*u+sign*C==(1<<row['k'])*v), "check: q ** row['D'] * u + sign * C == (1 << row['k']) * v")
        if i: need((u==int(rows[i-1]['v'])), "check: u == int(rows[i - 1]['v'])")
        need((C>0 and u%2==v%2==1), 'check: C > 0 and u % 2 == v % 2 == 1')
        carry=q**row['D']*carry+sign*C*(1<<Ktot)
        Ptot+=row['D'];Ktot+=row['k']
        need((q**Ptot*u0+carry==(1<<Ktot)*v), 'check: q ** Ptot * u0 + carry == (1 << Ktot) * v')
        if q==5:
            need(((u<<row['depth'])%3==1 and (v<<row['next_depth'])%3==1), "check: (u << row['depth']) % 3 == 1 and (v << row['next_depth']) % 3 == 1")
    h0=min(min(x['D'],x['k']-1) for x in rows[:offset+N])-1
    need((h0>=0), 'check: h0 >= 0')
    configs=[]
    for j,off in enumerate((0,offset)):
        h=h0+j;z=F(1<<(h+1),q**h)
        prefix=rows[:off]
        Pc=Kc=Cc=0
        for row in prefix:
            Cc=q**row['D']*Cc+sign*int(row['C'])*(1<<Kc)
            Pc+=row['D'];Kc+=row['k']
        local=rows[off:off+N];P=K=0;c=[]
        for i,row in enumerate(local):
            P+=row['D']
            c.append(int(row['C'])*F(2)**(K-i*(h+1))*F(q)**((i+1)*h-P))
            K+=row['k']
        fn=pc.ev(c,z)
        need((q**h*int(local[0]['u'])+sign*fn==(1<<K)*F(q)**(h-P)*int(local[-1]['v'])), "check: q ** h * int(local[0]['u']) + sign * fn == (1 << K) * F(q) ** (h - P) * int(local[-1]['v'])")
        configs.append(dict(h=h,z=z,c=c,fn=fn,P=P,K=K,Pc=Pc,Kc=Kc,Cc=Cc,endpoint=int(local[-1]['v'])))
    constraints=[]
    for cfg in configs:
        c=cfg['c']
        for s in range(m,m+r):
            row=[c[s-j] for j in range(n+1)]
            den=math.lcm(*(x.denominator for x in row))
            ints=[int(den*x) for x in row];g=math.gcd(*ints)
            constraints.append([x//g for x in ints])
    Cmat=fmpz_mat(constraints)
    HH,U=Cmat.transpose().hnf(transform=True)
    zi=[i for i in range(n+1) if all(HH[i,j]==0 for j in range(2*r))]
    basis=fmpz_mat([[U[i,j] for j in range(n+1)] for i in zi]).lll()
    need((basis*Cmat.transpose()==fmpz_mat(basis.nrows(),2*r)), 'check: basis * Cmat.transpose() == fmpz_mat(basis.nrows(), 2 * r)')
    Qs=[[F(int(basis[i,j])) for j in range(n+1)] for i in range(basis.nrows())]
    def image(Q):
        ans=[]
        for cfg in configs:
            c=cfg['c'];z=cfg['z'];h=cfg['h']
            conv=lambda s:sum((Q[j]*c[s-j] for j in range(min(s,n)+1)),F(0))
            need((all(conv(s)==0 for s in range(m,m+r))), 'check: all((conv(s) == 0 for s in range(m, m + r)))')
            P=[conv(s) for s in range(m)]
            qv,pv=pc.ev(Q,z),pc.ev(P,z)
            scale=F(1<<cfg['Kc'],q**cfg['Pc'])
            a=q**h*qv
            b=q**h*qv*F(cfg['Cc'],q**cfg['Pc'])+scale*sign*pv
            E=scale*qv*(1<<cfg['K'])*F(q)**(h-cfg['P'])*cfg['endpoint']
            R=scale*sign*(qv*cfg['fn']-pv)
            need((a*u0+b==E-R), 'check: a * u0 + b == E - R')
            ans.append((a,b,E,R))
        return ans
    imgs=[image(Q) for Q in Qs]
    D=math.lcm(*(x.denominator for im in imgs for phase in im for x in phase[:2]))
    A=fmpz_mat([[int(D*x) for phase in im for x in phase[:2]] for im in imgs])
    HH,U=A.hnf(transform=True)
    nz=[i for i in range(HH.nrows()) if any(HH[i,j] for j in range(4))]
    need((len(nz)>=3), 'check: len(nz) >= 3')
    G=[math.gcd(*(int(HH[i,j]) for i in nz for j in (2*p,2*p+1))) for p in (0,1)]
    nu=[min(pc.min_finite(pc.valuation_or_none(im[p][2]),pc.valuation_or_none(im[p][3]))
            +pc.v2(D)-pc.v2(G[p]) for im in imgs if any(im[p])) for p in (0,1)]
    vmax=max(nu);w=[vmax-v for v in nu]
    B=fmpz_mat([[HH[i,j]//G[j//2]*(1<<w[j//2]) for j in range(4)] for i in nz])
    red,T=B.lll(transform=True)
    lifts=T*fmpz_mat([[U[i,j] for j in range(U.ncols())] for i in nz])
    order=sorted(range(red.nrows()),key=lambda i:max(abs(int(red[i,j])) for j in range(4)))[:3]
    out=[]
    for combo in [(i,) for i in order]+list(itertools.combinations(order,2)):
        v=[sum(int(red[i,j]) for i in combo) for j in range(4)]
        if v[0]*v[3]==v[1]*v[2]: continue
        coeff=[sum(int(lifts[i,j]) for i in combo) for j in range(lifts.ncols())]
        Q=[sum((a*qq[k] for a,qq in zip(coeff,Qs)),F(0)) for k in range(n+1)]
        priced=[sp.primitive_form(a,b,E,R,u0) for a,b,E,R in image(Q)]
        determinant=int(priced[0]['a'])*int(priced[1]['b'])-int(priced[0]['b'])*int(priced[1]['a'])
        need((determinant), 'check: determinant')
        bound=vmax-math.log2(max(map(abs,v)))
        need((min(f['gain'] for f in priced)>=bound-1e-8), "check: min((f['gain'] for f in priced)) >= bound - 1e-08")
        out.append(dict(combo=combo,gains=[f['gain'] for f in priced],bound=bound,determinant=str(determinant)))
    need((out), 'check: out')
    h3=max(abs(int(red[i,j])) for i in order for j in range(4))
    certified=vmax-(2*h3).bit_length()
    need((2*h3<1<<(vmax-certified)), 'check: 2 * h3 < 1 << vmax - certified')
    ans=dict(name=name,n=n,r=r,m=m,q=q,sign=sign,h0=h0,rows=offset+N,source_bits=u0.bit_length(),
             original_clock=sum(x['k'] for x in rows[:offset+N]),original_phase=sum(x['D'] for x in rows[:offset+N]),
             kernel_dimension=basis.nrows(),image_rank=len(nz),nu=nu,
             third_vector_bound=vmax-math.log2(h3)-1,certified_three_vector_gain=certified,
             best_gain=max(min(x['gains']) for x in out),candidates=out)
    print(json.dumps({k:v for k,v in ans.items() if k!='candidates'}),flush=True)
    return ans


if __name__=='__main__':
    fixtures=json.loads(FIXTURES.read_text())
    results=[]
    for name,n,r,m,q,s in [('deep',7,2,7,3,1),('stair14',7,2,7,3,1),
                           ('stair8_q3_s-1',5,1,5,3,-1),('stair8_q5_s1',5,1,5,5,1)]:
        results.append(run(name,fixtures[name],n,r,m,q=q,sign=s))
        floors = [606,42,21,7]
        need(results[-1]['certified_three_vector_gain'] >= floors[len(results)-1],
             'retained strict native-window bound')
        (OUTPUT / 'native_windows.json').write_text(json.dumps(results,indent=2)+'\n')
