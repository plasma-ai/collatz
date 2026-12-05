"""Exact checks of the Fourier attack's shadow identities.
 (S3) for an integer T-periodic point x0 (any sign) with word w0 in W(A0,K0), u in W(L,k), r1 >= 0, r2 >= 1,
      w = w0^r1 u w0^r2, D = |2^A - 3^K|, q = 3^(r2 K0):
         (S(w) q^-1 mod D)/D  ==  2^(r1 A0) (S(u) - x0 Delta_u)/D   (mod 1),  Delta_u = 2^L - 3^k.
 (SH) for ANY word w0 with Delta0 != 0, x0 = S(w0)/Delta0 (real), u of length L, w = u w0^r:
         xi(w) - x0 = rho^r (1 - lam_u)(xi(u) - x0)/(1 - rho^R),  rho = 3^K0/2^A0, lam_u = 3^k/2^L, rho^R = 3^K/2^A... (R A0 = A - L? see code)
 (MIRROR) Delta < 0 pinning: y = 1 (3x-1 fixed point, T-point x0 = -1, word '1'): for deep twin u (3^k >= 2*2^L) whose
      T'-point xi'(u) = S(u)/|Delta_u| <= 2k/3, |q theta| <= (2/3)^r1 |xi'(u) - 1| with q = 3^r2 (q theta taken in (-q/2, q/2]).
"""
import sys, os, random
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jlib import carry, Dw, rot

rng = random.Random(11)

def T(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2

def cycle_word(x0):
    w = []
    x = x0
    while True:
        w.append(x % 2)
        x = T(x)
        if x == x0:
            return w

cycles = [(x0, cycle_word(x0)) for x0 in (1, 2, -1, -5, -7, -10, -17, -25, -34)]
for (x0, w0) in cycles:
    assert carry(w0) == x0 * Dw(w0)
bad = 0
n = 0
for _ in range(3000):
    x0, w0 = rng.choice(cycles)
    L = rng.randint(1, 20)
    k = rng.randint(0, L)
    pos = set(rng.sample(range(L), k))
    u = [1 if i in pos else 0 for i in range(L)]
    r1 = rng.randint(0, 3)
    r2 = rng.randint(1, 3)
    w = w0 * r1 + u + w0 * r2
    A, K = len(w), sum(w)
    D = abs((1 << A) - 3 ** K)
    if D == 0:
        continue
    q = 3 ** (r2 * sum(w0))
    lhs = Fraction((carry(w) * pow(q, -1, D)) % D, D)
    rhs = Fraction(2 ** (r1 * len(w0)) * (carry(u) - x0 * Dw(u)), D)
    n += 1
    if (lhs - rhs).denominator != 1:
        bad += 1
print(f"(S3) {n} random cases (cycles 1,2,-1,-5,-17 families), failures {bad}")

bad = n = 0
for _ in range(2000):
    A0 = rng.randint(1, 8)
    K0 = rng.randint(0, A0)
    pos = set(rng.sample(range(A0), K0))
    w0 = [1 if i in pos else 0 for i in range(A0)]
    D0 = Dw(w0)
    if D0 == 0:
        continue
    x0 = Fraction(carry(w0), D0)
    L = rng.randint(1, 12)
    k = rng.randint(0, L)
    pos = set(rng.sample(range(L), k))
    u = [1 if i in pos else 0 for i in range(L)]
    r = rng.randint(1, 4)
    w = u + w0 * r
    Dwv, Du = Dw(w), Dw(u)
    if Dwv == 0 or Du == 0:
        continue
    xi_w = Fraction(carry(w), Dwv)
    xi_u = Fraction(carry(u), Du)
    rho = Fraction(3 ** K0, 2 ** A0)
    lam_u = Fraction(3 ** k, 2 ** L)
    lam_w = Fraction(3 ** sum(w), 2 ** len(w))
    n += 1
    if xi_w - x0 != rho ** r * (1 - lam_u) * (xi_u - x0) / (1 - lam_w):
        bad += 1
print(f"(SH) {n} random cases with arbitrary w0 (x0 real), failures {bad}")

# mirror pinning
ok = tot = 0
for _ in range(400):
    L = rng.randint(8, 30)
    # deep twin cell: 3^k >= 2 * 2^L
    kmin = next(k for k in range(L + 1) if 3 ** k >= 2 * (1 << L)) if 3 ** L >= 2 * (1 << L) else None
    if kmin is None:
        continue
    k = rng.randint(kmin, min(L, kmin + 2))
    pos = set(rng.sample(range(L), k))
    u = [1 if i in pos else 0 for i in range(L)]
    Du = abs(Dw(u))
    # rotate to the rotation with the smallest T'-point
    best = min(range(L), key=lambda t: carry(rot(u, t)))
    u = rot(u, best)
    xi = Fraction(carry(u), Du)
    assert xi <= Fraction(2 * k, 3), "twin cycle lemma"
    r2 = rng.randint(1, 4)
    for r1 in range(0, 12):
        w = [1] * r1 + u + [1] * r2
        A, K = len(w), sum(w)
        D = (3 ** K) - (1 << A)
        assert D > 0
        q = 3 ** r2
        th = Fraction((carry(w) * pow(q, -1, D)) % D, D)
        qt = q * th
        qt = qt - q * round(qt / q)  # representative in (-q/2, q/2]
        tot += 1
        assert abs(qt) <= Fraction(2, 3) ** r1 * abs(xi - 1), (L, k, r1, r2)
        ok += 1
print(f"(MIRROR) pinning bound |q theta| <= (2/3)^r1 |xi'(u)-1| holds in {ok}/{tot} exact cases; "
      f"twin cycle lemma (some rotation has xi' <= 2k/3) held on every sampled deep twin word")
