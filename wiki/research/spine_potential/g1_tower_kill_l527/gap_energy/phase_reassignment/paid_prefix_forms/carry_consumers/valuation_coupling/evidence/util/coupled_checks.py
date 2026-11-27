"""Paid split/carry/merge circuits on a single retained prefix at a time.

Every optimum is selected by integer comparison of R**64/H, including
the complete primitive height. Floating logs only display the result.
No search over finitely many sources establishes an H1 supplier.
"""
from fractions import Fraction as F
import json
import math
from pathlib import Path
import sys
import time

import ledger_checks as A

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)
POWER = 64


def triple(xs, q):
    A.require(len(xs) == 3 and sum(xs) == 0 and all(xs), 'exact retained circuit obligation')
    g = math.gcd(*xs)
    ys = [v // g for v in xs]
    H = max(map(abs, ys))
    W = math.prod(A.outside(v, q) for v in ys)
    return F(H, W), H, g


def compare(r, h, s, k):
    """Sign of r**POWER/h - s**POWER/k, without floating decisions."""
    a = r.numerator * s.denominator
    b = s.numerator * r.denominator
    lo_left = POWER * (a.bit_length()-1) + k.bit_length()-1
    hi_left = POWER * a.bit_length() + k.bit_length()
    lo_right = POWER * (b.bit_length()-1) + h.bit_length()-1
    hi_right = POWER * b.bit_length() + h.bit_length()
    if lo_left >= hi_right:
        return 1
    if hi_left <= lo_right:
        return -1
    left, right = a**POWER*k, b**POWER*h
    return (left > right) - (left < right)


def bezout(x, t):
    # All original prefixes used here have x,z positive, while t may be negative.
    b = pow(t, -1, x) if x > 1 else 0
    a = (1-b*t)//x
    A.require(a * x + b * t == 1, 'exact retained circuit obligation')
    return a, b


def candidates(x, t, z, q, compact=False, repair=False):
    ans = {}
    def add(h, tag):
        if h not in (0, x, z):
            ans.setdefault(h, tag)
    if repair == 'window':
        for bank_name, bank in [('source',x),('end',z)]:
            carrier = A.outside(bank,q)
            for a in range(A.pc.v2(z)+1):
                for b in range(A.vq(x,q)+1):
                    atom = (carrier << a)*q**b
                    for sign in (-1,1):
                        add(sign*atom,['whole_phase_window',bank_name,sign,a,b])
        return ans
    if repair:
        width = 4 if compact else 16
        for bank_name, bank in [('source',x),('toll',t),('end',z)]:
            v2 = A.pc.v2(abs(bank))
            vq = A.vq(abs(bank), q)
            carrier = bank // ((1 << v2)*q**vq)
            for a in range(max(0,v2-width),v2+width+1):
                for b in range(max(0,vq-width),vq+width+1):
                    atom = (carrier << a)*q**b
                    for sign in (-1,1):
                        add(sign*atom,['phase',bank_name,sign,a-v2,b-vq])
        # All three vertex outside gcds are forced, not just the two
        # endpoint gcds. The two residual cofactors and full height remain.
        L = A.outside(x,q)*A.outside(z,q)
        W = A.outside(t,q)
        A.require(math.gcd(L, W) == math.gcd(L * W, 2 * q) == 1, 'exact retained circuit obligation')
        base = L*(x*pow(L,-1,W)%W) if W > 1 else 0
        period = L*W
        grid = (0,1,4,16) if compact else (0,1,2,4,8,16,32,64,128,256)
        for m in grid:
            two = 1 << m
            j0 = (x-base)*pow(period,-1,two)%two if two > 1 else 0
            h0 = base+period*j0
            per2 = period*two
            for r in grid:
                qr = q**r
                j1 = (z-h0)*pow(per2,-1,qr)%qr if qr > 1 else 0
                h1, modulus = h0+per2*j1, per2*qr
                for origin,target in [('zero',0),('source',x),('end',z)]:
                    j = (target-h1)//modulus
                    for shift in (j,j+1):
                        h = h1+shift*modulus
                        A.require(h % L == (x - h) % W == (x - h) % two == (z - h) % qr == 0, 'exact retained circuit obligation')
                        add(h,['all_gcd_CRT',m,r,origin,shift])
        return ans
    width = 4 if compact else 16
    for c in range(-width, width+1):
        for d in range(-width, width+1):
            add(c*x+d*t, ['linear', c, d])
    bound = 16 if compact else 40
    smooth = []
    qb = 1
    b = 0
    while qb <= 1 << bound:
        for a in range(bound-qb.bit_length()+2):
            v = qb << a
            if v <= 1 << bound:
                smooth.append((v, a, b))
        b += 1
        qb *= q
    carrier = A.outside(x, q)*A.outside(z, q)
    A.require(math.gcd(A.outside(x, q), A.outside(z, q)) == 1, 'exact retained circuit obligation')
    for v, a, b in smooth:
        for s in (-1, 1):
            for origin, bank in (('zero', 0), ('source', x), ('end', z)):
                add(bank+s*v, ['smooth', origin, s, a, b])
            add(s*carrier*v, ['outside_carrier', s, a, b])
    # Deliberate repair: a=x-h has prescribed binary valuation; b=z-h
    # has prescribed q valuation. The carrier additionally shares all
    # outside factors of both endpoint banks, with its full size retained.
    grid = (1, 2, 4, 8, 16, 32) if compact else (1, 2, 4, 8, 16, 32, 64, 128, 256, 512)
    for ell in (1, carrier):
        for m in grid:
            two = 1 << m
            rx = x*pow(ell, -1, two) % two
            for r in grid:
                qr = q**r
                rz = z*pow(ell, -1, qr) % qr
                res = rx+two*((rz-rx)*pow(two, -1, qr) % qr)
                base, modulus = ell*res, ell*two*qr
                for origin, target in (('zero', 0), ('source', x), ('end', z)):
                    j = (target-base)//modulus
                    for shift in (j, j+1):
                        h = base+shift*modulus
                        A.require((x - h) % two == (z - h) % qr == h % ell == 0, 'exact retained circuit obligation')
                        add(h, ['CRT', 'outside' if ell != 1 else 'unit', m, r, origin, shift])
    return ans


def report(best, x, t, z, q, original_R, original_H, g_arc, raw_columns):
    h, tag, indices, Rs, Hs, gs, values = best
    rr = math.prod((Rs[i] for i in indices), start=F(1))
    hp = math.prod(Hs[i] for i in indices)
    aa, bb = bezout(x, t)
    aa, bb = aa*h, bb*h
    # Choose the least source coefficient among these Bezout representatives.
    shift = (-aa)//t if t else 0
    variants = [(aa+j*t, bb-j*x) for j in (shift, shift+1)]
    aa, bb = min(variants, key=lambda p: max(abs(p[0]), abs(p[1])))
    A.require(aa * x + bb * t == h, 'exact retained circuit obligation')
    columns = [[aa, bb], [1-aa, -bb], [1-aa, 1-bb]]
    A.require([c * x + d * t for c, d in columns] == [h, x - h, z - h], 'exact retained circuit obligation')
    # Before dividing the arc gcd these are INTEGER original-column forms.
    A.require(g_arc * h == aa * raw_columns[0] + bb * raw_columns[1], 'exact retained circuit obligation')
    mass = sum(abs(c*raw_columns[0])+abs(d*raw_columns[1]) for c,d in columns)
    phi = A.lg(rr)
    D = A.lg(original_R/rr)
    return dict(h=str(h), tag=tag, selected=indices, ell=len(indices),
                local_norms=[dict(coordinates=[str(v//g) for v in xs], gcd=str(g),
                                  R=str(r), H=str(H))
                             for xs,g,r,H in zip(values,gs,Rs,Hs)],
                Phi=phi, S=A.lg(hp), D=D, weighted_cost=D+A.lg(hp)/POWER,
                reward=phi-A.lg(hp)/POWER,
                R_product=str(rr), H_product=str(hp), D_factor=str(original_R/rr),
                original_Phi=A.lg(original_R), original_H=str(original_H),
                arc_full_gcd=str(g_arc), internal_column_vectors=columns,
                raw_column_mass=str(mass), raw_column_mass_bits=A.lg(mass),
                rank_claim=False, disjoint_support_claim=False)


def search(name, rows, i, j, q=3, sign=1, compact=False, repair=False):
    tic = time.monotonic()
    source, ts, bs, ps, end, K, P = A.data(rows, q, sign)
    original_xs = [source]+[sign*t for t in ts]+[-end]
    original_R = A.norm_ratio(original_xs, q)
    original_g = math.gcd(*original_xs)
    original_H = max(map(abs, original_xs))//original_g
    X = source+sign*sum(ts[:i])
    T = sign*sum(ts[i:j])
    Z = X+T
    g_arc = math.gcd(X, T)
    x, t, z = X//g_arc, T//g_arc, Z//g_arc
    A.require(math.gcd(x, t) == 1 and x > 0 and (z > 0) and t, 'exact retained circuit obligation')
    outer = []
    if i:
        outer.append([source, sign*sum(ts[:i]), -X])
    if j < len(rows):
        outer.append([Z, sign*sum(ts[j:]), -end])
    outer_data = [triple(xs, q) for xs in outer]
    baseline = [triple([x,t,-z], q)]+outer_data
    base_r = math.prod((p[0] for p in baseline), start=F(1))
    base_h = math.prod(p[1] for p in baseline)
    bests = {}
    count = 0
    scheme_counts = {}
    options = candidates(x, t, z, q, compact, repair)
    for h, tag in options.items():
        core = [[x, -h, h-x], [x-h, t, h-z], [h, z-h, -z]]
        ds = [triple(xs, q) for xs in core]
        Rs, Hs, gs = map(list, zip(*(ds+outer_data)))
        values = core+outer
        # Pairwise coprime vertex gcds and every internal residual charged.
        g1,g2,g3 = gs[:3]
        A.require(math.gcd(g1, g2) == math.gcd(g1, g3) == math.gcd(g2, g3) == 1, 'exact retained circuit obligation')
        A.require(h % (g1 * g3) == (x - h) % (g1 * g2) == (z - h) % (g2 * g3) == 0, 'exact retained circuit obligation')
        out_internal = math.prod(A.outside(v, q) for v in (h,x-h,z-h))
        out_gcds = math.prod(A.outside(v, q) for v in gs[:3])
        A.require(out_internal % (out_gcds * out_gcds) == 0, 'exact retained circuit obligation')
        rr_core = math.prod(Rs[:3], start=F(1))
        hp_core = math.prod(Hs[:3])
        A.require(baseline[0][0] / rr_core * hp_core == F(max(abs(x), abs(t), abs(z)) * out_internal ** 2, out_gcds ** 3), 'exact retained circuit obligation')
        A.require(out_internal ** 2 >= out_gcds ** 3, 'exact retained circuit obligation')
        full = list(range(len(Rs)))
        selected = [v for v in full if compare(Rs[v], Hs[v], F(1), 1) > 0]
        if not selected:
            v = 0
            for w in full[1:]:
                if compare(Rs[w], Hs[w], Rs[v], Hs[v]) > 0:
                    v = w
            selected = [v]
        scheme = tag[0]
        scheme_counts[scheme] = scheme_counts.get(scheme, 0)+1
        count += 1
        for label, indices in [('full',full),('selected',selected),('full_'+scheme,full)]:
            rr = math.prod((Rs[v] for v in indices), start=F(1))
            hp = math.prod(Hs[v] for v in indices)
            old = bests.get(label)
            if old is None or compare(rr,hp,old[0],old[1]) > 0:
                bests[label] = (rr,hp,(h,tag,indices,Rs,Hs,gs,values))
    results = {label: report(best[2],x,t,z,q,original_R,original_H,g_arc,[X,T])
               for label,best in bests.items()}
    for key,result in results.items():
        result['weighted_gain_over_base'] = result['reward']-(A.lg(base_r)-A.lg(base_h)/POWER)
        result['norm_gain_over_base'] = result['Phi']-A.lg(base_r)
        result['exact_D_above_K_over_20'] = F(result['D_factor'])**20 > 1 << K
    ans = dict(name=name,q=q,sign=sign,arc=[i,j],K=K,P=P,count=count,
               scheme_counts=scheme_counts,compact=compact,repair=repair,
               original_rows=rows, original_binary_clocks=bs,original_q_phases=ps,
               source=str(source),original_tolls=[str(v) for v in ts],end=str(end),
               original_norm=A.norm(original_xs,q),
               contracted_base=dict(Phi=A.lg(base_r),S=A.lg(base_h),
                                    D=A.lg(original_R/base_r),
                                    weighted_cost=A.lg(original_R/base_r)+A.lg(base_h)/POWER),
               results=results,seconds=time.monotonic()-tic)
    print(name,'arc',i,j,'count',count,'time',round(ans['seconds'],2),
          'original Phi',round(A.lg(original_R),4),
          'base cost',round(ans['contracted_base']['weighted_cost'],4),
          'full cost',round(results['full']['weighted_cost'],4),
          'selected cost',round(results['selected']['weighted_cost'],4),flush=True)
    return ans


def main():
    A.require(F(9 * (7 - 7), 4096) == 0, 'exact retained circuit obligation')
    # A fully priced improvement, so box failures cannot imply monotonicity.
    old = triple([27,1,-28],3)
    ds = [triple(xs,3) for xs in ([27,-12,-15],[15,1,-16],[12,16,-28])]
    rr = math.prod((p[0] for p in ds), start=F(1))
    hh = math.prod(p[1] for p in ds)
    A.require(rr / old[0] == F(36, 25) and F(hh, old[1]) == 36, 'exact retained circuit obligation')
    A.require(compare(rr, hh, old[0], old[1]) > 0, 'exact retained circuit obligation')
    mode = sys.argv[1] if len(sys.argv)>1 else 'base'
    repair = 'window' if mode == 'window' else mode == 'repair'
    smooth_families = []
    for q, peak in [(3,64),(5,32)]:
        opt = triple([q**peak,-1,1-q**peak],q)
        for m in range(1,257):
            rr,hh,_ = triple([q**m,-1,1-q**m],q)
            A.require(compare(opt[0], opt[1], rr, hh) >= 0, 'exact retained circuit obligation')
        # The proof reduces every valuation class to its smallest m;
        # beyond peak, consecutive dyadic classes strictly decrease.
        smooth_families.append(dict(q=q,peak=peak,R=str(opt[0]),H=str(opt[1]),
                                    Phi=A.lg(opt[0]),S=A.lg(opt[1]),
                                    reward=A.lg(opt[0])-A.lg(opt[1])/POWER))
    (HERE/'coupled_phase_family.json').write_text(json.dumps(smooth_families,indent=2)+'\n')
    fixtures = {f['name']: f['path'] for f in A.pc.original_fixtures()}
    stair = A.M.stairs(14)
    cases = [('stair14',stair,0,14,3,1,False),
             ('stair14_first',stair,0,7,3,1,False),
             ('stair14_last',stair,7,14,3,1,False),
             ('crt',fixtures['crt'],0,2,3,1,False),
             ('deep12',fixtures['deep'][:12],0,12,3,1,True),
             ('negative8',A.M.stairs(8,q=3,sign=-1),0,8,3,-1,False),
             ('five8',A.M.stairs(8,q=5,sign=1),0,8,5,1,False)]
    if mode == 'window':
        cases = cases[:1]
    out = []
    for case in cases:
        out.append(search(*case,repair=repair))
        target = 'coupled_coupled_window.json' if mode == 'window' else ('coupled_coupled_repair.json' if repair else 'coupled_coupled.json')
        (HERE/target).write_text(json.dumps(out,indent=2)+'\n')
    print('PASS exact diamond identity, normalization, column lifts, optimization and controls',flush=True)


if __name__ == '__main__':
    main()
