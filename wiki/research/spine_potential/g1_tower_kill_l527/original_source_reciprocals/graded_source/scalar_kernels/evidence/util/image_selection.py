"""Exact final-image primes and paid adjacent-core lattices.

The infinite ramp is a formal calibration, never an ordinary integer orbit.
Checks all b=2,...,102 complete pencils, six raw determinant reconstructions,
1212 modular comparisons, 24 adjacent windows, 99 adjacent triple indices,
the stated prime-power lift searches through b=100000 and 16 actual-source
congruence controls. Arithmetic is integer/rational; floating logarithms are
diagnostic and their gain signs are checked by integer comparison. Inputs are
formulaic and all failures are explicit under Python -O. Uses the shared
Checker and standard Python only. Allow under a minute on one CPU.

Run from the repository root:
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/evidence/util/image_selection.py

The owning evidence/main.py also checks the retained witnesses and declared
outcomes. --quick retains this entire finite domain. Disposable output goes
only to evidence/output/image_selection.json. No cofinal estimate follows.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import gcd, isqrt, log2
from pathlib import Path
import json

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)

OUT = Path(__file__).resolve().parents[1] / "output" / "image_selection.json"
checks = 0


def need(ok, msg):
    global checks
    checks += 1
    if not CHECKER.check(msg, bool(ok)):
        raise ArithmeticError(msg)


def R(k):
    return k * (k + 3) // 2


def cut(t):
    k = (isqrt(9 + 8 * t) - 3) // 2
    need(R(k) <= t < R(k + 1), "exact reset cutoff")
    return k


@lru_cache(None)
def z(k):
    return Q(2 ** (k + R(k)), 3 ** R(k))


@lru_cache(None)
def S(k):
    return Q(0) if k < 0 else S(k - 1) + z(k)


def data(b):
    h, L = b + 3, b + 7
    a, bb, c, d = [z(h + j) for j in range(4)]
    P, QQ = S(cut(L)) - 1, S(cut(2 * L)) - S(cut(L))
    u = (a * d - bb * c, QQ * c - P * d, P * bb - QQ * a)
    A = sum(u)
    B = u[0] + u[1] * S(h - 1) + u[2] * S(h + 1)
    H, m = R(h) + R(h + 3) + 3, R(h + 1) + h + 4
    aa, ba = A * 3**H / 2**m, B * 3**H / 2**m
    need(aa.denominator == ba.denominator == 1, "complete clearing")
    aa, ba = int(aa), int(ba)
    need(aa % 2 and ba % 2, "exact binary content")
    g = gcd(aa, ba)
    prim = (aa // g, ba // g)
    if prim[0] < 0:
        prim = tuple(-v for v in prim)
    E=R(b + 5) + 3 * b + 20
    need((1<<E)<sum(abs(x) for x in prim), "each tested individual complete pencil has negative gain")
    return prim, g, E


def literal_determinant_test(b, expected):
    I,J=[0,R(b+2),R(b+4)],[0,b+7,2*b+14]
    top=max(I)+max(J)
    deposits={R(j):1<<j for j in range(b+20) if R(j)<=top}
    coeff=[]
    aa,bb=0,0
    for k in range(top+1):
        aa=3*aa+int(k==0)
        bb=3*bb+(1<<k)*deposits.get(k,0)
        coeff.append((aa,bb))
    def det_at(X):
        m=[[coeff[i+j][0]*X+coeff[i+j][1] for j in J] for i in I]
        return (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])
                -m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])
                +m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))
    B=det_at(0)
    A=det_at(1)-B
    need(det_at(7)==7*A+B, "complete source determinant retains its affine variable")
    g=gcd(A,B)
    pair=(A//g,B//g)
    if pair[0]<0:
        pair=tuple(-x for x in pair)
    need(pair==expected, "literal full determinant agrees with the reduced three-row formula")


def moddata(b, mod):
    h, L = b + 3, b + 7
    zz = [pow(2, j + R(j), mod) * pow(pow(3, R(j), mod), -1, mod) % mod
          for j in range(h + 4)]
    ss, total = [], 0
    for v in zz:
        total = (total + v) % mod
        ss.append(total)
    k, ell = cut(L), cut(2 * L)
    P, QQ = (ss[k] - 1) % mod, (ss[ell] - ss[k]) % mod
    a, bb, c, d = zz[h:h + 4]
    u = [(a * d - bb * c) % mod, (QQ * c - P * d) % mod,
         (P * bb - QQ * a) % mod]
    A = sum(u) % mod
    B = (u[0] + u[1] * ss[h - 1] + u[2] * ss[h + 1]) % mod
    # At A=0 this residual is precisely B, with no hidden cofactor division.
    residual = (u[2] * (a + bb) - u[0] * (ss[h - 1] - 1)) % mod
    need((B - A * ss[h - 1] - residual) % mod == 0,
         "complete prefix residual at the final image")
    return dict(b=b, mod=mod, h=h, k=k, ell=ell, P=P, Q=QQ, z=zz[h:h+4],
                prefixes=[ss[h-1], ss[h+1]], u=u, A=A, B=B, residual=residual)


def egcd(a, b):
    oldr, rr, olds, ss, oldt, tt = a, b, 1, 0, 0, 1
    while rr:
        q = oldr // rr
        oldr, rr = rr, oldr - q * rr
        olds, ss = ss, olds - q * ss
        oldt, tt = tt, oldt - q * tt
    if oldr < 0:
        return -oldr, -olds, -oldt
    return oldr, olds, oldt


def row_hnf(rows):
    g, r, c = 0, 0, 0
    for a, b in rows:
        if not a:
            c = gcd(c, b)
            continue
        ng, s, t = egcd(g, a)
        c = gcd(c, (g // ng) * b - (a // ng) * r)
        r, g = s * r + t * b, ng
        if c:
            r %= c
    need(g > 0 and c > 0, "rank-two integer lattice")
    r %= c
    need(all(a % g == 0 and (b - (a // g) * r) % c == 0 for a,b in rows),
         "every full input is in the displayed HNF")
    minors = [abs(a * d - b * cc) for i, (a,b) in enumerate(rows)
              for cc,d in rows[i+1:]]
    need(g * c == gcd(*minors), "full minor gcd verifies exact lattice index")
    return (g,r), (0,c)


def dot(v,w):
    return sum(a*b for a,b in zip(v,w))


def reduce2(rows):
    a,b = row_hnf(rows)
    original_det = abs(a[0] * b[1] - a[1] * b[0])
    while True:
        if dot(b,b) < dot(a,a):
            a,b = b,a
        n = dot(a,a)
        q = (2 * dot(a,b) + n) // (2*n)
        if not q:
            break
        b = tuple(y-q*x for x,y in zip(a,b))
    need(abs(a[0]*b[1]-a[1]*b[0]) == original_det,
         "integral reduction preserves the entire lattice")
    return a,b,original_det


def residue(bits):
    mod=1<<bits
    total=0
    k=0
    while R(k)+k<bits:
        total=(total+pow(2,R(k)+k,mod)*pow(pow(3,R(k),mod),-1,mod))%mod
        k+=1
    return -total%mod


def v2(n):
    return (abs(n)&-abs(n)).bit_length()-1 if n else None


def prime_power_table(p, power):
    mod=p**power
    period=(12 if p==7 else 18)*p**(power-1)
    q=2*pow(3,-1,mod)%mod
    zz=[]
    current,ratio=1,2*q*q%mod
    for _ in range(period):
        zz.append(current)
        current=current*ratio%mod
        ratio=ratio*q%mod
    need(current==1 and ratio==2*q*q%mod, "full prime-power sequence period")
    half=period//2
    need(all((zz[j]+zz[j+half])%mod==0 for j in range(half)),
         "proved prime-power antiperiod matches every residue")
    ss=[]
    total=0
    for a in zz:
        total=(total+a)%mod
        ss.append(total)
    need(total==0, "prefix sums are periodic without additive drift")
    return mod,period,zz,ss


def table_image(b, table):
    mod,period,zz,ss=table
    h,L=b+3,b+7
    k=(isqrt(9+8*L)-3)//2
    ell=(isqrt(9+16*L)-3)//2
    a,bb,c,d=[zz[(h+j)%period] for j in range(4)]
    P=(ss[k%period]-1)%mod
    QQ=(ss[ell%period]-ss[k%period])%mod
    u0=(a*d-bb*c)%mod
    u1=(QQ*c-P*d)%mod
    u2=(P*bb-QQ*a)%mod
    A=(u0+u1+u2)%mod
    B=(u0+u1*ss[(h-1)%period]+u2*ss[(h+1)%period])%mod
    return A,B


def local_residual_test(b,p,power):
    mod=p**power
    md=moddata(b,mod)
    a,bb,c,d=md['z']
    T=md['prefixes'][0]
    U=(a+bb)%mod
    if U%p==0:
        need((md['B']-T*md['A']-md['u'][0]*(1-T))%p==0,
             "singular increment keeps its own residual")
        return
    Pstar=(a+(a-c)*(T-1)*pow(U,-1,mod))%mod
    Qstar=(bb+(bb-d)*(T-1)*pow(U,-1,mod))%mod
    need((md['A']==md['B']==0)==(md['P']==Pstar and md['Q']==Qstar),
         "extra prime-power content is exactly two matched prefix residues")


def actual_root_controls():
    result=[]
    for C in [8,9,63,25]:
        for E in [40,80,160,320]:
            u,v,index=reduce2([(1,-C),(0,1<<E)])
            need(index==1<<E, "entire integer source congruence lattice")
            need(u[0]*C+u[1]==0, "shortest vector is the original root")
            value=v[0]*C+v[1]
            need(value!=0 and value%(1<<E)==0, "independent direction pays its full index")
            need(max(1,C)*sum(abs(x) for x in v)>=1<<E,
                 "nonroot norm lower bound from one original positive source")
            result.append(dict(C=C,E=E,first=list(u),second=[str(x) for x in v],
                               value_multiple=str(value//(1<<E))))
    return result


def latticetest(start,width,cache):
    end=start+width
    E=cache[end][2]
    rows=[tuple(v * (1<<(E-cache[b][2])) for v in cache[b][0])
          for b in range(start,end+1)]
    u,v,index=reduce2(rows)
    need(v2(index)==E, "the last exact-order pencil makes the binary index exactly the target precision")
    bits=E+100
    rho=residue(bits)
    result=[]
    for w in [u,v]:
        content=gcd(*w)
        primitive=tuple(t//content for t in w)
        known=E-v2(content)
        value=(primitive[0]*rho+primitive[1])%(1<<bits)
        actual=v2(value)
        need(value!=0 and actual>=known, "paid primitive binary order")
        norm=sum(abs(t) for t in primitive)
        need((actual-log2(norm)>0)==((1<<actual)>norm), "exact finite gain sign")
        result.append(dict(coefficients=[str(t) for t in primitive],
                           guaranteed_v=known, exact_v=actual,
                           norm_bits=norm.bit_length(),
                           gain=actual-log2(norm),
                           original_lattice_content_bits=abs(content).bit_length()))
    return dict(start=start,width=width,E=E,index_bits=index.bit_length(),
                odd_index=str(index>>v2(index)),
                odd_index_bits=(index>>v2(index)).bit_length(),vectors=result)


def main():
    args = evidence_parser(__doc__).parse_args()
    if args.quick:
        print('--quick retains the complete finite domain.', flush=True)
    cache={b:data(b) for b in range(2,103)}
    for b in [2,8,17,19,70,100]:
        literal_determinant_test(b,cache[b][0])
    prime_controls=[]
    for b,p in [(17,19),(19,7)]:
        layers=[moddata(b,p**k) for k in range(1,5)]
        need(layers[0]['A']==layers[0]['B']==0, "reported extra prime exists")
        need(any(layers[0]['u']), "extra prime is absent from the cofactor gcd")
        need(layers[1]['A'] or layers[1]['B'], "reported prime has exact valuation one")
        prime_controls.append(dict(b=b,p=p,layers=layers))
    cross=0
    for b,(pair,g,E) in cache.items():
        for p in [5,7,11,13,19,31]:
            for j in [1,2]:
                md=moddata(b,p**j)
                need((g%(p**j)==0)==(md['A']==md['B']==0),
                     "modular original image agrees with the exact full gcd")
                cross+=1
        for p in [7,19]:
            for power in [1,2,3]:
                local_residual_test(b,p,power)
    periodic=[]
    for p in [7,19]:
        T=2*(p-1)
        zz=[pow(2,k+R(k),p)*pow(pow(3,R(k),p),-1,p)%p for k in range(2*T)]
        need(zz[:T]==zz[T:], "safe multiplicative period")
        periodsum=sum(zz[:T])%p
        periodic.append(dict(p=p,T=T,period_sum=periodsum,
                             residues=[b for b in cache if cache[b][1]%p==0]))
    lattices=[latticetest(b,w,cache) for b in [2,8,17,30,50,70]
              for w in [1,2,4,8] if b+w<=100]
    triple_indices=[]
    for b in range(2,101):
        E=cache[b+2][2]
        rows=[tuple(x*(1<<(E-cache[j][2])) for x in cache[j][0])
              for j in range(b,b+3)]
        u,v=row_hnf(rows)
        idx=abs(u[0]*v[1]-u[1]*v[0])
        need(v2(idx)==E, "all tested adjacent triples pay the exact binary index")
        triple_indices.append(dict(b=b,E=E,odd_index=str(idx>>E)))
    lifts=[]
    for p in [7,19]:
        tables=[prime_power_table(p,power) for power in [1,2,3,4]]
        for power,table in enumerate(tables,1):
            for b in range(2,101):
                direct=moddata(b,p**power)
                need(table_image(b,table)==(direct['A'],direct['B']),
                     "periodic prefix representation agrees with direct literal coefficients")
            hits=[]
            for b in range(2,100001):
                if table_image(b,table)==(0,0):
                    hits.append(b)
                    if len(hits)==8:
                        break
            lifts.append(dict(p=p,power=power,period=table[1],first_hits=hits,
                              search_end=100000))
    controls=actual_root_controls()
    summary=dict(checks=checks,exact_gcd_cases=len(cache),modular_crosschecks=cross,
                 prime_controls=prime_controls,periodic=periodic,lattices=lattices,
                 prime_power_lifts=lifts,actual_source_controls=controls,
                 triple_indices=triple_indices,
                 positive_pair_gains=[(r['start'],r['width']) for r in lattices
                                     if all(v['gain']>0 for v in r['vectors'])])
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(summary,indent=2)+"\n")
    print(json.dumps({k:v for k,v in summary.items()
                      if k not in ['prime_controls','lattices','actual_source_controls','triple_indices']},indent=2))
    print(json.dumps([dict(start=r['start'],width=r['width'],E=r['E'],
                          odd_index_bits=r['odd_index_bits'],
                          gains=[v['gain'] for v in r['vectors']]) for r in lattices]))

    return CHECKER.finish()


if __name__=='__main__':
    raise SystemExit(main())
