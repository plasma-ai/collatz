"""Realized-weight wrap common-root census for maps (q x + c)/2^e (controls).

Same fixed-point reduction as fp_roots.py, but only the dyadic weights whose
products pi_t = l_t * s_t (Q-free) lie within ratio 2 of each other, the
asymptotic realized-height window, are tried.  Arc parts up to ML rows, total
up to TL rows, exponents {1,3}.  Reports every realized common root.
"""
from fractions import Fraction as F
from itertools import product
import json, math, sys

QQ, CC = int(sys.argv[4]), int(sys.argv[5])
ALPH = tuple(int(a) for a in sys.argv[6].split(','))

def arc(word):
    s, c = F(1), F(0)
    for e in word:
        s, c = s * QQ / 2**e, (QQ * c + CC) / F(2**e)
    return s, c

def is_pow2(x):
    n, d = x.numerator, x.denominator
    return n > 0 and (n & (n - 1)) == 0 and (d & (d - 1)) == 0

def words(maxlen, allow_empty):
    for L in range(0 if allow_empty else 1, maxlen + 1):
        for w in product(ALPH, repeat=L):
            yield w

def near_pow2(x):
    # exponents i with 2^i / x in [1/2, 2]
    e = x.numerator.bit_length()-x.denominator.bit_length()
    if F(2)**e>x:
        e-=1
    return [i for i in (e - 1, e, e + 1, e + 2) if F(1, 2) <= F(2)**i / x <= 2]

ML, TL = int(sys.argv[1]), int(sys.argv[2])
arcs = {w: arc(w) for w in words(ML, True)}
res = {"q": QQ, "c": CC, "alphabet": ALPH, "ML": ML, "TL": TL, "configs": 0, "weight_trials": 0, "roots": []}
for w1 in arcs:
    if not w1:
        continue
    s1, c1 = arcs[w1]
    if s1 == 1:
        continue
    phi = c1 / (1 - s1)
    for w2 in arcs:
        sF, cF = arcs[w2]
        num = QQ * (sF * phi + cF) + CC
        for w3 in arcs:
            if len(w1) + len(w2) + len(w3) > TL:
                continue
            sG, cG = arcs[w3]
            Ginv = (phi - cG) / sG
            if Ginv == 0:
                continue
            Qs = num / Ginv
            if Qs == 0:
                continue
            sig = QQ * sF * sG  # crossing slope times Q
            for kind in ("WR1", "WR2"):
                res["configs"] += 1
                if kind == "WR1":
                    s = (F(1), s1, s1 * sig / Qs)
                    # pi = (mu, s1, nu*s1*sig); mu/s1 in [1/2,2]
                    for i in near_pow2(s1):
                        mu = F(2)**i
                        res["weight_trials"] += 1
                        nu = (mu * (s[1] - s[2]) + (s[2] - s[0])) / (Qs * (s[1] - s[0]))
                        if nu <= 0 or not is_pow2(nu):
                            continue
                        pis = (mu, s1, nu * s1 * sig)
                        if max(pis) / min(pis) > 2:
                            continue
                        l = (mu, F(1), Qs * nu)
                        if l[0] == l[1] == l[2]:
                            continue
                        res["roots"].append([kind, w1, w2, w3, str(mu), str(nu), str(Qs)])
                else:
                    sy = sig / Qs
                    s = (F(1), sy, sy * s1)
                    # pi = (1, 2^i*sig, 2^j*sig*s1)
                    for i in near_pow2(1 / sig):
                        res["weight_trials"] += 1
                        t = ((s[1] - s[2]) + Qs * F(2)**i * (s[2] - s[0])) / (Qs * (s[1] - s[0]))
                        if t <= 0 or not is_pow2(t):
                            continue
                        pis = (F(1), F(2)**i * sig, t * sig * s1)
                        if max(pis) / min(pis) > 2:
                            continue
                        l = (F(1), Qs * F(2)**i, Qs * t)
                        if l[0] == l[1] == l[2]:
                            continue
                        res["roots"].append([kind, w1, w2, w3, str(F(2)**i), str(t), str(Qs)])
json.dump(res, open(sys.argv[3], "w"), default=str)
print({k: (v if not isinstance(v, list) else len(v)) for k, v in res.items()})
