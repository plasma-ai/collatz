"""Exact tests of bounded signed-scale run matching and H2 envelopes."""
from .checks import require
from fractions import Fraction as F
from .histories import pair, v2, power2
from .returns import source, A, E

def parameters(S, C):
    R = C + 1 + 2 ** S
    H = 0
    while 3 ** H <= 2 ** H * 2 ** S * R:
        H += 1
    return (R, H, (2 * S + 1) * H)

def run_check(rows, S, C):
    R, H, K = parameters(S, C)
    D = len(rows)
    require(all((abs(row[2]) <= S and abs(row[3]) <= C for row in rows)), 'all((abs(row[2]) <= S and abs(row[3]) <= C for row in rows))')
    require(all((row[5] == 1 for row in rows[:-1])), 'all((row[5] == 1 for row in rows[:-1]))')
    rs = [row[3] - 1 + 1 / power2(row[2]) for row in rows]
    require(all((abs(r) <= R for r in rs)), 'all((abs(r) <= R for r in rs))')
    require(all((r == 0 or abs(r) >= F(1, 2 ** S) for r in rs)), 'all((r == 0 or abs(r) >= F(1, 2 ** S) for r in rs))')
    for j, (row, r) in enumerate(zip(rows[:-1], rs)):
        a = row[4]
        require(rs[j + 1] == (3 * r + 2 - 2 ** a) / 2 ** a, 'rs[j + 1] == (3 * r + 2 - 2 ** a) / 2 ** a')
        if r < 0:
            require(rs[j + 1] < 0, 'rs[j + 1] < 0')
        if r == 0 and a > 1:
            require(rs[j + 1] < 0, 'rs[j + 1] < 0')
    zero = [j for j, r in enumerate(rs) if r == 0]
    if zero:
        require(zero == list(range(zero[0], zero[-1] + 1)), 'zero == list(range(zero[0], zero[-1] + 1))')
        j = zero[0]
        require(j <= K, 'j <= K')
        require(D <= v2(rows[j][0] + 1) + K, 'D <= v2(rows[j][0] + 1) + K')
    else:
        require(D <= K, 'D <= K')
        j = 0
    require(j <= K, 'j <= K')
    require(D <= v2(rows[j][0] + 1) + K, 'D <= v2(rows[j][0] + 1) + K')
    return {'D': D, 'witness_j': j, 'original_depth': v2(rows[j][0] + 1), 'zero_states': len(zero), 'K': K}

def binary(n):
    xs = []
    while n != 1:
        xs.append(n)
        n = (3 * n + 1) // 2 if n % 2 else n // 2
    return xs + [1, 2, 1, 2, 1, 2, 1]

def envelope(xs):
    ds = [v2(x + 1) for x in xs]
    scores = [3 * d - 2 * t for t, d in enumerate(ds)]
    best = -10 ** 20
    W = [0] * len(xs)
    for t in range(len(xs) - 1, -1, -1):
        best = max(best, scores[t])
        W[t] = best + 2 * t
    return (ds, scores, W)

def run():
    stats = {'runs_checked': 0, 'runs_with_zero': 0, 'runs_without_zero': 0, 'longest': None, 'proper_merger': {}, 'long_diagonal': [], 'envelope_selection_checks': 0, 'control_center_checks': {}, 'surviving_control_cycles': []}
    for n in range(1, 4000, 2):
        hist = pair(n, 2 * n + 1, 1, cap=1000)
        start = 0
        for j, row in enumerate(hist):
            if row[5] > 1:
                rows = hist[start:j + 1]
                if all((abs(r[2]) <= 4 and abs(r[3]) <= 3 for r in rows)):
                    require(len(rows) == v2(rows[0][1] + 1), 'len(rows) == v2(rows[0][1] + 1)')
                    checked = run_check(rows, 4, 3)
                    stats['runs_checked'] += 1
                    stats['runs_with_zero' if checked['zero_states'] else 'runs_without_zero'] += 1
                    if stats['longest'] is None or checked['D'] > stats['longest']['D']:
                        stats['longest'] = {'n': n, **checked}
                start = j + 1
    for h in [256, 512]:
        aa = (1,) * h + A
        ee = (1,) * h + E
        n = source(aa, ee)
        hist = pair(n, 2 * n + 1, 1, cap=h + 5)
        D = v2(2 * n + 2)
        require(D == h + 2, 'D == h + 2')
        checked = run_check(hist[:D], 4, 3)
        require(checked['D'] > checked['K'], "checked['D'] > checked['K']")
        stats['long_diagonal'].append({'h': h, 'n_bits': n.bit_length(), **checked})
    for n in [3, 27, 59047, 21845, 2 ** 30 - 1, 514176091]:
        xs = binary(n)
        ds, scores, W = envelope(xs)
        for t in range(len(xs) - 6):
            B = W[t]
            if B > 30:
                continue
            J = B // 2 + 1
            if t < J:
                continue
            r = max(range(t - J, t), key=lambda i: scores[i])
            require(all((scores[r] >= scores[u] for u in range(r, len(xs)))), 'all((scores[r] >= scores[u] for u in range(r, len(xs))))')
            require(ds[r] <= B // 3 + J, 'ds[r] <= B // 3 + J')
            stats['envelope_selection_checks'] += 1
    n = 1232715743494143
    y = 2 * n + 1
    dx, sx, Wx = envelope(binary(n))
    dy, sy, Wy = envelope(binary(y))
    S, C, s0 = (4, 3, 1)
    _, _, K = parameters(S, C)
    checked = 0
    for t in range(min(len(Wx), len(Wy) - s0 - S) - 6):
        u = t + s0 + S
        require(Wy[u] <= Wx[t] + 5 * K + 4 * S, 'Wy[u] <= Wx[t] + 5 * K + 4 * S')
        checked += 1
    stats['proper_merger'] = {'source': n, 'H': parameters(S, C)[1], 'K': K, 'envelope_pairs': checked, 'max_envelope_difference': max((Wy[t + s0 + S] - Wx[t] for t in range(checked)))}
    for multiplier, offset in [(3, 1), (3, -1), (5, 1)]:
        c = F(offset, multiplier - 2)
        checks = 0
        for x in range(1, 65, 2):
            for y in range(1, 65, 2):
                for s in range(-4, 5):
                    row = pair(x, y, s, A=multiplier, b=offset, cap=1)[0]
                    if row[5] != 1:
                        continue
                    r = row[3] - c + c / power2(s)
                    rp = row[6] - c + c / power2(row[7])
                    require(rp == (multiplier * r + c * (2 - 2 ** row[4])) / 2 ** row[4], 'rp == (multiplier * r + c * (2 - 2 ** row[4])) / 2 ** row[4]')
                    if row[4] == 1:
                        require(rp == F(multiplier, 2) * r, 'rp == F(multiplier, 2) * r')
                    if c * r < 0:
                        require(c * rp < 0, 'c * rp < 0')
                    if r == 0 and row[4] > 1:
                        require(c * rp < 0, 'c * rp < 0')
                    checks += 1
        stats['control_center_checks'][f'{multiplier}x{offset:+}'] = checks
    for multiplier, offset, x, y in [(3, -1, 5, 7), (5, 1, 13, 33)]:
        rows = pair(x, y, 0, A=multiplier, b=offset, cap=12)
        stats['surviving_control_cycles'].append({'map': f'{multiplier}x{offset:+}', 'initial_pair': [x, y], 'max_abs_s': max((abs(r[2]) for r in rows)), 'max_abs_q': max((abs(r[3]) for r in rows)), 'states': sorted({r[0] for r in rows})})
    return stats
