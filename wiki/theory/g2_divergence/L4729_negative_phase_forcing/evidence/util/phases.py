"""Exact finite spike, precision, source-boundary and forcing checks."""
from collections import Counter
from fractions import Fraction as F
from .checks import require

def v2(n):
    require(n, 'n')
    if isinstance(n, F):
        return v2(n.numerator) - v2(n.denominator)
    n = abs(n)
    return (n & -n).bit_length() - 1

def two(s):
    return F(2 ** s) if s >= 0 else F(1, 2 ** (-s))

def step(x, A=3, b=1):
    e = v2(A * x + b)
    return ((A * x + b) // 2 ** e, e)

def phase(x, K, h, A=3, b=1):
    """One fixed positive pair: y=2^h*x+K; reference is the signed K."""
    x0 = x
    y, z, s, E, L, r = (2 ** h * x + K, K, h, 0, 0, 0)
    require(y > 0 and y % 2 and (x > 0) and x % 2 and K % 2, 'y > 0 and y % 2 and (x > 0) and x % 2 and K % 2')
    while True:
        zz, e = step(z, A, b)
        require(y - z == A ** r * 2 ** (h - E) * x0, 'y - z == A ** r * 2 ** (h - E) * x0')
        require(s == h + L - E, 's == h + L - E')
        if E + e >= h:
            return {'K': K, 'h': h, 'r': r, 'precision': h - E, 'scale': s, 'next_reference_e': e, 'next_actual_e': step(y, A, b)[1]}
        xx, a = step(x, A, b)
        yy, ey = step(y, A, b)
        require(ey == e, 'ey == e')
        x, y, z = (xx, yy, zz)
        E, L, r = (E + e, L + a, r + 1)
        s += a - e

def signed_class(K, A, b, max_steps=2000):
    seen, order = ({}, [])
    for r in range(max_steps):
        if K in seen:
            cyc = order[seen[K]:]
            return 'cycle:' + ','.join(map(str, sorted(cyc)))
        seen[K] = r
        order.append(K)
        K, _ = step(K, A, b)
        if abs(K).bit_length() > 4096:
            return 'unclassified:4096-bit cutoff'
    return 'unclassified:2000-step cutoff'

def spikes(A, b, C=64, S=6):
    M = A * C + 1 + 2 ** S
    bound = S + M.bit_length() - 1
    count, states, infeasible, zero = (0, 0, 0, 0)
    keys, sampled = (set(), [])
    for s in range(-S, S + 1):
        den = 2 ** max(s, 0)
        start = -C * den
        if s:
            start += 1
        for num in range(start, C * den + 1, 2):
            q = F(num, den)
            N = A * q - b + b / two(s)
            if N == 0:
                zero += 1
                continue
            t = v2(N)
            K = N / two(t)
            require(K.denominator == 1 and K.numerator % 2, 'K.denominator == 1 and K.numerator % 2')
            K = int(K)
            admissible = False
            for a in range(bound + 1, bound + 41):
                X = b * pow(pow(2, a, A), -1, A) % A
                if X % 2 == 0:
                    X += A
                x = (2 ** a * X - b) // A
                yf = two(s) * (x + q)
                if yf.denominator != 1 or int(yf) % 2 == 0:
                    continue
                y = int(yf)
                require(x > 0 and y > 0 and x % 2, 'x > 0 and y > 0 and x % 2')
                xx, ax = step(x, A, b)
                yy, e = step(y, A, b)
                require(xx == X and ax == a, 'xx == X and ax == a')
                ns = s + a - e
                require(ns == a - t and ns > 0, 'ns == a - t and ns > 0')
                require(yy - 2 ** ns * xx == K, 'yy - 2 ** ns * xx == K')
                require(F(K, 2 ** ns) == N / 2 ** a, 'F(K, 2 ** ns) == N / 2 ** a')
                count += 1
                admissible = True
            if admissible:
                states += 1
                keys.add(K)
            else:
                infeasible += 1
    classes = Counter((signed_class(K, A, b) for K in keys))
    for K in sorted(keys):
        h = max(16, abs(K).bit_length() + 2)
        row = phase(3, K, h, A, b)
        if len(sampled) < 3:
            sampled.append(row)
    return {'state_count': states, 'spike_checks': count, 'incompatible_states': infeasible, 'zero_numerators': zero, 'distinct_signed_K': len(keys), 'max_abs_K': max(map(abs, keys)), 'signed_classification': dict(classes), 'phase_examples': sampled}

def shallow_spikes():
    rows = []
    for h in [1, 3, 10, 40]:
        for k in [1, 2, 5]:
            n = 1
            exponents = []
            for _ in range(k):
                r = next((r for r in range(6) if 2 ** r * n % 9 == 4))
                a = 6 * h + r
                require((2 ** a * n - 1) % 3 == 0, '(2 ** a * n - 1) % 3 == 0')
                n = (2 ** a * n - 1) // 3
                require(n % 3 == 1, 'n % 3 == 1')
                exponents.append(a)
            x = n
            for a in reversed(exponents):
                require(v2(x + 1) == 1, 'v2(x + 1) == 1')
                x, ax = step(x)
                require(ax == a, 'ax == a')
            require(x == 1, 'x == 1')
            rows.append({'exponents': list(reversed(exponents)), 'number_of_spikes': k, 'source': n})
    return rows

def complete_histories():
    result = []
    for n in [1, 3, 27, (4 ** 8 - 1) // 3, 2 ** 30, 7291, 1232715743494143, 2465431486988287, 973997624489199]:
        x = n
        steps = 0
        max_depth = 0
        while x != 1:
            max_depth = max(max_depth, v2(x + 1))
            x = (3 * x + 1) // 2 if x % 2 else x // 2
            steps += 1
            require(steps < 100000, 'steps < 100000')
        result.append({'source': n, 'shortcut_steps_to_1': steps, 'maximum_depth': max(1, max_depth)})
    return result

def forcing_budget():
    rows = []
    C = 64
    for X in [1, 3, 27, 7291]:
        for h in [8, 32, 128]:
            x, y, s, P, S, delta = (X, 2 ** h * X - 1, h, F(1), F(0), F(1))
            first_exit = None
            checked = 0
            for r in range(h - 1):
                q = F(y) / two(s) - x
                require(q == -1 / two(s) - P * S, 'q == -1 / two(s) - P * S')
                if abs(q) > C:
                    first_exit = r
                    break
                if r:
                    require(P <= 3 * C, 'P <= 3 * C')
                    require(r <= 1 + 9 * C * C / delta, 'r <= 1 + 9 * C * C / delta')
                    checked += 1
                S += 1 / (3 * P)
                x, a = step(x)
                y, e = step(y)
                require(e == 1, 'e == 1')
                s += a - e
                P *= F(3, 2 ** a)
                delta = min(delta, P)
            rows.append({'X': X, 'h': h, 'cap': C, 'tested_negative_phase_states': checked, 'first_cap_exit': first_exit, 'finite_prefix_minimum_P': str(delta)})
    return rows

def run():
    result = {"spikes": {f"{A}x{b:+}": spikes(A, b)
                          for A, b in [(3, 1), (3, -1), (5, 1)]}}
    result["scale_is_not_precision"] = [phase(1, -1, h) for h in [3, 8, 32, 128]]
    result["source_dependent_exit"] = [dict(x=x, **phase(x, -1, 3))
                                       for x in [1, 3, 5, 7, 27]]
    result["arbitrary_shallow_spikes"] = shallow_spikes()
    result["complete_histories"] = complete_histories()
    result["forcing_budget"] = forcing_budget()
    return result
