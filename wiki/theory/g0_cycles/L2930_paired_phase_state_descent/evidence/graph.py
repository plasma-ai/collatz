"""Build the declared phase graph and decide its complete cyclic label relation."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Callable, Iterable
from fractions import Fraction
from functools import lru_cache

Word = tuple[int, ...]
State = tuple[int, int, int]
Edge = tuple[State, State, int, Word]


@lru_cache(None)
def words(k: int, a: int) -> tuple[Word, ...]:
    """List every positive composition of a into k parts."""
    if k == 1:
        return ((a,),) if a >= 1 else ()
    if k < 1 or a < k:
        return ()
    return tuple(
        (e, *tail) for e in range(1, a - k + 2) for tail in words(k - 1, a - e)
    )


def rho(w: Word) -> int:
    """Compose the ordinary affine forcing numerator."""
    r = a = 0
    for e in w:
        r = 3 * r + 2**a
        a += e
    return r


def build() -> tuple[list[State], list[Edge]]:
    """Generate all allowed edges and retain the specified strong component."""
    hs = range(-1, 5)
    js = range(-1, 2)
    qs = range(-64, 65)
    states = {
        (h, j, q)
        for h in hs
        for j in js
        for q in qs
        if 58 * Fraction(2) ** h * Fraction(3) ** j + q > 0
    }
    edges = []
    out = defaultdict(list)
    back = defaultdict(list)
    configs = {}
    for h in hs:
        for j in js:
            rows = []
            for hh in hs:
                for jj in js:
                    pp = 29 * Fraction(2) ** h * Fraction(3) ** jj
                    for s in range(3):
                        k = s + 2 + jj - j
                        a = s + 4 + h - hh
                        if k < 1 or a < k:
                            continue
                        for w in words(k, a):
                            rows.append(
                                (
                                    hh,
                                    jj,
                                    s,
                                    w,
                                    a,
                                    3**k,
                                    rho(w),
                                    pp.numerator * (0, 1, 5)[s],
                                    pp.denominator,
                                )
                            )
            configs[h, j] = rows
    for h, j, q in states:
        st = (h, j, q)
        for hh, jj, s, w, a, p, r, cnum, cden in configs[h, j]:
            numerator = cden * (p * q + r) - cnum
            den = cden * 2**a
            if numerator % den:
                continue
            nxt = (hh, jj, numerator // den)
            if nxt in states:
                edge = (st, nxt, s, w)
                edges.append(edge)
                out[st].append(edge)
                back[nxt].append(st)
    start = (0, 0, -2)

    def reach(adjacency: Callable[[State], Iterable[State]]) -> set[State]:
        seen = {start}
        todo = [start]
        while todo:
            for v in adjacency(todo.pop()):
                if v not in seen:
                    seen.add(v)
                    todo.append(v)
        return seen

    component = reach(lambda u: (e[1] for e in out[u])) & reach(lambda u: back[u])
    return sorted(component), [
        e for e in edges if e[0] in component and e[1] in component
    ]


def accept(states: list[State], edges: list[Edge], ss: list[int]) -> list[Edge] | None:
    """Find a closed labeled path with a large output exponent, or exhaust it."""
    number = {u: i for i, u in enumerate(states)}
    n = len(states)
    by = defaultdict(list)
    for u, v, s, w in edges:
        by[s].append((number[u], number[v], max(w) >= 3, w))
    r0 = [1 << i for i in range(n)]
    r1 = [0] * n
    for s in ss:
        z0 = [0] * n
        z1 = [0] * n
        for u, v, hit, _w in by[s]:
            if hit:
                z1[v] |= r0[u] | r1[u]
            else:
                z0[v] |= r0[u]
                z1[v] |= r1[u]
        r0, r1 = z0, z1
    starts = [i for i in range(n) if (r1[i] >> i) & 1]
    if not starts:
        return None
    initial = starts[0]
    cur = {(initial, False): []}
    for s in ss:
        nxt = {}
        for u, v, hit, w in by[s]:
            for old in (False, True):
                if (u, old) in cur and (v, old or hit) not in nxt:
                    nxt[v, old or hit] = cur[u, old] + [(states[u], states[v], s, w)]
        cur = nxt
    return cur[initial, True]
