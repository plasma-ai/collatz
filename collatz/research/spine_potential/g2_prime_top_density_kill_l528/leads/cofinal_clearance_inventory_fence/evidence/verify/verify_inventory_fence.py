#!/usr/bin/env python3
"""Independent exact-integer audit of the inventory-fence max-plus families."""

from __future__ import annotations

from dataclasses import dataclass
from itertools import product


def require(condition: bool, tag: str, detail: str = "") -> None:
    if not condition:
        raise AssertionError(f"{tag}: {detail}")


@dataclass(frozen=True)
class Anchor:
    p: int
    d: int
    g: int
    kind: str
    macro: int
    t: int = 0

    @property
    def e(self) -> int:
        return self.p + self.d

    @property
    def score(self) -> int:
        return 3 * self.d - 2 * self.p


@dataclass(frozen=True)
class Macro:
    selected: int
    K: int
    G: int
    H: int
    Hnext: int
    q: int


def append_anchor(rows: list[Anchor], d: int, g: int, kind: str,
                  macro: int, t: int = 0) -> None:
    p = 0 if not rows else rows[-1].p + rows[-1].d + rows[-1].g
    rows.append(Anchor(p, d, g, kind, macro, t))


def direct_q(rows: list[Anchor], i: int) -> int:
    """Clearance from the definition, via global S-ranking."""
    return max(
        [0]
        + [rows[k].score + 2 * rows[i].e for k in range(i + 1, len(rows))]
    )


def direct_pd(rows: list[Anchor], i: int) -> bool:
    return all(rows[i].score >= row.score for row in rows[i + 1 :])


def build_p(params: tuple[tuple[int, int], ...],
            h0: int = 1) -> tuple[list[Anchor], list[Macro]]:
    rows: list[Anchor] = []
    macros: list[Macro] = []
    H = h0
    for n, (K, G) in enumerate(params):
        require(K >= 1 and G >= 1, "P-domain", f"K={K},G={G}")
        selected = len(rows)
        append_anchor(rows, H, G, "selected", n)
        for t in range(1, K + 1):
            append_anchor(rows, 2, 1, "filler", n, t)
        L = G + 3 * K
        Hnext = (2 * L + 4) // 3
        q = 3 * Hnext - 2 * L
        macros.append(Macro(selected, K, G, H, Hnext, q))
        H = Hnext
    append_anchor(rows, H, 1, "terminal", len(params))
    return rows, macros


def build_z(params: tuple[tuple[int, int], ...],
            h0: int = 1) -> tuple[list[Anchor], list[Macro]]:
    rows: list[Anchor] = []
    macros: list[Macro] = []
    H = h0
    for n, (K, G) in enumerate(params):
        require(K >= 1 and G >= 2, "Z-domain", f"K={K},G={G}")
        selected = len(rows)
        append_anchor(rows, H, G, "selected", n)
        append_anchor(rows, 1, 1, "depth1", n)
        for t in range(1, K + 1):
            append_anchor(rows, 2, 1, "filler", n, t)
        L = G + 2 + 3 * K
        Hnext = (2 * L) // 3
        q = 3 * Hnext - 2 * L
        macros.append(Macro(selected, K, G, H, Hnext, q))
        H = Hnext
    append_anchor(rows, H, 1, "terminal", len(params))
    return rows, macros


def certify_p(rows: list[Anchor], macros: list[Macro]) -> int:
    """Check formulae and certify that the omitted infinite tail is harmless."""
    checks = 0
    selected_scores = [rows[m.selected].score for m in macros]
    selected_scores.append(rows[-1].score)
    require(
        all(a > b for a, b in zip(selected_scores, selected_scores[1:])),
        "P-selected-score-descent",
    )
    for m in macros:
        require(m.q in (2, 3, 4), "P-q-range", repr(m))
        next_selected = m.selected + m.K + 1
        # Every filler in this macro is globally no higher than the next
        # selected anchor.  That selected anchor also dominates its entire
        # continuation, so the finite direct maximum is the infinite one.
        require(
            max(rows[j].score for j in range(m.selected + 1, next_selected))
            <= rows[next_selected].score,
            "P-terminal-dominance",
            repr(m),
        )
        expected_selected = max(0, 6 - 2 * m.G, m.q)
        require(direct_q(rows, m.selected) == expected_selected <= 4,
                "P-selected-Q", repr(m))
        require(direct_pd(rows, m.selected), "P-selected-pd", repr(m))
        mass = 0
        for t in range(1, m.K + 1):
            i = m.selected + t
            expected = 2 * m.G + 6 * t + m.q - 2
            require(direct_q(rows, i) == expected,
                    "P-filler-Q", f"{m!r},t={t}")
            mass += expected
            checks += 1
        require(
            mass == m.K * (2 * m.G + m.q - 2)
            + 3 * m.K * (m.K + 1),
            "P-mass",
            repr(m),
        )
        checks += 4
    return checks


def certify_z(rows: list[Anchor], macros: list[Macro]) -> int:
    checks = 0
    selected_scores = [rows[m.selected].score for m in macros]
    selected_scores.append(rows[-1].score)
    require(
        all(a > b for a, b in zip(selected_scores, selected_scores[1:])),
        "Z-selected-score-descent",
    )
    for m in macros:
        require(m.q in (-2, -1, 0), "Z-q-range", repr(m))
        next_selected = m.selected + m.K + 2
        # The selected anchor dominates its depth-one filler.  From that
        # filler's exit onward, the next selected anchor dominates every
        # depth-two filler and all later macros.
        require(rows[m.selected].score > rows[m.selected + 1].score,
                "Z-selected-dominates-depth1", repr(m))
        require(
            max(rows[j].score for j in range(m.selected + 2, next_selected))
            <= rows[next_selected].score,
            "Z-next-selected-dominance",
            repr(m),
        )
        require(direct_q(rows, m.selected) == 0,
                "Z-selected-Q", repr(m))
        require(direct_pd(rows, m.selected), "Z-selected-pd", repr(m))
        first = m.q + 2 * m.G + 2
        require(direct_q(rows, m.selected + 1) == first,
                "Z-depth1-Q", repr(m))
        mass = first
        for t in range(1, m.K + 1):
            i = m.selected + 1 + t
            expected = m.q + 2 * m.G + 6 * t + 2
            require(direct_q(rows, i) == expected,
                    "Z-filler-Q", f"{m!r},t={t}")
            mass += expected
            checks += 1
        require(
            mass == (m.K + 1) * (m.q + 2 * m.G + 2)
            + 3 * m.K * (m.K + 1),
            "Z-mass",
            repr(m),
        )
        checks += 6
    return checks


def periodic_q(ds: tuple[int, ...], gs: tuple[int, ...]) -> tuple[int, ...]:
    """Use four literal periods; no cyclic-tail recurrence is assumed."""
    require(len(ds) == len(gs), "period-length")
    rows: list[Anchor] = []
    for rep in range(4):
        for phase, (d, g) in enumerate(zip(ds, gs)):
            append_anchor(rows, d, g, f"period-{phase}", rep)
    m = len(ds)
    # Period two has two complete future periods in the literal schedule.
    # Any omitted corresponding anchor has still smaller S because p grew.
    return tuple(direct_q(rows, m + phase) for phase in range(m))


def slope_above(D: int, E: int, t: int) -> bool:
    """R > t, written without logarithms."""
    return 3**D > 2 ** (D + E + t)


def slope_below(D: int, E: int, t: int) -> bool:
    """R < -t, written without logarithms."""
    return 3**D * 2**t < 2 ** (D + E)


def alternating_slope(turns: int = 10, scan_cap: int = 20000) -> list[tuple]:
    """Choose the least parameter in a bounded linear scan."""
    H = 2
    D = E = 0
    out: list[tuple] = []
    for t in range(1, turns + 1):
        if t & 1:
            G = 1
            for K in range(1, scan_cap + 1):
                Dn = D + H + 2 * K
                En = E + G + K
                if slope_above(Dn, En, t):
                    break
            else:
                raise AssertionError(f"high scan cap exhausted at t={t}")
            require(slope_above(Dn, En, t), "slope-high", f"t={t}")
            side = "+"
        else:
            K = 1
            for G in range(1, scan_cap + 1):
                Dn = D + H + 2
                En = E + G + 1
                if slope_below(Dn, En, t):
                    break
            else:
                raise AssertionError(f"low scan cap exhausted at t={t}")
            require(slope_below(Dn, En, t), "slope-low", f"t={t}")
            side = "-"
        L = G + 3 * K
        Hnext = (2 * L + 4) // 3
        require(3 * Hnext - 2 * L in (2, 3, 4),
                "slope-P-grammar", f"t={t}")
        out.append((side, t, K, G, H, Hnext, Dn, En))
        H, D, E = Hnext, Dn, En
    return out


def parity_mask(x: int, length: int) -> int:
    """Literal shortcut-map parity vector, packed least-significant-bit first."""
    mask = 0
    for j in range(length):
        bit = x & 1
        mask |= bit << j
        x = (3 * x + 1) // 2 if bit else x // 2
    return mask


def main() -> int:
    p_checks = z_checks = schedules = 0

    # Exhaust all two-macro pairs in independent parameter boxes.  The
    # starting depth includes the page's sharp H_0=1 boundary.
    p_params = tuple(product(range(1, 6), range(1, 7)))
    for a, b in product(p_params, repeat=2):
        rows, macros = build_p((a, b), h0=1)
        p_checks += certify_p(rows, macros)
        schedules += 1

    z_params = tuple(product(range(1, 6), range(2, 8)))
    for a, b in product(z_params, repeat=2):
        rows, macros = build_z((a, b), h0=1)
        z_checks += certify_z(rows, macros)
        schedules += 1

    require(
        periodic_q((9, 2, 2, 2, 2), (1, 1, 1, 1, 1))
        == (4, 7, 13, 19, 25),
        "periodic-V1",
    )
    require(
        periodic_q((9, 1, 2, 2, 2, 2), (2, 1, 1, 1, 1, 1))
        == (0, 4, 7, 13, 19, 25),
        "periodic-V0",
    )
    require(3**17 > 2**22 and 2**40 > 3**18, "periodic-V1-powers")
    require(3**18 > 2**25 and 14 < 27, "periodic-V0-powers")

    # Parameterized attacks on the fence's quantifiers.
    sparse_params = tuple((n + 1, 1) for n in range(20))
    sparse_rows, sparse_macros = build_p(sparse_params, h0=2)
    certify_p(sparse_rows, sparse_macros)
    selected = len(sparse_macros)
    anchors_before_terminal = len(sparse_rows) - 1
    require(10 * selected < anchors_before_terminal,
            "density-floor-mutation",
            f"{selected}/{anchors_before_terminal}")
    m = sparse_macros[-1]
    last_mass = m.K * (2 * m.G + m.q - 2) + 3 * m.K * (m.K + 1)
    require(last_mass >= 3 * m.K * (m.K + 1), "quadratic-mass")

    cap_rows, cap_macros = build_p(((64, 1),), h0=2)
    certify_p(cap_rows, cap_macros)
    last_q = direct_q(cap_rows, 64)
    require(last_q > 100, "skipped-clearance-cap-mutation", str(last_q))

    # Rounding directions are load-bearing and fire on the same small input.
    Lp = 2 + 3
    p_floor = (2 * Lp + 4) // 3
    p_ceil = (2 * Lp + 4 + 2) // 3
    require(3 * p_floor - 2 * Lp == 2, "P-floor-input")
    require(3 * p_ceil - 2 * Lp == 5, "P-ceil-mutation")
    Lz = 2 + 2 + 3
    z_floor = (2 * Lz) // 3
    z_ceil = (2 * Lz + 2) // 3
    require(3 * z_floor - 2 * Lz == -2, "Z-floor-input")
    require(3 * z_ceil - 2 * Lz == 1, "Z-ceil-mutation")

    steering = alternating_slope()
    require(
        [x[0] for x in steering] == ["+", "-", "+", "-", "+",
                                      "-", "+", "-", "+", "-"],
        "slope-alternation",
    )

    # A disjoint finite-cylinder stress test for the scope sentence.  The
    # all-residue permutation is stronger than checking only the two families'
    # sampled words; the all-length theorem is the usual one-bit lifting
    # induction and is re-derived in the report.
    cylinder_length = 12
    masks = {parity_mask(x, cylinder_length)
             for x in range(1 << cylinder_length)}
    require(len(masks) == 1 << cylinder_length,
            "finite-parity-cylinder-bijection")

    print("INVENTORY FENCE INDEPENDENT GLOBAL-SCORE AUDIT -- exact integers")
    print(
        "PASS exhaustive two-macro boxes: "
        f"schedules={schedules}, P formula checks={p_checks}, "
        f"Z formula checks={z_checks}; H_0=1 boundary included"
    )
    print(
        "PASS infinite-tail certification: selected S strictly descends; "
        "next-selected dominance makes every finite maximum exact"
    )
    print(
        "PASS periodic predecessors by four literal periods: "
        "V1 Q=(4,7,13,19,25), V0 Q=(0,4,7,13,19,25)"
    )
    print(
        "PASS sparse/mass attacks: first 20 K_n=n+1 blocks have "
        f"selected density={selected}/{anchors_before_terminal}<1/10; "
        f"last block mass={last_mass}"
    )
    print(
        "PASS unbounded skipped inventory: P(K,G)=(64,1) has "
        f"last filler Q={last_q}>100"
    )
    print(
        "PASS alternating selected-boundary slope targets: "
        + " ".join(f"{side}{t}[K={K},G={G}]"
                   for side, t, K, G, *_ in steering)
    )
    print(
        "PASS finite-cylinder scope stress: every one of "
        f"2^{cylinder_length} parity words has a residue mod "
        f"2^{cylinder_length}"
    )
    print(
        "PASS mutations fired on named inputs: upward rounding "
        "P(1,2) gives q=5 and Z(1,2) gives q=1; "
        "density floor uses 20-block prefix; monotonicity uses +/- targets"
    )
    print("OVERALL PASS -- no inventory-fence ledger-level statement refuted")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
