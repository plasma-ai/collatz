"""Exact finite forests and inverse searches for positive shortcut orbits.

Every negative forest conclusion requires a completed forward orbit. Resource
limits raise; they never certify absence. No floating point or cached verdicts
are used. All policy thresholds refer to the original seed.
"""

from collections import deque


def step(x, q=3, c=1):
    if x < 1:
        raise ValueError('positive integer required')
    return (q * x + c) // 2 if x % 2 else x // 2


def depth(x):
    z = x + 1
    return (z & -z).bit_length() - 1


def orbit(x, q=3, c=1, limit=10000):
    """Return every distinct value, stopping only at the first repetition."""
    path, seen = [], set()
    while x not in seen:
        if len(path) >= limit:
            raise RuntimeError('unfinished orbit: no negative conclusion')
        seen.add(x)
        path.append(x)
        x = step(x, q, c)
    return path


def forest(n, cap=None, q=3, c=1):
    """Map each reached value to its least start in [1,n).

    In capped mode every vertex through and including the endpoint must have
    depth at most cap. The ordinary forest follows every smaller start to its
    first repeated value, even when capped membership stops earlier.
    """
    found, longest = {}, 0
    for m in range(1, n):
        path = orbit(m, q, c)
        longest = max(longest, len(path))
        for x in path:
            if cap is not None and depth(x) > cap:
                break
            found.setdefault(x, m)
    return found, longest


def prefix(m, y):
    path = orbit(m)
    return path[: path.index(y) + 1]


def replay(path, q=3, c=1):
    return (
        bool(path)
        and all(x > 0 for x in path)
        and all(step(a, q, c) == b for a, b in zip(path, path[1:]))
    )


def inverse_children(y):
    result = [2 * y]
    if y % 3 == 2:
        result.append((2 * y - 1) // 3)
    return result


def block(y, j, q=3, c=1):
    """Inverse of j odd steps and one even step; reject invalid divisibility."""
    if j == 0:
        return 2 * y
    unit, rem = divmod(2 * (q - 2) * y + c, q**j)
    if rem:
        raise ValueError('block divisibility fails')
    x, rem = divmod(2**j * unit - c, q - 2)
    if rem or x <= 0:
        raise ValueError('block is not a positive integer')
    return x


def replay_block(x, j, y, q=3, c=1, cap=None):
    for _ in range(j):
        if x % 2 != 1 or (cap is not None and depth(x) > cap):
            return False
        x = step(x, q, c)
    if x % 2 or (cap is not None and depth(x) > cap):
        return False
    return step(x, q, c) == y


def literal_next(y, n, cap=None):
    z, j = 2 * y + 1, 0
    while z % 3 == 0:
        j += 1
        z //= 3
    if cap is not None:
        j = min(j, cap)
    child = block(y, j)
    if child >= n and child % 3 == 0:
        j = j - 1 if j >= 2 else 0
        child = block(y, j)
    if not replay_block(child, j, y, cap=cap):
        raise RuntimeError('literal policy returned an invalid block')
    return child


def greedy_next(y, n):
    if y % 3 == 2:
        child = (2 * y - 1) // 3
        if child < n or child % 3:
            return child
    return 2 * y


def policy_trace(y, n, known_forest, mode='greedy', limit=10000):
    """Stop at success or certified forest loss, never infer loss from a cutoff."""
    trace = [y]
    for _ in range(limit):
        if y < n:
            return 'success', trace
        if y not in known_forest:
            return 'permanent_loss', trace
        y = literal_next(y, n) if mode == 'literal' else greedy_next(y, n)
        trace.append(y)
    raise RuntimeError('unfinished policy trace')


def side_root(previous, y):
    if step(previous) != y:
        raise ValueError('not an actual forward edge')
    return next((x for x in inverse_children(y) if x != previous), None)


def search_under_ceiling(y, n, ceiling):
    """Exhaust the full inverse graph under a finite inclusive height ceiling.

    Return a forward replay path from below n, or None after exhausting the
    graph. There are at most ceiling positive integer vertices.
    """
    if y > ceiling:
        return None
    queue, parent = deque([y]), {y: None}
    while queue:
        x = queue.popleft()
        if x < n:
            path = [x]
            while parent[path[-1]] is not None:
                path.append(parent[path[-1]])
            if not replay(path) or path[-1] != y:
                raise RuntimeError('invalid inverse search witness')
            return path
        for z in inverse_children(x):
            if z <= ceiling and z not in parent:
                parent[z] = x
                queue.append(z)
    return None


def pd_indices(path, before):
    """Exact pd times before the first 1 of a completed orbit ending at 1,2.

    The score at the first 1 strictly dominates every later score on that
    cycle, so suffix maxima through that 1 suffice for the infinite future.
    """
    if not replay(path) or 1 not in path or step(path[-1]) not in path:
        raise ValueError('complete orbit reaching 1 required')
    stop = path.index(1)
    if before > stop:
        raise ValueError('requested range must precede the first 1')
    best, result = None, []
    for k in range(stop, -1, -1):
        score = 3 * depth(path[k]) - 2 * k
        best = score if best is None else max(best, score)
        if k < before and score == best:
            result.append(k)
    return sorted(result)


def check_capped_example(check):
    """The full finite certificate for L4201; no conjectural termination used."""
    n = 23547
    path = orbit(n)
    lower, longest = forest(n)
    sigma = next(k for k, x in enumerate(path) if x < n)
    arrival = next(k for k, x in enumerate(path) if x in lower)
    expected = [
        23547,
        35321,
        52982,
        26491,
        39737,
        59606,
        29803,
        44705,
        67058,
        33529,
        50294,
        25147,
        37721,
        56582,
        28291,
        42437,
        63656,
        31828,
        15914,
    ]
    check.check(
        '23547: stated prefix and first descent', sigma == 18 and path[:19] == expected
    )
    check.check(
        '23547: whole future has depth at most two',
        1 in path and max(map(depth, path)) == 2,
    )
    check.check(
        '23547: complete ordinary forest excludes every earlier endpoint',
        arrival == 18 and set(path[:18]).isdisjoint(lower),
    )
    check.check(
        '23547: exact thirteen true pd times before descent',
        pd_indices(path, 18) == [0, 1, 3, 4, 6, 7, 9, 11, 12, 14, 15, 16, 17],
    )
    check.check(
        '23547: forest size, maximum and completion bound',
        (len(lower), max(lower), longest) == (37256, 25071632, 179),
    )
