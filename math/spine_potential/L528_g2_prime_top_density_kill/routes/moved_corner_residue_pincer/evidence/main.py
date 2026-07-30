#!/usr/bin/env python3
"""Exit-determining evidence for the moved-corner residue pincer route.

Exact-integer / exact-rational throughout (stdlib only). Exit 0 = green;
the first failing check exits nonzero naming itself. Expected runtime:
a few seconds.

Checks:
  C1  MASTER identity: 2^{N_j} x_{r_j} = 3^{D_j} n + c_j on the full
      anchor-block transients of seeds 27, 703, 871, 626331, with the
      per-step carry law (c <- 3c + 2^k at the odd step at elapsed time
      k) and the block deposit recursion
      c_{j+1} = 3^{d_{j+1}} c_j + 2^{N_j} (3^{d_{j+1}} - 2^{d_{j+1}})
      agreeing exactly at every block.
  C2  Anchor factorisation: x_{r_j} + 1 = (n+1) 2^{rho_j} Q_j with
      Q_j = prod over even steps (1 + 1/(x_i+1)) exact rational and
      strictly increasing in j (2^{rho_j} = 3^{D_j}/2^{N_j} exact).
  C3  PINCH: past the effective threshold (n+1) Q_j < 2^{N_j}, the least
      positive representative rep_{3^{D_j}}(c_j 2^{-N_j}) equals the
      anchor value x_{r_j} exactly. The four transients carry exactly
      147 blocks total (C1/C2 hold on all of them); exactly 140 sit past
      the threshold and every one passes the pinch -- the 7 early blocks
      sit below it, as the lemma's large-j clause states. Both counts
      are pinned.
  C4  A1 storage identity: rep_{3^{D_j}}(c_j 2^{-N_j}) * 2^{N_j}
      = 3^{D_j} n_min(j) + c_j, where n_min(j) is the least positive
      member of the prefix seed class mod 2^{N_j}, on EVERY (d,g) block
      word with 1 <= d,g <= 3 and length <= 5 (exhaustive, 66429 words,
      checked at every prefix), plus the exact Gamma increment law
      Gamma_{j+1} - Gamma_j = 2^{-rho_j} (1 - (2/3)^{d_{j+1}}) with
      Gamma_j = c_j / 3^{D_j}.
"""

import json
import sys
from fractions import Fraction
from itertools import product
from pathlib import Path

SEEDS = (27, 703, 871, 626331)
PINCH_BLOCKS_PINNED = None  # set below after derivation; see PIN note
A1_ALPHABET = (1, 2, 3)
A1_MAX_LEN = 5


def fail(name: str, detail: str):
    print(f"FAIL {name}: {detail}")
    sys.exit(1)


def v2(x: int) -> int:
    return (x & -x).bit_length() - 1


def anchor_blocks(n: int):
    """Yield per-block data of the T-transient of odd seed n down to 1.

    Block j: d_j odd steps then g_j even steps between odd anchors;
    tracks elapsed steps k, exact carry c (c <- 3c + 2^k at odd steps),
    and the even-step bank product Q as an exact Fraction.
    """
    x, k, c = n, 0, 0
    D = 0
    Q = Fraction(1)
    while x != 1:
        d = v2(x + 1)
        for _ in range(d):
            c = 3 * c + (1 << k)
            k += 1
            x = (3 * x + 1) // 2
        g = v2(x)  # x = A - 1 here, A = 3^d m; g = v2(A - 1)
        for _ in range(g):
            Q *= Fraction(x + 2, x + 1)
            k += 1
            x //= 2
        D += d
        yield d, g, D, k, c, Q, x


def rep3(c: int, N: int, threeD: int) -> int:
    """Least positive representative of c * 2^{-N} mod 3^{D}."""
    r = (c * pow(pow(2, N, threeD), -1, threeD)) % threeD
    return r if r != 0 else threeD


def run_orbit_checks():
    pinch_checked = 0
    total_blocks = 0
    for n in SEEDS:
        c_rec = 0
        N_prev = 0
        for d, _g, D, N, c, Q, x in anchor_blocks(n):
            total_blocks += 1
            threeD = 3**D
            # C1a: per-step carry vs deposit recursion.
            c_rec = (3**d) * c_rec + (1 << N_prev) * (3**d - 2**d)
            if c_rec != c:
                fail("C1-deposit", f"seed {n} D={D}: recursion {c_rec} != per-step {c}")
            # C1b: MASTER.
            if (1 << N) * x != threeD * n + c:
                fail("C1-master", f"seed {n} D={D}")
            # C2: anchor factorisation via the even-step bank product.
            if (x + 1) * (1 << N) * Q.denominator != (n + 1) * threeD * Q.numerator:
                fail("C2-factorisation", f"seed {n} D={D}")
            # C3: pinch past the effective threshold.
            if (n + 1) * Q < (1 << N):
                r = rep3(c, N, threeD)
                if r != x:
                    fail("C3-pinch", f"seed {n} D={D}: rep {r} != anchor {x}")
                pinch_checked += 1
            N_prev = N
    return total_blocks, pinch_checked


def run_a1_exhaustive():
    checked = 0
    for L in range(1, A1_MAX_LEN + 1):
        for word in product(product(A1_ALPHABET, A1_ALPHABET), repeat=L):
            c = 0
            D = N = 0
            gamma = Fraction(0)
            for d, g in word:
                # Gamma increment law, before the block is applied.
                rho_pow = Fraction(3**D, 1 << N)  # 2^{rho_j} exact
                inc = (1 / rho_pow) * (1 - Fraction(2**d, 3**d))
                c = (3**d) * c + (1 << N) * (3**d - 2**d)
                D += d
                N += d + g
                gamma_next = Fraction(c, 3**D)
                if gamma_next - gamma != inc:
                    fail("C4-gamma", f"word {word} D={D}")
                gamma = gamma_next
                # A1 at this prefix.
                threeD = 3**D
                r = rep3(c, N, threeD)
                inv3 = pow(threeD, -1, 1 << N)
                nm = (-c * inv3) % (1 << N)
                n_min = nm if nm != 0 else (1 << N)
                if r * (1 << N) != threeD * n_min + c:
                    fail("C4-a1", f"word {word} prefix D={D}: rep {r} n_min {n_min}")
                checked += 1
    return checked


def main():
    total_blocks, pinch_checked = run_orbit_checks()
    # PIN: the four transients carry exactly 147 blocks (the survey probe's
    # 147/147 count is C1/C2 on all of them); exactly 140 sit past the
    # pinch threshold and all pass. Falsifying the pinch on any threshold
    # block flips C3 before these counts are reached.
    if total_blocks != 147:
        fail("C1-count", f"total blocks {total_blocks} != 147")
    if pinch_checked != 140:
        fail("C3-count", f"threshold blocks checked {pinch_checked} != 140")
    a1_checked = run_a1_exhaustive()
    expected = sum(9**L * L for L in range(1, A1_MAX_LEN + 1))
    if a1_checked != expected:
        fail("C4-count", f"A1 prefixes checked {a1_checked} != {expected}")
    out = Path(__file__).parent / "output"
    out.mkdir(exist_ok=True)
    (out / "results.json").write_text(
        json.dumps(
            {
                "seeds": list(SEEDS),
                "total_blocks": total_blocks,
                "pinch_threshold_blocks_checked": pinch_checked,
                "a1_words_alphabet": list(A1_ALPHABET),
                "a1_max_len": A1_MAX_LEN,
                "a1_prefixes_checked": a1_checked,
            },
            indent=2,
        )
        + "\n"
    )
    print(
        f"GREEN: {total_blocks} blocks (C1/C2), pinch on {pinch_checked} "
        f"threshold blocks; A1 {a1_checked} prefixes exact."
    )


if __name__ == "__main__":
    main()
