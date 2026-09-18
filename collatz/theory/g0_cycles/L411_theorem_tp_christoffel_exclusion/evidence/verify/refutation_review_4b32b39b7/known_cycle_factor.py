"""Attack (3): are the known cycles' words rotations of some u^m v^n with u, v lower
Christoffel words (trivial words 0 and 1 admitted)?  Exhaustive over all rotations,
all cut points, all exponents (u^m must be a power of a Christoffel word, v^n likewise).
Also lists which hypothesis clause excludes each factorization found.
"""
from math import gcd

def christoffel(p, q):
    n = p + q
    return tuple(((i + 1) * p) // n - (i * p) // n for i in range(n))

def D_of(w):
    return 2 ** len(w) - 3 ** sum(w)

def is_power_of_christoffel(s):
    """Return (root, exponent, (p,q)) if s = root^e with root a lower Christoffel word (incl. 0, 1)."""
    L = len(s)
    for e in range(1, L + 1):
        if L % e:
            continue
        r = s[:L // e]
        if r * e != s:
            continue
        p, q = sum(r), len(r) - sum(r)
        if gcd(p, q) == 1 and christoffel(p, q) == r:
            return r, e, (p, q)
    return None

known = {"T+1 {1,2} / T-1 mirror": (0, 1), "T-1 {1}": (1,), "T-1 {5,7,10}": (0, 1, 1),
         "T-1 17-cycle": (1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0), "fixed point 0": (0,)}
for name, w in known.items():
    L = len(w)
    found = []
    for r in range(L):
        wr = w[r:] + w[:r]
        for cut in range(1, L):
            a = is_power_of_christoffel(wr[:cut]); b = is_power_of_christoffel(wr[cut:])
            if a and b:
                u, m, pu = a; v, n, pv = b
                farey = abs(pu[0] * pv[1] - pv[0] * pu[1]) == 1
                Du, Dv = D_of(u), D_of(v)
                clause = []
                if not farey: clause.append("not Farey-adjacent")
                if Du * Dv < 0: clause.append("opposite-sign D")
                if abs(Du * Dv) < 2 and Du * Dv > 0: clause.append("|D(u)D(v)|<2")
                found.append((''.join(map(str, wr)), ''.join(map(str, u)), m, ''.join(map(str, v)), n, Du, Dv, clause or ["IN FAMILY"]))
    print(f"{name}: word {''.join(map(str, w))}, D = {D_of(w)}: factorizations as u^m v^n = {len(found)}")
    for f in found:
        print("   ", f)
