#!/usr/bin/env python3
"""Exact disjoint reproduction and attack for the 19/10 extremal word.

The author leg uses direct substring sets and a discretized dynamic program.
This verifier leg instead (1) enumerates all vertices of the two normalized
linear programs over ``Fraction`` and (2) counts finite-word factors with a
suffix automaton.  No author evidence module is imported.

``--drop-hereditary`` removes the constraint ``m >= (5/2)u``.  The exact LP
minimum must then cease to be 9/10, so that option is the named failing input.
"""

from __future__ import annotations

import argparse
import itertools
from dataclasses import dataclass, field
from fractions import Fraction as F


Vec = tuple[F, F, F, F]  # (u, w1, w2, m)
Ineq = tuple[Vec, F, str]  # a.x >= b


def dot(a: Vec, x: Vec) -> F:
    return sum((ai * xi for ai, xi in zip(a, x)), F(0))


def solve4(rows: tuple[Ineq, ...]) -> Vec | None:
    a = [[*row[0], row[1]] for row in rows]
    for col in range(4):
        pivot = next((r for r in range(col, 4) if a[r][col]), None)
        if pivot is None:
            return None
        a[col], a[pivot] = a[pivot], a[col]
        q = a[col][col]
        a[col] = [z / q for z in a[col]]
        for r in range(4):
            if r == col or not a[r][col]:
                continue
            q = a[r][col]
            a[r] = [a[r][j] - q * a[col][j] for j in range(5)]
    return tuple(a[i][4] for i in range(4))  # type: ignore[return-value]


def constraints(case: str, drop_hereditary: bool) -> list[Ineq]:
    rows: list[Ineq] = [
        ((F(1), F(0), F(0), F(0)), F(0), "u>=0"),
        ((F(-1), F(0), F(0), F(0)), F(-1, 2), "u<=1/2"),
        ((F(-1), F(1), F(0), F(0)), F(0), "w1>=u"),
        ((F(0), F(-1), F(1), F(0)), F(0), "w2>=w1"),
        ((F(0), F(0), F(-1), F(0)), F(-1), "w2<=1"),
        ((F(0), F(-3, 2), F(0), F(1)), F(0), "m>=3w1/2"),
        ((F(0), F(1), F(-3, 2), F(1)), F(0), "m+w1>=3w2/2"),
    ]
    if not drop_hereditary:
        rows.append(((-F(5, 2), F(0), F(0), F(1)), F(0), "m>=5u/2"))
    if case == "A":
        rows.append(((-F(1), -F(1), F(0), F(0)), F(-1), "u+w1<=1"))
    elif case == "B":
        rows.append(((F(1), F(1), F(0), F(0)), F(1), "u+w1>=1"))
    else:
        raise ValueError(case)
    return rows


def lp_min(case: str, drop_hereditary: bool) -> tuple[F, Vec, int]:
    rows = constraints(case, drop_hereditary)
    vertices: set[Vec] = set()
    for active in itertools.combinations(rows, 4):
        x = solve4(active)
        if x is not None and all(dot(a, x) >= b for a, b, _ in rows):
            vertices.add(x)
    if case == "A":
        objective = lambda x: x[3] + 1 - x[2]
    else:
        objective = lambda x: x[3] - x[0] + 1 - x[1]
    best = min(vertices, key=lambda x: (objective(x), x))
    return objective(best), best, len(vertices)


@dataclass
class State:
    length: int = 0
    link: int = -1
    next: dict[str, int] = field(default_factory=dict)


def suffix_automaton(word: str) -> list[State]:
    st = [State()]
    last = 0
    for ch in word:
        cur = len(st)
        st.append(State(length=st[last].length + 1))
        p = last
        while p >= 0 and ch not in st[p].next:
            st[p].next[ch] = cur
            p = st[p].link
        if p < 0:
            st[cur].link = 0
        else:
            q = st[p].next[ch]
            if st[p].length + 1 == st[q].length:
                st[cur].link = q
            else:
                clone = len(st)
                st.append(State(st[p].length + 1, st[q].link, dict(st[q].next)))
                while p >= 0 and st[p].next.get(ch) == q:
                    st[p].next[ch] = clone
                    p = st[p].link
                st[q].link = st[cur].link = clone
        last = cur
    return st


def sam_factor_count(st: list[State], k: int) -> int:
    return sum(1 for v in st[1:] if st[v.link].length < k <= v.length)


def recurrence(n: int) -> list[int]:
    d = [21]
    while len(d) < n:
        d.append((5 * d[-1] + 2) // 3)
    return d


def delta_increment(a: int) -> int:
    """Increment in 10*p(d_i+2)-19*(d_i+2), with a=d_{i-1}."""
    b = (5 * a + 2) // 3
    return 10 * a - 9 * (((5 * b + 2) // 3) - b) + 10


def closed_count(d: list[int], k: int) -> int:
    return 1 + k + sum(
        min(d[i - 1], k - 2 - d[i]) + 1
        for i in range(1, len(d))
        if d[i] <= k - 2
    )


def build_extremal(max_k: int) -> tuple[str, list[int]]:
    d = [21]
    above = 0
    while above < 3:
        d.append((5 * d[-1] + 2) // 3)
        above = above + 1 if d[-1] > max_k else 0
    return "".join("1" * x + "0" for x in d), d


def run(drop_hereditary: bool) -> None:
    a_val, a_x, a_n = lp_min("A", drop_hereditary)
    b_val, b_x, b_n = lp_min("B", drop_hereditary)
    print(f"CASE_A_VERTICES={a_n} MIN={a_val} ARG={a_x}")
    print(f"CASE_B_VERTICES={b_n} MIN={b_val} ARG={b_x}")
    # Case A contains the sharp 9/10 vertex.  Case B is stronger (its exact
    # closed-polytope minimum is 11/12); the proof only spends the common
    # 9/10 lower bound.
    assert a_val == F(9, 10)
    assert b_val >= F(9, 10)

    ks = (64, 128, 256, 512, 1024)
    word, d = build_extremal(max(ks))
    st = suffix_automaton(word)
    rows = []
    for k in ks:
        sam = sam_factor_count(st, k)
        formula = closed_count(d, k)
        assert sam == formula
        rows.append((k, sam))
    print(f"SUFFIX_AUTOMATON_STATES={len(st)} WORD_LENGTH={len(word)}")
    print(f"AUTOMATON_EQUALS_CLOSED_FORM={rows}")

    long_d = recurrence(90)
    rows = []
    for i, x in enumerate(long_d):
        k = x + 2
        p = closed_count(long_d, k)
        rows.append((i, x, k, p, 10 * p - 19 * k, F(p, k)))
    first_nonbelow = next(row for row in rows if row[4] >= 0)
    # This exact witness refutes the page's extra assertion that the K_i ratios
    # approach 19/10 from below.  It does not refute the limit or the floor.
    assert first_nonbelow[:5] == (
        58,
        157782180676562,
        157782180676564,
        299786143285472,
        4,
    )
    assert all(row[4] < 0 for row in rows[:58])
    # For i>=2, monotonicity of d and
    # d_{i-2}+d_{i-1} <= d_i reduce the exact formula at K_i=d_i+2 to
    #   p_i=d_i+sum_{r=0}^{i-2}d_r+i+3.
    # Hence Delta_{i+1}-Delta_i is delta_increment(d_{i-1}).  This function
    # is 9-periodic (adding 9 to a adds 15 to b, with affine terms
    # cancelling), so the exact residue table proves it is nonnegative for
    # every integer a.  Thus Delta_58=4 makes every later ratio strictly
    # above 19/10, rather than merely producing one finite crossover.
    for i in range(2, len(rows)):
        simplified_p = long_d[i] + sum(long_d[: i - 1]) + i + 3
        assert rows[i][3] == simplified_p
        assert rows[i][4] - rows[i - 1][4] == delta_increment(long_d[i - 2])
    increments = tuple(delta_increment(a) for a in range(9))
    assert increments == (10, 2, 3, 4, 5, 6, 7, 8, 0)
    assert all(delta_increment(a + 9) == delta_increment(a) for a in range(9))
    assert all(row[4] > 0 for row in rows[58:])
    r58, r59 = rows[58][5], rows[59][5]
    assert r59 < r58  # the finite sequence is not monotone ascending either.
    last = rows[-1][5]
    assert abs(last - F(19, 10)) < F(1, 10**15)
    print(
        "EXACT_CLAUSE_COUNTEREXAMPLE="
        f"i={first_nonbelow[0]} d_i={first_nonbelow[1]} K={first_nonbelow[2]} "
        f"p(K)={first_nonbelow[3]} 10p-19K={first_nonbelow[4]} "
        f"ratio={first_nonbelow[5]}"
    )
    print(f"DELTA_INCREMENT_RESIDUES_MOD_9={increments}")
    print("EVENTUALLY_ABOVE_19_10_FROM_I=58")
    print(f"NEXT_RATIO_DECREASES={r58}>{r59}")
    print(f"FAR_RATIO={last}; ABS_DISTANCE_TO_19_10={abs(last-F(19,10))}")
    print("PAGE_CLAUSE_APPROACHED_FROM_BELOW=REFUTED")
    print("OVERALL=PASS")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--drop-hereditary", action="store_true")
    args = parser.parse_args()
    try:
        run(args.drop_hereditary)
    except (AssertionError, ValueError) as exc:
        print(f"OVERALL=FAIL {exc}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
