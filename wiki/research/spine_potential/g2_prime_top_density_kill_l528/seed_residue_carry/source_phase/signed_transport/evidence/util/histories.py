"""Exact first tests for signed-carry repairs; finite histories only."""
from .checks import require
from fractions import Fraction as F

def v2(z):
    require(z, 'z')
    z = abs(z)
    return (z & -z).bit_length() - 1

def power2(k):
    return F(2 ** k) if k >= 0 else F(1, 2 ** (-k))

def pair(x, y, s=0, A=3, b=1, cap=1000):
    ans = []
    for j in range(cap):
        q = y / power2(s) - x
        a, e = (v2(A * x + b), v2(A * y + b))
        nx, ny = (A * x + b >> a, A * y + b >> e)
        ns = s + a - e
        nq = ny / power2(ns) - nx
        require(nq == (A * q - b + b / power2(s)) / 2 ** a, 'nq == (A * q - b + b / power2(s)) / 2 ** a')
        ans.append((x, y, s, q, a, e, nq, ns))
        x, y, s = (nx, ny, ns)
        if x == 1 and y == 1:
            break
    return ans

def run():
    stats = {}
    controls = {}
    for A, b in [(3, 1), (3, -1), (5, 1)]:
        checks = 0
        examples = []
        for x in range(1, 130, 2):
            for y in range(1, 130, 2):
                for s in range(-8, 9):
                    q = F(y) / power2(s) - x
                    if abs(q) > 8:
                        continue
                    row = pair(x, y, s, A, b, cap=1)[0]
                    _, _, _, _, a, _, nq, _ = row
                    if abs(nq) <= 8 and s < 0:
                        C = max(abs(q), abs(nq))
                        require(2 ** (-s) <= (C + 1) * (A * C + 1), '2 ** (-s) <= (C + 1) * (A * C + 1)')
                        checks += 1
                        if len(examples) < 2:
                            examples.append(row)
        controls[f'{A}x{b:+}'] = {'lower_scale_checks': checks, 'examples': examples}
    stats['controls'] = controls
    segments = 0
    transitions = 0
    crossings = []
    for n in range(1, 12000, 2):
        hist = pair(n, 8 * n + 15, 3, cap=300)
        start = None
        mult = F(1)
        for x, y, s, q, a, e, nq, ns in hist:
            if q < 0 and s >= 0:
                if start is None:
                    start = -q
                    mult = F(1)
                    segments += 1
                require(-q >= start * mult, '-q >= start * mult')
                require(-nq >= -q * F(3, 2 ** a), '-nq >= -q * F(3, 2 ** a)')
                transitions += 1
                mult *= F(3, 2 ** a)
            else:
                start = None
            if s >= 0 and ns < 0 and (len(crossings) < 8):
                crossings.append({'n': n, 'row': (x, y, s, q, a, e, nq, ns)})
        C = max([F(1)] + [abs(r[3]) for r in hist] + [abs(hist[-1][6])])
        for row in hist:
            if row[2] < 0:
                require(2 ** (-row[2]) <= (C + 1) * (3 * C + 1), '2 ** (-row[2]) <= (C + 1) * (3 * C + 1)')
    stats['negative_growth'] = {'segments': segments, 'steps': transitions, 'orientation_crossings': crossings}
    for n in [1, 3, 27, 59047, 514176091, (4 ** 8 - 1) // 3, 2 ** 30 - 1]:
        hist = pair(n, 8 * n + 15, 3, cap=1000)
        C = max((abs(r[3]) for r in hist))
        stats[f'pair_{n}'] = {'steps': len(hist), 'last_states': hist[-1][:2], 'min_s': min((r[2] for r in hist)), 'max_s': max((r[2] for r in hist)), 'max_abs_q': C, 'scale_sign_changes': sum(((r[2] >= 0) != (r[7] >= 0) for r in hist))}
    diagonals = []
    for k in [1, 2, 3]:
        for h in [8, 32, 128]:
            y = 2 ** h - 1
            x = 2 ** k * (y + 1) - 1
            hist = pair(x, y, -k, cap=h - 1)
            require(all((r[2] == -k and r[3] == 1 - 2 ** k and (r[4:6] == (1, 1)) for r in hist)), 'all((r[2] == -k and r[3] == 1 - 2 ** k and (r[4:6] == (1, 1)) for r in hist))')
            diagonals.append({'k': k, 'h': h, 'fixed_q': 1 - 2 ** k, 'steps': len(hist)})
    stats['negative_orientation_plateaus'] = diagonals
    return stats
