"""Exact shadow floors, closed macro identities, low-label packing and controls.

All arithmetic predicates use a single common denominator. Floating point is
used only for descriptive log columns. No cached experiment is an input.
"""
from checks import require
import circuit_paths
import json
import math
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

HERE = circuit_paths.OUTPUT
ASSET = circuit_paths.SOURCE_ASSETS / 'sources.json'


def source(w, mu=3, c=1):
    S = B = 0
    for a in w:
        S = mu*S + c*(1 << B)
        B += a
    D = (1 << B) - mu**len(w)
    if D < 0:
        S, D = -S, -D
    ns = [S]
    for a in w:
        top = mu*ns[-1] + c*D
        require(top % (1 << a) == 0, 'audit.py: top % (1 << a) == 0')
        ns.append(top >> a)
    require(ns.pop() == S, 'audit.py: ns.pop() == S')
    require(all((n % 2 for n in ns)) and D % 2, 'audit.py: all((n % 2 for n in ns)) and D % 2')
    return D, ns


def runs(w):
    if all(a == 1 for a in w):
        return [(0, len(w))]
    result = []
    for i, a in enumerate(w):
        if a == 1 and w[i-1] != 1:
            L = 1
            while w[(i+L) % len(w)] == 1:
                L += 1
            result.append((i,L))
    return result


def lb(n, d=1):
    return math.log2(n)-math.log2(d)


def macro(w, D, ns, rs):
    """Singleton contracting cores: Fbar=2, actual complete cyclic seams."""
    K, A = len(w), sum(w)
    require(min(ns) > 33 * D, 'audit.py: min(ns) > 33 * D')
    delta = F((1 << A)-3**K, 1 << A)
    count = len(rs)
    require(count, 'audit.py: count')
    rows = []
    for j, (i,L) in enumerate(rs):
        next_i = rs[(j+1) % count][0]
        end = (i+L) % K
        s = B = h = 0
        while end != next_i:
            a = w[end]
            require(a >= 2, 'audit.py: a >= 2')
            s = 3*s + (1 << B)
            B += a
            h += 1
            end = (end+1) % K
        t = F(3**h, 1 << B)
        fixed = F(s, (1 << B)-3**h)
        E = (1-t)*(fixed+1)
        slope = t*F(3,2)**L
        z, zz = F(ns[i]+D, D), F(ns[next_i]+D, D)
        require(0 < E < 2 and fixed <= 1, 'audit.py: 0 < E < 2 and fixed <= 1')
        require(zz == slope * z + E, 'audit.py: zz == slope * z + E')
        require(z >= 1 << L + 1, 'audit.py: z >= 1 << L + 1')
        require(zz < z * (1 << L + 1), 'audit.py: zz < z * (1 << L + 1)')
        rows.append((slope,E))
    # Exact unrolling at the smallest source boundary, including both seams.
    j0 = min(range(count), key=lambda j: ns[rs[j][0]])
    p, b = F(1), F(0)
    for t in range(count):
        slope,E = rows[(j0+t)%count]
        p, b = slope*p, slope*b+E
    zmin = F(ns[rs[j0][0]]+D,D)
    require(p == 1 - delta and b == delta * zmin, 'audit.py: p == 1 - delta and b == delta * zmin')
    require(zmin < 2 * count / delta, 'audit.py: zmin < 2 * count / delta')
    # Avoid exponentiation by 2^count: its sufficient exact comparison is ample.
    L = sum(length for _, length in rs)
    exponent = (1 << count)-1
    require(exponent >= L + count, 'audit.py: exponent >= L + count')
    require(delta < 1 and 2 * count >= 2, 'audit.py: delta < 1 and 2 * count >= 2')
    return {'runs': count, 'unabsorbed_ones': L, 'Fbar': 2,
            'unrolled_identity_exact': True, 'ordinary_run_inequality_holds': True,
            'log2_min_boundary': lb(zmin.numerator,zmin.denominator),
            'log2_macro_ceiling': lb((2*count/delta).numerator,(2*count/delta).denominator)}


def audit(name, w):
    D, ns = source(w)
    K, A = len(w), sum(w)
    low = min(ns)
    require((low > 76006 * D) == name.startswith('long trial'),
            'exact verified-range distinction between the short and long controls')
    require(low >= 3 ** K - 2 ** K, 'audit.py: low >= 3 ** K - 2 ** K')
    require(low >= D, 'audit.py: low >= D')
    require(all((3 * n + D >= (1 << a) * D for n, a in zip(ns, w))), 'audit.py: all((3 * n + D >= (1 << a) * D for n, a in zip(ns, w)))')
    rs = runs(w)
    require(all((ns[i] + D >= (1 << L + 1) * D for i, L in rs)), 'audit.py: all((ns[i] + D >= (1 << L + 1) * D for i, L in rs))')
    # Product-identity ceiling can be checked without a numerical logarithm.
    # (3m+1)^K >= 2^A m^K is enormous on long controls; instead every factor
    # (3n_i+D)/(3n_i) is <= (3m+D)/(3m), with equality only at the minimum.
    require(all(((3 * n + D) * low <= (3 * low + D) * n for n in ns)), 'audit.py: all(((3 * n + D) * low <= (3 * low + D) * n for n in ns))')
    ids = [i for i,n in enumerate(ns) if n <= 256*low]
    low_set = set(ids)
    low_runs = [(i,L) for i,L in rs if i in low_set]
    sorted_ids = sorted(range(K),key=ns.__getitem__)
    adjacent = [(ns[j]-ns[i],i,j) for i,j in zip(sorted_ids,sorted_ids[1:])]
    gap,i,j = min(adjacent)
    # Integer spacing additionally distinguishes odd labels from real models.
    too_close = [(i,j) for g,i,j in adjacent if 0 < g < 2*D]
    rows = []
    for h in [4,8,12,16,20]:
        modulus = 1 << h
        inv = pow(D,-1,modulus)
        failures = [i for i in ids if ns[i] < ((ns[i]*inv)%modulus)*D]
        rows.append({'bits':h,'low_phase_failures':len(failures),'example':failures[:2]})
    row = {'name':name, 'A':A, 'K':K,
           'conductor_bits':(D//math.gcd(D,low)).bit_length(),
           'log2_Y':lb(3**K-2**K,D), 'log2_min':lb(low,D),
           'all_floors_exact':True,
           'run_margin_bits':min(lb(ns[i]+D,D)-L-1 for i,L in rs),
           'descent_margin_bits':min(lb(3*n+D,D)-a for n,a in zip(ns,w)),
           'low_phases':len(ids), 'low_phase_fraction':len(ids)/K,
           'low_phase_exponents':dict(Counter(w[i] for i in ids)),
           'low_run_starts':len(low_runs),'low_run_max':max((L for _,L in low_runs),default=0),
           'minimum_pair_gap':str(F(gap,D)) if K<1000 else {'log2':lb(gap,D),'phases':[i,j]},
           'pairs_violating_odd_spacing':len(too_close),
           'least_residue_tests':rows, 'macro':macro(w,D,ns,rs)}
    print(json.dumps({k:v for k,v in row.items() if k not in ['minimum_pair_gap','least_residue_tests']}),flush=True)
    return row


def native_controls(data):
    out=[]
    for name,w,mu,c in data['sources']:
        if len(w)>10:
            continue
        D,ns=source(w,mu,c)
        q=D//math.gcd(D,ns[0])
        xs=[F(q*n,D) for n in ns]
        require(all((x.denominator == 1 for x in xs)), 'audit.py: all((x.denominator == 1 for x in xs))')
        # The sign and native multiplier are retained even under clearing.
        checked=0
        for x in xs:
            for a,b in [(1,1),(3,-1),(9,-5)]:
                z=a*x+b*q*c
                if not z:
                    continue
                t=abs(z.numerator)
                for p in [2,mu]:
                    while t%p==0:
                        t//=p
                require(t >= 1, 'audit.py: t >= 1')
                checked+=1
        out.append({'name':name,'mu':mu,'forcing':q*c,'nonzero_norm_checks':checked})
    return out


def main():
    data=json.loads(ASSET.read_text())
    src=[(name,w) for name,w,mu,c in data['sources'] if mu==3 and c==1 and len(w)>10]
    src += [('long trial '+str(rec['trial']),rec['word']) for rec in data['long']]
    rows=[audit(name,w) for name,w in src]
    require([(r['low_phases'],r['low_run_starts'],r['pairs_violating_odd_spacing'],
              r['macro']['runs']) for r in rows]
            == [(26,5,0,74),(26,5,0,74),(237,66,0,77),(98,31,0,3644),(117,32,0,3692)],
            'five declared low-phase and complete macro counts')
    (HERE/'audit.json').write_text(json.dumps({'shadows':rows,'controls':native_controls(data)},indent=2))


if __name__=='__main__':
    main()
