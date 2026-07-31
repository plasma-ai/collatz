"""NEW WORK, part 5: divergence is EXACTLY positional -- closing the gap that
part 4 left open (whether H1 forces the positional divergence condition).

Identity:  2^N x_N = 3^{O_N} n + C_N  and  C_N = 3^{O_N} S_N  with
S_N = sum_{k<N} w_k 2^k 3^{-O_{k+1}},  so EXACTLY

        x_N = P_N * (n + S_N),      P_N := 3^{O_N} / 2^N,

with P_N and S_N functions of the parity word alone.  Since 1 <= n < infinity,

        x_N -> infinity   <==>   P_N (1 + S_N) -> infinity                (DIV*)

(the two differ by the fixed factor n:  P_N(1+S_N) <= x_N <= n P_N(1+S_N)).
So DIV* is a positional condition equivalent to divergence for EVERY positive
integer seed.  Checked here: the identity itself on real orbits, and DIV*'s
behaviour on divergent-shaped templates versus real (convergent) orbits.
"""
from __future__ import annotations

from fractions import Fraction


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def P_and_S(word: list[int]):
    """Exact P_N and S_N for every prefix; both from the word alone."""
    O = 0
    S = Fraction(0)
    out = []
    for k, wk in enumerate(word):
        if wk:
            S += Fraction(2 ** k, 3 ** (O + 1))
        O += wk
        out.append((Fraction(3 ** O, 2 ** (k + 1)), S))
    return out


print("A. the identity x_N = P_N (n + S_N), exact, on real orbits")
worst = 0
for n in [3, 7, 27, 41, 97, 703, 26623, 12345, 99999]:
    word, x = [], n
    for _ in range(120):
        word.append(x & 1)
        x = T(x)
    xs, y = [n], n
    for _ in range(120):
        y = T(y)
        xs.append(y)
    bad = 0
    for N, (P, S) in enumerate(P_and_S(word), start=1):
        if P * (n + S) != xs[N]:
            bad += 1
    worst = max(worst, bad)
    print(f"    n={n:6d}: 120 prefixes, mismatches = {bad}")
print(f"    worst mismatch count across seeds: {worst}")
assert worst == 0, "exact identity x_N = P_N (n + S_N) failed"

print()
print("B. DIV* on the divergent-shaped templates (must grow) vs real orbits")


def schedule_word(depths, gaps):
    w = []
    for d, g in zip(depths, gaps):
        w.extend([1] * d)
        w.extend([0] * g)
    return w


K = 40
tmpl = {
    "g1_escape d_i=i+2": schedule_word([i + 2 for i in range(1, K + 1)], [1] * K),
    "record_margin_fwd": schedule_word(
        [d for i in range(1, K + 1, 2) for d in (list(range(i, 0, -1)) + [1])],
        [1] * len([d for i in range(1, K + 1, 2)
                   for d in (list(range(i, 0, -1)) + [1])])),
}
for name, w in tmpl.items():
    ps = P_and_S(w)
    marks = [len(w) // 8, len(w) // 4, len(w) // 2, len(w) - 1]
    vals = []
    for N in marks:
        P, S = ps[N]
        v = P * (1 + S)
        vals.append((N + 1, v.numerator.bit_length() - v.denominator.bit_length()))
    print(f"    {name:20s} DIV* = P_N(1+S_N), log2 magnitude at "
          f"N = {[m for m, _ in vals]}: {[b for _, b in vals]}")
    bits = [b for _, b in vals]
    assert all(bits[i] < bits[i + 1] for i in range(len(bits) - 1)), \
        f"{name}: sampled log2 magnitudes must strictly increase, got {bits}"
print("    (log2 of P_N(1+S_N) strictly increasing across the four sampled")
print("     positions of each K=40 template -- a finite check, no unbounded claim)")

for n in [27, 703, 26623, 99999]:
    word, x = [], n
    while x != 1:
        word.append(x & 1)
        x = T(x)
    ps = P_and_S(word)
    mags = []
    for N in (len(word) // 4, len(word) // 2, len(word) - 1):
        P, S = ps[N]
        v = P * (1 + S)
        mags.append(v.numerator.bit_length() - v.denominator.bit_length())
    P, S = ps[-1]
    final = P * (1 + S)
    assert final < 1, "real convergent orbit's DIV* value must end below 1"
    print(f"    real orbit n={n:6d} (len {len(word)}): DIV* log2 magnitude "
          f"{mags} -> final < 1 (exact Fraction comparison; bounded: "
          f"converges)")
