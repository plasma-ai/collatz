"""Reviewer's independent checks for L29 (structurally distinct routes).

Exact integer arithmetic; no imports from the author's evidence and no
use of the tools package (own primitives throughout). Exit 0 iff all
checks pass.
"""
from fractions import Fraction
import sys

fails = []


def check(name, ok):
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    if not ok:
        fails.append(name)


def val2(n):
    """2-adic valuation via string stripping (different primitive from bit tricks)."""
    assert n != 0
    b = bin(abs(n))
    return len(b) - len(b.rstrip('0'))


def C(x):
    """Residue-branch formula on any integer (the Z_2 formula restricted to Z)."""
    return 3 * x + 1 if x % 2 else x // 2


def minus_third_trunc(j):
    """-1/3 mod 2^j via the geometric series -1/3 = sum_k 4^k (no inverse)."""
    return sum(4 ** k for k in range(0, (j + 1) // 2)) % (1 << j)


# 1. Congruence bridge via the geometric-series truncation, exhaustive j <= 20.
ok = True
for j in range(1, 21):
    s = minus_third_trunc(j)
    ok = ok and (3 * s + 1) % (1 << j) == 0 and s % 2 == 1
    for u in range(1, 1 << j, 2):
        ok = ok and ((val2(3 * u + 1) >= j) == (u == s))
    if not ok:
        break
check('bridge via sum 4^k truncation: v_2(3u+1) >= j <=> u == -1/3 mod 2^j, j <= 20', ok)

# 2. Sup identity: max_k v_2(n_k) == max(v_2(n_0), max over odd u of v_2(3u+1)).
def orbit_to_one(n0, cap=100000):
    seq = [n0]
    while seq[-1] != 1 and len(seq) < cap:
        seq.append(C(seq[-1]))
    return seq

ok = True
seeds = list(range(1, 3001)) + [27, 703, 2 ** 40 + 1, 3 ** 30 + 2, 2 ** 100 + 27, 2 ** 200 + 3]
for n0 in seeds:
    # the orbit is infinite: carry it through the trivial cycle so the 4 after the
    # final odd term 1 is present (a truncation at 1 would drop v_2(3*1+1) = 2)
    seq = orbit_to_one(n0) + [4, 2]
    lhs = max(val2(m) for m in seq)
    odd_terms = [u for u in seq if u % 2]
    rhs = max([val2(n0)] + [val2(3 * u + 1) for u in odd_terms])
    ok = ok and lhs == rhs
check(f'sup identity max_k v_2(n_k) = max(v_2(n_0), max_u v_2(3u+1)) on {len(seeds)} orbits', ok)

# 3. Continuity modulus of C on Z_2, exhaustive: x == y mod 2^k  =>  C(x) == C(y) mod 2^(k-1),
#    with sharpness (an even pair congruent mod 2^k whose images differ mod 2^k).
ok = True
sharp = True
for k in range(1, 13):
    mod = 1 << k
    for x in range(0, 2 * mod):
        y = x + mod  # same residue mod 2^k
        ok = ok and (C(x) - C(y)) % (mod >> 1) == 0
    sharp = sharp and any((C(x) - C(x + mod)) % mod != 0 for x in range(0, 2 * mod, 2))
check('C continuity modulus: x == y (mod 2^k) => C(x) == C(y) (mod 2^(k-1)), k <= 12', ok)
check('sharpness: the even branch loses exactly one level at every k <= 12', sharp)
odd_iso = all((C(x) - C(x + (1 << k))) % (1 << k) == 0
              for k in range(1, 13) for x in range(1, 2 << k, 2))
check('odd branch keeps the level: x == y mod 2^k, both odd => C(x) == C(y) mod 2^k', odd_iso)

# 4. Eventually periodic orbits (positive and negative seeds): Lambda = cycle, C(Lambda) = Lambda,
#    and every (iv) predicate false: 0 not in Lambda, sup v_2 finite, no odd term within 2^-(M+1) of -1/3.
ok_lambda = True
ok_iv = True
count = 0
for n0 in list(range(1, 301)) + list(range(-1, -61, -1)):
    seen = {}
    seq = []
    x = n0
    while x not in seen and len(seq) < 100000:
        seen[x] = len(seq)
        seq.append(x)
        x = C(x)
    if x not in seen:
        continue  # no repetition within cap (not expected for these seeds)
    cycle = set(seq[seen[x]:])
    # omega-limit set of an eventually periodic sequence is its cycle; full invariance:
    ok_lambda = ok_lambda and {C(z) for z in cycle} == cycle
    count += 1
    if n0 > 0:
        M = max(val2(m) for m in seq)
        ok_iv = ok_iv and 0 not in cycle
        for u in (t for t in seq if t % 2):
            ok_iv = ok_iv and val2(3 * u + 1) <= M
            # u is within 2^-j of -1/3 iff v_2(3u+1) >= j; so never within 2^-(M+1)
            ok_iv = ok_iv and (u - minus_third_trunc(M + 1)) % (1 << (M + 1)) != 0
check(f'eventually periodic: Lambda = cycle is fully invariant, C(Lambda) = Lambda ({count} seeds)', ok_lambda)
check('eventually periodic positive orbits: all four (iv) predicates false together', ok_iv)

# 5. CRT-engineered exact valuation: u = s_j + 2^j * t with u != s_{j+1} mod 2^(j+1) gives v_2(3u+1) = j exactly.
ok = True
for j in range(1, 201):
    s_j = minus_third_trunc(j)
    s_j1 = minus_third_trunc(j + 1)
    u = s_j if s_j != s_j1 else s_j + (1 << j)
    ok = ok and u > 0 and u % 2 == 1 and val2(C(u)) == j and (u - s_j) % (1 << j) == 0
check('CRT-engineered odd u with v_2(C(u)) = v_2(3u+1) exactly j, j <= 200', ok)

# 6. The funnel point exactly as a rational: -1/3 is odd in Z_2 and C(-1/3) = 0, C(0) = 0.
x = Fraction(-1, 3)
parity = (x.numerator * pow(x.denominator, -1, 2)) % 2
check('-1/3 is a 2-adic unit with odd parity, 3(-1/3)+1 = 0 exactly, and 0 is C-fixed',
      x.denominator % 2 == 1 and parity == 1 and 3 * x + 1 == 0 and C(0) == 0)
# -1/3 is the ONLY solution of 3x+1=0 in Z_2 (3 a unit): its truncations are coherent and unique mod 2^j
uniq = all(sum(1 for r in range(1 << j) if (3 * r + 1) % (1 << j) == 0) == 1 for j in range(1, 16))
check('3x+1 == 0 mod 2^j has exactly one residue for every j <= 15 (uniqueness of -1/3)', uniq)

# 7. No positive fixed point of C; no positive integer equals -1/3 (v_2(3u+1) finite for all u <= 2^20).
check('no fixed point of C in Z+ up to 10^6', all(C(n) != n for n in range(1, 10 ** 6 + 1)))

print('ALL INDEPENDENT CHECKS PASS' if not fails else f'FAILURES: {fails}')
sys.exit(1 if fails else 0)
