"""Exact finite-orbit classifier and finite consistency checks for two generators.

The proof is in ../two_generators.md. The census checks every unordered pair
with moduli at most six and compares its infinite-orbit counts with Kohl's
table; bounded trajectories only check consistency. Python 3.10+ and the
standard library suffice. Run with ordinary or optimized Python.
"""

from itertools import combinations_with_replacement
from math import gcd, lcm


def require(condition: bool, message: str) -> None:
    """Fail identically in ordinary and optimized Python."""
    if not condition:
        raise RuntimeError(message)


def classes(t):
    r, m, s, n = t
    require(0 <= r < m and 0 <= s < n, 'noncanonical class residues')
    require((r - s) % gcd(m, n), 'classes overlap')
    return ((r, m), (s, n))


def meets(c, d):
    return (c[0] - d[0]) % gcd(c[1], d[1]) == 0


def subset(c, d):
    return c[1] % d[1] == 0 and (c[0] - d[0]) % d[1] == 0


def crt(r, m, s, n):
    g = gcd(m, n)
    if (s - r) % g:
        return None
    n1 = n // g
    h = 0 if n1 == 1 else ((s - r) // g * pow(m // g, -1, n1)) % n1
    modulus = lcm(m, n)
    return (r + m * h) % modulus, modulus


def linear_congruence(a, b, m):
    g = gcd(a, m)
    if b % g:
        return None
    modulus = m // g
    residue = 0 if modulus == 1 else (b // g * pow(a // g, -1, modulus)) % modulus
    return residue, modulus


def partial_has_infinite(c):
    r, d, s, e = c
    if d == e and r == s:
        return False
    return (e % d == 0 and (s - r) % d == 0) or (d % e == 0 and (s - r) % e == 0)


def act(t, x):
    r, m, s, n = t
    if (x - r) % m == 0:
        return s + n * ((x - r) // m)
    if (x - s) % n == 0:
        return r + m * ((x - s) // n)
    return x


def type_value(c, d):
    if c == d:
        return 0
    if subset(d, c):
        return 1
    if subset(c, d):
        return 2
    if not meets(c, d):
        return 3
    return 4


def intersection_type(t, u):
    a, b = classes(t), classes(u)

    def typ(a, b):
        return tuple(type_value(c, d) for c in a for d in b)

    return min(
        typ(x, y)
        for a0, b0 in ((a, b), (b, a))
        for x in (a0, a0[::-1])
        for y in (b0, b0[::-1])
    )


def routing(a, b):
    """b's internal edges: A_i index -> A_j index along B0 -> B1."""
    (s0, n0), (s1, n1) = b
    out = {}
    for i in range(2):
        for j in range(2):
            r0, m0 = a[i]
            r1, m1 = a[j]
            c0 = linear_congruence(n0, r0 - s0, m0)
            c1 = linear_congruence(n1, r1 - s1, m1)
            if c0 is None or c1 is None:
                continue
            solution = crt(*c0, *c1)
            if solution is None:
                continue
            ell, L = solution
            r = (s0 + n0 * ell - r0) // m0
            d = n0 * L // m0
            s = (s1 + n1 * ell - r1) // m1
            e = n1 * L // m1
            require(0 <= r < d and 0 <= s < e, 'noncanonical routing branch')
            out[i, j] = (r, d, s, e)
    # A coset of a cyclic subgroup cannot contain three rectangle corners.
    require(len(out) <= 2, 'more than two routing edges')
    return out


def partial_witness(branch):
    """Return (point,direction), where branch^direction iterates infinitely."""
    require(partial_has_infinite(branch), 'branch has no infinite iterate')
    r, d, s, e = branch
    if e % d == 0 and (s - r) % d == 0 and e > d:
        return r + d, 1
    if d % e == 0 and (s - r) % e == 0 and d > e:
        return s + e, -1
    raise AssertionError(('noncanonical branch or identity', branch))


def restrict_image(branch, c):
    if branch is None:
        return None
    r, d, s, e = branch
    solution = crt(s, e, *c)
    if solution is None:
        return None
    z, L = solution
    t0 = (z - s) // e
    K = L // e
    out = (r + d * t0, d * K, z, L)
    require(
        0 <= out[0] < out[1] and 0 <= out[2] < out[3], 'noncanonical restricted branch'
    )
    return out


def move(branch, source, target):
    if branch is None:
        return None
    r, d, s, e = branch
    r0, m0 = source
    r1, m1 = target
    require(
        e % m0 == 0 and (s - r0) % m0 == 0,
        'branch image is not inside the source class',
    )
    out = (r, d, r1 + m1 * ((s - r0) // m0), m1 * (e // m0))
    require(0 <= out[2] < out[3], 'noncanonical moved branch')
    return out


def four_step_branch(a, b, i, j, eps_a, eps_b):
    c = crt(*a[i], *b[j])
    if c is None:
        return None
    branch = (*c, *c)
    for _ in range(2):
        branch = move(branch, a[i], a[1 - i])
        i, j = 1 - i, j ^ eps_a
        branch = restrict_image(restrict_image(branch, a[i]), b[j])
        branch = move(branch, b[j], b[1 - j])
        i, j = i ^ eps_b, 1 - j
        branch = restrict_image(restrict_image(branch, a[i]), b[j])
    return branch


def flatten(a):
    return (*a[0], *a[1])


def classify(t, u):
    original_a, original_b = classes(t), classes(u)
    for a0, b0 in ((original_a, original_b), (original_b, original_a)):
        for a in (a0, a0[::-1]):
            for b in (b0, b0[::-1]):
                rules = routing(a, b)
                if set(rules) <= {(0, 0), (0, 1)}:
                    branch = rules.get((0, 1))
                    finite = branch is None or not partial_has_infinite(branch)
                    result = {
                        'all_finite': finite,
                        'reason': 'one partial map plus sink matching',
                        'branch': branch,
                        'a': a,
                        'b': b,
                        'routing': rules,
                    }
                    if not finite:
                        n, direction = partial_witness(branch)
                        result['witness'] = a[0][0] + a[0][1] * n
                        word = (flatten(b), flatten(a))
                        result['word'] = word if direction == 1 else word[::-1]
                    return result
    a, b = original_a, original_b
    sa, sb = set(routing(a, b)), set(routing(b, a))
    diag = {(0, 0), (1, 1)}
    anti = {(0, 1), (1, 0)}
    require(
        sa in (diag, anti) and sb in (diag, anti),
        'Case 2 routing is neither diagonal nor antidiagonal',
    )
    eps_a = int(sb == anti)
    eps_b = int(sa == anti)
    branches = {}
    for i in range(2):
        for j in range(2):
            branch = four_step_branch(a, b, i, j, eps_a, eps_b)
            branches[i, j] = branch
            if branch is not None and partial_has_infinite(branch):
                x, direction = partial_witness(branch)
                word = (t, u, t, u)
                return {
                    'all_finite': False,
                    'reason': 'periodic four-step slot itinerary',
                    'branch': branch,
                    'slot': (i, j),
                    'routing_a': sa,
                    'routing_b': sb,
                    'witness': x,
                    'word': word if direction == 1 else word[::-1],
                }
    return {
        'all_finite': True,
        'reason': 'periodic four-step slot itineraries',
        'branches': branches,
        'routing_a': sa,
        'routing_b': sb,
    }


def verify_result(t, u, result):
    if result['all_finite']:
        for start in range(-30, 31):
            x = start
            for step in range(20000):
                x = act(u, act(t, x))
                if x == start:
                    break
            else:
                raise AssertionError(
                    ('finite prediction did not return within bound', t, u, start, x)
                )
    else:
        x = result['witness']
        seen = set()
        for _ in range(100):
            require(
                x not in seen,
                repr(('infinite prediction revisited a point', t, u, result, x)),
            )
            seen.add(x)
            for generator in result['word']:
                x = act(generator, x)


def main():
    cs = [(r, m) for m in range(2, 7) for r in range(m)]
    ts = [
        (*c, *d)
        for c, d in combinations_with_replacement(cs, 2)
        if (c[0] - d[0]) % gcd(c[1], d[1])
    ]
    require(len(ts) == 69, 'wrong number of disjoint class pairs')
    counts = {}
    reasons = {}
    for t, u in combinations_with_replacement(ts, 2):
        result = classify(t, u)
        verify_result(t, u, result)
        key = (intersection_type(t, u), result['all_finite'])
        counts[key] = counts.get(key, 0) + 1
        reasons[result['reason']] = reasons.get(result['reason'], 0) + 1
    print('Pairs:', sum(counts.values()))
    for key in sorted(counts):
        print(key, counts[key])
    print('Methods:', reasons)
    # Kohl 2011, the table on printed pages 3-5, covers the same pairs with moduli
    # at most six. A group orbit is one or two cycles of the product, so a pair has
    # an infinite orbit exactly when its row's cycle lengths include infinity; each
    # sum adds those rows' pair counts for one intersection type.
    kohl_infinite = {
        (0, 3, 3, 1): 2 + 8 + 10 + 76,
        (1, 3, 3, 2): 17 + 8 + 6 + 6,
        (1, 3, 3, 4): 4 + 20,
        (1, 4, 3, 2): 6 + 6,
        (1, 4, 3, 4): 2 + 6 + 6 + 4 + 16,
        (3, 4, 4, 4): 12,
        (4, 4, 4, 4): 4 + 10 + 26 + 6 + 22,
    }
    infinite = {key[0]: n for key, n in counts.items() if not key[1]}
    require(infinite == kohl_infinite, "infinite-orbit counts differ from Kohl's table")
    require(sum(infinite.values()) == 283, 'wrong number of infinite-orbit pairs')
    examples = [
        ((0, 2, 1, 6), (1, 4, 2, 6)),
        ((0, 4, 1, 6), (0, 5, 1, 5)),
        ((0, 2, 1, 4), (0, 3, 1, 3)),
        ((0, 40, 18, 28), (4, 42, 5, 15)),
    ]
    for t, u in examples:
        result = classify(t, u)
        verify_result(t, u, result)
        print('Example', t, u, result)


if __name__ == '__main__':
    main()
