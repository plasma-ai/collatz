"""Full quotient-algebra checks, component loss, and earlier finite families."""
from fractions import Fraction as F
from math import gcd
from collections import defaultdict
from common import cycle_of, rotate_to_min, norm, core6, blocks, req

def domain_correction():
    _, _, x = cycle_of([1, 1, 3])
    theta = 13 * x[0] - 8 * x[1]
    req(theta == x[0] - 4 == F(-1, 5), "raw actual-row polynomial")
    candidates = [n for n in range(1, 5) if n % 2]
    req(candidates == [1, 3], "context/window nonempty")
    req(all(n != 4 and abs(n - 4) >= 1 for n in candidates), "bound not on all class integers")
    req(norm(theta) == F(1, 5), "strict certificate")
    return {"word": [1, 1, 3], "labels": x, "theta": theta,
            "context": "X odd", "window": "0<X<5", "ZW": candidates,
            "norm": norm(theta)}


def kummer_correction():
    import sympy as sp
    y = sp.Symbol("y")
    rows = []
    for word in ([2], [1, 3], [1, 1, 3], [1, 2, 1, 2, 2], [1, 1, 1, 1, 4]):
        k, a = len(word), sum(word)
        d, s, x = cycle_of(word)
        b = 0
        p = 0
        for i, e in enumerate(word):
            p += 3 ** (k - 1 - i) * y ** b
            b += e
        ringpoly = y ** a - 3 ** k
        inverse = sum(2 ** (a - 1 - j) * y ** j for j in range(a)) / d
        nu = sp.rem(p * inverse, ringpoly, y)
        trace = a * nu.coeff(y, 0)
        wanted = F(a, 2) * 3 ** (k - 1) * (3 * x[0] + 1)
        req(trace == sp.Rational(wanted.numerator, wanted.denominator), "etale trace")
        integral = all(c.q == 1 for c in sp.Poly(nu, y).all_coeffs())
        req(integral == (x[0].denominator == 1), "full quotient ring integrality")
        rows.append({"word": word, "K": k, "A": a, "gcd": gcd(k, a),
                     "D": d, "root": x[0], "etale_trace": trace,
                     "etale_integral": integral})
    beta = sp.sqrt(3)
    actual_nu = sp.simplify((3 + beta) / (2 - beta))
    req(sp.simplify(actual_nu - (9 + 5 * beta)) == 0, "lost conductor field counterexample")
    req(sp.expand((2 - beta) * (2 + beta)) == 1, "small component conductor")
    return {"etale_checks": rows, "word_13_field_nu": str(actual_nu),
            "word_13_field_trace": 18, "word_13_field_norm": 6,
            "word_13_full_trace": "132/7"}


def ordered_minor_search(word, tmax=12, mult=3, forcing=1):
    word, _ = rotate_to_min(list(word), mult, forcing)
    d, s, x = cycle_of(word, mult, forcing)
    k = len(word)
    q = x[0].denominator
    req(all(z.denominator == q for z in x), "common denominator")
    n = [int(z * q) for z in x]
    best = {"all": None, "opposed": None, "crossed": None}
    counts = {"all": 0, "opposed": 0, "crossed": 0, "zero": 0}
    for t in range(1, min(tmax, k - 1) + 1):
        bs = blocks(word, t, mult)
        groups = defaultdict(list)
        for i, (e, si) in enumerate(bs):
            groups[e].append(i)
        for e, ids in groups.items():
            for aa, i in enumerate(ids):
                for j in ids[aa+1:]:
                    si, sj = bs[i][1], bs[j][1]
                    raw = n[i] * n[(j+t) % k] - n[j] * n[(i+t) % k]
                    req((1 << e) * raw == forcing * q * (sj * n[i] - si * n[j]), "block minor identity")
                    if not raw:
                        counts["zero"] += 1
                        continue
                    value = F(raw, q*q)
                    nn = norm(value)
                    opposed = (n[i] - n[j]) * (si - sj) <= 0
                    crossed = (n[i] - n[j]) * (n[(i+t) % k] - n[(j+t) % k]) < 0
                    if opposed and forcing > 0 and min(n) > 0:
                        req((sj * n[i] - si * n[j]) * (n[i] - n[j]) > 0, "opposed nonvanishing sign")
                    for cls, take in (("all", True), ("opposed", opposed), ("crossed", crossed)):
                        if not take:
                            continue
                        counts[cls] += 1
                        if best[cls] is None or nn < best[cls][0]:
                            best[cls] = (nn, {"i": i, "j": j, "lag": t, "weight": e,
                                "S_i": si, "S_j": sj, "value": value, "norm": nn,
                                "opposed": opposed, "crossed": crossed,
                                "four_labels": [x[i], x[j], x[(i+t) % k], x[(j+t) % k]],
                                "cleared_value": raw, "cleared_norm": core6(raw),
                                "q": q})
    if q == 1:
        req(all(v is None or v[0] >= 1 for v in best.values()), "ordinary norm floor")
    return {"K": k, "A": sum(word), "m": x[0], "forcing": forcing, "mult": mult,
            "counts": counts, "best": {c: None if v is None else v[1] for c,v in best.items()}}


def unequal_minor_search(word, tmax=3, mult=3, forcing=1):
    """Two actual blocks, possibly unequal clocks.  No rational-root choice.

    L = mu^s S_U x_j - mu^t S_V x_i and
    Theta = mu^s 2^E x_(i+t) x_j - mu^t 2^F x_i x_(j+s) = c L.
    The sign test is coefficientwise on L = a*m+c*b, not on its
    reconstructed value.  Every cost is retained in each winning record.
    """
    word, _ = rotate_to_min(list(word), mult, forcing)
    d, s0, x = cycle_of(word, mult, forcing)
    k, q = len(word), x[0].denominator
    n = [int(z*q) for z in x]
    pref_s, pref_b = [0], [0]
    for e in word:
        pref_s.append(mult * pref_s[-1] + (1 << pref_b[-1]))
        pref_b.append(pref_b[-1] + e)
    bs = {t: blocks(word, t, mult) for t in range(1, tmax+1)}
    best = {"all": None, "same_sign": None, "distinct_clocks": None}
    counts = {c: 0 for c in best}
    for i in range(k):
        for j in range(i+1, k):
            ai = mult ** i * (1 << pref_b[j])
            aj = mult ** j * (1 << pref_b[i])
            bi = pref_s[i] * (1 << pref_b[j])
            bj = pref_s[j] * (1 << pref_b[i])
            for t in range(1, tmax+1):
                eu, su = bs[t][i]
                for s in range(1, tmax+1):
                    ev, sv = bs[s][j]
                    aa, bb = mult ** s * su, mult ** t * sv
                    numerator = aa * n[j] - bb * n[i]
                    if not numerator:
                        continue
                    a_num, b_num = aa * aj - bb * ai, aa * bj - bb * bi
                    same_sign = a_num * (forcing*b_num) >= 0 and (a_num or b_num)
                    nn = F(core6(numerator), core6(q))
                    for cls, take in (("all", True), ("same_sign", same_sign),
                                      ("distinct_clocks", same_sign and t != s)):
                        if not take:
                            continue
                        counts[cls] += 1
                        if best[cls] is not None and best[cls][0] <= nn:
                            continue
                        l = F(numerator, q)
                        theta = mult**s * (1 << eu) * x[(i+t) % k] * x[j] - mult**t * (1 << ev) * x[i] * x[(j+s) % k]
                        req(theta == forcing*l, "unequal-clock actual-row identity")
                        an, bn = F(a_num, 1 << (pref_b[i]+pref_b[j])), F(b_num, 1 << (pref_b[i]+pref_b[j]))
                        req(an*x[0] + forcing*bn == l, "root-affine identity")
                        best[cls] = (nn, {"i": i, "j": j, "t": t, "s": s,
                            "E": eu, "F": ev, "S_U": su, "S_V": sv,
                            "L_coefficients": [aa, -bb], "raw_coefficients": [mult**s*(1 << eu), -mult**t*(1 << ev)],
                            "affine_a": an, "affine_b": bn, "L": l, "norm_L": nn,
                            "theta": theta, "norm_theta": norm(theta), "same_sign": bool(same_sign),
                            "q": q, "cleared_L_norm": core6(numerator),
                            "cleared_theta_norm": core6(q*forcing*numerator)})
    if q == 1:
        req(all(v is None or norm(forcing*v[1]["L"]) >= 1 for v in best.values()), "native unequal norm floor")
    return {"K": k, "A": sum(word), "m": x[0], "counts": counts,
            "best": {c: None if v is None else v[1] for c,v in best.items()}}


def polynomial_sign(poly, lo=F(33)):
    """A proved constant sign for a real polynomial of degree at most two on [lo,infinity)."""
    c, b, a = poly
    if a:
        sign = 1 if a > 0 else -1
        a, b, c = sign*a, sign*b, sign*c
        vertex = -b/(2*a)
        point = max(lo, vertex)
        return sign if a*point*point+b*point+c > 0 else 0
    if b:
        sign = 1 if b > 0 else -1
        return sign if sign*(b*lo+c) > 0 else 0
    return 1 if c > 0 else -1 if c < 0 else 0


def interleaved_matrix(word, mult=3, forcing=1, lagmax=3):
    """Actual-label multiplication matrix in the integral alpha basis.

    gcd(K,A)=1; alpha^A=mu.  Coefficients of alpha^(-v) P(alpha^K)/(2-alpha^K)
    are positive mu-powers times actual shortcut labels.  The cyclic index
    permutation and every multiplier are reconstructed exactly.
    """
    word, _ = rotate_to_min(list(word), mult, forcing)
    k, a = len(word), sum(word)
    if gcd(k, a) != 1:
        return {"K": k, "A": a, "skipped": "gcd(K,A)>1: no coefficient permutation"}
    d, s, x = cycle_of(word, mult, forcing)
    q = x[0].denominator
    pref_s, pref_b = [0], [0]
    for e in word:
        pref_s.append(mult*pref_s[-1] + (1 << pref_b[-1]))
        pref_b.append(pref_b[-1]+e)
    dmin = min(k*pref_b[i]-a*i for i in range(k))
    v = a*(k-1)+dmin
    wn, wa, wb, desc = [0]*a, [F(0)]*a, [F(0)]*a, [None]*a
    for i in range(k):
        for r in range(pref_b[i], pref_b[i+1]):
            loc = (k*r-v) % a
            power = (k*r-a*i-dmin)//a
            req(power >= 0, "normalized coefficients have nonnegative multiplier power")
            # Shortcut label after odd row i and r-B_i+1 halvings.
            shift = pref_b[i+1]-r-1
            phase = (i+1) % k
            scale = mult**power * (1 << shift)
            z = scale*x[phase]
            req(desc[loc] is None, "coefficient index permutation")
            wn[loc] = int(q*z)
            wa[loc] = scale*F(mult**phase, 1 << pref_b[phase])
            wb[loc] = scale*F(pref_s[phase], 1 << pref_b[phase])
            desc[loc] = {"r": r, "phase": phase, "shortcut_power2": shift, "power_mu": power}
            # Independently compute the coefficient of beta^r before normalization.
            tail = sum(mult**(k-1-j) * (1 << (pref_b[j]-1-r))
                       for j in range(k) if pref_b[j] > r)
            cr = x[0]*(1 << (a-1-r)) - forcing*tail
            mulpow = (k*r-v)//a
            normalized = cr * (mult**mulpow if mulpow >= 0 else F(1, mult**(-mulpow)))
            req(normalized == z, "normalized coefficient is actual scaled label")
    req(all(t is not None for t in desc), "all A coefficients accounted for")
    if min(x) > 0:
        req(all(F(n,q) >= min(x) for n in wn), "no small positive coefficient")
    def entry(row, col):
        idx = (row-col) % a
        fac = mult if row < col else 1
        return fac*wn[idx], fac*wa[idx], forcing*fac*wb[idx], idx, fac
    def prod_poly(u,z):
        return [u[2]*z[2], u[1]*z[2]+u[2]*z[1], u[1]*z[1]]
    best = {"all": None, "positive_domain": None, "linear": None}
    counts = {"nonzero": 0, "zero": 0, "linear": 0, "positive_domain": 0}
    for h in range(1, min(lagmax+1,a)):
        for j in range(a):
            for ell in range(1, min(lagmax+1,a)):
                l = (j+ell) % a
                u,z = entry(0,j),entry(h,l)
                vv,ww = entry(0,l),entry(h,j)
                num = u[0]*z[0]-vv[0]*ww[0]
                if not num:
                    counts["zero"] += 1
                    continue
                pp, qq = prod_poly(u,z),prod_poly(vv,ww)
                poly = [u1-u2 for u1,u2 in zip(pp,qq)]
                req(poly[0]+poly[1]*x[0]+poly[2]*x[0]**2 == F(num,q*q), "minor root polynomial")
                sign = polynomial_sign(poly)
                nn = norm(F(num,q*q))
                counts["nonzero"] += 1
                counts["linear"] += poly[2] == 0
                counts["positive_domain"] += bool(sign)
                for cls,take in (("all",True),("positive_domain",bool(sign)),("linear",poly[2]==0)):
                    if not take or (best[cls] is not None and best[cls][0] <= nn):
                        continue
                    best[cls] = (nn,{"row_gap":h,"columns":[j,l],"column_gap":ell,
                        "norm":nn,"value":F(num,q*q),"polynomial":poly,
                        "sign_on_m_ge_33":sign,"entries":[desc[t[3]]|{"wrap_factor":t[4]} for t in (u,z,vv,ww)],
                        "cleared_norm":core6(num),"q":q})
    if q == 1:
        req(all(v is None or v[0]>=1 for v in best.values()), "interleaved ordinary norm floor")
    return {"K":k,"A":a,"m":x[0],"v":v,"dmin":dmin,"counts":counts,
            "least_coefficient":F(min(wn),q),"largest_coefficient":F(max(wn),q),
            "best":{c:None if z is None else z[1] for c,z in best.items()}}
