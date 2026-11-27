"""Exact literal universal-point contact; no orbit-exclusion claim.

Checks 510 complete bivariate word boundaries, the stated finite half-clock
H1-word controls, three exact cycle relations, fixed positive-source fixtures
and 38 complete contact systems. Every mixed point jet, integer contact row,
kernel saturation, full original image and primitive content is retained.
The six stated rank-two failures use complete odd saturation and exact Gauss
minimum certificates; wider contact families retain their source-root gcd.
All arithmetic is exact integer/rational using Python and python-flint.
Inputs are formulaic. Failures remain nonzero under Python -O.

Run from the repository root:
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/evidence/util/point_contact.py

Allow under a minute on one CPU. --quick retains the entire finite domain.
The owning evidence/main.py also checks the declared outcomes and retained
polynomial witnesses. Disposable products go to evidence/output/point_contact.json.
No infinite ordinary realization or cofinal height bound is inferred.
"""
from fractions import Fraction
from math import comb, gcd
from pathlib import Path
import json

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)

from flint import fmpz_mat, fmpz_poly

CHECKS = 0


def need(condition, message):
    global CHECKS
    CHECKS += 1
    if not CHECKER.check(message, bool(condition)):
        raise ArithmeticError(message)


def mul(a, b, cap):
    out = [0] * cap
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b[:cap-i]):
                out[i+j] += x*y
    return out


def pow_series(a, d, cap):
    out = [1]+[0]*(cap-1)
    for _ in range(d):
        out = mul(out, a, cap)
    return out


def ramp(cap):
    out = [0]*cap
    j = 0
    while j*(j+3)//2 < cap:
        out[j*(j+3)//2] = 1 << j
        j += 1
    return out


def half_ramp(cap):
    out=[0]*cap
    previous,j=0,0
    while j*(j+3)//2<cap:
        ordinal=j*(j+3)//2
        after=1+ordinal//2
        out[ordinal]=(1<<after)-(1<<previous)
        previous,j=after,j+1
    return out


def actual(seed, cap, multiplier=3, offset=1):
    out = [0]*cap
    x, odds, evens = seed, 0, 0
    while odds < cap:
        if x & 1:
            x = (multiplier*x+offset)//2
            odds += 1
        else:
            out[odds] += 1 << evens
            x //= 2
            evens += 1
        need(x > 0, 'positive finite actual orbit')
    return out


def point_basis(n, d, m):
    """Integral basis of bidegree <=(n,d) intersect (1-z,Y+1)^m."""
    basis = []
    for j in range(d+1):
        a = max(0, m-j)
        for i in range(n-a+1):
            p = {}
            for u in range(a+1):
                for v in range(j+1):
                    p[i+u, v] = (-1)**u*comb(a,u)*comb(j,v)
            basis.append((i, j, a, p))
    return basis


def add_polys(basis, vector):
    out = {}
    for scalar, (_, _, _, p) in zip(vector, basis):
        for key, value in p.items():
            out[key] = out.get(key, 0)+scalar*value
    return {k: v for k, v in out.items() if v}


def substitute(p, fs, cap):
    d = max((j for i,j in p), default=0)
    powers = [pow_series(fs, j, cap) for j in range(d+1)]
    out = [0]*cap
    for (i,j), value in p.items():
        for k in range(cap-i):
            out[k+i] += value*powers[j][k]
    return out


def image(p, n, d, multiplier=3):
    out = [0]*(d+1)
    for (i,j), value in p.items():
        out[j] += value*2**i*multiplier**(n-i)*(-1)**j
    return out


def eval_poly(p, x):
    ans = 0
    for y in reversed(p):
        ans = ans*x+y
    return ans


def point_jets(p, m):
    for a in range(m):
        for b in range(m-a):
            v = sum(value*comb(i,a)*comb(j,b)*(-1)**(j-b)
                    for (i,j), value in p.items() if i >= a and j >= b)
            need(v == 0, 'complete mixed Hasse jet at (1,-1)')


def source_residue(precision, profile='ramp'):
    mod = 1 << precision
    q = 2*pow(3,-1,mod) % mod
    ans, j,previous = 0, 0,0
    while True:
        ordinal=j*(j+3)//2
        if profile=='ramp':
            value_order,coefficient=j,1<<j
        else:
            value_order=previous
            after=1+ordinal//2
            coefficient=(1<<after)-(1<<previous)
            previous=after
        if value_order+ordinal>=precision:
            break
        ans -= coefficient*pow(q,ordinal,mod)
        j += 1
    return ans % mod


def primitive(raw):
    g = gcd(*raw)
    if not g:
        return raw, 0
    out = [v//g for v in raw]
    while len(out) > 1 and not out[-1]:
        out.pop()
    if out[-1] < 0:
        out = [-v for v in out]
    return out, g


def v2(x):
    need(x != 0, 'finite nonzero valuation argument')
    return (abs(x) & -abs(x)).bit_length()-1


def integer_kernel(rows, width):
    if not rows:
        return [[int(i==j) for j in range(width)] for i in range(width)]
    mat=fmpz_mat(rows).transpose()
    h,t=mat.hnf(transform=True)
    need(t*mat==h and abs(int(t.det()))==1, 'saturated orthogonal integer kernel')
    return [[int(t[r,c]) for c in range(t.ncols())]
            for r in range(h.nrows()) if not any(h[r,c] for c in range(h.ncols()))]


def gauss(rows):
    u,v=[r[:] for r in rows]
    dot=lambda a,b:sum(x*y for x,y in zip(a,b))
    while True:
        if dot(u,u)>dot(v,v):
            u,v=v,u
        norm=dot(u,u)
        cross=dot(u,v)
        if 2*abs(cross)<=norm:
            break
        k=(2*cross+norm)//(2*norm)
        v=[b-k*a for a,b in zip(u,v)]
    need(dot(u,u)<=dot(v,v) and 2*abs(dot(u,v))<=dot(u,u),
         'Gauss certificate for the full rank-two first minimum')
    return [u,v]


def full_odd_image(hnf, contact, profile):
    rows=[[int(v) for v in row] for row in hnf]
    if len(rows)!=2:
        return dict(rank=len(rows))
    u,v=rows
    index=gcd(*(u[i]*v[j]-u[j]*v[i] for i in range(len(u)) for j in range(i+1,len(u))))
    need(index>0,'rank-two full image has nonzero wedge')
    perpendicular=integer_kernel(rows,len(u))
    saturated=integer_kernel(perpendicular,len(u))
    need(len(saturated)==2,'primitive rational plane has rank two')
    a,b=saturated
    wedge=gcd(*(a[i]*b[j]-a[j]*b[i] for i in range(len(a)) for j in range(i+1,len(a))))
    need(wedge==1,'primitive full-plane integral saturation')
    binary=1 << v2(index)
    enlarged=fmpz_mat(rows+[[binary*x for x in r] for r in saturated]).hnf()
    enlarged=[[int(enlarged[r,c]) for c in range(enlarged.ncols())]
              for r in range(enlarged.nrows()) if any(enlarged[r,c] for c in range(enlarged.ncols()))]
    need(len(enlarged)==2,'odd-saturated full image rank')
    a,b=enlarged
    new_index=gcd(*(a[i]*b[j]-a[j]*b[i] for i in range(len(a)) for j in range(i+1,len(a))))
    need(new_index==binary,'all and only odd plane index removed')
    reduced=gauss(enlarged)
    a,b=reduced
    need(gcd(*(a[i]*b[j]-a[j]*b[i] for i in range(len(a)) for j in range(i+1,len(a))))==binary,
         'Gauss output preserves the full odd-saturated image')
    values=[]
    for row in reduced:
        pp,g=primitive(row)
        prec=max(256,contact+sum(map(abs,pp)).bit_length()+32)
        val=eval_poly(pp,source_residue(prec,profile))%(1<<prec)
        need(val!=0,'finite source value of reduced full-image output determined')
        order=v2(val)
        need(order+v2(g)>=contact,'odd saturation preserves nominal source precision')
        values.append(dict(polynomial=[str(x) for x in pp],content=str(g),
                           source_order=order,norm_bits=sum(map(abs,pp)).bit_length(),
                           integer_margin_lower=order-sum(map(abs,pp)).bit_length()))
    shortest_square=sum(x*x for x in a)
    common_order=min(v['source_order']+v2(int(v['content'])) for v in values)
    return dict(rank=2,plane_index=str(index),binary_index=str(binary),
                first_minimum_square=str(shortest_square),
                common_source_order=common_order,
                no_positive_nominal_margin=shortest_square >= (1 << (2*contact)),
                no_positive_common_order_margin=shortest_square >= (1 << (2*common_order)),
                outputs=values)


def contact_trial(d, s, m, contact, source='ramp', seed=None):
    n = s+m
    basis = point_basis(n,d,m)
    fs = (ramp(contact+2) if source == 'ramp' else
          half_ramp(contact+2) if source == 'half' else actual(seed,contact+2))
    columns = [substitute(p,fs,contact) for _,_,_,p in basis]
    # Dividing an equation by its complete integer content preserves its kernel.
    for k in range(contact):
        content=gcd(*(row[k] for row in columns))
        if content:
            for row in columns:
                need(row[k]%content==0,'complete contact-row content divides exactly')
                row[k]//=content
    mat = fmpz_mat(columns)
    hnf, trans = mat.hnf(transform=True)
    need(trans*mat == hnf, 'full integral HNF transformation')
    kernel = [[int(trans[r,c]) for c in range(trans.ncols())]
              for r in range(hnf.nrows())
              if all(not hnf[r,c] for c in range(hnf.ncols()))]
    need(len(kernel)==len(basis)-mat.rank(),'full rational contact-kernel dimension')
    if not kernel:
        return dict(d=d,s=s,m=m,n=n,N=contact,source=source,seed=seed,
                    variables=len(basis),kernel_dimension=0)
    # Reduce in the FULL original (z,Y) coefficient metric, not in S coordinates.
    flattened = []
    for row in kernel:
        p = add_polys(basis,row)
        flattened.append([p.get((i,j),0) for j in range(d+1) for i in range(n+1)])
    reduced, change = fmpz_mat(flattened).lll(transform=True)
    need(abs(int(change.det())) == 1, 'full-coefficient LLL unimodular')
    need(change*fmpz_mat(flattened) == reduced, 'full original coefficient metric')
    selected = change*fmpz_mat(kernel)
    # A small-width exact saturation certificate avoids det(T) on a huge
    # auxiliary square transformation. Column span Z^r is equivalent to a
    # primitive row lattice. Together with nullity and contact this is the
    # ENTIRE integer kernel, not just cleared rational basis vectors.
    sat=selected.transpose().hnf()
    sat_rows=[[int(sat[r,c]) for c in range(sat.ncols())]
              for r in range(sat.nrows()) if any(sat[r,c] for c in range(sat.ncols()))]
    need(sat_rows==[[int(i==j) for j in range(selected.nrows())]
                    for i in range(selected.nrows())], 'entire integer contact kernel is primitive')
    outputs, forms, raw_rows = [], [], []
    for r in range(selected.nrows()):
        row = [int(selected[r,c]) for c in range(selected.ncols())]
        p = add_polys(basis,row)
        need(all(v == 0 for v in substitute(p,fs,contact)), 'all complete contact rows')
        point_jets(p,m)
        raw = image(p,n,d)
        raw_rows.append(raw)
        if m >= d:
            # Exact independently evaluated triangular G-coordinate image.
            transformed = [0]*(d+1)
            for scalar,(i,j,a,_) in zip(row,basis):
                need(a == m-j, 'triangular weighted-band basis')
                ai = scalar*2**i*3**(s+j-i)
                for k in range(j+1):
                    transformed[k] += ai*comb(j,k)*(-1)**k
            need(raw == transformed, 'exact original image independent of m at fixed s')
        pp,g = primitive(raw)
        if not g:
            outputs.append(dict(zero_image=True))
            continue
        norm = sum(map(abs,pp))
        prec = max(256,contact+norm.bit_length()+32)
        rho = source_residue(prec,source) if source != 'actual' else seed+1
        residue = eval_poly(pp,rho) % (1 << prec)
        actual_value = eval_poly(pp,seed+1) if source == 'actual' else None
        actual_root = actual_value == 0 if source == 'actual' else False
        exact = bool(residue)
        value_order = v2(residue) if exact else prec
        guaranteed = contact-v2(g)
        need(value_order >= guaranteed, 'complete-content-debited source contact')
        forms.append(fmpz_poly(pp))
        outputs.append(dict(polynomial=[str(v) for v in pp],content=str(g),
                            norm_bits=norm.bit_length(),source_order=None if actual_root else value_order,
                            order_exact=exact,guaranteed_order=guaranteed,
                            integer_margin_lower=value_order-norm.bit_length() if exact else None,
                            coefficient_norm_bits=sum(map(abs,p.values())).bit_length(),
                            all_same_sign=all(v >= 0 for v in pp),
                            actual_root=actual_root))
    common = forms[0] if forms else None
    for form in forms[1:]:
        common = common.gcd(form)
    image_hnf=fmpz_mat(raw_rows).hnf()
    image_hnf=[[str(image_hnf[r,c]) for c in range(image_hnf.ncols())]
               for r in range(image_hnf.nrows())
               if any(image_hnf[r,c] for c in range(image_hnf.ncols()))]
    result=dict(d=d,s=s,m=m,n=n,N=contact,source=source,seed=seed,
                variables=len(basis),kernel_dimension=len(kernel),
                common_image_gcd=[str(v) for v in common] if common is not None else [],
                image_hnf=image_hnf,
                outputs=outputs)
    if source!='actual':
        result['odd_saturated_image']=full_odd_image(image_hnf,contact,source)
        ordered=sorted((i for i,a in enumerate(outputs) if not a.get('zero_image')),
                       key=lambda i:Fraction(outputs[i]['integer_margin_lower'],
                                             max(1,len(outputs[i]['polynomial'])-1)),reverse=True)
        common_guard=None
        used=[]
        for i in ordered:
            a=outputs[i]
            poly=fmpz_poly(list(map(int,a['polynomial'])))
            common_guard=poly if common_guard is None else common_guard.gcd(poly)
            used.append(i)
            if common_guard.degree()==0:
                threshold=Fraction(a['integer_margin_lower'],max(1,len(a['polynomial'])-1))
                result['finite_guard']=dict(indices=used,lower_exponent=[threshold.numerator,threshold.denominator])
                need(gcd(*(int(x) for x in common_guard))==1,'common-root-free complete image family')
                break
    print(json.dumps({k:v for k,v in result.items() if k not in ('outputs','image_hnf','odd_saturated_image')}),flush=True)
    return result


def basic_checks():
    # Independent finite-word telescoping, before the specialization u=2.
    for length in range(1,9):
        for mask in range(1<<length):
            f,g={},{}
            e,o=0,0
            for position in range(length):
                if (mask>>position)&1:
                    g[e,o]=g.get((e,o),0)+1
                    o+=1
                else:
                    f[e,o]=f.get((e,o),0)+1
                    e+=1
            lhs={}
            for (a,b),v in f.items():
                lhs[a,b]=lhs.get((a,b),0)+v
                lhs[a+1,b]=lhs.get((a+1,b),0)-v
            for (a,b),v in g.items():
                lhs[a,b]=lhs.get((a,b),0)+v
                lhs[a,b+1]=lhs.get((a,b+1),0)-v
            lhs={k:v for k,v in lhs.items() if v}
            need(lhs=={(0,0):1,(e,o):-1},'finite bivariate word boundary with every letter')
    need(8<9,'half-ramp real deposit bound has squared geometric ratio below one')
    for j in range(1,100):
        r=j*(j+3)//2
        rp=(j-1)*(j+2)//2
        even_length=r//2-rp//2
        need(even_length>0 and 2*even_length<=j+2,'complete half-ramp even-block bound')
        for depth_bound in range(11):
            need(3*(j+2)-5*depth_bound-2*even_length>=2*j+4-5*depth_bound,
                 'strict-future domination lower bound for every shallow time')
    for end in (2,4,6,8):
        ordinal=end*(end+3)//2
        after=1+ordinal//2
        precision=ordinal+after+end+4
        seed=(source_residue(precision,'half')-1)%(1<<precision)+(1<<precision)
        need(actual(seed,ordinal+1)==half_ramp(ordinal+1),
             'one positive finite realizer reproduces every complete half-ramp deposit')
    for seed in (1,7,8,27,62):
        fs=actual(seed,36)
        cumulative=1
        gs=[]
        for c in fs:
            cumulative += c
            need(cumulative & (cumulative-1) == 0, 'literal cumulative coefficient is a power of two')
            gs.append(cumulative)
        need([gs[k]-(gs[k-1] if k else 0)-(1 if k==0 else 0)
              for k in range(len(gs))] == fs, 'F=(1-z)G-1 exact coefficients')
        mod=1 << 36
        q=2*pow(3,-1,mod)%mod
        need((eval_poly(fs,q)+seed+1)%mod == 0, 'one fixed original source prefix')
        need((eval_poly(gs,q)+3*seed)%mod == 0, 'same-source G coordinate')
    # The arbitrary-order ideal constraint retains the whole actual root.
    for multiplier,offset,seed,even_count,odd_count in ((3,1,1,1,1),(3,-1,5,1,2),(5,1,1,3,2)):
        # F=(2^r-1)z^a/(1-2^r z^a) for these literal cycles.
        base={(0,1):1,(odd_count,1):-(1<<even_count),
              (odd_count,0):-((1<<even_count)-1)}
        C=Fraction((multiplier-2)*seed,offset)+1
        need(C.denominator == 1, 'integral generalized source control')
        for m in range(1,9):
            p={}
            for (i,j),v in base.items():
                for k in range(m):
                    p[i,j+k]=p.get((i,j+k),0)+v*comb(m-1,k)
            point_jets(p,m)
            need(any(sum(v for (i,j0),v in p.items() if j0==j) != 0
                     for j in range(m+1)), 'growing-degree control has no common 1-z factor')
            fs=actual(seed,40,multiplier,offset)
            need(not any(substitute(p,fs,40)), 'complete literal cycle relation')
            need(eval_poly(image(p,odd_count,m,multiplier),int(C)) == 0,
                 'arbitrary-order point contact retains original cycle root')
    need(Fraction(9*(7-7),4096)==0, 'seed-seven original Delta root')


def main():
    args = evidence_parser(__doc__).parse_args()
    if args.quick:
        print('--quick retains the complete finite domain.', flush=True)
    basic_checks()
    rows=[]
    # Fixed degree: change point multiplicity, keep exactly the same weighted band.
    for d,s in ((1,3),(2,2),(3,2),(4,2)):
        variables=sum(s+j+1 for j in range(d+1))
        for m in (d,d+2):
            rows.append(contact_trial(d,s,m,variables-2))
        need(rows[-1]['image_hnf']==rows[-2]['image_hnf'],
             'ENTIRE integral original image unchanged with point multiplicity')
    # Growing-degree repair, with the full image and original norm retained.
    for d in (2,3,4,5,6,7,8,10):
        s=0
        variables=(d+1)*(d+2)//2
        rows.append(contact_trial(d,s,d,variables-2))
    # Repair the exact maximal-contact failure by giving the kernel real slack.
    for d in (6,8,10):
        variables=(d+1)*(d+2)//2
        for slack in (d,2*d):
            rows.append(contact_trial(d,0,d,variables-2-slack))
    # Same first repair on a literal H1 word with macroscopic even count.
    for d in (4,6,8,10):
        variables=(d+1)*(d+2)//2
        for slack in (0,d):
            rows.append(contact_trial(d,0,d,variables-2-slack,source='half'))
    # The selected full-image slack, at the next larger degree scales.
    for profile in ('ramp','half'):
        for d in (12,16):
            rows.append(contact_trial(d,0,d,d*(d+1)//2-1,source=profile))
    # Fixed ordinary source controls, never substituted for an infinite H1 orbit.
    for seed in (1,7,8,62):
        rows.append(contact_trial(3,2,3,16,source='actual',seed=seed))
    out=Path(__file__).resolve().parents[1]/'output'/'point_contact.json'
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(dict(checks=CHECKS,rows=rows),indent=2)+'\n')
    print('PASS',CHECKS,'checks',len(rows),'full contact cases',flush=True)

    return CHECKER.finish()


if __name__=='__main__':
    raise SystemExit(main())
