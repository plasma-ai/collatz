"""Exact arithmetic for the finite source-discrepancy evidence.

All certificate comparisons use integers or Fractions. Decimal fields are
for display only. Internal require guards remain active under python -O.
"""

from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import gcd
from pathlib import Path
import json

import numpy as np

HERE = Path(__file__).resolve().parent.parent
OUTPUT = HERE / "output"


def require(ok, detail):
    if not bool(ok):
        raise RuntimeError(str(detail))


def orbit(m, H, a=3, c=1):
    xs, counts, carries = [m], [0], [0]
    for u in range(H):
        bit = xs[-1] & 1
        xs.append((a * xs[-1] + c) // 2 if bit else xs[-1] // 2)
        counts.append(counts[-1] + bit)
        carries.append(a * carries[-1] + c * 2**u if bit else carries[-1])
        require(2**(u + 1) * xs[-1] == a**counts[-1] * m + carries[-1], 'exact arithmetic obligation: 2 ** (u + 1) * xs[-1] == a ** counts[-1] * m + carries[-1]')
    tau = next((u for u in range(1, H + 1) if xs[u] < m), H + 1)
    sigma = next((u for u in range(1, H + 1) if a**counts[u] < 2**u), H + 1)
    return xs, counts, carries, tau, sigma


def cut(xs, t, H):
    J = (H - t) // 4
    return t + next((j for j in range(1, J + 1) if xs[t+j] <= xs[t]), J)


@lru_cache(None)
def count0(o, u, length, a=3):
    if a**o < 2**u:
        return 0
    if not length:
        return 1
    return count0(o, u+1, length-1, a) + count0(o+1, u+1, length-1, a)


def p0(o, u, length, a=3):
    return F(count0(o, u, length, a), 2**length)


@lru_cache(None)
def exact(x, m, length, a=3, c=1):
    if x < m:
        return F(0)
    if not length:
        return F(1)
    return (exact(x/2, m, length-1, a, c)
            + exact((a*x+c)/2, m, length-1, a, c))/2


def margin(x, m, o, u, length):
    """Sufficient exact certificate of agreement with the homogeneous tree.

    At a first possible disagreement all previous heights are >=m.
    The relative multiplicative +1 correction is therefore bounded by
    (1+1/(3m))**length. No exponential/float inequality is used.
    """
    factor = F(x * 2**u, 3**o * m) * F(3*m+1, 3*m)**length
    require(factor >= 1, 'exact arithmetic obligation: factor >= 1')
    for i in range(length+1):
        for b in range(i+1):
            P, Q = 3**(o+b), 2**(u+i)
            if P < Q and P*factor >= Q:
                return False
    return True


class DyadicGrid:
    """Bounds use only integer branch indices and integer fair-word counts.

    Grid points m*k*2**e/M, M<=k<2M and 0<=e<=L. The child
    numerator is represented over denominator 2M. Index comparisons are
    exact Python integers; DP word counts fit uint64 for L<=61. The upper
    tail >=m*2**l has survival exactly one for c>=0.
    """

    def __init__(self, m, L, requests, M=8192):
        require(0 <= L <= 61 and M > 0, 'exact arithmetic obligation: 0 <= L <= 61 and M > 0')
        self.m, self.M, self.L = m, M, L
        G = (L+1)*M
        floor = [np.empty(G, dtype=np.int64) for _ in range(2)]
        ceil = [np.empty(G, dtype=np.int64) for _ in range(2)]
        dead = [np.empty(G, dtype=bool) for _ in range(2)]

        def loc(num):
            den = 2*m*M
            if num < den:
                return 0, 0, True
            e = num.bit_length() - den.bit_length()
            if e < 0:
                e = 0
            if num < den << e:
                e -= 1
            d = 2*m*(1 << e)
            k, rem = divmod(num, d)
            idx = e*M + k-M
            return min(idx, G-1), min(idx+bool(rem), G-1), False

        for e in range(L+1):
            for k in range(M, 2*M):
                idx = e*M+k-M
                numerator = m*k*(1 << e)
                for b, num in enumerate((numerator, 3*numerator+M)):
                    floor[b][idx], ceil[b][idx], dead[b][idx] = loc(num)

        grouped = defaultdict(list)
        for key, x, length in requests:
            grouped[length].append((key, F(x)))
        lo = np.ones(G, dtype=np.uint64)
        hi = lo.copy()
        self.result = {}

        def collect(length):
            for key, x in grouped[length]:
                if x < m:
                    self.result[key] = (F(0), F(0))
                elif x >= m*2**length:
                    self.result[key] = (F(1), F(1))
                else:
                    # Locate any rational query independently, by integer arithmetic.
                    num, den = x.numerator*M, x.denominator*m
                    e = num.bit_length() - (den*M).bit_length()
                    if e < 0:
                        e = 0
                    if num < (den*M) << e:
                        e -= 1
                    k, rem = divmod(num, den*(1 << e))
                    idx = e*M+k-M
                    require(0 <= idx < G, 'exact arithmetic obligation: 0 <= idx < G')
                    self.result[key] = (F(int(lo[idx]), 2**length),
                                        F(int(hi[idx+bool(rem)]), 2**length))

        collect(0)
        for length in range(1, L+1):
            lo = (np.where(dead[0], 0, lo[floor[0]])
                  + np.where(dead[1], 0, lo[floor[1]]))
            hi = (np.where(dead[0], 0, hi[ceil[0]])
                  + np.where(dead[1], 0, hi[ceil[1]]))
            lo[length*M:] = 2**length
            hi[length*M:] = 2**length
            require(np.all(lo <= hi), 'exact arithmetic obligation: np.all(lo <= hi)')
            collect(length)


def add(a, b):
    return (a[0]+b[0], a[1]+b[1])


def sub(a, b):
    return (a[0]-b[1], a[1]-b[0])


def scale(c, a):
    return tuple(sorted((c*a[0], c*a[1])))


def show(a):
    return {"exact": [str(x) for x in a], "decimal": [float(x) for x in a]}


def window(N, t, H, starts=None, M=8192):
    if starts is None:
        starts = range(N+1, 2*N+1)
    S, C, mu0 = 0, 0, F(0)
    mu = G = PV = PT = (F(0), F(0))
    terms = exact_partners = 0
    detailed = []
    for m in starts:
        xs, os, Bs, tau, sigma = orbit(m, H)
        require(tau == sigma, "window optimization requires first-dip agreement within H")
        S += tau > H
        if tau <= t:
            continue
        q = cut(xs, t, H)
        if tau <= q:
            continue
        C += sigma > H
        mu0 += p0(os[q], q, H-q) if sigma > q else 0
        requests = [("mu", F(xs[q]), H-q)]
        for u in range(q, min(tau, H)):
            requests.extend([((u, 0), F(xs[u], 2), H-u-1),
                             ((u, 1), F(3*xs[u]+1, 2), H-u-1)])
        all_margin = all(margin(xs[u], m, os[u], u, H-u)
                         for u in range(q, min(tau, H)))
        if all_margin:
            values = {"mu": (p0(os[q], q, H-q),)*2}
            for u in range(q, min(tau, H)):
                for b in (0, 1):
                    values[(u, b)] = (p0(os[u]+b, u+1, H-u-1),)*2
        else:
            values = DyadicGrid(m, H-q, requests, M).result
        mu = add(mu, values["mu"])
        for u in range(q, min(tau, H)):
            eps = F(2*(xs[u] & 1)-1, 2)
            D = sub(values[(u, 1)], values[(u, 0)])
            D0 = (p0(os[u]+1, u+1, H-u-1)-p0(os[u], u+1, H-u-1)
                  if sigma > u else F(0))
            n = m+2**u
            nx, no, _, ntau, _ = orbit(n, u)
            require(nx[u] == xs[u]+3**os[u] and (nx[u]&1) != (xs[u]&1), 'exact arithmetic obligation: nx[u] == xs[u] + 3 ** os[u] and nx[u] & 1 != xs[u] & 1')
            if ntau <= u:
                Fn = (F(0), F(0))
            elif margin(nx[u], n, no[u], u, H-u):
                Fn = (D0, D0)
                exact_partners += 1
            else:
                req = [(0, F(nx[u], 2), H-u-1),
                       (1, F(3*nx[u]+1, 2), H-u-1)]
                val = DyadicGrid(n, H-u-1, req, M).result
                Fn = sub(val[1], val[0])
            G = add(G, scale(eps, D))
            PV = add(PV, scale(eps, sub(D, Fn)))
            PT = add(PT, scale(eps, Fn))
            terms += 1
            detailed.append({"m": m, "u": u, "eps": str(eps),
                             "D": show(D), "partner_D": show(Fn),
                             "far_D": str(D0)})
    defect = sub((F(S), F(S)), mu)
    carry = sub((F(S-C)+mu0,)*2, mu)
    require(G[0] <= defect[1] and defect[0] <= G[1], 'exact arithmetic obligation: G[0] <= defect[1] and defect[0] <= G[1]')
    result = {"N": N, "t": t, "H": H, "S": S, "C": C,
              "mu": show(mu), "mu0": str(mu0), "defect": show(defect),
              "scale_free_defect": str(C-mu0), "carry": show(carry),
              "signed_sum": show(G), "pair_variation": show(PV),
              "partner_sum": show(PT), "terms": terms,
              "exact_partner_certificates": exact_partners,
              "grid_M": M}
    (OUTPUT/f"window_{N}_{t}_{H}.json").write_text(
        json.dumps({"summary": result, "terms": detailed}, indent=2)+"\n")
    return result


def grid_tests():
    comparisons = 0
    for m in (3, 5, 27):
        requests = [(i, F(m*k, 7), l) for i, (k, l) in enumerate(
            (k, l) for k in range(6, 57) for l in range(9))]
        g = DyadicGrid(m, 8, requests, 32)
        for key, x, length in requests:
            true = exact(x, m, length)
            lo, hi = g.result[key]
            require(lo <= true <= hi, (m, x, length, lo, true, hi))
            comparisons += 1
    exact.cache_clear()
    return comparisons


def sbp():
    """Cylinder tests with nontrivial interiors; selected large-u are singletons."""
    checks = jumps = survival_jumps = 0
    example = None
    for N, t, H in ((16, 1, 13), (32, 1, 13), (64, 2, 14), (16, 6, 22)):
        for u in range(t, H):
            M = 2**u
            cylinders = defaultdict(list)
            for n in range(N+1, 2*N+1):
                xs, os, _, tau, _ = orbit(n, H)
                q = cut(xs, t, H) if tau > t else H+1
                selected = int(q <= u)
                Fval = (exact(F(3*xs[u]+1, 2), n, H-u-1)
                        - exact(F(xs[u], 2), n, H-u-1))
                cylinders[n % M].append((n, selected, Fval, xs[u]&1, tau > u))
            for rows in cylinders.values():
                a = [row[1] for row in rows]
                f = [row[2] for row in rows]
                s = [F(2*row[3]-1, 2) for row in rows]
                require(all(s[i] == s[0]*(-1)**i for i in range(len(rows))), 'exact arithmetic obligation: all((s[i] == s[0] * (-1) ** i for i in range(len(rows))))')
                live = [int(row[4]) for row in rows]
                lhs = sum(s[i]*a[i]*live[i]*f[i] for i in range(len(rows)))
                # Antiderivative E_i = 1 for even i, 0 for odd i.
                terminal = int(len(rows) % 2)*a[-1]*live[-1]*f[-1]
                variation = sum(a[i]*live[i]*(f[i]-f[i+1])
                                for i in range(0, len(rows)-1, 2))
                killing = sum(a[i]*(live[i]-live[i+1])*f[i+1]
                              for i in range(0, len(rows)-1, 2))
                entry = sum((a[i]-a[i+1])*live[i+1]*f[i+1]
                            for i in range(0, len(rows)-1, 2))
                require(lhs == s[0]*(terminal+variation+killing+entry), 'exact arithmetic obligation: lhs == s[0] * (terminal + variation + killing + entry)')
                checks += 1
                jumps += sum(a[i] != a[i+1] for i in range(len(a)-1))
                survival_jumps += sum(rows[i][4] != rows[i+1][4]
                                      for i in range(len(rows)-1))
                if entry and example is None:
                    example = {"N": N, "t": t, "H": H, "u": u,
                               "rows": [(n, b, str(v), odd, live)
                                        for n, b, v, odd, live in rows],
                               "lhs": str(lhs), "endpoint": str(s[0]*terminal),
                               "variation": str(s[0]*variation),
                               "entry_boundary": str(s[0]*entry)}
        exact.cache_clear()
    # An explicitly labelled arbitrary-cut case permitted by L7000, to make
    # the spatial cut-boundary term nonzero. This is not the L7001 return rule.
    a, f, signs = [], [], []
    for i, n in enumerate(range(17, 33, 2)):
        xs, _, _, tau, _ = orbit(n, 8)
        require(tau > 1, 'exact arithmetic obligation: tau > 1')
        a.append(int(i % 2 == 0))  # q_n=1 or 2; both within H/4=2.
        f.append(exact(F(3*xs[1]+1, 2), n, 6)-exact(F(xs[1], 2), n, 6))
        signs.append(F(2*(xs[1]&1)-1, 2))
    lhs = sum(signs[i]*a[i]*f[i] for i in range(len(a)))
    variation = signs[0]*sum(a[i]*(f[i]-f[i+1]) for i in range(0, len(a)-1, 2))
    entry = signs[0]*sum((a[i]-a[i+1])*f[i+1] for i in range(0, len(a)-1, 2))
    require(lhs == variation+entry and entry != 0, 'exact arithmetic obligation: lhs == variation + entry and entry != 0')
    return {"cylinder_identities": checks, "cut_jumps": jumps,
                      "survival_jumps": survival_jumps, "entry_example": example,
                      "arbitrary_cut_boundary_test": {"N": 16, "t": 0, "H": 8, "u": 1,
                          "lhs": str(lhs), "variation": str(variation), "entry": str(entry)}}


def controls():
    rows = []
    for N, t, H, a, c in ((16, 6, 22, 3, 1), (4, 4, 14, 3, -1),
                          (8, 5, 14, 5, 1), (8, 5, 20, 5, 1)):
        S = C = 0
        mu = mu0 = signed = F(0)
        entries = defaultdict(F)
        for m in range(N+1, 2*N+1):
            xs, os, _, tau, sigma = orbit(m, H, a, c)
            S += tau > H
            if tau <= t:
                continue
            q = cut(xs, t, H)
            if tau <= q:
                continue
            C += sigma > H
            value = exact(F(xs[q]), m, H-q, a, c)
            mu += value
            entries[q] += value
            z = p0(os[q], q, H-q, a) if sigma > q else F(0)
            mu0 += z
            sf_sum = F(0)
            for u in range(q, H):
                eps = F(2*(xs[u]&1)-1, 2)
                if sigma > u:
                    sf_sum += eps*(p0(os[u]+1, u+1, H-u-1, a)-p0(os[u], u+1, H-u-1, a))
                if tau > u:
                    signed += eps*(exact(F(a*xs[u]+c, 2), m, H-u-1, a, c)
                                   - exact(F(xs[u], 2), m, H-u-1, a, c))
            require(sf_sum == int(sigma > H)-z, 'exact arithmetic obligation: sf_sum == int(sigma > H) - z')
        require(signed == S-mu, 'exact arithmetic obligation: signed == S - mu')
        rows.append({"map": [a, c], "N": N, "t": t, "H": H,
                     "S": S, "C": C, "mu": str(mu), "mu0": str(mu0),
                     "signed": str(signed), "carry": str(S-C-mu+mu0),
                     "time_entry_masses": {str(q): str(v) for q, v in entries.items()}})
        exact.cache_clear()
    return rows


def centers():
    table = []
    lattice_rows = []
    for m in (27, 31, 703, 10087, 63728127):
        xs, os, Bs, tau, _ = orbit(m, 500)
        require(tau <= 500, "center scan exhausted before first descent")
        best = None
        for u in range(1, min(tau, 501)):
            P, Q, B = 3**os[u], 2**u, Bs[u]
            if P <= Q:
                continue
            d = P-Q
            g = gcd(d, B)
            numerator, denominator = B//g, d//g
            payment = (m*denominator+numerator)//Q
            require(m*denominator+numerator == Q*payment, 'exact arithmetic obligation: m * denominator + numerator == Q * payment')
            require(payment == (xs[u]-m)//g and payment >= 1, 'exact arithmetic obligation: payment == (xs[u] - m) // g and payment >= 1')
            if best is None or payment < best[0]:
                best = (payment, u, g, xs[u])
        table.append({"m": m, "first_descent": tau, "min_center_payment": best})
        for H in (6, min(tau-1, 55)):
            Q, P, B = 2**H, 3**os[H], Bs[H]
            v0, v1, vH = (Q, 0), (3*Q//2, Q//2), (P, B)
            require((2*v1[0]-3*v0[0], 2*v1[1]-3*v0[1]) == (0, Q), 'exact arithmetic obligation: (2 * v1[0] - 3 * v0[0], 2 * v1[1] - 3 * v0[1]) == (0, Q)')
            inverse = pow(P, -1, Q)
            coeff0 = (1-inverse*P)//Q
            require(inverse*P+coeff0*Q == 1, 'exact arithmetic obligation: inverse * P + coeff0 * Q == 1')
            vertical = (inverse*B+m)//Q
            require(inverse*B-vertical*Q == -m, 'exact arithmetic obligation: inverse * B - vertical * Q == -m')
            # The lattice generated by these three rows is precisely the
            # source-congruence kernel, with basis (1,-m),(0,Q).
            require(gcd(abs(v0[0]*vH[1]-vH[0]*v0[1]),
                       abs(v1[0]*vH[1]-vH[0]*v1[1]),
                       abs(v0[0]*v1[1]-v1[0]*v0[1])) == Q, 'exact arithmetic obligation: gcd(abs(v0[0] * vH[1] - vH[0] * v0[1]), abs(v1[0] * vH[1] - vH[0] * v1[1]), abs(v0[0] * v1[1] - v1[0] * v0[1])) == Q')
            lattice_rows.append((m, H, "index = 2^H; basis (1,-m),(0,2^H)"))
    xs, os, Bs, _, _ = orbit(27, 4)
    payment_increase = []
    for u in (3, 4):
        g = gcd(3**os[u]-2**u, Bs[u])
        payment_increase.append((u, xs[u], g, (xs[u]-27)//g))
    # A positive formal rational trajectory, aperiodic sequence of expanding blocks.
    # W^1 V W^2 V ... W^R V, W=110, V=1110. All coefficient prefixes expand.
    word = "".join("110"*r + "1110" for r in range(1, 21))
    P, Q, B = 1, 1, 0
    x = F(3)
    first_bad = None
    max_carry = F(0)
    prefix_rows = []
    for u, letter in enumerate(word):
        b = int(letter)
        if first_bad is None and (x.denominator != 1 or (x.numerator&1) != b):
            first_bad = (u, str(x), b)
        if b:
            B = 3*B+Q
            P *= 3
        Q *= 2
        x = F(P*3+B, Q)
        require(P > Q, 'exact arithmetic obligation: P > Q')
        max_carry = F(B, P)
        if u+1 in (3, 7, 17, 34, 100, len(word)):
            r = (-B*pow(P, -1, Q)) % Q
            prefix_rows.append((u+1, r.bit_length(), str(F(B, P)) if u < 34 else float(F(B, P))))
    return {"rational_centers": table,
                      "center_payment_increase_at_27": payment_increase,
                      "signed_prefix_lattice": lattice_rows,
                      "aperiodic_formal_control": {"word_length": len(word),
                          "first_parity_violation_from_3": first_bad,
                          "normalized_carry": float(max_carry),
                          "prefix_residue_bit_lengths": prefix_rows}}
