"""Close the gap: could a POWER W^k of a known cycle word be a rotation of some u^m v^n?
(a) exhaustive for k <= 6 over all rotations and cuts, both blocks powers of lower
Christoffel words (trivial words admitted), reporting the excluding clause;
(b) the finiteness argument for the 17-cycle word W: no rotation of W is balanced, so a
block u^m or v^n (a factor of the balanced word u^inf or v^inf) cannot contain a full
period of W^k; hence m|u| <= 10, n|v| <= 10, |u^m v^n| <= 20 < 22, so k = 1.
"""
from math import gcd
def christoffel(p, q):
    n = p + q
    return tuple(((i + 1) * p) // n - (i * p) // n for i in range(n))
def D_of(w): return 2 ** len(w) - 3 ** sum(w)
def power_of_christoffel(s):
    L = len(s)
    for e in range(1, L + 1):
        if L % e: continue
        r = s[:L // e]
        if r * e != s: continue
        p, q = sum(r), len(r) - sum(r)
        if gcd(p, q) == 1 and christoffel(p, q) == r:
            return r, e, (p, q)
    return None
def balanced(w):
    ww = w + w
    for L in range(1, len(w)):
        c = {sum(ww[i:i + L]) for i in range(len(w))}
        if max(c) - min(c) > 1: return False
    return True
known = {"01": (0, 1), "1": (1,), "011": (0, 1, 1), "W=11110111000": (1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0), "0": (0,)}
for name, W in known.items():
    in_family = []; total = 0
    for k in range(1, 7):
        w = W * k; L = len(w)
        for r in range(L):
            wr = w[r:] + w[:r]
            for cut in range(1, L):
                a = power_of_christoffel(wr[:cut]); b = power_of_christoffel(wr[cut:])
                if a and b:
                    total += 1
                    (u, m, pu), (v, n, pv) = a, b
                    if pu == pv: continue
                    farey = abs(pu[0] * pv[1] - pv[0] * pu[1]) == 1
                    Du, Dv = D_of(u), D_of(v)
                    if farey and Du * Dv > 0 and abs(Du * Dv) >= 2:
                        in_family.append((k, ''.join(map(str, wr)), ''.join(map(str, u)), m, ''.join(map(str, v)), n))
    print(f"{name}: factorizations of W^k (k<=6) as u^m v^n with Christoffel blocks: {total}; IN FAMILY: {len(in_family)} {in_family}")
W = known["W=11110111000"]
rots = [W[r:] + W[:r] for r in range(11)]
print("rotations of the 17-cycle word that are balanced:", sum(balanced(r) for r in rots), "of 11")
# every length-11 factor of the cyclic word W^k is a rotation of W (W primitive) -- sanity
w3 = W * 3
print("length-11 factors of W^3 all rotations of W:", all(w3[i:i + 11] in rots for i in range(len(w3) - 10)))
