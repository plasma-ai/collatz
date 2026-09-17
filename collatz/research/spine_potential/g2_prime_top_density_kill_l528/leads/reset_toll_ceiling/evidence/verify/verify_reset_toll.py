#!/usr/bin/env python3
"""Independent exact attack on the reset-toll ceiling page.

This leg deliberately does not enumerate shortcut-T orbits.  It uses:

* the autonomous anchor hop, generated backwards from (d', g, m');
* the inclusive max-plus recursion, exhaustively over bounded integer boxes;
* finite anchor chains generated directly at block level; and
* suffix-score dynamic programming on abstract anchor words.

All decisions use ``int`` or ``fractions.Fraction``.  A failed assertion prints
the exact input that refutes the checked statement.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product


def require(ok: bool, tag: str, detail: str) -> None:
    if not ok:
        raise AssertionError(f"{tag}: {detail}")


def v2(n: int) -> int:
    require(n > 0, "v2-domain", f"n={n}")
    return (n & -n).bit_length() - 1


def shortcut(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def backward_hop_checks() -> tuple[int, int]:
    """Generate an honest hop from its target data, opposite to forward orbits."""
    hops = identity = 0
    for dp in range(1, 9):
        for g in range(1, 9):
            for mp in range(1, 64, 2):
                B = 2 ** (dp + g) * mp
                A = B - (2**g - 1)
                if A % 3:
                    continue
                # Taking source depth d=1 gives odd source mantissa A/3.
                m = A // 3
                require(m & 1 == 1, "backward-source", f"dp={dp} g={g} mp={mp}")
                require(v2(A - 1) == g, "gap", f"A={A} g={g}")
                q = max(0, 3 * dp - 2 * g)
                theta = 2 * g + q - 3 * dp
                require(q >= 0 and theta >= 0, "local-toll",
                        f"dp={dp} g={g} q={q} theta={theta}")
                require((theta == 0) == (3 * dp >= 2 * g), "identity-branch",
                        f"dp={dp} g={g} theta={theta}")
                require(A**3 < 2 ** (5 * g + q) * mp**3, "archimedean",
                        f"A={A} dp={dp} g={g} mp={mp}")
                require(B**3 == 2 ** (3 * (dp + g)) * mp**3, "hop-cubed",
                        f"B={B} dp={dp} g={g} mp={mp}")
                require(2 * mp < A, "odd-part-upper", f"A={A} mp={mp}")
                if 3 * dp >= 2 * g:
                    V = (q + 4) // 5
                    require(2 ** (5 * g) <= B**3
                            <= 2 ** (5 * g + 5 * V) * mp**3,
                            "gap-window",
                            f"B={B} dp={dp} g={g} mp={mp} V={V}")
                    identity += 1
                hops += 1
    require(hops > 0 and identity > 0, "backward-nonvacuity",
            f"hops={hops} identity={identity}")
    return hops, identity


def inclusive_recursion_checks() -> tuple[int, int, int]:
    """Exhaust the one-block recursion, assigning every tie to reset."""
    boxes = ties = triple_ties = 0
    for dp in range(1, 13):
        for g in range(1, 13):
            q = max(0, 3 * dp - 2 * g)
            for Qp in range(0, 97):
                carry = Qp - 2 * (dp + g)
                Q = max(q, carry)
                # Binding branch convention: reset gets equality.
                branch = "reset" if q >= carry else "carry"
                require(Q >= q and 3 * dp <= 2 * g + q <= 2 * g + Q,
                        "inclusive-local", f"dp={dp} g={g} Qp={Qp}")
                theta = 2 * g + q - 3 * dp
                require(theta >= 0
                        and (theta == 0) == (3 * dp >= 2 * g),
                        "inclusive-identity",
                        f"dp={dp} g={g} Qp={Qp} theta={theta}")
                if q == carry:
                    ties += 1
                    require(branch == "reset", "tie-priority",
                            f"dp={dp} g={g} Qp={Qp}")
                    if q == 0:
                        triple_ties += 1
                boxes += 1

    # L577(C)'s exhibited reset=carry witness.
    dp, g, Qp = 1, 1, 5
    q = max(0, 3 * dp - 2 * g)
    carry = Qp - 2 * (dp + g)
    require(q == carry == 1, "named-tie", f"q={q} carry={carry}")

    # Equality of the zero and local-demand branches is also identity-side.
    dp, g, mp = 2, 3, 5
    A = 2 ** (dp + g) * mp - (2**g - 1)
    require(3 * dp == 2 * g and A % 3 == 0, "zero-reset-tie",
            f"dp={dp} g={g} A={A}")
    return boxes, ties, triple_ties


def hop(d: int, m: int) -> tuple[int, int, int, int, Fraction]:
    """One autonomous anchor hop, without expanding its individual T steps."""
    A = 3**d * m
    g = v2(A - 1)
    x_next = (A - 1) // 2**g
    y_next = x_next + 1
    dp = v2(y_next)
    mp = y_next >> dp
    require(2 ** (dp + g) * mp == A + 2**g - 1, "honest-hop",
            f"d={d} m={m} g={g} dp={dp} mp={mp}")
    return g, dp, mp, A, Fraction(2**g - 1, A)


def chain_checks() -> tuple[int, int, int]:
    """Check the ceiling and its exact bank slack on direct anchor chains."""
    chains = windows = carried = 0
    starts = [(d, m) for d in range(1, 7) for m in range(1, 40, 2)]
    for d0, m0 in starts:
        ds, ms, gs, us = [d0], [m0], [], []
        d, m = d0, m0
        for _ in range(12):
            g, d, m, _A, u = hop(d, m)
            gs.append(g)
            us.append(u)
            ds.append(d)
            ms.append(m)
        for terminal in (0, 7, 31):
            Q = [0] * 13
            Q[12] = terminal
            for j in range(11, -1, -1):
                reset = 3 * ds[j + 1] - 2 * gs[j]
                carry = Q[j + 1] - 2 * (ds[j + 1] + gs[j])
                Q[j] = max(0, reset, carry)
                if carry > max(0, reset):
                    carried += 1
            for s in range(0, 9):
                for t in range(s + 1, min(12, s + 4) + 1):
                    O = sum(ds[s:t])
                    E = sum(gs[s:t])
                    sumQ = sum(Q[s:t])
                    P = Fraction(1)
                    for u in us[s:t]:
                        P *= 1 + u
                    require(
                        Fraction(2 ** (O + E + ds[t]) * ms[t])
                        == Fraction(2 ** ds[s] * ms[s] * 3**O) * P,
                        "chain-transfer", f"start={d0,m0} term={terminal} s={s} t={t}",
                    )
                    S1 = 3 * (O - ds[s] + ds[t]) - 2 * E
                    require(sumQ >= S1, "summed-recursion",
                            f"start={d0,m0} term={terminal} s={s} t={t}")
                    left = Fraction(27**O * ms[s] ** 3)
                    right = Fraction(2 ** (5 * E + sumQ) * ms[t] ** 3)
                    require(left < right, "window",
                            f"start={d0,m0} term={terminal} s={s} t={t}")
                    require(right / left == Fraction(2) ** (sumQ - S1) * P**3,
                            "bank-slack",
                            f"start={d0,m0} term={terminal} s={s} t={t}")
                    windows += 1
        chains += 1
    return chains, windows, carried


def unrolled_periodic_clearances(ds: tuple[int, ...],
                                 gs: tuple[int, ...]) -> tuple[int, ...]:
    """Compute periodic clearances by long suffix-score unrolling.

    This is intentionally not the frozen driver's one-period candidate formula.
    The score falls by ``2*sum(d+g)`` per period, so 20 periods are more than
    enough and the negative period drift proves that omitted periods cannot win.
    """
    period = sum(ds) + sum(gs)
    require(period > 0, "period", f"ds={ds} gs={gs}")
    depths: list[int] = []
    positions: list[int] = []
    p = 0
    for _ in range(20):
        for d, g in zip(ds, gs):
            depths.append(d)
            positions.append(p)
            p += d + g
    out = []
    for phase in range(len(ds)):
        i = phase
        e = positions[i] + depths[i]
        candidates = [0]
        for k in range(i + 1, len(depths)):
            candidates.append(3 * depths[k] - 2 * (positions[k] - e))
        out.append(max(candidates))
    return tuple(out)


def cofinal_countermodel_checks() -> tuple[tuple[int, ...], tuple[int, ...]]:
    v1d, v1g = (9, 2, 2, 2, 2), (1, 1, 1, 1, 1)
    v0d, v0g = (9, 1, 2, 2, 2, 2), (2, 1, 1, 1, 1, 1)
    q1 = unrolled_periodic_clearances(v1d, v1g)
    q0 = unrolled_periodic_clearances(v0d, v0g)
    require(q1 == (4, 7, 13, 19, 25), "V1-clearance", f"q={q1}")
    require(q0 == (0, 4, 7, 13, 19, 25), "V0-clearance", f"q={q0}")
    require(3**17 > 2**22 and 2**40 > 3**18, "V1-certificates",
            "expected 3^17>2^22 and 2^40>3^18")
    require(3**18 > 2**25 and 2 * 7 < 3 * (18 - 9), "V0-certificates",
            "expected 3^18>2^25 and 14<27")
    return q1, q0


def finite_h2_checks() -> tuple[int, int]:
    """Exhaust finite anchor words and test L577(E), including equality."""
    words = equality_hits = 0
    for ds in product(range(1, 4), repeat=4):
        for gs in product(range(1, 4), repeat=3):
            pos = [0]
            for d, g in zip(ds[:-1], gs):
                pos.append(pos[-1] + d + g)
            scores = [3 * d - 2 * p for d, p in zip(ds, pos)]
            for i in range(3):
                e = pos[i] + ds[i]
                Q = max([0] + [
                    3 * ds[k] - 2 * (pos[k] - e)
                    for k in range(i + 1, 4)
                ])
                anchor_pd = scores[i] >= max(scores[i:])
                require(anchor_pd == (5 * ds[i] >= Q), "anchor-pd",
                        f"ds={ds} gs={gs} i={i} Q={Q}")
                for j in range(ds[i]):
                    a = ds[i] - j
                    t = pos[i] + j
                    point_score = 3 * a - 2 * t
                    point_pd = point_score >= max(
                        [point_score] + scores[i + 1:]
                    )
                    require(point_pd == (5 * a >= Q), "run-pd",
                            f"ds={ds} gs={gs} i={i} j={j} Q={Q}")
                    if 5 * a == Q:
                        require(point_pd, "pd-tie-inclusive",
                                f"ds={ds} gs={gs} i={i} j={j} Q={Q}")
                        equality_hits += 1
                exit_pd = (-2 * e) >= max([-2 * e] + scores[i + 1:])
                require(exit_pd == (Q == 0), "zero-depth-exit",
                        f"ds={ds} gs={gs} i={i} Q={Q}")
            words += 1
    return words, equality_hits


def prosecution_record_checks() -> tuple[int, int, int]:
    """Reproduce the injection-1 aggregate/equality-model record directly."""
    words = identities = 0
    # Every {1,2}-depth, gap-one word has strictly decreasing anchor scores.
    for ds in product((1, 2), repeat=7):
        pos = [0]
        for d in ds[:-1]:
            pos.append(pos[-1] + d + 1)
        scores = [3 * d - 2 * p for d, p in zip(ds, pos)]
        require(all(scores[j] > scores[j + 1] for j in range(6)),
                "family-suffix-record", f"ds={ds} scores={scores}")
        Q = [3 * ds[j + 1] - 2 for j in range(6)]
        left = sum(Q)
        right = (5 * sum(ds) - 3 * ds[0] - 2 * ds[-1]
                 - 2 * (pos[-1] - pos[0]))
        require(left == right, "aggregate-identity",
                f"ds={ds} Q={Q} left={left} right={right}")
        require(set(Q) <= {1, 4}, "family-H2", f"ds={ds} Q={Q}")
        words += 1
        identities += 1

    # Positive rational c=1 lift of the constant d=2,g=1 equality word:
    # m_{j+1}=(9m_j+1)/8 and m_j+1=2(9/8)^j.
    m = Fraction(1)
    rational_steps = 0
    for _ in range(20):
        mp = Fraction(9 * m + 1, 8)
        require(mp > m > 0 and 8 * mp == 9 * m + 1,
                "rational-lift", f"m={m} mp={mp}")
        m = mp
        rational_steps += 1

    # Every finite constant-word prefix has arbitrarily high honest integer
    # completions.  For length N and any even C use
    # m_j=C*9^j*8^(N-j)-1; varying C is the unbounded-height parameter.
    completions = 0
    for N in range(1, 13):
        previous_start = 0
        for C in (2, 4, 8, 16, 32, 64, 128, 256):
            ms = [C * 9**j * 8 ** (N - j) - 1 for j in range(N + 1)]
            require(ms[0] > previous_start, "completion-height",
                    f"N={N} C={C} start={ms[0]} previous={previous_start}")
            previous_start = ms[0]
            for j in range(N):
                require(ms[j] & 1 == 1 and ms[j + 1] & 1 == 1,
                        "completion-odd", f"N={N} C={C} j={j}")
                A = 9 * ms[j]
                require(v2(A - 1) == 1 and 8 * ms[j + 1] == A + 1,
                        "completion-hop", f"N={N} C={C} j={j} A={A}")
            completions += 1
    return words, rational_steps, completions


def mutation_checks() -> None:
    # Exclusive reset/carry cases fail on the named tie.
    q = max(0, 3 * 1 - 2 * 1)
    carry = 5 - 2 * (1 + 1)
    require(q == carry, "mutation-exclusive-cases",
            f"failing input (d',g,Q')=(1,1,5), reset={q}, carry={carry}")

    # Dropping the bank from the ceiling implication fails.
    ratio = Fraction(2) ** (-1) * Fraction(4, 3) ** 3
    require(ratio == Fraction(32, 27) and ratio > 1, "mutation-drop-bank",
            f"failing input (S1,sumQ,P)=(1,0,4/3), ratio={ratio}")

    # Extending the block tiling over the initial segment fails at seed 4.
    xs = [4]
    for _ in range(3):
        xs.append(shortcut(xs[-1]))
    dep = [v2(x + 1) for x in xs]
    scores = [3 * a - 2 * t for t, a in enumerate(dep)]
    first_anchor = next(t for t, a in enumerate(dep)
                        if a >= 1 and (t == 0 or dep[t - 1] == 0))
    time0_pd = scores[0] == max(scores)
    require(first_anchor == 2 and dep[0] == 0 and time0_pd,
            "mutation-initial-segment",
            f"failing input seed=4, xs={xs}, depths={dep}, scores={scores}")


def main() -> int:
    hops, identity = backward_hop_checks()
    boxes, ties, triple = inclusive_recursion_checks()
    chains, windows, carried = chain_checks()
    q1, q0 = cofinal_countermodel_checks()
    words, equality_hits = finite_h2_checks()
    family_words, rational_steps, completions = prosecution_record_checks()
    mutation_checks()

    print("RESET TOLL INDEPENDENT ANCHOR/MAX-PLUS AUDIT -- exact int/Fraction")
    print(f"PASS backward-hop route: hops={hops}, identity-branch={identity}")
    print(f"PASS tie-INCLUSIVE recursion: boxes={boxes}, reset=carry ties={ties}, "
          f"zero/reset/carry triple ties={triple}")
    print("     named tie input (d',g,Q')=(1,1,5): reset=carry=1; "
          "reset priority used and all toll conclusions remain true")
    print(f"PASS direct anchor chains: chains={chains}, windows={windows}, "
          f"strict-carry branches={carried}; exact ceiling slack reproduced")
    print(f"PASS cofinal-scope attacks: V=1 Q={q1}; V=0 Q={q0}; "
          "both refute the forbidden cofinal reading")
    print(f"PASS finite L577(E) suffix audit: words={words}, "
          f"tie-inclusive pd equalities={equality_hits}")
    print(f"PASS injection-1 prosecution record: equality-family words="
          f"{family_words}, rational c=1 lift steps={rational_steps}, "
          f"power-of-two honest completions={completions}")
    print("PASS mutations fired on named inputs: exclusive cases "
          "(1,1,5); bank deletion (1,0,4/3); initial-segment extension seed=4")
    print("OVERALL PASS -- no reset-toll statement refuted")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
