"""Fixed-point form of wrap common roots.

Three labels across one formal drop Q.  WR1: X,y pre-drop, z post-drop.
WR2: X pre-drop, y,z post-drop.  A common root Q* of R,C (after content
removal) holds iff (i) the crossing arc at divisor Q* fixes the fixed point
phi of the same-side arc and (ii) det[1; s(Q*); l(Q*)] = 0 with the
canonical vector nonzero at Q* after polynomial content removal.
We enumerate arcs over exponents {1,3}, all dyadic weights in a range, and
classify Q*: 3-adic unit or not, signed power of two or not, realized
height window (pi ratios in [1/2,2]) or not.
"""
from fractions import Fraction as F
from itertools import product
import json, sys

def arc(word):
    # affine map x -> s x + c for the word (3x+1)/2^e per step
    s, c = F(1), F(0)
    for e in word:
        s, c = s * 3 / 2**e, (3 * c + 1) / F(2**e)
    return s, c

def v3(x):
    x = F(x)
    if x == 0:
        return 10**9
    n, d, v = x.numerator, x.denominator, 0
    while n % 3 == 0:
        n //= 3; v += 1
    while d % 3 == 0:
        d //= 3; v -= 1
    return v

def is_signed_pow2(x):
    x = abs(F(x))
    n, d = x.numerator, x.denominator
    return (n & (n - 1)) == 0 and (d & (d - 1)) == 0

def words(maxlen, allow_empty):
    for L in range(0 if allow_empty else 1, maxlen + 1):
        for w in product((1, 3), repeat=L):
            yield w

def det3(a, b, c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0])
            + a[2]*(b[0]*c[1]-b[1]*c[0]))

def crossing_root(phi, w_pre, w_post):
    # Q* such that x -> G((3F(x)+1)/Q) fixes phi
    sF, cF = arc(w_pre)
    sG, cG = arc(w_post)
    Ginv = (phi - cG) / sG
    num = 3 * (sF * phi + cF) + 1
    if Ginv == 0:
        return None
    return num / Ginv

E = range(-30, 31)
ML = int(sys.argv[1]) if len(sys.argv) > 1 else 5
out = {"maxlen": ML, "cases": 0, "roots": 0, "bad_unit_nonpow2": [],
       "pow2_roots": {}, "nonunit_roots": 0, "realized_bad": [],
       "realized_any": []}
for w1 in words(ML, False):          # same-side arc (nonempty)
    s1, c1 = arc(w1)
    phi = c1 / (1 - s1)
    for w2 in words(ML, True):      # pre-drop part of crossing arc
        for w3 in words(ML, True):  # post-drop part of crossing arc
            if len(w1) + len(w2) + len(w3) > 2 * ML:
                continue
            Qs = crossing_root(phi, w2, w3)
            sF, _ = arc(w2); sG, _ = arc(w3)
            for kind in ("WR1", "WR2"):
                out["cases"] += 1
                if Qs is None or Qs == 0:
                    continue
                if kind == "WR1":
                    # X -w1-> y -w2-> drop -w3-> z
                    s = (F(1), s1, s1 * 3 * sF * sG / Qs)
                    slopeQ_z = s1 * 3 * sF * sG  # slope times Q
                    for i in E:
                        mu = F(2)**i
                        nu = (mu * (s[1] - s[2]) + (s[2] - s[0])) / (Qs * (s[1] - s[0]))
                        if nu <= 0 or not is_signed_pow2(nu):
                            continue
                        j = nu.numerator.bit_length() - nu.denominator.bit_length()
                        l = (mu, F(1), Qs * nu)
                        # content: all three equal at Q*
                        if l[0] == l[1] == l[2]:
                            continue
                        if det3((1, 1, 1), s, l) != 0:
                            continue
                        out["roots"] += 1
                        pis = (mu, s1, nu * slopeQ_z)
                        realized = max(pis) / min(pis) <= 2
                        rec = [kind, w1, w2, w3, i, j, str(Qs), realized]
                        if v3(Qs) != 0:
                            out["nonunit_roots"] += 1
                        elif is_signed_pow2(Qs):
                            out["pow2_roots"][str(Qs)] = out["pow2_roots"].get(str(Qs), 0) + 1
                        else:
                            if len(out["bad_unit_nonpow2"]) < 200:
                                out["bad_unit_nonpow2"].append(rec)
                            if realized:
                                out["realized_bad"].append(rec)
                        if realized and len(out["realized_any"]) < 200:
                            out["realized_any"].append(rec)
                else:
                    # X -w2-> drop -w3-> y -w1-> z ; phi is fixed pt of w1
                    sy = 3 * sF * sG / Qs
                    s = (F(1), sy, sy * s1)
                    for i in E:
                        t = ((s[1] - s[2]) + Qs * F(2)**i * (s[2] - s[0])) / (Qs * (s[1] - s[0]))
                        if t <= 0 or not is_signed_pow2(t):
                            continue
                        j = t.numerator.bit_length() - t.denominator.bit_length()
                        l = (F(1), Qs * F(2)**i, Qs * F(2)**j)
                        if l[0] == l[1] == l[2]:
                            continue
                        if det3((1, 1, 1), s, l) != 0:
                            continue
                        out["roots"] += 1
                        pis = (F(1), F(2)**i * 3 * sF * sG, F(2)**j * 3 * sF * sG * s1)
                        realized = max(pis) / min(pis) <= 2
                        rec = [kind, w1, w2, w3, i, j, str(Qs), realized]
                        if v3(Qs) != 0:
                            out["nonunit_roots"] += 1
                        elif is_signed_pow2(Qs):
                            out["pow2_roots"][str(Qs)] = out["pow2_roots"].get(str(Qs), 0) + 1
                        else:
                            if len(out["bad_unit_nonpow2"]) < 200:
                                out["bad_unit_nonpow2"].append(rec)
                            if realized:
                                out["realized_bad"].append(rec)
                        if realized and len(out["realized_any"]) < 200:
                            out["realized_any"].append(rec)
out["n_bad_listed"] = len(out["bad_unit_nonpow2"])
out["n_realized_bad"] = len(out["realized_bad"])
json.dump(out, open(sys.argv[2], "w"), indent=0, default=str)
print({k: (v if not isinstance(v, list) else len(v)) for k, v in out.items()})
