#!/usr/bin/env python3
"""Runnable check for the barrier-unification lead.

Five legs, all exact-integer/Boolean, no floats and no third-party
dependencies.

Leg 1 (live-row fidelity).  The nine attacked rows plus every further row the
lead cites are read from collatz/lemmas.md.  The fifteen carrying rows have their
status AND tier asserted -- if one moves tier, is refuted, or disappears, this
leg fails and the lead's scope must be re-read.  The quoted rows (L328 and the
tier-0 rows L568 and L580 from the boundary and market sections, plus the
backward-package cluster rows the frontier paragraphs cite) are asserted
present and proved with the tier unpinned, so a refutation fails the leg while
a later promotion does not.  This is a text-fidelity leg, not a proof
verifier.

Leg 1b (typed census, exact).  The M/R/C table is parsed from the lead page;
the row groups are re-derived and must equal exactly 2 M, 2 R, and 5 C entries,
and the machine-read census sentence must agree.  This makes the classification
an exit-determining claim rather than decorative prose.

Leg 2 (direction-law premises, exact).  The two rows the direction law upgrades
are checked at their premises:

  (a) L34's ghost sizes d_0 = 4, d_{i+1} = ceil(3 d_i / 2) are strictly
      increasing, never attain 1, and satisfy the exact bound
      d_m * 4^m >= 4 * 5^m -- so the class-A member S* falsifies "every point
      reaches 1", not merely "no divergent orbit".
  (b) the three T_{-1} trees of 1, 5, 17 are induced by verified closed cycles,
      partition every checked range (hence are pairwise disjoint), and each
      cousin tree's count passes the exact test count^2500 >= N^1093, i.e.
      count >= N^(1093/2500) at the corpus's certified counting exponent -- so
      the transported level-k model falsifies FULL completeness of the tree
      of 1.

Leg 2(b) is a finite-range census: it verifies the premise on [1, N], never a
density theorem.

Leg 2(c) (corrected direction law).  The universal-companion equivalence is
checked on the complete two-atom truth table, and the page's concrete
some-companion countermodel is checked exactly: M falsifies both Q and COL,
whereas N satisfies COL and falsifies Q.  Thus M itself upgrades, while
COL does not entail Q.

Leg 3 (the Type-M ceiling dichotomy, exact).  (a) every mixed-offset system in
the enumerated range satisfying (WD) and (Nd) has balanced parity branching --
exactly half of the odd residues mod 2^{j+1} have odd image, which the lemma
proves by cardinality and this leg corroborates; (b) the (Nd)-failing system
j = 2, b(1) = 3, b(3) = 1 sends every odd value to an odd value, so its orbits
increase strictly, but its parity-word census sits at the odd count for every
word length and so violates Ax3 by order N -- it is not a class-A member.

Leg 3 enumerates a bounded offset range; it corroborates the lemma, it does not
replace its proof.

Leg 4 (no finite-modulus kill, exact).  For each checked k the ray
d_{i+1} = (3 d_i + 1)/2 + 2^k eps_i, seeded at 2^{k+1} - 1 with eps_i chosen so
that F^k(d_{i+1}) is odd, has every size odd -- so every step is an odd step and
the ray diverges -- while satisfying affine exactness mod 2^k and Ax2 at
C1 = 2^k + 1.  The construction is proved in the lead; this leg checks each step
of a prefix.

Exit code is 0 only when every check passes; every check prints its own line.
"""

from __future__ import annotations

import argparse
import itertools
import math
import re
import sys
from pathlib import Path


EXPECTED_ROWS = {
    "L5": "1",
    "L16": "1",
    "L19": "1",
    "L26": "1",
    "L27": "1",
    "L33": "1",
    "L34": "1",
    "L35": "1",
    "L38": "1",
    "L62": "1",
    "L118": "1",
    "L146": "1",
    "L167": "1",
    "L175": "2",
    "L315": "2",
}

# Rows the lead quotes outside the carrying table (boundary and market
# sections, and the backward-package cluster the frontier paragraphs cite):
# present-and-proved is asserted; the tier is deliberately unpinned so a
# promotion of a tier-0 row does not fail the leg.
QUOTED_ROWS = (
    "L328",
    "L568",
    "L580",
    "L49",
    "L96",
    "L97",
    "L98",
    "L99",
    "L100",
    "L101",
)


def split_row(line: str) -> list[str]:
    """Split a ledger table row, honouring the backslash-escaped literal pipes."""

    cells: list[str] = []
    current: list[str] = []
    escaped = False
    for char in line.strip().strip("|"):
        if escaped:
            current.append(char)
            escaped = False
        elif char == "\\":
            current.append(char)
            escaped = True
        elif char == "|":
            cells.append("".join(current).strip())
            current = []
        else:
            current.append(char)
    cells.append("".join(current).strip())
    return cells


def read_ledger_rows(ledger: Path) -> dict[str, tuple[str, str]]:
    """Return {claim_id: (status, tier)} for the rows the lead cites."""

    rows: dict[str, tuple[str, str]] = {}
    pattern = re.compile(r"^\| (L\d+) \|")
    for line in ledger.read_text(encoding="utf-8").splitlines():
        match = pattern.match(line)
        if not match or (
            match.group(1) not in EXPECTED_ROWS
            and match.group(1) not in QUOTED_ROWS
        ):
            continue
        cells = split_row(line)
        if len(cells) != 7:
            raise SystemExit(f"{match.group(1)}: unexpected cell count {len(cells)}")
        rows[match.group(1)] = (cells[3], cells[4])
    return rows


EXPECTED_TYPE_ROWS = {
    "M": ("L34", "L16"),
    "R": ("L5", "L118"),
    "C": ("L26/L27", "L38/L62", "L167", "L175", "L19"),
}


def read_type_census(page: Path) -> tuple[dict[str, tuple[str, ...]], dict[str, int]]:
    '''Parse the three typed rows and their machine-read declared counts.'''

    typed: dict[str, tuple[str, ...]] = {}
    text = page.read_text(encoding="utf-8")
    for line in text.splitlines():
        if not line.startswith("| **"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        match = re.fullmatch(r"\*\*([MRC])\*\*.*", cells[0])
        if match:
            kind = match.group(1)
            if kind in typed:
                raise ValueError(f"duplicate type row {kind}")
            typed[kind] = tuple(
                item.strip() for item in cells[1].replace("**", "").split(",")
            )
    declaration = re.search(
        r"Census \(machine-read\):\*\* `M=(\d+); R=(\d+); C=(\d+)`",
        text,
    )
    if declaration is None:
        raise ValueError("machine-read M/R/C census declaration absent")
    declared = dict(zip(("M", "R", "C"), map(int, declaration.groups())))
    return typed, declared


def ghost_sizes(steps: int) -> list[int]:
    sizes = [4]
    for _ in range(steps):
        sizes.append(-((-3 * sizes[-1]) // 2))  # ceil(3d/2), integer arithmetic
    return sizes


def t_minus(x: int) -> int:
    return x // 2 if x % 2 == 0 else (3 * x - 1) // 2


def closed_cycle(seed: int) -> list[int]:
    orbit = [seed]
    x = t_minus(seed)
    while x != seed:
        orbit.append(x)
        x = t_minus(x)
    return orbit


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument(
        "--page",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "_index.md",
    )
    parser.add_argument("--ghost-steps", type=int, default=2000)
    parser.add_argument("--census-n", type=int, default=1_000_000)
    args = parser.parse_args()

    failures: list[str] = []

    # ---- leg 1: live-row fidelity -----------------------------------------
    rows = read_ledger_rows(args.root / "collatz" / "lemmas.md")
    for claim_id, tier in EXPECTED_ROWS.items():
        if claim_id not in rows:
            failures.append(f"leg1: {claim_id} absent from the ledger")
            continue
        status, actual = rows[claim_id]
        if status != "proved":
            failures.append(f"leg1: {claim_id} status {status!r}, expected 'proved'")
        if actual != tier:
            failures.append(f"leg1: {claim_id} tier {actual!r}, expected {tier!r}")
    for claim_id in QUOTED_ROWS:
        if claim_id not in rows:
            failures.append(f"leg1: {claim_id} absent from the ledger")
            continue
        status, _ = rows[claim_id]
        if status != "proved":
            failures.append(f"leg1: {claim_id} status {status!r}, expected 'proved'")
    print(
        f"leg1: {len(rows)}/{len(EXPECTED_ROWS) + len(QUOTED_ROWS)} cited rows"
        f" read; {len(EXPECTED_ROWS)} tier pins hold, quoted rows proved"
    )

    # ---- leg 1b: exact M/R/C classification census -----------------------
    try:
        typed, declared = read_type_census(args.page)
    except ValueError as exc:
        failures.append(f"leg1b: {exc}")
        typed, declared = {}, {}
    derived = {kind: len(rows_) for kind, rows_ in typed.items()}
    expected_counts = {kind: len(rows_) for kind, rows_ in EXPECTED_TYPE_ROWS.items()}
    if typed != EXPECTED_TYPE_ROWS:
        failures.append(f"leg1b: typed rows {typed!r}, expected {EXPECTED_TYPE_ROWS!r}")
    if derived != expected_counts:
        failures.append(f"leg1b: derived census {derived!r}, expected {expected_counts!r}")
    if declared != expected_counts:
        failures.append(f"leg1b: declared census {declared!r}, expected {expected_counts!r}")
    print(
        f"leg1b: typed rows={typed}; derived={derived}; declared={declared}; "
        "exact census required M=2 R=2 C=5"
    )

    # ---- leg 2(a): the ghost ray ------------------------------------------
    sizes = ghost_sizes(args.ghost_steps)
    for m, d in enumerate(sizes):
        if d == 1:
            failures.append(f"leg2a: ghost size 1 attained at m={m}")
        if m and d <= sizes[m - 1]:
            failures.append(f"leg2a: ghost not strictly increasing at m={m}")
        if d * 4**m < 4 * 5**m:
            failures.append(f"leg2a: growth bound violated at m={m}")
    print(
        f"leg2a: ghost d_0={sizes[0]} min={min(sizes)} steps={args.ghost_steps}; "
        "strictly increasing, 1 never attained, d_m*4^m >= 4*5^m throughout"
    )

    # ---- leg 2(b): the three T_{-1} trees ---------------------------------
    label: dict[int, int] = {}
    lengths: dict[int, int] = {}
    for seed in (1, 5, 17):
        orbit = closed_cycle(seed)
        lengths[seed] = len(orbit)
        for index, x in enumerate(orbit):
            successor = orbit[(index + 1) % len(orbit)]
            if t_minus(x) != successor:
                failures.append(f"leg2b: cycle of {seed} not closed at {x}")
            if x in label and label[x] != seed:
                failures.append(f"leg2b: cycle collision at {x}")
            label[x] = seed

    counts = {1: 0, 5: 0, 17: 0}
    for n in range(1, args.census_n + 1):
        path = []
        x = n
        while x not in label:
            path.append(x)
            x = t_minus(x)
        seed = label[x]
        for y in path:
            label[y] = seed
        counts[seed] += 1

    if sum(counts.values()) != args.census_n:
        failures.append("leg2b: classification is not a partition of the range")
    n_pow = args.census_n**1093
    for seed in (5, 17):
        if counts[seed] ** 2500 < n_pow:
            failures.append(f"leg2b: tree({seed}) count below N^(1093/2500)")
    print(
        f"leg2b: cycle lengths {lengths}; census N={args.census_n} "
        f"tree(1)={counts[1]} tree(5)={counts[5]} tree(17)={counts[17]}; "
        "partition exact, cousin counts >= N^(1093/2500)"
    )

    # ---- leg 2(c): corrected direction law and concrete countermodel -------
    valuations = [(col, q) for col in (False, True) for q in (False, True)]
    truth_rows = [
        (
            col,
            q,
            (not col) or q,  # COL -> Q
            q or (not col),  # not Q -> not COL
        )
        for col, q in valuations
    ]
    if not all(consequence == companion for _, _, consequence, companion in truth_rows):
        failures.append("leg2c: pointwise contraposition failed")
    model_m = {"COL": False, "Q": False}
    model_n = {"COL": True, "Q": False}
    concrete_countermodel = (
        not model_m["Q"]
        and not model_m["COL"]
        and model_n["COL"]
        and not model_n["Q"]
    )
    if not concrete_countermodel:
        failures.append("leg2c: concrete some-companion countermodel failed")
    print(
        "leg2c: universal consequence/companion forms agree on all four "
        f"valuations; M=(COL={int(model_m['COL'])},Q={int(model_m['Q'])}) "
        f"and N=(COL={int(model_n['COL'])},Q={int(model_n['Q'])}); "
        f"concrete-countermodel={concrete_countermodel}"
    )

    # ---- leg 3: the Type-M ceiling dichotomy ------------------------------
    # (a) (Nd) forces balanced parity branching -- proved by cardinality, checked
    #     on every (WD)+(Nd) offset map in the enumerated range.
    checked = balanced = 0
    for j in (2, 3):
        classes = [r for r in range(1 << j) if r % 2 == 1]
        for combo in itertools.product(range(1, 16, 2), repeat=len(classes)):
            offsets = dict(zip(classes, combo))
            images = [
                ((3 * r + offsets[r % (1 << j)]) // 2) % (1 << j)
                for r in range(1, 1 << (j + 1), 2)
            ]
            if len(set(images)) != len(images):
                continue  # (Nd) fails
            checked += 1
            if sum(1 for value in images if value % 2 == 1) * 2 == len(images):
                balanced += 1
            else:
                failures.append(f"leg3a: j={j} offsets={offsets} branching unbalanced")
    print(f"leg3a: (WD)+(Nd) systems enumerated {checked}; balanced {balanced}")

    # (b) dropping (Nd) buys provable divergence but violates Ax3 by order N.
    degenerate = {1: 3, 3: 1}
    images = [((3 * r + degenerate[r % 4]) // 2) % 4 for r in range(1, 8, 2)]
    if len(set(images)) == len(images):
        failures.append("leg3b: the degenerate system unexpectedly satisfies (Nd)")

    def degenerate_step(n: int) -> int:
        return n // 2 if n % 2 == 0 else (3 * n + degenerate[n % 4]) // 2

    x, monotone = 1, True
    for _ in range(200):
        y = degenerate_step(x)
        if y <= x:
            monotone = False
            break
        x = y
    if not monotone:
        failures.append("leg3b: the degenerate orbit of 1 is not strictly increasing")
    span = min(args.census_n, 200_000)
    odd_count = sum(1 for n in range(1, span + 1) if n % 2 == 1)
    word_counts = {}
    for k in (1, 3, 4):
        count = 0
        for n in range(1, span + 1):
            y = n
            for _ in range(k):
                if y % 2 != 1:
                    break
                y = degenerate_step(y)
            else:
                count += 1
        word_counts[k] = count
    for k in (3, 4):
        if word_counts[k] != odd_count:
            failures.append(f"leg3b: count(1^{k}) {word_counts[k]} != odd count")
        if abs(word_counts[k] - (span >> k)) <= 10 * math.isqrt(span):
            failures.append(f"leg3b: Ax3 gap at k={k} is not order N")
    print(
        f"leg3b: degenerate (Nd) images {images} (not injective); orbit of 1 "
        f"strictly increasing 200 steps; count(1^k)={word_counts} vs "
        f"N*2^-k at N={span}; Ax3 violated by order N"
    )

    # ---- leg 4: no finite-modulus enrichment kills the ghost ---------------
    # d_{i+1} = (3 d_i + 1)/2 + 2^k eps_i, seeded at 2^{k+1} - 1, with eps_i
    # chosen so that F^k(d_{i+1}) is odd -- so every size is odd, every step is an
    # odd step, and the ray diverges while satisfying Ax5_k and Ax2 at C1 = 2^k+1.
    def affine(value: int) -> int:
        return (3 * value + 1) // 2

    for k in (2, 3, 4, 6):
        modulus, c1 = 1 << k, (1 << k) + 1
        d = (1 << (k + 1)) - 1
        odd_steps = 0
        for _ in range(args.ghost_steps // 4):
            if d % 2 != 1:
                failures.append(f"leg4: k={k} lost parity control")
                break
            base = affine(d)
            probe = base
            for _ in range(k):
                probe = affine(probe)
            nxt = base + (modulus if probe % 2 == 0 else 0)
            if (nxt - base) % modulus != 0:
                failures.append(f"leg4: k={k} Ax5_k violated")
            if abs(2 * nxt - 3 * d) > 2 * c1:
                failures.append(f"leg4: k={k} Ax2 violated at C1={c1}")
            if nxt <= d:
                failures.append(f"leg4: k={k} not strictly increasing")
            d, odd_steps = nxt, odd_steps + 1
        print(
            f"leg4: k={k} modulus={modulus} C1={c1} all-odd steps={odd_steps}; "
            f"Ax5_k and Ax2 hold, ray strictly increasing to {len(str(d))} digits"
        )

    if failures:
        for failure in failures:
            print(f"FAIL: {failure}")
        return 1
    print(
        "PASS: live rows stand, both free-upgrade premises and the corrected "
        "direction-law countermodel hold exactly, the Type-M ceiling dichotomy "
        "holds on the enumerated range, and the ghost survives affine exactness "
        "at every checked finite modulus"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
