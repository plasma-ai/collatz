"""Finite stress tests of the marker/detour identity, not its general proof.

Direct matrix evaluation is compared with an independent decomposition into
long sojourns separated by detours.  The fixtures have several crossings,
killed and transient components, a group component and a branching reset
component.  No fixture is asserted to satisfy Collatz weak descent.
"""

from functools import lru_cache
from itertools import product


def require(test, message):
    if not test:
        raise RuntimeError(message)


def identity(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def zero(n):
    return tuple((0,) * n for _ in range(n))


def add(a, b):
    return tuple(tuple(x + y for x, y in zip(ra, rb)) for ra, rb in zip(a, b))


def sub(a, b):
    return tuple(tuple(x - y for x, y in zip(ra, rb)) for ra, rb in zip(a, b))


def mul(a, b):
    n = len(a)
    out = [[0] * n for _ in range(n)]
    for i, row in enumerate(a):
        for k, left in enumerate(row):
            if left:
                for j, right in enumerate(b[k]):
                    if right:
                        out[i][j] += left * right
    return tuple(tuple(row) for row in out)


def scalar(u, a, c):
    return sum(u[i] * a[i][j] * c[j]
               for i in range(len(u)) for j in range(len(c)))


def fixture(which):
    if which == "two_killed":
        # Three survivable singleton components, separated by two killed ones.
        comp = (0, 1, 2, 3, 4)
        n0 = [[int(i == j) for j in range(5)] for i in range(5)]
        n1 = [[int(i == j and i % 2 == 0) for j in range(5)] for i in range(5)]
        for i in range(4):
            n0[i][i + 1] = i + 1
            n1[i][i + 1] = 2
        n0[0][2] = n0[2][4] = 1
        live, marker = (0, 2, 4), "1"
    else:
        # A two-state group, a killed singleton, a nondeterministic
        # unambiguous reset component, and an acyclic singleton.
        comp = (0, 0, 1, 2, 2, 3)
        n0 = [[0] * 6 for _ in range(6)]
        n1 = [[0] * 6 for _ in range(6)]
        n0[0][0] = n0[1][1] = 1
        n1[0][1] = n1[1][0] = 1
        n0[2][2] = 1
        n0[3][3] = n0[3][4] = 1
        n1[4][3] = n1[4][4] = 1
        for n in (n0, n1):
            n[0][2] = 1
            n[1][2] = 2
            n[2][3] = 1
            n[2][4] = 2
            n[3][5] = 1
            n[4][5] = 2
        live, marker = (0, 1, 3, 4), "11"
    mats = tuple(tuple(tuple(row) for row in mat) for mat in (n0, n1))
    return mats, comp, live, marker


def check_fixture(which):
    mats, comp, live, marker = fixture(which)
    q = len(comp)
    unit, empty = identity(q), zero(q)
    internal = tuple(tuple(tuple(mat[i][j] if comp[i] == comp[j] else 0
                                 for j in range(q)) for i in range(q))
                     for mat in mats)
    crossing = tuple(sub(mat, inside) for mat, inside in zip(mats, internal))

    @lru_cache(None)
    def value(word, inside=False):
        result = unit
        for digit in word:
            result = mul(result, (internal if inside else mats)[int(digit)])
        return result

    @lru_cache(None)
    def mu(word):
        full = value(word, True)
        return tuple(tuple(full[i][j] for j in live) for i in live)

    # Construct the full finite internal monoid and test group cancellation,
    # including recovery from the actual global prefix states.
    monoid = {mu("")}
    todo = [mu("")]
    while todo:
        state = todo.pop()
        for digit in "01":
            nxt = mul(state, mu(digit))
            require(all(x in (0, 1) for row in nxt for x in row),
                    "internal product not 0/1")
            if nxt not in monoid:
                monoid.add(nxt)
                todo.append(nxt)
    e = mu(marker)
    require(mul(e, e) == e, "marker not idempotent")
    left_fixed = tuple(y for y in monoid if mul(e, y) == y)

    @lru_cache(None)
    def theta(s, a, t):
        candidates = [mul(a, y) for y in left_fixed if mul(mul(s, a), y) == t]
        require(bool(candidates), "interval recovery has no witness")
        require(len(set(candidates)) == 1, "interval recovery is ambiguous")
        return candidates[0]

    @lru_cache(None)
    def pre(word):
        if not word:
            return unit
        total = empty
        for j, digit in enumerate(word):
            if marker not in word[:j]:
                total = add(total, mul(mul(value(word[:j], True),
                                           crossing[int(digit)]), pre(word[j + 1:])))
        return total

    @lru_cache(None)
    def detour(word):
        return mul(crossing[int(word[0])], pre(word[1:]))

    r = q + 1
    pword = marker * r
    # Nontrivial initial and terminal vectors exercise entry and exit paths.
    u = tuple(range(1, q + 1))
    c = tuple(range(q, 0, -1))
    broken = sub(value(marker), value(marker, True))
    broken_powers = [unit]
    for _ in range(r):
        broken_powers.append(mul(broken_powers[-1], broken))
    cases = recoveries = 0
    max_detours = 0
    for length in range(4):
        for bits in product("01", repeat=length):
            middle = "".join(bits)
            suffix = "01"
            word = pword + middle + pword + suffix
            direct = scalar(u, value(word), c)
            states = [mu(word[:i]) for i in range(len(word) + 1)]
            total = 0
            degrees = [0] * q
            for low_copy in range(r):
                end = len(pword) + length + (low_copy + 1) * len(marker)

                @lru_cache(None)
                def first_end(i):
                    start = word.find(marker, i, end)
                    return start + len(marker) if start >= 0 else None

                @lru_cache(None)
                def recovered(i, j):
                    nonlocal recoveries
                    mark_end = first_end(i)
                    require(mark_end is not None and mark_end <= j,
                            "long sojourn lacks marker")
                    small = theta(states[i], mu(word[i:mark_end]), states[j])
                    full = value(word[i:j], True)
                    require(small == mu(word[i:j]), "Theta differs from actual interval")
                    for ix in range(q):
                        if ix not in live:
                            require(not any(full[ix]), "killed component survives marker")
                    recoveries += 1
                    return full

                @lru_cache(None)
                def expansion(i):
                    mark_end = first_end(i)
                    if mark_end is None:
                        return (empty,) * q
                    terms = [recovered(i, end)] + [empty] * (q - 1)
                    for begin in range(mark_end, end):
                        initial = recovered(i, begin)
                        for stop in range(begin + 1, end + 1):
                            if first_end(stop) is None:
                                continue
                            bridge = mul(initial, detour(word[begin:stop]))
                            if bridge == empty:
                                continue
                            rest = expansion(stop)
                            for degree in range(q - 1):
                                terms[degree + 1] = add(terms[degree + 1],
                                                       mul(bridge, rest[degree]))
                    return tuple(terms)

                tail = mul(broken_powers[r - low_copy - 1], value(suffix))
                for top_copy in range(r):
                    begin = top_copy * len(marker)
                    for degree, term in enumerate(expansion(begin)):
                        contribution = scalar(u, mul(mul(broken_powers[top_copy],
                                                        term), tail), c)
                        degrees[degree] += contribution
                        total += contribution
            require(total == direct,
                    f"partition mismatch: {which}, middle={middle!r}, {total} != {direct}")
            max_detours = max(max_detours, *(i for i, count in enumerate(degrees) if count))
            cases += 1
    minimum_detours = 2 if which == "two_killed" else 1
    require(max_detours >= minimum_detours, "fixture failed to exercise its detours")
    print(which, {"words": cases, "interval_recoveries": recoveries,
                  "max_detours": max_detours, "monoid_size": len(monoid)})


if __name__ == "__main__":
    for fixture_name in ("two_killed", "group_reset_transient"):
        check_fixture(fixture_name)
    print("Exact stress tests passed; no quantified comparison theorem certified.")
