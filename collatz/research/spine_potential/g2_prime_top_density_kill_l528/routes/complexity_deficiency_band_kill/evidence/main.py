#!/usr/bin/env python3
"""Exit-determining evidence for the complexity-deficiency band kill route.

Exact-integer throughout (stdlib only). Exit 0 = green; the first failing
check exits nonzero naming itself. Expected runtime: under a minute.

Checks:
  C1  The c = 2 greedy band's regime-entry crossing certificates, exact:
      9^73 < 8^73 * 75^2 and 9^74 > 8^74 * 76^2 (the greedy prefix holds
      d = 2 through j = 73 and first drops at j = 74).
  C2  Band membership: the constructed word keeps the exact two-sided
      band 3^D <= 2^{N+1} (j+2)^2 and 2 * 3^D >= 2^N (j+2)^2
      (|rho_j - 2 log2 (j+2)| <= 1) at every block j >= 74.
  C3  Factor-complexity saturation: on the band parity word at
      24000 blocks, p(n) for n in {8, 16, 24, 32} computed at horizons
      L/4, L/2, L are identical (saturation) and equal the pinned values
      9, 26, 56, 91.
  C4  The escape-demand comparison: p(32) < 2^{32/2} = 65536 exactly
      (measured margin worse than 700x).
  C5  The complement split: the four-rotation cell family of (1,2,2,2)
      at g = 1 contains a de Bruijn member realizing ALL 4^6 = 4096
      aligned six-cell factors (exact count on the wrapped word), with
      parity factor complexity at n = 36 equal to the pinned value far
      above the band's; the single periodic member (1,2,2,2)^inf has
      p(n) pinned at its period 11 for n >= 11 -- bounded complexity.
"""

import json
import sys
from pathlib import Path

BAND_BLOCKS = 24000
PINNED_BAND = {8: 9, 16: 26, 24: 56, 32: 91}
PINNED_RICH_P36 = 991
PERIODIC_PERIOD = 11


def fail(name: str, detail: str):
    print(f"FAIL {name}: {detail}")
    sys.exit(1)


def de_bruijn(k: int, n: int) -> list[int]:
    """A cyclic de Bruijn word B(k, n) over alphabet range(k)."""
    a = [0] * (k * n + 1)
    seq: list[int] = []

    def db(t: int, p: int):
        if t > n:
            if n % p == 0:
                seq.extend(a[1 : p + 1])
        else:
            a[t] = a[t - p]
            db(t + 1, p)
            for j in range(a[t - p] + 1, k):
                a[t] = j
                db(t + 1, t)

    db(1, 1)
    return seq


def band_depth_word(blocks: int) -> list[int]:
    """The c = 2 greedy band depth word (g = 1 every block)."""
    D = E = 0
    out = []
    for j in range(blocks):
        if j < 74:
            d = 2
        else:
            d = 2 if 3**D < (1 << (D + E)) * (j + 2) ** 2 else 1
        out.append(d)
        D += d
        E += 1
    return out


def parity(ds: list[int]) -> bytes:
    return bytes(bit for d in ds for bit in ([1] * d + [0]))


def pcount(word: bytes, n: int) -> int:
    return len({word[i : i + n] for i in range(len(word) - n + 1)})


def main():
    # C1: exact crossing certificates.
    if not 9**73 < 8**73 * 75**2:
        fail("C1-cross73", "9^73 >= 8^73 * 75^2")
    if not 9**74 > 8**74 * 76**2:
        fail("C1-cross74", "9^74 <= 8^74 * 76^2")

    # C2: exact band membership past the regime entry.
    ds = band_depth_word(BAND_BLOCKS)
    D = E = 0
    for j, d in enumerate(ds):
        D += d
        E += 1
        if j >= 74:
            if not 3**D <= (1 << (D + E + 1)) * (j + 2) ** 2:
                fail("C2-upper", f"j={j}")
            if not 2 * 3**D >= (1 << (D + E)) * (j + 2) ** 2:
                fail("C2-lower", f"j={j}")

    # C3: complexity saturation at three horizons, pinned values.
    w = parity(ds)
    L = len(w)
    measured = {}
    for n, pinned in PINNED_BAND.items():
        counts = [pcount(w[:h], n) for h in (L // 4, L // 2, L)]
        if len(set(counts)) != 1:
            fail("C3-saturation", f"n={n}: counts {counts} differ across horizons")
        if counts[-1] != pinned:
            fail("C3-pin", f"n={n}: p={counts[-1]} != pinned {pinned}")
        measured[n] = counts[-1]

    # C4: escape-demand comparison at N = 32.
    if not measured[32] * 700 < 1 << 16:
        fail("C4-demand", f"p(32)={measured[32]} not far below 2^16")

    # C5: the complement split.
    cells = ((1, 2, 2, 2), (2, 1, 2, 2), (2, 2, 1, 2), (2, 2, 2, 1))
    choices = de_bruijn(4, 6)
    if len(choices) != 4096:
        fail("C5-db", f"de Bruijn length {len(choices)} != 4096")
    wrapped = choices + choices[:5]
    aligned = {tuple(wrapped[i : i + 6]) for i in range(4096)}
    if len(aligned) != 4096:
        fail("C5-aligned", f"aligned six-cell factors {len(aligned)} != 4096")
    rich_d = [d for a in choices for d in cells[a]]
    rich_w = parity(rich_d)
    p36 = pcount(rich_w, 36)
    if p36 != PINNED_RICH_P36:
        fail("C5-rich", f"rich member p(36)={p36} != pinned {PINNED_RICH_P36}")
    if not p36 > 8 * measured[32]:
        fail("C5-separation", f"rich p(36)={p36} not >> band p(32)={measured[32]}")
    per_w = parity(list(cells[0]) * 800)
    for n in (11, 24, 36):
        if pcount(per_w, n) != PERIODIC_PERIOD:
            fail("C5-periodic", f"periodic member p({n}) != {PERIODIC_PERIOD}")

    out = Path(__file__).parent / "output"
    out.mkdir(exist_ok=True)
    (out / "results.json").write_text(
        json.dumps(
            {
                "band_blocks": BAND_BLOCKS,
                "band_parity_length": L,
                "band_p": measured,
                "escape_demand_at_32": 1 << 16,
                "rich_p36": p36,
                "aligned_six_cell_factors": 4096,
                "periodic_p": PERIODIC_PERIOD,
            },
            indent=2,
        )
        + "\n"
    )
    print(
        f"GREEN: band p{sorted(measured.items())} saturated at {L} letters; "
        f"rich p(36)={p36}; periodic p={PERIODIC_PERIOD}."
    )


if __name__ == "__main__":
    main()
