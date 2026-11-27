"""Independent exact finite rank construction and original-source controls."""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json
import sys
HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[5]

def trace(n, H=4000, A=3, c=1):
    x, P, Q = (n, 1, 1)
    rows = [(0, x, P, Q)]
    for u in range(1, H + 1):
        if x & 1:
            x = (A * x + c) // 2
            P *= A
        else:
            x //= 2
        Q *= 2
        rows.append((u, x, P, Q))
        if P < Q:
            return rows
    return rows

def rank_small(N):
    table = (HERE / 'output/omin.csv').read_text().splitlines()
    if not len(table) == 4000:
        raise AssertionError('len(table) == 4000')
    for line in table:
        u, o = map(int, line.split(','))
        if not 3 ** (o - 1) < 2 ** u < 3 ** o:
            raise AssertionError('3 ** (o - 1) < 2 ** u < 3 ** o')
    D = [0] * (N + 1)
    for n in range(1, N + 1):
        rows = trace(n)
        if not rows[-1][2] < rows[-1][3]:
            raise AssertionError('rows[-1][2] < rows[-1][3]')
        minP, minQ = (0, 1)
        for u, m, P, Q in rows[1:]:
            if P < Q:
                break
            if not minP or P * minQ < minP * Q:
                minP, minQ = (P, Q)
                if not m > n:
                    raise AssertionError('m > n')
                if m <= N:
                    D[m] = max(D[m], D[n] + 1)
    got = [int(line.split(',')[1]) for line in (HERE / 'output/rank_small.csv').read_text().splitlines()]
    if not got == D[1:]:
        raise AssertionError('got == D[1:]')
    if not D[2308] == 16:
        raise AssertionError('D[2308] == 16')
    if not all((8 ** D[m] <= 5 ** D[m] * (m + 1) for m in range(1, N + 1))):
        raise AssertionError('all((8 ** D[m] <= 5 ** D[m] * (m + 1) for m in range(1, N + 1)))')
    return {'N': N, 'max_depth': max(D), 'exact_cpp_agreement': True}

def five_control():
    tr = trace(7, 4000, A=5)
    stack = []
    for u, x, P, Q in tr:
        if P < Q:
            break
        while stack and stack[-1][2] * Q > P * stack[-1][3]:
            stack.pop()
        stack.append((u, x, P, Q))
        N = len(stack) - 1
        if 8 ** N > 3 ** N * (x + 1):
            if not stack[0][0] == 0:
                raise AssertionError('stack[0][0] == 0')
            for a, b in zip(stack, stack[1:]):
                lam = F(b[2] * a[3], b[3] * a[2])
                if not (1 < lam <= F(5, 2) and a[1] < b[1]):
                    raise AssertionError('1 < lam <= F(5, 2) and a[1] < b[1]')
                if not all((F(tr[t][2] * a[3], tr[t][3] * a[2]) > lam for t in range(a[0] + 1, b[0]))):
                    raise AssertionError('all((F(tr[t][2] * a[3], tr[t][3] * a[2]) > lam for t in range(a[0] + 1, b[0])))')
            return {'m': 7, 'u': u, 'x': str(x), 'N': N, 'q': '8/3', 'chain': [[a[0], str(a[1])] for a in stack], 'strict_price_failure': True}
    raise AssertionError('expected finite native-five control missing')

def negative_control():
    rows = trace(-5, 3)
    if [row[1] for row in rows] != [-5, -7, -10, -5]:
        raise AssertionError('native negative 110 cycle')
    _, z, P, Q = rows[-1]
    B = Q * z - P * (-5)
    if (P, Q, B) != (9, 8, 5) or (P - Q) * z + B != 0:
        raise AssertionError('positive terminal payment must vanish on negative control')
    return {'source': -5, 'endpoint': z, 'P': P, 'Q': Q, 'B': B,
            'terminal_payment': (P - Q) * z + B}

def edge(n, m, k):
    rows = trace(n, k)
    if not (len(rows) == k + 1 and rows[-1][1] == m):
        raise AssertionError('len(rows) == k + 1 and rows[-1][1] == m')
    _, _, P, Q = rows[-1]
    if not (P > Q and all((p * Q > P * q for _, _, p, q in rows[1:-1]))):
        raise AssertionError('P > Q and all((p * Q > P * q for _, _, p, q in rows[1:-1]))')
    if not F(P, Q) <= F(3, 2):
        raise AssertionError('F(P, Q) <= F(3, 2)')
    return {'n': n, 'm': m, 'u': k, 'lambda': str(F(P, Q)), 'word': ''.join((str(x & 1) for _, x, _, _ in rows[:-1]))}

def chain_witness():
    vertices = [27, 31, 47, 71, 91, 103, 155, 167, 251, 283, 319, 479, 719, 911, 1367, 2051, 2308]
    times = [3, 1, 1, 6, 3, 1, 11, 1, 3, 3, 1, 1, 6, 1, 1, 3]
    rows = [edge(a, b, k) for a, b, k in zip(vertices, vertices[1:], times)]
    term = F(1)
    partial = term
    for j in range(1, 15):
        term *= F(8, j)
        partial += term
    if not partial > 2309:
        raise AssertionError('partial > 2309')
    if not 8 ** 16 < 5 ** 16 * 2309:
        raise AssertionError('8 ** 16 < 5 ** 16 * 2309')
    if not 13 ** 16 > 8 ** 16 * 2309:
        raise AssertionError('13 ** 16 > 8 ** 16 * 2309')
    return {'edges': rows, 'exp8_lower': str(partial), 'refutes_D_le_2log': True, 'refutes_13_over_8_C1': True}

def finite_potential_countermodels():
    rows = []
    for K in (3, 4, 8, 16, 32, 64):
        M = 6 ** K
        n, m = (8 * M - 5, 9 * M - 5)
        r = edge(n, m, 3)
        if not (m - n) % M == 0:
            raise AssertionError('(m - n) % M == 0')
        if not (n + 1) % 8 == (m + 1) % 8 == 4:
            raise AssertionError('(n + 1) % 8 == (m + 1) % 8 == 4')
        if not (n + 1) % 3 == (m + 1) % 3 == 2:
            raise AssertionError('(n + 1) % 3 == (m + 1) % 3 == 2')
        if not 5 * (m + 1) < 8 * (n + 1):
            raise AssertionError('5 * (m + 1) < 8 * (n + 1)')
        rows.append({'K': K, 'M': str(M), 'n': str(n), 'm': str(m), 'word': r['word'], 'lambda': r['lambda']})
    return rows

def finite_original_controls():
    evid = ROOT / 'wiki/research/spine_potential/paid_excursion/evidence'
    sys.path.insert(0, str(evid))
    from util import survivor_checks
    retained = survivor_checks.finite_controls()
    cases = json.loads((evid / 'assets/inputs.json').read_text())['finite_optima']
    stats = []
    for case in cases:
        n, H = (case['m'], case['H'])
        tr = trace(n, H)
        live = [r for r in tr if r[2] >= r[3]]
        maxN = 0
        for u, x, P, Q in live:
            if u % 4:
                continue
            points = [0]
            while points[-1] < u:
                j = min(range(points[-1] + 1, u + 1), key=lambda t: F(live[t][2], live[t][3]))
                points.append(j)
            for a, b in zip(points, points[1:]):
                r = edge(live[a][1], live[b][1], b - a)
                if not F(r['lambda']) == F(live[b][2] * live[a][3], live[b][3] * live[a][2]):
                    raise AssertionError("F(r['lambda']) == F(live[b][2] * live[a][3], live[b][3] * live[a][2])")
            N = len(points) - 1
            maxN = max(maxN, N)
            if not P * 2 ** N <= Q * 3 ** N:
                raise AssertionError('P * 2 ** N <= Q * 3 ** N')
            Gamma = F(x + 1, 1) / F(P, Q)
            exact = F(n + 1) + sum((F(q, p) for _, y, p, q in live[:u] if y % 2 == 0), F(0))
            if not Gamma == exact:
                raise AssertionError('Gamma == exact')
            if not 8 ** N <= 5 ** N * (x + 1):
                raise AssertionError('8 ** N <= 5 ** N * (x + 1)')
        stats.append({'m': str(n), 'H': H, 'max_displayed_depth': maxN})
    return {'paid': sum((r['test'] == 'paid' for r in retained)), 'cuts': sum((r['test'] == 'cuts' for r in retained)), 'chains': stats}

def run():
    return {'independent_rank': rank_small(4096), 'chain_counterexample': chain_witness(), 'finite_potential_countermodels': finite_potential_countermodels(), 'original_controls': finite_original_controls(), 'narrow_edge': edge(15935335, 15968647, 84), 'native_five': five_control(), 'native_negative': negative_control()}
