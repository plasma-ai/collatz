"""Exact finite tests for the negative-carry measure and its dyadic potentials.

All non-control paths use fixed ordinary positive integers.  The synthetic
measure at the end deliberately does NOT assert Collatz carry realizability.
"""
from fractions import Fraction as F
from math import gcd

from .common import orbit


from .checks import need


def v2(n):
    need(n != 0, "infinite valuation")
    n = abs(n)
    return (n & -n).bit_length() - 1


def lifetime_table(D):
    """V[u][o] * 2**(D-u), for fair lifetime truncated at clock D."""
    powers = [3**o for o in range(D + 1)]
    rows = [None] * (D + 1)
    rows[D] = [int(powers[o] >= 2**D) for o in range(D + 1)]
    for u in range(D - 1, -1, -1):
        den = 2 ** (D - u)
        rows[u] = [
            den + rows[u + 1][o] + rows[u + 1][o + 1]
            if powers[o] >= 2**u else 0
            for o in range(u + 1)
        ]
    return rows


def path_potential(m, D, rows, r=F(2), c=1):
    """Integral r**v2(m-z) against the carry measure through length D."""
    xs, os, _, _, sig = orbit(m, D, c=c)
    z = r / 2
    mass = F(rows[0][0], 2**D)
    bulk = F(0)
    terminal = F(0)
    logpot = F(0)
    for u in range(D + 1):
        if sig is not None and u >= sig:
            break
        val = v2(xs[u])
        terminal += z**u * (r**val - 1)
        logpot += F(val, 2**u)
        if u:
            V = F(rows[u][os[u]], 2 ** (D - u))
            bulk += z**u * V
            logpot += F(1, 2**u) * V
    return mass + (1 - 1 / r) * bulk + terminal, terminal, logpot, mass


def direct_potential(m, D, r, c=1):
    """Independent complete word enumeration, used only at small D."""
    layer = [(1, 1, 0)]
    pot = F(r ** v2(m))
    logpot = F(v2(m))
    mass = F(1)
    for H in range(1, D + 1):
        nxt = []
        for P, Q, B in layer:
            for bit in (0, 1):
                p = 3 * P if bit else P
                b = 3 * B + c * Q if bit else B
                q = 2 * Q
                if p >= q:
                    nxt.append((p, q, b))
        layer = nxt
        mass += F(len(layer), 2**H)
        for P, Q, B in layer:
            numerator = P * m + B
            need(numerator != 0, (m, H, "atom equals source"))
            val = v2(numerator)
            pot += F(1, 2**H) * r**val
            logpot += F(val, 2**H)
    return pot, logpot, mass


def tight_words(D):
    """Enumerate the short tight words, independently of the renewal counts."""
    for L in range(1, D+1):
        for bits in range(2**L):
            P = Q = 1
            B = 0
            heights = []
            for u in range(L):
                if (bits >> u) & 1:
                    P *= 3
                    B = 3*B+Q
                Q *= 2
                heights.append(F(P, Q))
            if heights[-1] > 1 and all(t > heights[-1] for t in heights[:-1]):
                yield L, P, Q, B


def run(quick=False):
    print("INDEPENDENT EXACT WORD ENUMERATION VERSUS BALL FORMULA")
    for D in (3, 7, 12):
        rows = lifetime_table(D)
        for m, c in ((1, 1), (27, 1), (31, 1), (1087, 1), (5, -1)):
            for r in (F(3, 2), F(7, 4), F(2)):
                actual, _, logpot, mass = path_potential(m, D, rows, r, c)
                direct, direct_log, direct_mass = direct_potential(m, D, r, c)
                need((actual, logpot, mass) == (direct, direct_log, direct_mass),
                     (D, m, c, r, "potential identity"))
        print({"D": D, "exact_checks": 15})

    print("EXACT FINITE ORDERED-KERNEL POTENTIAL IDENTITY")
    D = 10
    words = list(tight_words(D))
    for m in (1, 27, 31, 1087):
        for r in (F(3, 2), F(2)):
            rhs = F(r**v2(m))
            for L, P, Q, B in words:
                t = v2(P*m+B)
                if t >= L:
                    child, _, _ = direct_potential((P*m+B)//Q, D-L, r)
                    rhs += (r/2)**L * child
                else:
                    _, _, Z = direct_potential(1, D-L, r)
                    rhs += F(1, 2**L) * r**t * Z
            lhs, _, _ = direct_potential(m, D, r)
            need(lhs == rhs, (m, r, "ordered kernel potential"))
    print({"D": D, "tight_words": len(words), "exact_checks": 8})

    print("FIXED SOURCES AND THE EVEN-TAIL CORRECTION")
    for D in ((22, 55) if quick else (22, 55, 120, 400, 800)):
        rows = lifetime_table(D)
        starts = (27, 31, 63728127) if D >= 120 else (27, 31)
        for m in starts:
            critical, terminal, logpot, mass = path_potential(m, D, rows)
            fractional, _, _, _ = path_potential(m, D, rows, F(7, 4))
            print({"m": m, "D": D, "critical_potential": float(critical),
                   "renormalized_critical": float(critical - terminal),
                   "terminal_even_term": int(terminal),
                   "logarithmic_potential": float(logpot),
                   "r_7_over_4_potential": float(fractional),
                   "fair_mass": float(mass)})
        if D in (22, 55, 120, 400):
            U, terminal, _, _ = path_potential(5, D, rows, c=-1)
            need(U >= F(D + 1, 1), (D, "minus-cycle lower bound"))
            print({"control": "3x-1 cycle source 5", "D": D,
                   "critical_potential": float(U), "even_term": int(terminal)})
        if D in (22, 55, 120):
            m = 2**D - 1
            U, terminal, logpot, _ = path_potential(m, D, rows)
            print({"control": "moving all-odd source", "D": D,
                   "critical_potential": float(U), "log_potential": float(logpot)})

    print("ORDERED REDUCED-PAYMENT COUNTEREXAMPLE FAMILY")
    for k in (0, 1, 10, 1000):
        m = 1087 + 2048 * k
        xs, os, Bs, _, _ = orbit(m, 11)
        records = []
        best = F(2)
        for u in range(1, 12):
            lam = F(3**os[u], 2**u)
            if 1 < lam < best:
                records.append(u)
                best = lam
        need(9 in records and 11 in records, (m, "not consecutive tight records"))
        need(records[records.index(9) + 1] == 11, (m, records))
        R = []
        for u in (9, 11):
            P = 3**os[u]
            Q = 2**u
            g = gcd(P-Q, Bs[u])
            R.append((xs[u] - m) // g)
        need(R == [66 + 124*k, 75 + 139*k], (m, R))
        print({"m": m, "record_times": records,
               "R9": R[0], "R11": R[1], "rise": R[1] - R[0]})

    print("SYNTHETIC NEGATIVE-CENTER MEASURE: NOT A COLLATZ WORD MEASURE")
    m = 27
    total_mass = F(0)
    critical = F(0)
    logpot = F(0)
    accepted = 0
    # Tight exponent ratios, but no claim that B is a Collatz carry.
    for o in range(1, 301):
        P = 3**o
        H = P.bit_length() - 1
        Q = 2**H
        if 2*P > 3*Q:
            continue
        h = H + 6
        B = 2**h - P*m
        need(B > 0 and F(B, P) > 15 and F(B, P) < 37,
             (o, H, "real separation"))
        # z=-B/P is negative, but z == m modulo 2**h.
        need(v2(P*m+B) == h, (o, H, "synthetic congruence"))
        weight = F(1, 2**H)
        total_mass += weight
        critical += weight * 2**h
        logpot += weight * h
        accepted += 1
    need(critical == 64*accepted, "constant critical payment")
    print({"fixed_m": m, "atoms": accepted,
           "total_mass": float(total_mass), "log_potential": float(logpot),
           "critical_potential": int(critical),
           "critical_contribution_per_atom": 64})
