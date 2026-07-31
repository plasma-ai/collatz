"""NEW WORK, part 4: the tape-infinitude form of the target.

Lemma B makes H1 positional; and for a positive seed n >= 1,
x_N = 3^{O_N}(n + S_N)/2^N with S_N = sum_{k<N} w_k 2^k 3^{-O_{k+1}} positional,
so 3^{O_N}/2^N -> infinity is a POSITIONAL sufficient condition for divergence.
Hence the whole hypothesis of L527's horn lives on the parity word, and the only
non-positional input left in the problem is INTEGRALITY of the 2-adic seed

    nu(w) = lim_N (-C_N 3^{-O_N})  in Z_2,     nu(w) in Z_{>=0}  <=>  finitely
                                               many nonzero binary digits.

This script tabulates, for the two structural templates that matter and AT THE
CHECKED PREFIX LENGTHS ONLY, R_N's bitlength tracking N, its 1-bit count
tracking N/2, and the DIV exponent margin 3^{O_N} vs 2^N growing.  A finite
table proves nothing about the infinite expansion: whether nu(w) ever
terminates on the DIV* and H1 class is exactly TIF*, the open target — no
infinite behavior is claimed by this check.  Everything is exact (the ratio
column is integer-rounded, never float); the lift is independent of any
census driver.
"""
from __future__ import annotations

from fractions import Fraction


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def lift(word: list[int]) -> tuple[int, list[int]]:
    """R_N and the eta bits, by exact affine parity-cylinder lifting.

    Invariant: after k letters, `seed` is the unique residue mod 2^k realizing
    the prefix.  Adding 2^k is the only freedom, and it toggles the next parity
    because the endpoint moves by the odd number 3^{O_k}.
    """
    seed, endpoint, pow3, etas = 0, 0, 1, []
    for k, want in enumerate(word):
        bit = int((endpoint & 1) != want)
        if bit:
            seed += 1 << k
            endpoint += pow3
        assert (endpoint & 1) == want, (k, want)
        etas.append(bit)
        endpoint = T(endpoint)
        if want:
            pow3 *= 3
    return seed, etas


def schedule_word(depths: list[int], gaps: list[int]) -> list[int]:
    w: list[int] = []
    for d, g in zip(depths, gaps):
        w.extend([1] * d)
        w.extend([0] * g)
    return w


L3 = Fraction(0)  # placeholder; exact comparisons below use integer powers


def ratio_display(ones: int, n: int) -> str:
    """Exact 3-decimal display of ones/n (integer rounding, no float)."""
    thousandths = (1000 * ones + n // 2) // n
    assert 0 <= thousandths < 1000
    return f"0.{thousandths:03d}"


def div_exponent(O: int, N: int) -> str:
    """Sign and rough size of O*log2(3) - N, via exact integer comparison
    3^O vs 2^N."""
    a, b = 3 ** O, 1 << N
    if a == b:
        return "0"
    return f"{'+' if a > b else '-'}{abs(a.bit_length() - b.bit_length())}"


TEMPLATES = {
    # the g = 1 escape template of the door: d_i = i + 2, every gap 1
    "g1_escape (d_i = i+2, g=1)":
        lambda K: ([i + 2 for i in range(1, K + 1)], [1] * K),
    # the forward record-margin schedule: deep block i (depths i..1) alternating
    # with a single depth-1 point, every gap 1  (the H1-HOLDING half)
    "record_margin_forward":
        lambda K: ([d for i in range(1, K + 1, 2)
                    for d in (list(range(i, 0, -1)) + [1])][:3 * K],
                   [1] * len(([d for i in range(1, K + 1, 2)
                               for d in (list(range(i, 0, -1)) + [1])][:3 * K]))),
}

for name, build in TEMPLATES.items():
    print(f"\n{name}")
    print(f"  {'K':>4} {'N':>6} {'O_N':>6} {'3^O vs 2^N':>11} "
          f"{'bitlen R_N':>11} {'ones(R_N)':>10} {'ones/N':>7}")
    for K in (8, 16, 32, 48, 64):
        depths, gaps = build(K)
        w = schedule_word(depths, gaps)
        N, O = len(w), sum(w)
        R, etas = lift(w)
        # the lift really does realize the word
        x, chk = R, []
        for _ in range(N):
            chk.append(x & 1)
            x = T(x)
        assert chk == w, name
        assert sum(etas) == bin(R).count("1")
        print(f"  {K:>4} {N:>6} {O:>6} {div_exponent(O, N):>11} "
              f"{R.bit_length():>11} {bin(R).count('1'):>10} "
              f"{ratio_display(bin(R).count('1'), N):>7}")

print("\nReading (finite): at every tabulated K, bitlength(R_N) tracks N and")
print("ones(R_N) tracks N/2 in both templates.  A finite table cannot prove")
print("that the 2-adic seed nu(w)'s expansion never terminates -- that")
print("assertion, on the DIV* and H1 word class, is exactly TIF*, the open")
print("target this row poses, not a finding of this check.")
