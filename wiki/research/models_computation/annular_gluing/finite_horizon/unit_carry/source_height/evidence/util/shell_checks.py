"""Fresh rational-orbit replay and native checks of the anchored envelope."""

import bisect
import json
from fractions import Fraction
from pathlib import Path

from util.anchored_forward import envelope, occupied, two_profiles, immediate_drop
from util.source_cells import analyse, step
from util.deep_sources import require

HERE = Path(__file__).resolve().parent


def height(x):
    p, q = x.numerator**16, x.denominator**16
    h = p.bit_length() - q.bit_length()
    if (p < q << h) if h >= 0 else (p << -h < q):
        h -= 1
    require((p >= q << h) if h >= 0 else (p << -h >= q), 'height lower')
    require((p < q << (h + 1)) if h + 1 >= 0 else (p << (-h - 1) < q), 'height upper')
    return h


def rational_check(row):
    m = Fraction(int(row['m_num']), int(row['m_den']))
    ns = [m]
    A = [0]
    w = [0]
    aa = []
    while ns[-1] != 1:
        x = ns[-1]
        num = 3 * x.numerator + x.denominator
        a = (num & -num).bit_length() - 1
        require(a >= 1, 'literal rational valuation')
        y = Fraction(num >> a, x.denominator)
        require(y.numerator % 2 and y.denominator % 2, 'odd reduced rational orbit')
        ns.append(y)
        aa.append(a)
        A.append(A[-1] + a)
        w.append(w[-1] + 19 - 10 * a)
        require(len(ns) < 2000, 'rational orbit replay cap')
    H = [height(x) for x in ns]
    K1 = A[1] + H[1]
    require(A[-1] > K1, 'full first-shift horizon available')
    T = bisect.bisect_right(A, K1) - 1
    J = [bisect.bisect_right(A, A[t] + H[t]) - 1 for t in range(T + 1)]
    mu = [max(w[t : J[t] + 1]) for t in range(T + 1)]
    ranks = [ns[t] ** 10 * 2 ** (mu[t] - w[t]) for t in range(T + 1)]
    require(
        all(R >= ranks[0] for R in ranks[1:]), 'every complete rational P16 rank fails'
    )
    s = next(t for t in range(1, T + 1) if w[t] == mu[1])
    z = int(row['z'])
    require(
        ns[s] == z and (s, T) == (row['s'], row['T']), 'same integer critical anchor'
    )
    require(
        aa[:s] == list(reversed(row['reverse_word'])),
        'freshly generated valuation word',
    )
    require(H[0] < A[s] <= H[0] + 11 and 4 <= mu[1] - mu[0] <= 99, 'critical shell')
    require(all(w[s] > w[t] for t in range(s)), 'first strict support')
    require(min(ns[: T + 1]) >= 33 and m >= 3080831, 'same original core inequalities')
    denom = m.denominator
    v3 = 0
    while denom % 3 == 0:
        denom //= 3
        v3 += 1
    require(
        denom == 1 and v3 > 0, 'only missing source integrality is a power of three'
    )
    integer_depth = 0
    for j in range(s + 1):
        if ns[s - j].denominator != 1:
            break
        integer_depth = j
    maxrun = run = 0
    for a in aa[:s]:
        run = run + 1 if a == 1 else 0
        maxrun = max(run, maxrun)
    if 'one_run_limit' in row:
        require(maxrun <= row['one_run_limit'], 'short one runs preserved')
        require(
            integer_depth >= len(row['integer_suffix']),
            'literal reverse prefix preserved',
        )
    k = H[0] // 16
    lo, hi = 1 << k, (1 << (k + 1)) - 1
    P = 1
    C = 0
    B = 0
    empty = None
    for j, a in enumerate(aa[:s], 1):
        C = 3 * C + (1 << B)
        P *= 3
        B += a
        if occupied(lo, hi, P, C, B) is None:
            empty = dict(prefix_length=j, valuation=B, annulus=k)
            break
    require(empty is not None, 'exact binary source cells reject the rational word')
    below = m.numerator // m.denominator
    below -= 1 - below % 2
    neighbors = []
    for n in (below, below + 2):
        d = analyse(n)
        require(
            d['first_rank_drop'] is not None,
            'neighbor integers retain literal P16 pass',
        )
        neighbors.append(dict(n=n, first=d['first_rank_drop']))
    return dict(
        z=str(z),
        source_floor=m.numerator // m.denominator,
        denominator_power=v3,
        s=s,
        T=T,
        A=A[s],
        H=H[0],
        gain=mu[1] - mu[0],
        lambda0=mu[0],
        integer_reverse_depth=integer_depth,
        max_one_run=maxrun,
        first_empty_binary=empty,
        neighbors=neighbors,
    )


def native_envelope(z, d, b, G=99):
    A = [0]
    w = 0
    mx = [0]
    n = z
    while A[-1] < 2000:
        n, a = step(n, d, b)
        A.append(A[-1] + a)
        w += 19 - 10 * a
        mx.append(max(mx[-1], w))

    def F(q):
        require(q <= 2000, 'native profile horizon available')
        return mx[bisect.bisect_right(A, q) - 1]

    todo = [(z, 0, 0, [])]
    leaves = []
    while todo:
        n, j, B, rows = todo.pop()
        if B >= 11:
            leaves.append(rows)
            continue
        for a in range(1, (19 * (j + 1) - 1) // 10 - B + 1):
            num = (n << a) - b
            if num % d:
                continue
            x = num // d
            if x > 0:
                todo.append(
                    (x, j + 1, B + a, rows + [(B + a, 19 * (j + 1) - 10 * (B + a))])
                )
    options = []
    for rows in leaves:
        for h in range(1, 12):
            gh = min(G, min(c for B, c in rows if B >= h))
            if gh >= 4:
                options.append((h, gh, rows))

    def bound(delta):
        if delta <= 0:
            return 0
        values = [0]
        for h, g, rows in options:
            if delta >= h:
                values.append(g + F(delta - h))
            else:
                values.extend(g - c for B, c in rows if h - delta <= B < h)
        return max(values)

    return bound


def check_envelopes():
    rows = []
    for m, d, b in [
        (268360655214719480367, 3, 1),
        (100759293214567, 3, 1),
        (6852539645233079741799, 3, 1),
        (7219136416377236271195, 3, 1),
        (5, 3, -1),
        (17, 3, -1),
        (13, 5, 1),
        (27, 5, 1),
    ]:
        data = analyse(m, mult=d, add=b, detail=True)
        ns = list(map(int, data['ns']))
        A = data['As']
        mu = data['mus']
        s = data['argmax'][1]
        z = ns[s]
        h = A[s] - data['H0']
        g = mu[1] - mu[0]
        out = dict(m=str(m), mult=d, add=b, z=str(z), s=s, h=h, g=g)
        if not (1 <= h <= 11 and 4 <= g <= 99):
            require(d == 5, 'declared native hypothesis failure')
            out['applicable'] = False
            rows.append(out)
            continue
        if (d, b) == (3, 1):
            G = {32428961494589: 22, 102328708446629: 42}.get(z, 99)
            bound, _, _ = envelope(z, G)
        else:
            bound = native_envelope(z, d, b)
        for t in range(1, s + 1):
            delta = A[t] + height(Fraction(ns[t])) - data['H0']
            require(
                mu[t] - mu[0] <= bound(delta),
                ('true maximum below anchored envelope', m, t),
            )
            num = ns[t] << A[t]
            E = bound(delta) - 19 * t
            lhs = num**10
            rhs = m**10
            cut = (lhs << E < rhs) if E >= 0 else (lhs < rhs << -E)
            if cut:
                Rt = ns[t] ** 10 << (mu[t] - data['ws'][t])
                require(Rt < m**10 << mu[0], 'anchored cut forces actual rank drop')
            if b == -1:
                require(not cut, 'native minus failures retained')
        out['applicable'] = True
        rows.append(out)
    return rows


def gain_cylinders():
    out = []
    for z, g, depth in ((32428961494589, 23, 14), (102328708446629, 43, 8)):
        reference = None
        for shift in (0, 1, 17):
            value = z + 2 * 3**depth * shift
            front = [(value, 0)]
            counts = []
            for j in range(1, depth + 1):
                new = []
                for n, B in front:
                    for a in range(1, (19 * j - 1) // 10 - B + 1):
                        if ((n << a) - 1) % 3:
                            continue
                        bn = B + a
                        if bn >= 11 and 19 * j - 10 * bn < g:
                            continue
                        # No height or positive-core restriction in this check.
                        new.append((((n << a) - 1) // 3, bn))
                counts.append(len(new))
                front = new
            require(not front, 'complete gain obstruction without a height cut')
            if reference is None:
                reference = counts
            else:
                require(counts == reference, 'whole ternary congruence calibration')
        out.append(
            dict(
                z=str(z),
                forbidden_gain=g,
                depth=depth,
                counts=reference,
                odd_modulus=2 * 3**depth,
                residue=z % (2 * 3**depth),
            )
        )
    return out


def profile_checks():
    from util.integer_profiles import direct_profile

    inputs = list(range(33, 4000, 2)) + [
        30957503,
        21146727,
        1224961663,
        2081751768559,
        7219136416377236271195,
    ]
    for m in inputs:
        h = (m**16).bit_length() - 1
        budgets = [0, 1, 2, 17, h, h + 11]
        require(
            two_profiles(m, budgets) == [direct_profile(m, B) for B in budgets],
            ('exact paired run profiles', m),
        )
    for m in inputs[::101] + inputs[-5:]:
        require(
            immediate_drop(m) == (analyse(m)['first_rank_drop'] == 1),
            ('literal immediate comparison', m),
        )
    return len(inputs)


def original_cell_controls():
    root = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
    asset = (
        root
        / 'wiki/research/models_computation/annular_gluing/finite_horizon/unit_carry/evidence/assets/period_height_witness.json'
    )
    data = json.loads(asset.read_text())
    P = 1
    C = A = 0
    for a in map(int, data['closure_word']):
        P *= 3
        C = 3 * C + (1 << A)
        A += a
    require((len(data['closure_word']), A) == (797, 1260), 'retained L5013 word')
    require(
        occupied(1 << 37, (1 << 38) - 1, P, C, A) is None,
        'L5013 original annulus excluded',
    )
    rows = []
    for m, d, b in (
        (16408062403, 3, 1),
        (10383226991, 3, 1),
        (5, 3, -1),
        (17, 3, -1),
        (13, 5, 1),
        (17, 5, 1),
        (27, 5, 1),
    ):
        data = analyse(m, mult=d, add=b, detail=True)
        P = 1
        C = A = 0
        n = m
        for _ in range(len(data['ns']) - 1):
            n, a = step(n, d, b)
            P *= d
            C = d * C + b * (1 << A)
            A += a
            require(
                occupied(m, m, P, C, A) == (m, m, 1),
                'actual original singleton preserved before rank tests',
            )
        rows.append(
            dict(
                m=str(m),
                mult=d,
                add=b,
                prefixes=len(data['ns']) - 1,
                first=data['first_rank_drop'],
            )
        )
    return rows


def run_checks():
    return dict(
        envelopes=check_envelopes(),
        gain_cylinders=gain_cylinders(),
        paired_profile_inputs=profile_checks(),
        original_cells=original_cell_controls(),
    )
