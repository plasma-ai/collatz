"""Exact cut recurrences, context certificates, and declared finite searches.

All inputs are retained here or in the adjacent cyclic-minor evidence utilities.
No cached output or working-directory-dependent input is consumed.
"""

from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm

from arithmetic import N, core6, cycle, v
from context_cofactors import block_data, primitive_cofactor, odd_tail_bound
from minor_windows import L2171
from exact_helpers import affine_window, cut_coords, linear_cut, translation, follows


def need(test, message):
    if not test:
        raise RuntimeError(message)


def vp(z, p):
    z = F(z)
    return v(z.numerator, p) - v(z.denominator, p) if z else 10**9


def content(al, be):
    den = lcm(al.denominator, be.denominator)
    g = gcd(int(al * den), int(be * den))
    return core6(g) if g else 0


def cut_table(word, coeff, mu=3, c=1, independent=True):
    """Full prime-to-six contents; do NOT remove prime five in mu=5 controls."""
    K, A = len(word), sum(word)
    D, S, xs = cycle(word, mu, c)
    val = sum(a * xs[i] for i, a in coeff.items())
    q = xs[0].denominator
    t = q * val
    need(t.denominator == 1, "common reduced denominator")
    al, be = linear_cut(word, coeff, 0, mu, c)
    result = []
    for k in range(K):
        if independent:
            need((al, be) == linear_cut(word, coeff, k, mu, c), "independent cut polynomial")
        need(al * xs[k] + be == val, "same actual value at every cut")
        g = content(al, be)
        if val:
            need(g > 0 and int(t) % g == 0, "each full content divides q L")
        if q == 1:
            need(content(al, val) == g, "source-centered content identity")
        result.append((al, be, g))
        ck = coeff.get(k, 0)
        S_k = F(D * xs[k], c)
        need(S_k.denominator == 1, "unit translation integral")
        al_next = F(1 << word[k], mu) * (al - F(ck * D, 1 << A))
        be_next = be + F(ck * c * S_k, 1 << A) - al_next * F(c, 1 << word[k])
        al, be = al_next, be_next
    need((al, be) == result[0][:2], "closing seam of the cut recurrence")
    gam = lcm(*(g for _, _, g in result))
    if val:
        need(N(val / gam) >= F(1, q), "full charged rational norm floor")
        if q == 1:
            need(N(val / gam) >= 1, "ordinary normalized norm floor")
    for k in range(K):
        g0, g1 = result[k][2], result[(k + 1) % K][2]
        if q == 1:
            # Factor-free check of ALL primes, including large cofactors.
            # Substitution is a p-adic unit only away from 2*mu.
            dd = core6(D)
            if mu == 5:
                while dd % 5 == 0:
                    dd //= 5
            need(gcd(g0, dd) == gcd(g1, dd), "truncated D-adic invariance")
    return result, gam, val


CONTROLS = [
    ("trivial", [2], 3, 1),
    ("19/5", [1, 1, 3], 3, 1),
    ("19/5 clearing", [1, 1, 3], 3, 5),
    ("5/7", [1, 3], 3, 1),
    ("5/7 clearing", [1, 3], 3, 7),
    ("minus5", [1, 2], 3, -1),
    ("minus17", [1, 1, 1, 2, 1, 1, 4], 3, -1),
    ("five13", [1, 1, 5], 5, 1),
    ("five17", [1, 3, 3], 5, 1),
    ("negative1", [1], 3, 1),
    ("negative5", [1, 2], 3, 1),
    ("negative17", [1, 1, 1, 2, 1, 1, 4], 3, 1),
] + [(f"perturbation{n}", [1, 1, 3 + 2 * 3 ** (n - 1)], 3, 1) for n in range(1, 5)]


def recurrence_tests():
    out = []
    for name, word, mu, c in CONTROLS:
        for i, j in combinations(range(len(word)), 2):
            tab, gam, val = cut_table(word, {i: -1, j: 1}, mu, c)
            out.append((name, (i, j), gam, str(val), str(N(val / gam))))
    for rows, aa in [
        ((25, 259, 265, 271), (-57, 20, -8, 45)),
        ((252, 253, 255, 259), (-483985422, 598815343, -109667682, -5162239)),
    ]:
        tab, gam, val = cut_table(L2171, dict(zip(rows, aa)))
        need(gam == 1, "retained 306-state forms have Gamma one")
        print("306-form", rows, "Gamma", gam, "norm", float(N(val)))
    for name, word, c, coeff, expected in [
        ("offset5 content jump", [1, 1, 3], 5, {0: -12, 1: 5, 2: 2}, [25, 5, 5]),
        ("minus17 content jump", [1, 1, 1, 2, 1, 1, 4], -1,
         {0: 3 * 139**2 + 3, 1: -2 * 139**2 - 5, 2: 2},
         [139**2, 139, 139, 139**2, 139**2, 139**2, 139**2]),
    ]:
        tab, gam, val = cut_table(word, coeff, 3, c)
        need([t[2] for t in tab] == expected, "counterexample exact contents")
        need(N(val / gam) == 1, "counterexample still has norm floor")
        print(name, "L", val, "contents", expected, "norm normalized", N(val / gam))
    # The converse also fails: p|q does not force any jump for a given form.
    tab, gam, val = cut_table([1, 1, 3], {0: 1})
    need([t[2] for t in tab] == [1, 1, 1], "q-prime need not occur in any content")
    print("q=5, L=x0: contents", [t[2] for t in tab])
    print("all-cut native pair controls checked", len(out))
    return out


def least_lifts(word, mu=3, c=1, periods=1):
    K, A = len(word), sum(word)
    M = 1 << (periods * A + 1)
    D, _, xs = cycle(word, mu, c)
    q = xs[0].denominator
    negative = max(xs) < 0
    rho = []
    for i in range(K):
        wp = (word[i:] + word[:i]) * periods
        C, B = translation(wp, mu)
        r = ((1 << B) - c * C) * pow(mu ** len(wp), -1, M) % M
        if negative:
            r -= M
        need(follows(r, wp, mu, c) is not None, "least lift has exact exponents")
        rho.append(r)
    ns = [int(x * q) for x in xs]
    need(all((n - q * r) % M == 0 for n, r in zip(ns, rho)), "rational residue agreement")
    ws = [(n - q * r) // M for n, r in zip(ns, rho)]
    js = [(mu * rho[i] + c - (1 << word[i]) * rho[(i + 1) % K]) // M for i in range(K)]
    for i in range(K):
        need(mu * rho[i] + c - (1 << word[i]) * rho[(i + 1) % K] == M * js[i], "carry integer")
        need((1 << word[i]) * ws[(i + 1) % K] == mu * ws[i] + q * js[i], "correct PLUS carry recurrence")
    if all(abs(x) < M for x in xs):
        need(all(abs(w) < q for w in ws), "defects bounded by denominator")
        need((all(w == 0 for w in ws)) == (q == 1), "defect vanishes iff ordinary")
        for x, r in zip(xs, rho):
            if q > 1:
                need(0 < N(x - r) < 1, "least-lift certificate")
    return xs, q, M, rho, ws, js


def carry_tests():
    out = []
    for name, word, mu, c in CONTROLS + [("306", L2171, 3, 1)]:
        xs, q, M, rho, ws, js = least_lifts(word, mu, c, periods=2)
        rec = dict(name=name, q=str(q), w_first=list(map(str, ws[:7])), j_first=js[:7],
                   min_j=min(js), max_j=max(js), positive_w=sum(w > 0 for w in ws),
                   negative_w=sum(w < 0 for w in ws))
        out.append(rec)
        print("carry", rec)
    # A sign claim based on the finite sample is not universal: enumerate
    # short positive words and retain the first positive defect if present.
    positive_defect = None
    count = 0
    for K in range(1, 7):
        for ww in product(range(1, 5), repeat=K):
            word = list(ww)
            if (1 << sum(word)) < 3**K:
                continue
            xs, q, M, rho, ws, js = least_lifts(word)
            count += 1
            if max(ws) > 0:
                positive_defect = dict(word=word, x=list(map(str, xs)), rho=rho, w=ws, j=js)
                break
        if positive_defect:
            break
    print("positive-defect search", count, positive_defect)
    # Deliberately go beyond the short-word search: a real integer path
    # starting at 165 drops below its start and later returns to 167.
    # Its affine coefficient is contracting, so its rational fixed point
    # exceeds its least integer realization. No external premise is used.
    ww = [4, 1, 1, 1, 1, 2, 2, 1, 2, 1, 1, 2, 1, 1, 1, 2, 3]
    need(follows(165, ww, 3, 1) == 167, "literal increasing ordinary open segment")
    xs, q, M, rho, ws, js = least_lifts(ww)
    need(q == 5077565 and xs[0] == F(1106233681, 5077565), "paradoxical fixed point")
    need(min(xs) == F(207736163, 5077565), "positive rational minimum above one")
    need(rho[0] == 165 and ws[0] == 1, "positive one-period defect")
    positive_defect = dict(word=ww, q=q, x0=str(xs[0]), minimum=str(min(xs)),
                           rho0=rho[0], w=ws, j=js)
    print("positive-defect counterexample", positive_defect)
    return out, positive_defect


def adaptive_tests():
    """Rebuild a primitive local cofactor at each phase; retain affine forcing.

    Declared family: pair differences, and cofactors of [1,P,C] on three
    relative row templates at four (past,future) lengths. Choose the least
    structural real bound before the all-cut normalization. This is a
    finite diagnostic and deliberately makes no uniform selection claim.
    """
    report = []
    for name, word, mu, c in CONTROLS + [("306", L2171, 3, 1)]:
        K, A = len(word), sum(word)
        D, _, xs = cycle(word, mu, c)
        if K == 1:
            continue
        candidates = []
        if name == "306" or K >= 7:
            for h, lag in ((3, 3), (3, 8), (9, 9), (17, 9)):
                past = [block_data(word, i-h, h, mu) for i in range(K)]
                fut = [block_data(word, i, lag, mu) for i in range(K)]
                Fmax = max(f for _, f in past)
                Bs = [b << (Fmax-f) for b, f in past]
                Cs = [b for b, _ in fut]
                Es = [f for _, f in fut]
                candidates.append((h, lag, Bs, Cs, Es))
        chosen = []
        ranks_lost = slopes_zero = actual_zero = 0
        for k in range(K):
            # Pair is an admissible nonzero fallback on every primitive
            # control, including the short native cycles.
            pair = {k: -1, (k+1) % K: 1}
            pa, pb = linear_cut(word, pair, k, mu, c)
            pv = xs[(k+1) % K] - xs[k]
            need(pa != 0 and pv != 0, "nonzero pair fallback")
            best = (abs(pv)/2, pair, pa, pb/c, 1, 0, "pair", 1)
            for h, lag, Bs, Cs, Es in candidates:
                for offsets in ((0, 1, 2, 3), (0, 1, 3, 7), (0, 2, 4, 6)):
                    rows = [(k+r) % K for r in offsets]
                    if len(set(rows)) != 4:
                        continue
                    aa, gg = primitive_cofactor([[1, Bs[i], Cs[i]] for i in rows])
                    if aa is None:
                        ranks_lost += 1
                        continue
                    coef = dict(zip(rows, aa))
                    al, be = linear_cut(word, coef, k, mu, c)
                    val = sum(a*xs[i] for i, a in coef.items())
                    if not al:
                        slopes_zero += 1
                        continue
                    if not val:
                        actual_zero += 1
                        continue
                    g2 = odd_tail_bound(aa, [Es[i] for i in rows])
                    g3 = h + min(v(a, 3) for a in aa if a) if mu == 3 else 0
                    need(vp(val, 2) >= g2 and vp(val, 3) >= g3, "adaptive structural valuations")
                    bound = abs(val)/((1 << g2)*3**g3)
                    if bound < best[0]:
                        best = (bound, coef, al, be/c, g2, g3, (h, lag, offsets), gg)
            bound, coef, al, be, g2, g3, typ, gg = best
            tab, gam, val = cut_table(word, coef, mu, c, independent=(K < 10))
            chosen.append(dict(alpha=al/F(gam), beta=be/F(gam),
                               value=val/F(gam), gamma=gam, kind=typ,
                               g2=g2, g3=g3, bound=bound/gam,
                               coeff=coef, cofactor_gcd=gg))
        total_R, total_H = F(1), F(0)
        local = []
        for k in range(K):
            now, nxt = chosen[k], chosen[(k+1) % K]
            R = F(mu, 1 << word[k])*nxt["alpha"]/now["alpha"]
            H = nxt["beta"]+nxt["alpha"]/F(1 << word[k])-R*now["beta"]
            need(nxt["value"] == R*now["value"]+c*H, "adaptive affine forced recurrence")
            total_R, total_H = R*total_R, R*total_H+H
            local.append((R,H))
        multiplier = F(mu**K, 1 << A)
        need(total_R == multiplier, "real monodromy multiplier")
        need(chosen[0]["value"]*(1-multiplier) == c*total_H, "exact closing forcing")
        # For multiplier-three the product norm is exactly one; multiplier
        # five is deliberately not substituted by three.
        if mu == 3:
            need(N(total_R) == 1, "cross-prime monodromy norm floor")
        q = xs[0].denominator
        if q == 1:
            need(all(N(rec["value"]) >= 1 for rec in chosen), "ordinary adaptive minors remain above floor")
        imin = min(range(K), key=lambda i: xs[i])
        result = dict(name=name, K=K, q=str(q),
                      cofactor_selected=sum(z["kind"] != "pair" for z in chosen),
                      deficient=ranks_lost, zero_slope=slopes_zero, zero_value=actual_zero,
                      structural_subunit=sum(z["bound"] < 1 for z in chosen),
                      norm_subunit=sum(N(z["value"]) < 1 for z in chosen),
                      max_gamma=str(max(z["gamma"] for z in chosen)),
                      R_norm_less=sum(N(r)<1 for r,h in local),
                      R_norm_more=sum(N(r)>1 for r,h in local),
                      H_positive=sum(h>0 for r,h in local),
                      H_negative=sum(h<0 for r,h in local),
                      minimum_phase=imin,
                      minimum_choice=str(chosen[imin]["kind"]),
                      minimum_bound=float(chosen[imin]["bound"]),
                      first_value=str(chosen[0]["value"]),
                      total_R=str(total_R), total_R_norm=str(N(total_R)),
                      total_H=str(total_H))
        report.append(result)
        print("adaptive", {key:val for key,val in result.items() if key not in ("q","first_value","total_R","total_H")})
    return report


def quadratic_tests():
    """All primitive exchanges of monomials, not only equal slope products."""
    word = [L2171[(252 + j) % 306] for j in range(-9, 16)]
    ab = affine_window(word, 9)
    C, B = translation(word, 3)
    M = 1 << (B + 1)
    u0 = ((1 << B) - C) * pow(3 ** len(word), -1, M) % M
    m0 = (F(u0) - ab[0][1]) / ab[0][0]
    step = F(M) / ab[0][0]
    need(m0.denominator == step.denominator == 1, "designated ordinary class")
    mon = []
    for i in range(len(word) + 1):
        for j in range(i, len(word) + 1):
            a, b = ab[i]
            c, d = ab[j]
            mon.append(((i, j), (a*c, a*d+b*c, b*d)))
    best = [None, None]
    count = 0
    best_rat = None
    x = cycle(L2171)[2][252]
    for (ij, p), (kl, r) in combinations(mon, 2):
        ratio = p[0] / r[0]
        lam, eta = ratio.denominator, -ratio.numerator
        aa, bb = lam*p[1]+eta*r[1], lam*p[2]+eta*r[2]
        need(lam*p[0]+eta*r[0] == 0, "quadratic cancellation")
        if not aa:
            continue
        count += 1
        val, inc = aa*m0+bb, aa*step
        need(val.denominator == inc.denominator == 1, "integer quadratic on ordinary class")
        raw_g = gcd(int(val), int(inc))
        raw_norm = N(aa*x+bb)
        if raw_norm and (best_rat is None or raw_norm < best_rat[0]):
            best_rat = (raw_norm, ij, kl, lam, eta)
        g2, g3 = v(raw_g, 2), v(raw_g, 3)
        for mode, divisor in enumerate(((1 << g2)*3**g3, raw_g)):
            root = -bb/aa
            lo, hi = root-F(divisor, 1)/abs(aa), root+F(divisor, 1)/abs(aa)
            if lo < 1 and hi > 1 and (root < 1 or root.denominator > 1):
                need(hi <= m0, "sound normalized affine interval")
                rec = dict(hi=str(hi), hi_float=float(hi), root=str(root), rows=ij+kl,
                           exchange_coeff=(lam,eta), alpha=str(aa), beta=str(bb),
                           content6=core6(raw_g), v2=g2, v3=g3, norm_at_control=str(raw_norm),
                           norm_normalized=str(raw_norm/core6(raw_g)))
                if best[mode] is None or hi > F(best[mode]["hi"]):
                    best[mode] = rec
    print("all slope-cancelled exchanges", count, "ordinary designated minimum", m0)
    print("best 2,3 only", best[0])
    print("best full fixed divisor", best[1])
    print("best raw rational norm", tuple(map(str, best_rat)))
    return dict(count=count, least=str(m0), step=str(step), best=best,
                best_rational=list(map(str, best_rat)))


def short_quadratic_and_family_tests():
    # The newly found exchange has a much shorter sufficient window.
    # Relative labels -1..7, exponents (2,1,1,1,1,1,2,1).
    word = [2,1,1,1,1,1,2,1]
    ab = affine_window(word, 1)
    aa = ab[0][0]*ab[5][0]-3*ab[1][0]*ab[3][0]
    bb = ab[0][0]*ab[5][1]+ab[0][1]*ab[5][0]-3*(ab[1][0]*ab[3][1]+ab[1][1]*ab[3][0])
    cc = ab[0][1]*ab[5][1]-3*ab[1][1]*ab[3][1]
    need((aa,bb,cc) == (F(0),F(-1,48),F(-65,48)), "short quadratic exact identity")
    C,B = translation(word,3)
    M = 1 << (B+1)
    first = ((1 << B)-C)*pow(3**len(word),-1,M) % M
    m0 = (first-ab[0][1])/ab[0][0]
    step = F(M)/ab[0][0]
    need((m0,step) == (F(1471),F(1536)), "exact short-window residue class")
    for c in (1,5,7,59,-1):
        # Choose an ordinary signed realization of these same exact rows
        # with forcing c; this tests forcing, not a different native word.
        start = ((1 << B)-c*C)*pow(3**len(word),-1,M) % M
        for t in range(3):
            y = start+t*M
            labs=[F(y)]
            for exponent in word:
                z=3*labs[-1]+c
                need(vp(z,2)==exponent, "offset path exact exponent")
                labs.append(z/(1 << exponent))
            m=labs[1]
            Q=labs[0]*labs[5]-3*labs[1]*labs[3]
            need(Q == -F(c,48)*(m+65*c), "full forcing quadratic identity")
            need(Q == 0 or N(Q/c) >= 1, "nonzero normalized ordinary path floor")
    print("short quadratic: relative rows (-1,4,0,2), c-normalized -(m+65c)/48;")
    print("unit-forcing ordinary minimum",m0,"step",step,"strict interval [1,1471)")
    # First test of the named (1^r,b) repair. This is a calibration of
    # closure-height plus local congruence, not a new one-run exclusion.
    # The infinite part is conditional on L2921 and is written in the repeated-context proof.
    p3=1
    survivors=[]
    for K in range(1,65536):
        p3 *= 3
        A=p3.bit_length()
        b=A-K+1
        D=(1 << A)-p3
        # Increasing b only makes this difference minus 2^(b-1) larger.
        if D < (1 << (b-1)):
            survivors.append((K,b,D))
    need(survivors == [(1,2,1)], "one-run finite arithmetic candidates")
    print("(1^(K-1),b), 1<=K<65536: D<2^(b-1) survivors",survivors)
    return dict(short_window=word, m0=str(m0), step=str(step), one_run_survivors=survivors)


def mixed_basis_test():
    """Near-cancel slopes, retaining the nonconstant affine source term.

    The two input forms and their prefix valuations are L2952's proved
    finite-context certificates. This checks their exact combination and
    the enlarged interval, including the coefficient/forcing charge.
    """
    M1, M2 = 2**12*3**17, 2**11*3**9
    A1 = F(-2808119272316465277694532824400506044627, 2**104*M1)
    B1 = F(-3128087168442506768605184226239139459987, 2**104*M1)
    A2, B2 = F(2129739,256*M2), F(-989020149,256*M2)
    best = None
    for u in range(-100,101):
        for v_ in range(-100,101):
            if gcd(u,v_) != 1:
                continue
            aa,bb=u*A1+v_*A2,u*B1+v_*B2
            if not aa:
                continue
            root=-bb/aa
            lo,hi=sorted([(-1-bb)/aa,(1-bb)/aa])
            if lo<1<hi and (root<1 or root.denominator>1):
                if best is None or hi>best[0]:
                    best=(hi,u,v_,lo,root)
    need(best[1:3] in ((7,9),(-7,-9)), "bounded basis search optimum")
    aa,bb=7*A1+9*A2,7*B1+9*B2
    den=4905598995193968586193556443905879179264
    an=123670531008739872796730743754103569
    bn=-4241357618556541814345650536236676249263
    need((aa,bb) == (F(an,den),F(bn,den)), "mixed-basis exact affine formula")
    need(max(abs(aa+bb),abs(aa*73962+bb))<1, "strict closed interval through 73962")
    need((-bb/aa).denominator>1, "nonzero at every ordinary integer minimum")
    co1=dict(zip((25,259,265,271),(-57,20,-8,45)))
    co2=dict(zip((252,253,255,259),(-483985422,598815343,-109667682,-5162239)))
    need(F(9*M1,M2)==118098,"full dyadic/triadic basis clearing")
    co={i:7*co1.get(i,0)+118098*co2.get(i,0) for i in co1.keys() | co2.keys()}
    D,S,xs=cycle(L2171)
    q=xs[0].denominator
    val=sum(a*xs[i] for i,a in co.items())/M1
    need(val==aa*xs[252]+bb,"actual closed-source mixed value")
    need(0<abs(val)<1,"finite rational control rejected")
    need((q*val).denominator==1 and N(q*val)>=1,"literal offset clearing pays q")
    word=[L2171[(252+j)%306] for j in range(-10,88)]
    ab=affine_window(word,10)
    C,B=translation(word,3)
    M=1 << (B+1)
    first=((1 << B)-C)*pow(3**len(word),-1,M)%M
    m0=(first-ab[0][1])/ab[0][0]
    step=F(M)/ab[0][0]
    need((aa*m0+bb).denominator == (aa*step).denominator == 1,"integer on the whole ordinary open class")
    need(m0>73962,"no ordinary realization falsely excluded")
    # An independent second row supplies nonvanishing without checking
    # whether the first affine root is an integer. The basis has index one.
    second_a,second_b=4*A1+5*A2,4*B1+5*B2
    need(7*5-9*4 == -1,"unimodular change of the two certified forms")
    need(A1*B2-A2*B1 != 0,"independent affine functions")
    for a,b in ((aa,bb),(second_a,second_b)):
        need(max(abs(a+b),abs(a*34465+b))<1,"two-form common interval")
    covolume=abs(A1*B2-A2*B1)
    out=dict(alpha=str(aa),beta=str(bb),root=str(-bb/aa),strict_hi=str((1-bb)/aa),
             strict_hi_float=float((1-bb)/aa),cap=73962,coeff=co,clearing=M1,
             max_coeff=max(abs(a) for a in co.values()),span=98,
             value_at_control=str(val),value_float=float(val),
             least_ordinary_designated=str(m0),step=str(step),
             search_u_v=[-100,100],primitive_pairs_only=True,
             two_form_basis=[[7,9],[4,5]],two_form_cap=34465,
             affine_covolume=str(covolume),affine_covolume_float=float(covolume))
    print("mixed basis",out)
    return out
