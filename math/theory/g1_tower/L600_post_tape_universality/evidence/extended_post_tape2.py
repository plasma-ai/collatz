"""NEW WORK, part 2: the three quantitative legs of extended post-tape universality.

LEG 1 (exact, large H).  The length-H parity word of y = f(q) = (9^q-1)/8
depends only on q mod 2^H.  Checked by modular arithmetic for H up to 64.

LEG 2 (exact, on real data).  THEOREM U pins the bank comparison:
    m' <= m   <==>   (2^{d'+g} - 3^d) * m >= 2^g - 1.
So the WORD-DETERMINED prediction sign(2^{d'+g} - 3^d) is exact whenever
m >= 2^g - 1.  Measured over the full census corpus: how often, and only
where, the prediction differs from the truth.

LEG 3 (magnitudes).  Two representatives of the same class q mod 2^20 with
y in the millions of bits: the window's bank comparisons, regime flags and
v_3 values must agree.

The LEG 2 census vector is claim-bearing and asserted exactly.  Mutation
control: `python3 extended_post_tape2.py m_hop_count_double` doubles the
reported hop count; the exact-vector assertion must reject it (nonzero
exit).
"""
from __future__ import annotations

import sys
from collections import Counter

MUTATIONS = ("none", "m_hop_count_double")
MUTATION = sys.argv[1] if len(sys.argv) > 1 else "none"
assert MUTATION in MUTATIONS, f"unknown mutation: {MUTATION}"


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def v3(n: int) -> int:
    c = 0
    while n % 3 == 0:
        n //= 3
        c += 1
    return c


def parity_word_mod(y: int, H: int) -> tuple:
    """First H parities; only y mod 2^H is used (each step stays in Z/2^H)."""
    out, x, mod = [], y % (1 << H), 1 << H
    for _ in range(H):
        out.append(x & 1)
        x = ((3 * x + 1) // 2 if x & 1 else x // 2) % mod
    return tuple(out)


print("LEG 1: parity word of f(q) depends only on q mod 2^H")
bad = 0
for H in (8, 16, 24, 32, 48, 64):
    mod = 1 << H
    for q in (3, 5, 11, 101, 1001, 65537):
        # 8 is not invertible mod 2^k: reduce 9^q - 1 mod 2^(H+3) and divide (exact,
        # since v2(9^q - 1) = 3 + v2(q) >= 3)
        y0 = ((pow(9, q, 1 << (H + 3)) - 1) % (1 << (H + 3))) // 8
        y1 = ((pow(9, q + mod, 1 << (H + 3)) - 1) % (1 << (H + 3))) // 8
        w0, w1 = parity_word_mod(y0, H), parity_word_mod(y1, H)
        # cross-check the modular y against the exact value for small q
        if q <= 11:
            assert y0 == (9 ** q - 1) // 8 % (1 << H), (H, q, y0)
        if w0 != w1:
            bad += 1
            print(f"   MISMATCH H={H} q={q}")
print(f"   H in 8..64, 6 residues each: mismatches = {bad}")
assert bad == 0, f"class invariance failed at {bad} of 36 cases"

print()
print("LEG 2: bank comparison vs the word-determined sign prediction, census corpus")
agree = Counter()
disagree_examples = []
for seed in range(1, 100000):
    x = seed
    while x % 2 == 0:
        x //= 2
    d = v2(x + 1)
    m = (x + 1) >> d
    while x != 1:
        g = v2(3 ** d * m - 1)
        xn = (3 ** d * m - 1) >> g
        dn = v2(xn + 1)
        mn = (xn + 1) >> dn
        pred_le = 2 ** (dn + g) > 3 ** d           # word-determined prediction
        true_le = mn <= m
        # the exact criterion from THEOREM U
        assert true_le == ((2 ** (dn + g) - 3 ** d) * m >= 2 ** g - 1)
        agree[(pred_le, true_le)] += 1
        if pred_le != true_le:
            # the claimed consequence GATES: every disagreement sits in the
            # small-mantissa case m < 2^g - 1 (prediction exact once m >= 2^g - 1)
            assert m < 2 ** g - 1, (seed, d, m, g, dn, mn)
            if len(disagree_examples) < 6:
                disagree_examples.append((seed, d, m, g, dn, mn))
        x, d, m = xn, dn, mn
tot = sum(agree.values())
dis = agree[(True, False)] + agree[(False, True)]
# the filed census is claim-bearing: assert the exact vector, never just print
EXPECTED = {"hops": 1781129, "disagreements": 0}
got = {"hops": tot, "disagreements": dis}
if MUTATION == "m_hop_count_double":       # the firing control
    got["hops"] *= 2
assert got == EXPECTED, f"coverage/exact-counts: expected={EXPECTED}, got={got}"
print(f"   hops = {tot}; prediction wrong at {dis} ({dis/tot:.6%})")
print(f"   breakdown (pred m'<=m, true m'<=m): {dict(agree)}")
print(f"   all disagreements have 2^(d'+g) > 3^d and m < 2^g - 1:")
for (seed, d, m, g, dn, mn) in disagree_examples:
    ok = (2 ** (dn + g) > 3 ** d) and (m < 2 ** g - 1)
    print(f"     seed={seed} d={d} m={m} g={g} d'={dn} m'={mn}  "
          f"2^(d'+g)-3^d={2**(dn+g)-3**d} 2^g-1={2**g-1}  small-m case: {ok}")
mx = max((m for (s, d, m, g, dn, mn) in disagree_examples), default=0)
print(f"   -> the prediction is EXACT once m >= 2^g - 1; disagreements are")
print(f"      confined to small mantissas (largest m among the shown: {mx})")

print()
print("LEG 3: two representatives of the same class q mod 2^20, y in the millions of bits")
H = 20
mod = 1 << H
q_base = 1001
rows_by_t = []
for t in (0, 1):
    q = q_base + t * mod
    if q % 2 == 0:
        q += 1
    y = (9 ** q - 1) // 8
    xs = [y]
    for _ in range(H + 8):
        xs.append(T(xs[-1]))
    w = tuple(x & 1 for x in xs[:H])
    rows = []
    r = 0
    while r < H:
        if w[r] == 1 and (r == 0 or w[r - 1] == 0):
            d = 0
            while r + d < H and w[r + d] == 1:
                d += 1
            g = 0
            while r + d + g < H and w[r + d + g] == 0:
                g += 1
            if r + d + g < H and w[r + d + g] == 1:
                dn_w = 0
                while r + d + g + dn_w < H and w[r + d + g + dn_w] == 1:
                    dn_w += 1
                if r + d + g + dn_w < H:
                    m = (xs[r] + 1) >> d
                    xn = xs[r + d + g]
                    dn = v2(xn + 1)
                    mn = (xn + 1) >> dn
                    rows.append((r, d, g, dn, mn <= m, v3(m), (g == 1 and mn <= m)))
                else:
                    break
            else:
                break
        r += 1
    print(f"   t={t} q={q} y has {y.bit_length()} bits; word={''.join(map(str,w))}")
    print(f"        window hops (r,d,g,d',bank m'<=m,v3(m),regime): {rows}")
    rows_by_t.append(rows)
    print(f"        post-tape: n = 2^(2q)-1 has bitlength {2*q}, window starts at "
          f"{2*q+3} > {2*q}  =>  access payment 0")
print(f"   identical across the two representatives: {rows_by_t[0] == rows_by_t[1]}")
assert rows_by_t[0] == rows_by_t[1], "identical-window leg failed: class representatives disagree"
assert rows_by_t[0], "identical-window leg vacuous: no window hops parsed"
