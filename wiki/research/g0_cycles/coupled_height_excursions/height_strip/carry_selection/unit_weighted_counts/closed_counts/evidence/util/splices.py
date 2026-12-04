"""Complete CRT cells, selected-half identities and conductor controls."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from pathlib import Path
import importlib.util
import json

ROOT = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file())
OUT = Path(__file__).resolve().parents[1] / "output"
OUT.mkdir(exist_ok=True)
EP = ROOT / "wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits/evidence/util/exact.py"
spec = importlib.util.spec_from_file_location("closed_counts_exact", EP)
ex = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ex)


def need(p, s):
    ex.require(p, s)


def words(t, a):
    for cuts in combinations(range(1, a), t - 1):
        k = (0, *cuts, a)
        yield tuple(k[i + 1] - k[i] for i in range(t))


def endpoint(z, w, d):
    for k in w:
        need((3 * z + d) % (1 << k) == 0, "forward integral")
        z = (3 * z + d) // (1 << k)
        need(z % 2 == 1 and z > 0, "forward odd positive")
    return z


def backward(z, w, d):
    path = [z]
    for k in reversed(w):
        need(((z << k) - d) % 3 == 0, "backward integral")
        z = ((z << k) - d) // 3
        need(z % 2 == 1, "backward odd")
        path.append(z)
    return path


def splice_cell(t, a, d, detailed=True):
    A, T = 3**t, 2**a
    D, M, L2 = T - A, T + A, 2*T
    L = L2*A
    W = list(words(t, a))
    N = [ex.rho(w) for w in W]
    f = [d*n*pow(D, -1, L2) % L2 for n in N]
    b = [d*n*pow(D, -1, A) % A for n in N]
    inv = pow(L2, -1, A)
    def Z(i,j):
        z = f[i] + L2*((b[j]-f[i])*inv % A)
        need(z > 0 and z % 2, "CRT representative")
        need((D*z-d*N[i]) % L2 == (D*z-d*N[j]) % A == 0, "both CRT equations")
        return z
    sub, chains, full, bad_positive, one_way = {}, [], [], [], []
    diag = []
    for i, u in enumerate(W):
        for j, v in enumerate(W):
            z = Z(i,j)
            e = endpoint(z,u,d) if detailed else None
            if detailed:
                bp = backward(z,v,d)
                if min(bp) <= 0:
                    bad_positive.append([list(u),list(v),z,bp])
            if D*z < L:
                sub[i,j] = z
                if i == j:
                    diag.append(list(u))
                if detailed and e == Z(j,i):
                    one_way.append((i,j))
                    if endpoint(e,v,d) == z:
                        chains.append([list(u),list(v),z,e])
            numer = d*(A*N[i]+T*N[j])
            if numer % (D*M) == 0:
                x = numer // (D*M)
                y = d*(A*N[j]+T*N[i])//(D*M)
                need(endpoint(x,u,d)==y and endpoint(y,v,d)==x, "actual full chain")
                full.append([list(u),list(v),x,y,D*x<L,D*y<L,x==z])
    targets = [list(w) for w,n in zip(W,N) if d*n % D == 0]
    syms = [[list(W[i]),list(W[j]),z,sub[j,i]] for (i,j),z in sub.items() if i<j and (j,i) in sub]
    return dict(t=t,a=a,d=d,D=D,M=M,L=L,nW=len(W),targets=targets,
                sub_diag=diag,sub_total=len(sub),sub_offdiag=len(sub)-len(diag),
                symmetric_pairs=syms,chained_orientations=chains,full_balanced_roots=full,
                one_direction_chain_count=len(one_way),
                bad_positive_count=len(bad_positive),bad_positive_examples=bad_positive[:2],
                residue_pair_injective=len(set((n%D,n%M) for n in N))==len(N),
                numerator_range=[min(N),max(N)],conductor=D*M)


def size_control(t,a,d):
    Bfull,cs=ex.fixed_cell(2*t,2*a,d)
    Bhalf,hs=ex.fixed_cell(t,a,d)
    A,T=3**t,2**a
    D,M=T-A,T+A
    rows=[]
    for vals,w in cs:
        n=len(w)
        if n != 2*t:
            continue
        cuts=[]
        for i in range(n):
            wi=w[i:]+w[:i]
            e,f=wi[:t],wi[t:]
            h=sum(e)-a
            if h<0:
                continue
            q=2**h
            x,y=vals[i],vals[(i+t)%n]
            U=x-q*y
            G=ex.rho(e)-q*ex.rho(f)
            need(M*U == -d*G,"full M identity")
            bound=F(d*2**(a-t+h),3)
            need(abs(U)<bound,"oriented U size bound")
            lo=A-2**t
            def hi(K):
                return A//3+2**(K-t)*(2*(A//3)-2**t)
            gmin=lo-q*hi(a-h)
            gmax=hi(a+h)-q*lo
            need(gmin<=G<=gmax,"exact extrema bound")
            selected=None
            if h==0:
                xe=F(d*ex.rho(e),D)
                xf=F(d*ex.rho(f),D)
                need(xe==x-F(T*U,D) and xf==y+F(T*U,D),"selected half formula")
                need(xe.denominator==D//gcd(D,U),"selected denominator")
                need(min(xe,xf)<min(x,y)<max(x,y)<max(xe,xf),"outside order")
                selected=dict(xe=str(xe),xf=str(xf),denominator=xe.denominator)
            cuts.append(dict(i=i,h=h,x=x,y=y,U=U,S=x+q*y,G=G,
                             bound=str(bound),normalized_U=str(F(U,d)),
                             U_over_D=str(F(abs(U),D)),
                             normalized_unit_lattice=F(U,d).denominator==1,
                             selected=selected))
        rows.append(dict(values=vals,word=w,cuts=cuts,
                         nonconstant_abs_height=len(set(abs(sum((w+w)[i:i+t])-a) for i in range(n)))>1))
    return dict(t=t,a=a,d=d,D=D,M=M,gcdD=gcd(d,D),gcdM=gcd(d,M),
                bound_full=Bfull,bound_half=Bhalf,half_cycles=len(hs),
                full_roots=sum(len(v) for v,w in cs),cycles=rows)


def main():
    out={}
    out['splices']=[splice_cell(*row) for row in [(3,5,1),(3,5,59),(4,7,1),(4,7,11),(4,7,19)]]
    out['unit_parity_scan']=[]
    for t in range(2,8):
        for a in range(t,2*t):
            if 2**a<=3**t:
                continue
            r=splice_cell(t,a,1,detailed=False)
            row={k:r[k] for k in ('t','a','nW','sub_total','sub_diag','targets')}
            out['unit_parity_scan'].append(row)
    out['size_controls']=[size_control(*row) for row in [(3,5,59),(4,7,11),(8,15,67),(12,23,191)]]
    # A normalized minimum upper bound is identical for a full cell and its half:
    # (3z+d)^(2t)>=2^(2a)z^(2t) iff (3z+d)^t>=2^a z^t.
    for r in out['size_controls']:
        need(r['bound_full']==r['bound_half'],"full/half minimum bounds agree")
    # General odd forcing needs a positivity check on the least CRT lift.
    out['backward_positivity_counterexample'] = dict(t=3,a=5,d=1729,
        u=[1,1,3],v=[1,1,3],Z=695,
        forward_endpoint=endpoint(695,(1,1,3),1729),
        backward_path=backward(695,(1,1,3),1729))
    need(out['backward_positivity_counterexample']['backward_path']==[695,1277,275,-393],
         "explicit negative predecessor")
    need((5*695-1729*19)%1728==0,"diagonal CRT congruence")
    # Does order interpolation at least find a legal rational half word?
    out['order_first_tests']=[]
    for r in out['size_controls']:
        t,a,d,D=r['t'],r['a'],r['d'],r['D']
        if t>5:
            continue
        for c in r['cycles']:
            for cut in c['cuts']:
                if cut['h'] or cut['U']<0:
                    continue
                lo,hi=sorted((cut['x'],cut['y']))
                inside=[dict(word=w,x=str(F(d*ex.rho(w),D))) for w in words(t,a)
                        if lo<F(d*ex.rho(w),D)<hi]
                out['order_first_tests'].append(dict(t=t,a=a,d=d,lo=lo,hi=hi,inside=inside))
    # The required ordinary-U/nonordinary-S controls are actual unit rationals.
    inputs=ROOT/'wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/canonical_phase/evidence/assets/inputs.json'
    out['unit_rational_controls']=[]
    for name,w in json.loads(inputs.read_text())['words'].items():
        if name not in ('W1016','W2337'):
            continue
        n=len(w);t=n//2;a=sum(w)//2;A=3**t;T=2**a;D=T-A;M=T+A
        vals=[F(ex.rho(w[i:]+w[:i]),D*M) for i in range(n)]
        cuts=[]
        for i in range(n):
            h=sum((w+w)[i:i+t])-a
            if h<0:
                continue
            U=vals[i]-2**h*vals[(i+t)%n]
            S=vals[i]+2**h*vals[(i+t)%n]
            need(U.denominator==1,"control retains full M")
            need(S.denominator>1,"control lacks full D")
            need(abs(U)<F(2**(a-t+h),3),"unit rational U bound")
            cuts.append(dict(i=i,h=h,S=str(S),U=str(U),bound=str(F(2**(a-t+h),3))))
        out['unit_rational_controls'].append(dict(name=name,t=t,a=a,D=D,M=M,
            denominator=vals[0].denominator,minimum=str(min(vals)),word=w,cuts=cuts))
    # Algebraic half-period identities transport; the strict 3x+1 source scope does not.
    out['native_controls']=[]
    native=[(3,-1,5,[1,2]),(3,-1,17,[1,1,1,2,1,1,4]),
            (5,1,1,[1,4]),(5,1,13,[1,1,5]),(5,1,17,[1,3,3])]
    for m,d,x,w in native:
        y=x
        for k in w:
            need((m*y+d)%(1<<k)==0,"native integral")
            y=(m*y+d)//(1<<k)
            need(y>0 and y%2==1,"native positive odd")
        need(y==x,"native closure")
        out['native_controls'].append(dict(m=m,d=d,start=x,word=w,period=len(w),
                                          total=sum(w),even_even=len(w)%2==sum(w)%2==0))
    (OUT/'splices.json').write_text(json.dumps(out,indent=2)+'\n')
    for r in out['splices']:
        print({k:r[k] for k in ('t','a','d','sub_total','sub_diag','targets','bad_positive_count')},
              'symmetric',len(r['symmetric_pairs']),'chained',len(r['chained_orientations']),
              'all_full_balanced',len(r['full_balanced_roots']))
    print('unit parity scan',out['unit_parity_scan'])
    for r in out['size_controls']:
        print('size',{k:r[k] for k in ('t','a','d','D','M','gcdD','gcdM','bound_full','bound_half','half_cycles','full_roots')})
        for c in r['cycles']:
            print('cuts',[(z['h'],z['U'],z['bound']) for z in c['cuts']])


if __name__=='__main__':
    main()
