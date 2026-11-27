"""Exact source-qualified denominator-73 construction and controls."""
from .check_support import need, output_path
from fractions import Fraction as F
from itertools import product
import json
from .native import original

def native(g, N):
    values = [g]
    digits = []
    for _ in range(N):
        if g % 8 not in (0, 7):
            break
        e = int(g % 8 == 7)
        g = (9 * g + e) // 8
        digits.append(e)
        values.append(g)
    return (values, digits)

def tile_pair(w):
    return all((w[t] == w[t + 1] for t in range(0, len(w) - 1, 2)))

def tile_zero_double(w):
    t = 0
    while t < len(w):
        if w[t] == 0:
            t += 1
        elif t + 1 == len(w):
            return True
        elif w[t + 1] == 1:
            t += 2
        else:
            return False
    return True

def nonnegative_domain(k, e):
    d = len(k) - 1
    if not d:
        return all((digit % k[0] == 0 and digit // k[0] in (0, 1) for digit in e))
    for initial in product((0, 1), repeat=d):
        eta = list(initial)
        for t, digit in enumerate(e):
            value = digit - sum((k[j] * eta[t + j] for j in range(d)))
            if value % k[d] or value // k[d] not in (0, 1):
                break
            eta.append(value // k[d])
        else:
            return True
    return False

def main():
    runs = [3, 4, 2, 3, 5, 2, 4, 3, 2, 5, 3, 4, 2, 4, 5, 3, 2, 3, 4, 5, 2, 4, 3, 5]
    eta = [t % 2 for t, a in enumerate(runs) for _ in range(a)]
    N = len(eta) - 2
    need(all((eta[t:t + 3] not in ([0, 1, 0], [1, 0, 1]) for t in range(N))), 'all((eta[t:t + 3] not in ([0, 1, 0], [1, 0, 1]) for t in range(N)))')
    e = [eta[t] - eta[t + 1] + eta[t + 2] for t in range(N)]
    a = original(eta)
    baseg = a[0] - a[1] + a[2]
    lift = (8 - baseg) * pow(73 * 8 ** N, -1, 17) % 17
    a = [value + lift * 9 ** t * 8 ** (N + 2 - t) for t, value in enumerate(a)]
    g = [a[t] - a[t + 1] + a[t + 2] for t in range(N + 1)]
    need(g[0] > a[0] > 0, 'g[0] > a[0] > 0')
    need(all((8 * g[t + 1] == 9 * g[t] + e[t] for t in range(N))), 'all((8 * g[t + 1] == 9 * g[t] + e[t] for t in range(N)))')
    need(all((73 * a[t] == 64 * g[t] - eta[t] - 8 * eta[t + 1] for t in range(N + 1))), 'all((73 * a[t] == 64 * g[t] - eta[t] - 8 * eta[t + 1] for t in range(N + 1)))')
    carries = [-eta[t] - 8 * eta[t + 1] for t in range(N + 1)]
    need(all((8 * carries[t + 1] == 9 * carries[t] + 73 * eta[t] - 64 * e[t] for t in range(N))), 'all((8 * carries[t + 1] == 9 * carries[t] + 73 * eta[t] - 64 * e[t] for t in range(N)))')
    need(set(carries) == {0, -1, -8, -9}, 'set(carries) == {0, -1, -8, -9}')
    need(g[0] % 73 == 0 and a[0] == 64 * g[0] // 73, 'g[0] % 73 == 0 and a[0] == 64 * g[0] // 73')
    need(g[0] % 17 == 8, 'g[0] % 17 == 8')
    need(g[0] // 8 > 8 ** (N - 1), 'g[0] // 8 > 8 ** (N - 1)')
    tests = []
    for s in range(N):
        gs = g[s]
        for u, offset, kind in ((1, -8, 'pairs'), (8, 0, 'zero_double'), (9, 0, 'zero_double')):
            num = u * gs + offset
            if num <= 0 or num % 17:
                continue
            h = num // 17
            if h >= g[0]:
                continue
            allowed = tile_pair(e[s:]) if kind == 'pairs' else tile_zero_double(e[s:])
            tests.append(dict(start=s, u=u, root=h, prefix_compatible=allowed))
            need(not allowed, 'not allowed')
    need(not tile_pair(e) and (not tile_zero_double(e)), 'not tile_pair(e) and (not tile_zero_double(e))')
    need(tests and tests[0]['start'] == 0 and (tests[0]['u'] == 1), "tests and tests[0]['start'] == 0 and (tests[0]['u'] == 1)")
    need((9 ** 25 - 17 * 8 ** 25) * g[0] >= 8 ** 26, '(9 ** 25 - 17 * 8 ** 25) * g[0] >= 8 ** 26')
    need(8 * 9 ** 7 >= 17 * 8 ** 7, '8 * 9 ** 7 >= 17 * 8 ** 7')
    need(9 * 9 ** 6 >= 17 * 8 ** 6, '9 * 9 ** 6 >= 17 * 8 ** 6')
    nonnegative = []
    for tail in product(range(4), repeat=6):
        for a0 in range(1, 5 - sum(tail)):
            k = [a0, *tail]
            while k[-1] == 0:
                k.pop()
            if k != [1]:
                nonnegative.append((k, nonnegative_domain(k, e)))
    need(len(nonnegative) == 119, 'len(nonnegative) == 119')
    need(not any((ok for k, ok in nonnegative)), 'not any((ok for k, ok in nonnegative))')
    edges = []
    for x in (0, 1):
        for y in (0, 1):
            for z in (0, 1):
                digit = x - y + z
                if digit in (0, 1):
                    c = -x - 8 * y
                    cp = -y - 8 * z
                    need(8 * cp == 9 * c + 73 * x - 64 * digit, '8 * cp == 9 * c + 73 * x - 64 * digit')
                    edges.append((c, digit, x, cp))
    controls = []
    for mult, offset, seed in ((3, -1, 1), (3, -1, 5), (3, -1, 17), (5, 1, 1), (5, 1, 13), (5, 1, 17)):
        x = seed
        seen = {}
        path = []
        for _ in range(1000):
            if x in seen:
                cycle = path[seen[x]:]
                need(x == seed, 'x == seed')
                controls.append(dict(multiplier=mult, offset=offset, cycle=cycle))
                break
            seen[x] = len(path)
            path.append(x)
            x = x // 2 if x % 2 == 0 else (mult * x + offset) // 2
        else:
            raise AssertionError('control did not close')
    for y in range(1, 10000):
        pred = [(8 * y - d) // 9 for d in (0, 1) if 8 * y - d > 0 and (8 * y - d) % 9 == 0]
        need(len(pred) <= 1, 'len(pred) <= 1')
        for x in pred:
            vals, digs = native(x, 1)
            need(len(digs) == 1 and vals[-1] == y and (x < y), 'len(digs) == 1 and vals[-1] == y and (x < y)')
    result = dict(input_source=g[0], output_source=a[0], input_digits=''.join(map(str, e)), output_digits=''.join(map(str, eta)), input_length=N, edges=edges, denominator17_tests=tests, control_cycles=controls, lift=lift, nonnegative_bank_excluded=len(nonnegative), all_retained_kernel_windows_unaffordable=True, source_residue73=g[0] % 73, original_price=str(F(a[0], g[0])))
    with open(output_path(__file__), 'w') as stream:
        json.dump(result, stream, indent=2)
