"""Complete integer fibers and exact return clocks for two fixed cuts.

The C census is rerun and compared to retained source/path witnesses. No digest
or prior success is trusted. A C11 compiler is required; limits fail closed.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from pathlib import Path
import csv
import subprocess
import tempfile
from util.paid.checks import require

OWNER = Path(__file__).resolve().parents[1]
ASSETS = OWNER / 'assets/returns'


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def analyze(J):
    N = 2**J
    H = 2 ** (3 * J // 2)
    rows = list(csv.DictReader((ASSETS / f'tree_{J}.csv').open()))
    sources = [int(r['source']) for r in rows]
    terminal = int(rows[0]['last_exit'])
    edges = {}
    births = Counter()
    B = defaultdict(Q)
    direct = Q(0)
    final = Q(0)
    sequences = {}
    for y in sources:
        path = []
        x = y
        o = b = t = 0
        h = Q(1)
        exits = []
        while x <= H:
            require(
                2**t * x == 3**o * y + b, 'Exact check: 2 ** t * x == 3 ** o * y + b'
            )
            path.append((x, t, o, b, h))
            if x <= N and step(x) > N:
                exits.append(len(path) - 1)
            if x % 2:
                b = 3 * b + 2**t
                o += 1
                h *= Q(3, 2)
            else:
                h /= 2
            x = step(x)
            t += 1
            require(t < 100000, 'Exact check: t < 100000')
        require(
            path[exits[-1]][0] == terminal,
            'Exact check: path[exits[-1]][0] == terminal',
        )
        seq = [path[i][0] for i in exits]
        sequences[y] = seq
        u = path[exits[0]]
        births[u[0]] += 1
        mass = u[4] ** 2 / u[0] ** 2
        B[u[0]] += mass
        direct += mass
        v = path[exits[-1]]
        final += v[4] ** 2 / v[0] ** 2
        for i, j in zip(exits, exits[1:]):
            u, v = (path[i], path[j])
            dt = v[1] - u[1]
            do = v[2] - u[2]
            clock = Q(3**do, 2**dt)
            carry = 2**dt * v[0] - 3**do * u[0]
            require(carry > 0, 'Exact check: carry > 0')
            trace = (clock * u[0] / v[0]) ** 2
            edge = {
                'target': v[0],
                'length': dt,
                'odd': do,
                'carry': carry,
                'trace': str(trace),
                'path': [w[0] for w in path[i : j + 1]],
            }
            require(
                u[0] not in edges or edges[u[0]] == edge,
                'Exact check: u[0] not in edges or edges[u[0]] == edge',
            )
            edges[u[0]] = edge
    vertices = set(births) | set(edges) | {terminal}
    indeg = Counter((e['target'] for e in edges.values()))
    ready = [v for v in vertices if not indeg[v]]
    counts = Counter(births)
    masses = defaultdict(Q, B)
    seen = []
    while ready:
        p = ready.pop()
        seen.append(p)
        if p in edges:
            q = edges[p]['target']
            counts[q] += counts[p]
            masses[q] += masses[p] * Q(edges[p]['trace'])
            indeg[q] -= 1
            if not indeg[q]:
                ready.append(q)
    require(len(seen) == len(vertices), 'Exact check: len(seen) == len(vertices)')
    require(
        counts[terminal] == len(sources) and masses[terminal] == final,
        'Exact check: counts[terminal] == len(sources) and masses[terminal] == final',
    )
    columns = defaultdict(list)
    for p, e in edges.items():
        columns[e['target']].append(p)
    norms = {
        q: sum((Q(edges[p]['trace']) * min(Q(q, p), Q(q, p) ** 2) for p in ps), Q(0))
        for q, ps in columns.items()
    }
    worst = max(norms, key=norms.get)
    out = {
        'N': N,
        'H': H,
        'terminal': terminal,
        'sources': sources,
        'exit_sequences': sequences,
        'edges': edges,
        'original_births': dict(births),
        'vertices': len(vertices),
        'max_return_indegree': max(map(len, columns.values())),
        'direct_basin_at_terminal': births[terminal],
        'source_count_at_terminal': counts[terminal],
        'worst_power_column': {
            'endpoint': worst,
            'parents': columns[worst],
            'all_alpha_1_to_2_lower': str(norms[worst]),
            'decimal': float(norms[worst]),
        },
        'normalized_trace_at_first_exits': str(direct),
        'normalized_trace_at_last_exit': str(final),
        'retained_fraction': str(final / direct),
        'retained_fraction_decimal': float(final / direct),
        'exact_weighted_recurrence_checked': True,
    }
    require(len(sources) == {20: 107, 24: 130}[J], 'retained complete fiber size')
    require(len(vertices) == {20: 30, 24: 33}[J], 'exit vertex coverage')
    require(
        births[terminal] == {20: 1, 24: 2}[J], 'direct versus returning source counts'
    )
    require(max(map(len, columns.values())) == 9, 'nine-parent return column')
    expected = {
        20: Q(107688707447618034099, 15729666123521589248),
        24: Q(205046941838162816529, 28022331466382835712),
    }[J]
    require(norms[worst] == expected, 'exact all-exponent counterexample')
    require(final / direct > Q(99998, 100000), 'retained mass lower bound')
    return out


def certificate():
    output = OWNER / 'output'
    output.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='return-census-', dir=output) as tmp:
        binary = Path(tmp) / 'census'
        subprocess.run(
            [
                'cc',
                '-O2',
                '-std=c11',
                str(Path(__file__).with_name('returns_census.c')),
                '-o',
                str(binary),
            ],
            check=True,
            capture_output=True,
            timeout=60,
        )
        for J in (20, 24):
            result = subprocess.run(
                [str(binary), str(J)],
                check=True,
                capture_output=True,
                text=True,
                timeout=120,
            )
            require(
                result.stdout == (ASSETS / f'tree_{J}.csv').read_text(),
                ('complete census equals retained integer witnesses', J),
            )
            analyze(J)
            with (ASSETS / f'tree_{J}.csv').open() as handle:
                histogram = Counter(
                    (int(row['excursions_before_p']) for row in csv.DictReader(handle))
                )
            expected = {
                20: {0: 1, 1: 2, 2: 1, 3: 2, 4: 2, 5: 5, 6: 60, 7: 27, 8: 5, 9: 2},
                24: {0: 2, 1: 16, 2: 5, 3: 10, 4: 49, 5: 19, 6: 21, 7: 4, 8: 4},
            }[J]
            require(histogram == expected, ('stated earlier-excursion histogram', J))
    for k in (9, 11, 21, 41, 101):
        q = 2**k - 1
        N = (4 * q - 1) // 3
        require(3 * N == 4 * q - 1 and N % 8 == 1, 'integral odd starting source')
        require(step(N) == 2 * q > N and step(2 * q) == q < N, 'returning excursion')
        require(step(q) > N, 'next exit input')
        x = q
        for _ in range(k):
            require(x % 2 == 1, 'actual odd run parity')
            x = step(x)
        require(x == 3**k - 1 and x * x > N**3, 'subsequent high climb')
