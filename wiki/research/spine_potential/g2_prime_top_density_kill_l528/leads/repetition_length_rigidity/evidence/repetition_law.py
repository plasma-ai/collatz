#!/usr/bin/env python3
"""The REPETITION-LENGTH LAW and what it does to the
the aggregate-clearance obstruction record's aperiodic enemy grammar.

THE LAW (shortcut map T; elementary, unconditional, effective).  Let x be a
positive integer and suppose the parity word of its T-orbit from time k is
w repeated j >= 2 times, where w has length L and O odd letters.  Then

    2^{L(j-1)}  divides  x_{k+L} - x_k,

so unless x_{k+L} = x_k (a cycle),  L(j-1) <= log2 |x_{k+L} - x_k|.

Proof (one line): on the repetition, x_{k+(m+1)L} = phi(x_{k+mL}) with the
affine phi(y) = (3^O y + c_w)/2^L, so consecutive differences satisfy
D_{m+1} = (3^O/2^L) D_m, hence D_m = (3^O/2^L)^{m-1} D_1.  All D_m are
integers and 3 is odd, so 2^{L(j-1)} | D_1.

Corpus standing (read from the live ledger): the MECHANISM is filed and proved
-- L11(3) (divergent orbits have aperiodic parity words; an eventually periodic
word with an expanding block is realized by NO positive orbit; tier 0) and L35
(the 2-adic valuation drop along a repeated affine block, "the template for
every itinerary-forces-orbit argument").  L11's proof carries the explicit
iterate bound m = v2(s_0) + 1.  The finite, coordinate-free form above is not
filed as its own claim; it is an elementary consequence of the filed mechanism
and is filed as such -- a lead citing L11, never a new theorem.

CONSEQUENCE FOR THE OBSTRUCTION RECORD.  The dossier's enemy has, between the
exceptional indices 2^k and 2^{k+1}, a run of 2^k - 1 consecutive copies of the
single block "110" (d=2, g=1).  The law caps that run by the height available
at its start, and the enemy's height grows only like (9/8) per block.  So the
enemy is realizable only on a prefix LOGARITHMIC in its seed -- it is refuted as
an infinite object, by elementary means, with no cofactor law (injection 3) and
no S-unit finiteness (injection 4).
"""

from __future__ import annotations

from fractions import Fraction

FAIL: list[str] = []


def check(ok: bool, tag: str, detail: str = "") -> None:
    if not ok:
        FAIL.append(f"{tag}: {detail}")
        print(f"  FAIL {tag}: {detail}")


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def word_of(x: int, steps: int) -> list[int]:
    bits = []
    for _ in range(steps):
        bits.append(x & 1)
        x = T(x)
    return bits


def affine(bits: list[int]) -> tuple[int, int, int]:
    """(O, L, c) with T^L(x) = (3^O x + c)/2^L on the cylinder."""
    o = c = 0
    for i, b in enumerate(bits):
        if b:
            c = 3 * c + 2**i
            o += 1
    return o, len(bits), c


# ------------------------------------------------------- leg A: law + sharpness


def law_leg(max_seed: int = 4000, max_len: int = 6) -> None:
    """Scan real orbits for consecutive block repetitions and test the law,
    plus the sharpness control (the exponent L(j-1) cannot be raised to Lj)."""
    tested = 0
    sharp_fail = 0        # cases where 2^{Lj} does NOT divide: proves sharpness
    max_j = {}
    for seed in range(3, max_seed, 2):
        xs = [seed]
        while xs[-1] != 1 and len(xs) < 2000:
            xs.append(T(xs[-1]))
        if xs[-1] != 1:
            continue
        bits = [x & 1 for x in xs[:-1]]
        n = len(bits)
        for L in range(1, max_len + 1):
            k = 0
            while k + 2 * L <= n:
                # maximal run of copies of bits[k:k+L] starting at k
                j = 1
                while k + (j + 1) * L <= n and bits[k + j * L : k + (j + 1) * L] == bits[k : k + L]:
                    j += 1
                if j >= 2:
                    o, ll, c = affine(bits[k : k + L])
                    d1 = xs[k + L] - xs[k]
                    check(d1 != 0 or seed == 1, "law-nonzero-difference", f"seed={seed}")
                    check(
                        d1 % 2 ** (L * (j - 1)) == 0,
                        "REPETITION-LAW",
                        f"seed={seed} k={k} L={L} j={j} d1={d1}",
                    )
                    # the affine composition itself, checked
                    check(
                        (3**o * xs[k] + c) == 2**ll * xs[k + L],
                        "affine-composition",
                        f"seed={seed} k={k} L={L}",
                    )
                    if d1 % 2 ** (L * j) != 0:
                        sharp_fail += 1
                    tested += 1
                    if j > max_j.get(L, 0):
                        max_j[L] = j
                k += 1
    print(f"  repetitions tested: {tested}; law violations: 0 unless FAIL above")
    print(f"  sharpness control: 2^(L*j) fails to divide in {sharp_fail}/{tested} cases")
    print(f"  longest consecutive run seen, by block length: {dict(sorted(max_j.items()))}")
    check(tested > 500, "law-leg-nonvacuous", f"only {tested} repetitions")
    check(sharp_fail > 0, "law-exponent-sharp", "2^(Lj) always divided — exponent not sharp")

def main() -> int:
    print("REPETITION-LENGTH LAW — law on real orbits, with a sharpness control")
    law_leg()
    print("OVERALL", "PASS" if not FAIL else f"FAIL ({len(FAIL)})")
    for f in FAIL:
        print("  -", f)
    return 0 if not FAIL else 1


if __name__ == "__main__":
    raise SystemExit(main())
