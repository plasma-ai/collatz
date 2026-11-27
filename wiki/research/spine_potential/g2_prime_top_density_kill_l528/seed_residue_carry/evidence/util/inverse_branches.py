"""Exact inverse phases, source-height bounds and finite run-budget decisions.
All bounds are computed with integers. A capped search reports incompleteness;
no finite decision implies occurrence on an infinite positive orbit.
"""

from collections import deque
from fractions import Fraction
from .checks import require as check


def step(x, a=3, b=1):
    return (a * x + b) // 2 if x & 1 else x // 2


def history(n, cap=10000):
    xs = [n]
    seen = {n}
    for _ in range(cap):
        x = step(xs[-1])
        xs.append(x)
        if x in seen:
            return xs
        seen.add(x)
    raise ValueError(('unclosed history', n, cap))


def affine(xs):
    p, B, E, o = (1, 0, 0, 0)
    for x, y in zip(xs, xs[1:]):
        check(step(x) == y, 'step(x) == y')
        if x & 1:
            B = 3 * B + (1 << E)
            p *= 3
            o += 1
        E += 1
    check(p * xs[0] + B == xs[-1] << E, 'p * xs[0] + B == xs[-1] << E')
    return dict(p=p, B=B, E=E, o=o)


def f_prefix(n):
    x, L, w = (n, 0, '')
    while True:
        if x % 8 == 3:
            x, L, w = ((9 * x + 5) // 8, L + 3, w + '2')
        elif x % 16 == 7:
            x, L, w = ((27 * x + 19) // 16, L + 4, w + '3')
        else:
            return (w, L, x)


def minimal_exponent(y, a=3, b=1):
    period = {3: 2, 5: 4}[a]
    if y % a == 0:
        return None
    for e in range(1, period + 1):
        if (2**e * y - b) % a == 0:
            return e
    raise ValueError((y, a, b))


def certify(n, original, ans, a=3, b=1):
    m, path = ans
    check(
        original[0] == n and n > 0, 'certificate retains the original positive source'
    )
    y = original[-1]
    D, E, r, deviations = (0, 0, 0, [])
    for i, e in enumerate(path):
        check(isinstance(e, int) and e >= 1, 'positive integral inverse exponent')
        e0 = minimal_exponent(y, a, b)
        check(e0 is not None, 'e0 is not None')
        if e != e0:
            deviations.append(dict(index=i, value=y, minimal=e0, actual=e))
        numerator = 2**e * y - b
        check(numerator % a == 0, 'numerator % a == 0')
        y = numerator // a
        check(y > 0 and y & 1, 'y > 0 and y & 1')
        D = 2**e * D + b * a**r
        E += e
        r += 1
    check(y == m and 0 < m < n, 'y == m and 0 < m < n')
    check(
        a**r * m == 2**E * original[-1] - D, 'a ** r * m == 2 ** E * original[-1] - D'
    )
    if (a, b) == (3, 1):
        org = affine(original)
        slope = Fraction(2**E * org['p'], 2 ** org['E'] * a**r)
        constant = Fraction(2**E * org['B'] - 2 ** org['E'] * D, 2 ** org['E'] * a**r)
        check(slope * n + constant == m, 'slope * n + constant == m')
        costs = dict(
            slope=str(slope),
            constant=str(constant),
            extra_odd=r - org['o'],
            extra_twos=E - org['E'],
        )
    else:
        costs = {}
    return dict(
        n=n,
        endpoint=original[-1],
        m=m,
        inverse_exponents=path,
        odd_count=r,
        twos=E,
        nonunit_exponents=sum((e > 1 for e in path)),
        deviations=deviations,
        **costs,
    )


def f_end(n, blocks):
    h = [n]
    for _ in range(blocks):
        x = h[-1]
        d = 2 if x % 8 == 3 else 3 if x % 16 == 7 else None
        check(d is not None, 'd is not None')
        for _ in range(d + 1):
            h.append(step(h[-1]))
    return h


def family(n, y, tail, a=3, b=1):
    period = {3: 2, 5: 4}[a]
    base = 2**period
    e0 = minimal_exponent(y, a, b)
    check(e0 is not None, 'e0 is not None')
    E, D, r = (0, 0, 0)
    for e in tail:
        check(isinstance(e, int) and e >= 1, 'positive integral suffix exponent')
        D = 2**e * D + b * a**r
        E += e
        r += 1
    s = r + 1
    A, C, modulus = (2 ** (E + e0) * y, b * 2**E + a * D, a**s)
    check(A % a and C * pow(A, -1, a) % a == 1, 'A % a and C * pow(A, -1, a) % a == 1')
    target = C * pow(A, -1, modulus) % modulus
    residue, j_period = (0, 1)
    for level in range(1, s):
        mod = a ** (level + 1)
        lifts = [
            residue + k * j_period
            for k in range(a)
            if pow(base, residue + k * j_period, mod) == target % mod
        ]
        check(len(lifts) == 1, 'len(lifts) == 1')
        residue = lifts[0]
        j_period *= a
    check(
        pow(base, residue, modulus) == target, 'pow(base, residue, modulus) == target'
    )
    check(pow(base, j_period, modulus) == 1, 'pow(base, j_period, modulus) == 1')
    if j_period > 1:
        check(
            pow(base, j_period // a, modulus) != 1,
            'pow(base, j_period // a, modulus) != 1',
        )
    upper = (C + n * modulus - 1) // A
    jmin, value = (1, base)
    while A * value <= C:
        value *= base
        jmin += 1
    jmax = -1 if upper < 1 else (upper.bit_length() - 1) // period
    first = residue + max(0, (jmin - residue + j_period - 1) // j_period) * j_period
    js = list(range(first, jmax + 1, j_period)) if first <= jmax else []
    sources = []
    for j in js:
        m = (A * base**j - C) // modulus
        check(
            0 < m < n and (A * base**j - C) % modulus == 0,
            '0 < m < n and (A * base ** j - C) % modulus == 0',
        )
        x = (2 ** (e0 + period * j) * y - b) // a
        check(x > 0 and x & 1, 'x > 0 and x & 1')
        for e in tail:
            check((2**e * x - b) % a == 0, '(2 ** e * x - b) % a == 0')
            x = (2**e * x - b) // a
            check(x > 0 and x & 1, 'x > 0 and x & 1')
        check(x == m, 'x == m')
        sources.append(m)
    for j in range(1, max(40, jmax + 5)):
        valid = (A * base**j - C) % modulus == 0 and 0 < A * base**j - C < n * modulus
        check(valid == (j in js), 'valid == (j in js)')
    return dict(
        n=n,
        branch_input=y,
        tail=list(tail),
        e0=e0,
        base=base,
        A=A,
        C=C,
        modulus=modulus,
        phase=residue,
        phase_period=j_period,
        lower_j=jmin,
        upper_j=jmax,
        accepting_j=js,
        sources=sources,
    )


def power_bound(n, y, R, a=3, b=1):
    """Every accepting branch with <=R further inverses has 1<=j<=J."""
    e0 = minimal_exponent(y, a, b)
    check(
        e0 is not None and R >= 0 and ((a - 2) * n + b > 0),
        'e0 is not None and R >= 0 and ((a - 2) * n + b > 0)',
    )
    period = {3: 2, 5: 4}[a]
    A = (a - 2) * 2**e0 * y
    M = (a - 2) * n + b
    top = ((a ** (R + 1) * M - 1) // 2**R - 2 * b) // A
    J = -1 if top < 1 else (top.bit_length() - 1) // period
    for j in (max(1, J), max(1, J + 1)):
        permitted = 2**R * (A * 2 ** (period * j) + 2 * b) < a ** (R + 1) * M
        check(permitted == (j <= J), 'permitted == (j <= J)')
    return max(0, J)


def greedy_trace(z, n, R, a=3, b=1):
    path, seen = ([], set())
    while True:
        if 0 < z < n:
            return dict(kind='accept', source=z, path=path)
        if z in seen:
            return dict(kind='cycle', source=z, path=path)
        seen.add(z)
        e = minimal_exponent(z, a, b)
        if e is None:
            return dict(kind='dead', source=z, path=path)
        if len(path) == R:
            return dict(kind='depth', source=z, path=path)
        z = (2**e * z - b) // a
        check(z > 0 and z & 1, 'z > 0 and z & 1')
        path.append(e)


def at_branch(n, y, R, a=3, b=1):
    e0 = minimal_exponent(y, a, b)
    check(e0 is not None, 'e0 is not None')
    period = {3: 2, 5: 4}[a]
    J = power_bound(n, y, R, a, b)
    counts = dict(accept=0, cycle=0, dead=0, depth=0)
    successes, longest = ([], 0)
    for j in range(1, J + 1):
        z = (2 ** (e0 + period * j) * y - b) // a
        res = greedy_trace(z, n, R, a, b)
        counts[res['kind']] += 1
        longest = max(longest, len(res['path']))
        if res['kind'] == 'accept':
            r = len(res['path'])
            check(j <= power_bound(n, y, r, a, b), 'j <= power_bound(n, y, r, a, b)')
            exact = family(n, y, res['path'], a, b)
            check(j in exact['accepting_j'], "j in exact['accepting_j']")
            successes.append(
                dict(
                    j=j,
                    source=res['source'],
                    tail=res['path'],
                    exact_phase=exact['phase'],
                    phase_period=exact['phase_period'],
                )
            )
    return dict(
        n=n, y=y, R=R, J=J, counts=counts, longest_tail=longest, successes=successes
    )


def height_caps(n, R, a=3, b=1):
    M = (a - 2) * n + b
    check(M > 0, 'M > 0')
    return [((a**r * M - 1) // 2**r - b) // (a - 2) for r in range(R + 1)]


def search(n, y, R, a=3, b=1, node_cap=2000000):
    caps = height_caps(n, R, a, b)
    if y > caps[R]:
        return dict(complete=True, answer=None, nodes=0, deepest=0)
    todo = deque([(y, 0)])
    parents = {y: None}
    depths, layer_counts = ({y: 0}, [0] * (R + 1))
    layer_counts[0] = 1
    period = {3: 2, 5: 4}[a]
    max_e, max_j = (0, 0)
    while todo:
        u, d = todo.popleft()
        if 0 < u < n:
            path, v = ([], u)
            while parents[v] is not None:
                w, e = parents[v]
                path.append(e)
                v = w
            path.reverse()
            check(len(path) == d, 'len(path) == d')
            return dict(
                complete=True,
                answer=(u, path),
                nodes=len(parents),
                deepest=d,
                layers=layer_counts,
                largest_exponent=max_e,
                largest_branch_power=max_j,
            )
        if d == R:
            continue
        e0 = minimal_exponent(u, a, b)
        if e0 is None:
            continue
        cutoff = (a * caps[R - d - 1] + b) // u
        emax = cutoff.bit_length() - 1 if cutoff > 0 else 0
        for e in range(e0, emax + 1, period):
            v = (2**e * u - b) // a
            check(
                0 < v <= caps[R - d - 1] and v & 1, '0 < v <= caps[R - d - 1] and v & 1'
            )
            max_e, max_j = (max(max_e, e), max(max_j, (e - e0) // period))
            if v in parents:
                check(depths[v] <= d + 1, 'depths[v] <= d + 1')
                continue
            if len(parents) == node_cap:
                return dict(
                    complete=False,
                    answer=None,
                    nodes=len(parents),
                    deepest=d,
                    layers=layer_counts,
                    largest_exponent=max_e,
                    largest_branch_power=max_j,
                )
            parents[v] = (u, e)
            depths[v] = d + 1
            layer_counts[d + 1] += 1
            todo.append((v, d + 1))
    return dict(
        complete=True,
        answer=None,
        nodes=len(parents),
        deepest=max(depths.values()),
        layers=layer_counts,
        largest_exponent=max_e,
        largest_branch_power=max_j,
    )


def brute_forward(n, target, R, a=3, b=1):
    """Independent forward odd-orbit check for small sources."""
    best = None
    for m in range(1, n, 2):
        x = m
        for r in range(R + 1):
            if x == target and (best is None or r < best[0]):
                best = (r, m)
            if r == R:
                break
            x = a * x + b
            check(x > 0, 'x > 0')
            while x % 2 == 0:
                x //= 2
                if x == target and (best is None or r + 1 < best[0]):
                    best = (r + 1, m)
    return best


def valuation(x, p):
    check(x, 'x')
    v = 0
    while x % p == 0:
        v += 1
        x //= p
    return v


def contraction_steps(H):
    """If all odd vertices exceed 1, e>=2 gives x'-1<=(3/4)(x-1)."""
    left, right, h = (2, H - 1, 0)
    if left > right:
        return 0
    while left * 4 <= right * 3:
        left *= 4
        right *= 3
        h += 1
    return h


def run_bound(n, K):
    check(n > 3 and K >= 0, 'n > 3 and K >= 0')
    H = n - 1
    R = contraction_steps(H)
    stages = []
    for _ in range(K):
        ell = (H + 1).bit_length() - 2
        check(ell >= 1, 'ell >= 1')
        newH = 3**ell * (H + 1) // 2**ell - 1
        contraction = contraction_steps(newH)
        R += ell + contraction
        stages.append(
            dict(
                input_height=H,
                expanding_steps=ell,
                output_height=newH,
                contracting_steps=contraction,
                cumulative_steps=R,
            )
        )
        H = newH
    return dict(n=n, K=K, R=R, height=H, stages=stages)


def one_runs(path):
    return sum((e == 1 and (i == 0 or path[i - 1] != 1) for i, e in enumerate(path)))


def one_branch_full_runs(n, h, K, b=1):
    """Decide <=1 branch and <=K expanding runs, without a chain premise.

    If the target is even, its last inverse odd step may end a partial
    halving run; deleting that step leaves an odd-to-odd path, hence the
    extra one in the radius. Using the same extra one for odd targets is
    harmless. Radius exhaustion is complete for this declared run class.
    """
    bound = run_bound(n, K)
    R = bound['R'] + 1
    y, prefix, seen, hits = (h[-1], [], set(), [])
    tested, depth_cuts = (0, 0)
    while len(prefix) <= R and y not in seen:
        if one_runs(prefix) > K:
            break
        if 0 < y < n:
            cert = certify(n, h, (y, tuple(prefix)), 3, b)
            cert['expanding_runs'] = one_runs(prefix)
            hits.append(cert)
            break
        seen.add(y)
        e0 = minimal_exponent(y, 3, b)
        if e0 is None or len(prefix) == R:
            break
        row = at_branch(n, y, R - len(prefix) - 1, 3, b)
        tested += row['J']
        depth_cuts += row['counts']['depth']
        for hit in row['successes']:
            path = prefix + [e0 + 2 * hit['j']] + hit['tail']
            if one_runs(path) <= K:
                cert = certify(n, h, (hit['source'], tuple(path)), 3, b)
                cert['expanding_runs'] = one_runs(path)
                hits.append(cert)
        prefix.append(e0)
        y = (2**e0 * y - b) // 3
    return dict(
        n=n,
        endpoint=h[-1],
        b=b,
        K=K,
        radius=R,
        complete_for_stated_class=True,
        tested_powers=tested,
        prefix_steps=len(prefix),
        tail_depth_cuts=depth_cuts,
        hits=hits,
    )


def one_branch_unpriced(n, y, K, b):
    """Same radius theorem, direct replay, without an original history."""
    R = run_bound(n, K)['R'] + 1
    prefix, seen = ([], set())
    while len(prefix) <= R and y not in seen:
        if one_runs(prefix) > K:
            return False
        if 0 < y < n:
            return True
        seen.add(y)
        e0 = minimal_exponent(y, 3, b)
        if e0 is None or len(prefix) == R:
            return False
        row = at_branch(n, y, R - len(prefix) - 1, 3, b)
        if any(
            (
                one_runs(prefix + [e0 + 2 * hit['j']] + hit['tail']) <= K
                for hit in row['successes']
            )
        ):
            return True
        prefix.append(e0)
        y = (2**e0 * y - b) // 3
    return False


def vp(x, p):
    check(x != 0, 'x != 0')
    r = 0
    while x % p == 0:
        x //= p
        r += 1
    return r


def one_defect(y, a=3, b=1):
    c = 4 * (a - 2) * y + (4 - a) * b
    if c <= 0:
        return None
    r = vp(c, a)
    if r < 2:
        return None
    numerator = (1 << r - 1) * (c // a**r) - b
    if numerator % (a - 2):
        return None
    m = numerator // (a - 2)
    if m <= 0:
        return None
    bits = [1] * (r - 1) + [0, 1]
    h = [m]
    for bit in bits:
        check(h[-1] % 2 == bit, 'h[-1] % 2 == bit')
        h.append(step(h[-1], a, b))
    check(h[-1] == y, 'h[-1] == y')
    return dict(m=m, r=r, history=h)


def original_certificate(n, original, alternate):
    orig, alt = (affine(original), affine(alternate))
    A = (1 << alt['E']) * orig['p']
    B = (1 << alt['E']) * orig['B'] - (1 << orig['E']) * alt['B']
    D = (1 << orig['E']) * alt['p']
    from math import gcd

    g = gcd(gcd(A, B), D)
    A, B, D = (A // g, B // g, D // g)
    check(A * n + B == D * alternate[0], 'A * n + B == D * alternate[0]')
    return dict(
        A=A, B=B, D=D, extra_odd=alt['o'] - orig['o'], extra_twos=alt['E'] - orig['E']
    )
