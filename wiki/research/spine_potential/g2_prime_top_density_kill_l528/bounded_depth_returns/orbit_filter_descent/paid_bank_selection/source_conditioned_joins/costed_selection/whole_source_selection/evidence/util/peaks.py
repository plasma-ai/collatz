"""Exact unit-shadow peak inequalities and native controls. Finite tests exercise the stated domains; the all-parameter argument is in L11814."""
from fractions import Fraction
import whole_source_mixed as inv

def floor_log(x, base):
    if not (x >= 1 and base > 1):
        raise AssertionError('x >= 1 and base > 1')
    k, p = (0, Fraction(1))
    while p * base <= x:
        p *= base
        k += 1
    return k

def shadow_prefix_check(n, v, K, q=3):
    if not (n > 1 and (n - 1) % q ** v == 0):
        raise AssertionError('n > 1 and (n - 1) % q ** v == 0')
    M = K * n
    R = Fraction(M - 1, n - 1)
    cycle_odds, cycle_slope = (1, Fraction(4, 3)) if q == 3 else (2, Fraction(32, 25))
    bound = R.numerator // R.denominator - 1 + cycle_odds * floor_log(R, cycle_slope)
    stack = [(n, 0, Fraction(1), Fraction(0), Fraction(1))]
    seen = set()
    largest_odds, states = (0, 0)
    while stack:
        y, a, alpha, beta, z = stack.pop()
        key = (y, a)
        if key in seen:
            continue
        seen.add(key)
        states += 1
        if not y == alpha * (n - 1) + z == alpha * n + beta:
            raise AssertionError('y == alpha * (n - 1) + z == alpha * n + beta')
        if not (z == alpha + beta and z.denominator == 1 and (z >= 1)):
            raise AssertionError('z == alpha + beta and z.denominator == 1 and (z >= 1)')
        if not z <= alpha <= R:
            raise AssertionError('z <= alpha <= R')
        if not a <= bound:
            raise AssertionError('a <= bound')
        if not y >= n:
            raise AssertionError('y >= n')
        largest_odds = max(largest_odds, a)
        if a == v:
            continue
        for yy, bit in inv.predecessors(y, q, 1):
            if yy > M:
                continue
            if bit:
                aa, bb = (2 * alpha / q, (2 * beta - 1) / q)
                zz = (2 * z - 1) / q
                if not (zz.denominator == 1 and zz > 0):
                    raise AssertionError('zz.denominator == 1 and zz > 0')
            else:
                aa, bb, zz = (2 * alpha, 2 * beta, 2 * z)
            stack.append((yy, a + bit, aa, bb, zz))
    return dict(n=n, q=q, v=v, K=K, R=str(R), bound=bound, maximum_prefix_odds=largest_odds, states=states, first_vth_odd_reachable=largest_odds == v, excludes_paid_paths_under_cap=v > bound)

def paid_family(v):
    B = 3 ** (v - 1)
    a = 1
    while 3 ** a <= 2 ** (a + B):
        a += 1
    u = (3 * 2 ** B + 1) * pow(3 ** a, -1, 2 ** (B + 4)) % 2 ** (B + 4)
    n = (3 ** a * u - 1) // 2 ** B
    m = 2 ** a * u - 1
    if not (0 < m < n and (n - 1) % 3 ** v == 0):
        raise AssertionError('0 < m < n and (n - 1) % 3 ** v == 0')
    xs = [m]
    for bit in '1' * a + '0' * B:
        if not xs[-1] & 1 == int(bit):
            raise AssertionError('xs[-1] & 1 == int(bit)')
        xs.append(inv.step(xs[-1]))
    if not xs[-1] == n:
        raise AssertionError('xs[-1] == n')
    M = max(xs)
    if not M == 2 ** B * n:
        raise AssertionError('M == 2 ** B * n')
    R = Fraction(M - 1, n - 1)
    bound = R.numerator // R.denominator - 1 + floor_log(R, Fraction(4, 3))
    if not v <= bound:
        raise AssertionError('v <= bound')
    alpha, beta, a_seen = (Fraction(1), Fraction(0), 0)
    shadow = [1]
    for y, z in zip(reversed(xs[1:]), reversed(xs[:-1])):
        if z == 2 * y:
            alpha, beta = (2 * alpha, 2 * beta)
        else:
            if not (2 * y - 1) % 3 == 0:
                raise AssertionError('(2 * y - 1) % 3 == 0')
            alpha, beta = (2 * alpha / 3, (2 * beta - 1) / 3)
            a_seen += 1
        zz = alpha + beta
        if a_seen <= v:
            if not (zz.denominator == 1 and zz >= 1):
                raise AssertionError('zz.denominator == 1 and zz >= 1')
            if not z == alpha * (n - 1) + zz:
                raise AssertionError('z == alpha * (n - 1) + zz')
            shadow.append(int(zz))
        if a_seen == v:
            break
    if not a_seen == v:
        raise AssertionError('a_seen == v')
    return dict(v=v, B=B, a=a, u=u, n=n, m=m, peak=M, shadow_prefix=shadow)

def before_descent_check(n, v, K):
    if not (n % 16 == 3 and (n - 1) % 3 ** v == 0 and (K >= 3)):
        raise AssertionError('n % 16 == 3 and (n - 1) % 3 ** v == 0 and (K >= 3)')
    xs, _, _ = inv.source(n, 4)
    if not (xs[4] < n and all((y >= n for y in xs[:4]))):
        raise AssertionError('xs[4] < n and all((y >= n for y in xs[:4]))')
    M = K * n
    if not max(xs[:4]) <= M:
        raise AssertionError('max(xs[:4]) <= M')
    R = Fraction(M - 1, n - 1)
    B = int(Fraction(14, 9) * R)
    bound = max(B - 2, int(R) - 1 + floor_log(R, Fraction(4, 3)))
    stack = [(xs[3], 0, Fraction(9, 8), Fraction(7, 4), 0)]
    seen = set()
    maximum_odds = 0
    while stack:
        y, A, alpha, beta, L = stack.pop()
        if (y, A) in seen:
            continue
        seen.add((y, A))
        if not (y == alpha * (n - 1) + beta and y >= n):
            raise AssertionError('y == alpha * (n - 1) + beta and y >= n')
        if L >= 3:
            if not (beta.denominator == 1 and beta >= 1):
                raise AssertionError('beta.denominator == 1 and beta >= 1')
            if not beta / alpha <= Fraction(14, 9):
                raise AssertionError('beta / alpha <= Fraction(14, 9)')
            if not (alpha <= R and beta <= B):
                raise AssertionError('alpha <= R and beta <= B')
        maximum_odds = max(maximum_odds, A)
        if A == v + 2:
            continue
        for z, bit in inv.predecessors(y, 3, 1):
            if z > M:
                continue
            if bit:
                aa, bb = (2 * alpha / 3, (2 * beta - 1) / 3)
            else:
                aa, bb = (2 * alpha, 2 * beta)
            stack.append((z, A + bit, aa, bb, L + 1))
    if v > bound:
        if not maximum_odds < v + 2:
            raise AssertionError('maximum_odds < v + 2')
    return dict(v=v, n=n, K=K, R=str(R), B=B, bound=bound, maximum_inverse_odds=maximum_odds, states=len(seen), excludes_all_paid_joins_at_t_less_than_4=v > bound)

def full_envelope(z):
    h = z.bit_length()
    if not z + 1 <= 2 ** h:
        raise AssertionError('z + 1 <= 2 ** h')
    x, maximum = (z, 0)
    for j in range(15 * h):
        d = (x + 1 & -(x + 1)).bit_length() - 1
        maximum = max(maximum, 3 * d - 2 * j)
        x = inv.step(x)
    return maximum

def checks():
    prefix_tests = []
    for q in (3, 5):
        for v in (1, 2, 4, 8, 16, 32):
            n = 1 + 2 * q ** v
            for K in (1, 2, 4, 8):
                row = shadow_prefix_check(n, v, K, q)
                if row['excludes_paid_paths_under_cap']:
                    if not not row['first_vth_odd_reachable']:
                        raise AssertionError("not row['first_vth_odd_reachable']")
                prefix_tests.append(row)
    family = [paid_family(v) for v in range(1, 7)]
    before_descent = []
    for v in (2, 4, 8, 16, 32):
        modulus = 3 ** v
        h = 2 * pow(modulus, -1, 16) % 16
        n = 1 + modulus * h
        for K in (3, 4, 8):
            before_descent.append(before_descent_check(n, v, K))
    sixth = family[-1]
    sixth['full_depth_envelope'] = full_envelope(sixth['n'])
    sixth['full_depth_envelope_next'] = full_envelope(inv.step(sixth['n']))
    before_descent.append(before_descent_check(sixth['n'], 6, 3))
    minus = []
    for v in (1, 2, 4, 8, 16, 32):
        n = 1 + 2 * 3 ** v
        m = (2 * n + 1) // 3
        if not (0 < m < n and inv.step(m, 3, -1) == n):
            raise AssertionError('0 < m < n and inv.step(m, 3, -1) == n')
        if not Fraction(2, 3) * (n - 1) + 1 == m:
            raise AssertionError('Fraction(2, 3) * (n - 1) + 1 == m')
        minus.append(dict(v=v, n=n, m=m, peak=n, word='1'))
    data = dict(prefix_tests=prefix_tests, paid_family=family, before_descent_tests=before_descent, minus_three_counterexamples=minus)
    return data
