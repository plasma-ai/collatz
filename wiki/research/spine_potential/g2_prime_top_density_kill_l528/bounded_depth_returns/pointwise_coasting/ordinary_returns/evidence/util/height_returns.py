"""First-height returns and complete original prefix banks of two sources."""

from fractions import Fraction as F
from math import gcd
from .arithmetic import FIXED, T, branch, orbit, require
from .odd_returns import FIXTURES, LANGS, full_D, order, prefix

ENTRY = FIXED['entry']
LEAF = FIXED['leaf']


def complete(n, q=3, c=1):
    xs, cycle = orbit(n, q, c, 10000)
    require(cycle is not None, 'cycle is not None')
    require(T(xs[-1], q, c) == xs[cycle], 'T(xs[-1], q, c) == xs[cycle]')
    return (xs, cycle)


def paid_bank(n, entry, end):
    xs, cyc = complete(n)
    rows = []
    for j in range(1, n.bit_length()):
        m = n >> j
        ys, yc = complete(m)
        require(order(m) < order(n), 'order(m) < order(n)')
        yi = {y: s for s, y in enumerate(ys)}
        hit = next(((t, yi[x], x) for t, x in enumerate(xs) if x in yi))
        sbit = m.bit_length()
        postbit_peak = max(ys[sbit:] + ys[yc:])
        rows.append(
            dict(
                j=j,
                m=m,
                price=order(m),
                cycle_start=yc,
                first_repeat=len(ys),
                cycle=ys[yc:],
                peak=max(ys),
                peak_clock=ys.index(max(ys)),
                postbit_peak=postbit_peak,
                first_common_input=hit,
            )
        )
    require(
        all((r['cycle'] in ([1, 2], [2, 1]) for r in rows)),
        "all((r['cycle'] in ([1, 2], [2, 1]) for r in rows))",
    )
    biggest = max(rows, key=lambda r: r['peak'])
    earliest = min(rows, key=lambda r: r['first_common_input'][0])
    first_loss = next((t for t, x in enumerate(xs) if order(x) < order(n)))
    require(
        all((order(x) >= order(n) for x in xs[: end + 1])),
        'all((order(x) >= order(n) for x in xs[:end + 1]))',
    )
    require(biggest['peak'] < xs[entry], "biggest['peak'] < xs[entry]")
    require(
        earliest['first_common_input'][0] > first_loss > end,
        "earliest['first_common_input'][0] > first_loss > end",
    )
    for t in range(entry, end, 7):
        word = ''.join((str(x & 1) for x in xs[t : t + 7]))
        require(word in LANGS['GE'], "word in LANGS['GE']")
        p, C, q, r = branch(word)
        require(xs[t] % q == r, 'xs[t] % q == r')
        require(q * xs[t + 7] == p * xs[t] + C, 'q * xs[t + 7] == p * xs[t] + C')
    return dict(
        n=n,
        price=order(n),
        bits=n.bit_length(),
        entry=entry,
        entry_value=xs[entry],
        entry_word=prefix(n, entry)[3],
        end=end,
        first_price_loss=first_loss,
        input_cycle_start=cyc,
        input_first_repeat=len(xs),
        bank_size=len(rows),
        greatest_output=biggest,
        earliest_paid_merger=earliest,
        rows=rows,
    )


def height_returns(n, j, cuts, q=3, c=1):
    """First reach of successive actual input levels by the same paid output.

    The caller supplies cuts at which the input level exceeds q/2 times the
    preceding level (with the small signed constants handled literally).
    Failure is certified over the complete output future for the ternary maps.
    """
    ys, yc = complete(n >> j, q, c)
    s = 0
    rows = []
    for t in cuts:
        x, O, Cx, iw = prefix(n, t, q, c)
        if ys[s] >= x:
            return dict(rows=rows, initialized_below=False, t=t, s=s, x=x, y=ys[s])
        choices = [r for r in range(s + 1, len(ys)) if ys[r] >= x]
        if not choices:
            require(max(ys[yc:]) < x, 'max(ys[yc:]) < x')
            return dict(
                rows=rows,
                halt=dict(
                    t=t,
                    x=x,
                    s=s,
                    complete_future_peak=max(ys[s:]),
                    cycle_start=yc,
                    first_repeat=len(ys),
                ),
            )
        r = choices[0]
        y = ys[r]
        previous = ys[r - 1]
        require(previous < x and previous & 1, 'previous < x and previous & 1')
        require(y == (q * previous + c) // 2, 'y == (q * previous + c) // 2')
        require(2 * y <= q * (x - 1) + c, '2 * y <= q * (x - 1) + c')
        Q = prefix(n >> j, r, q, c)[1]
        row = dict(
            t=t,
            s=r,
            x=x,
            y=y,
            predecessor=previous,
            odd_input=O,
            odd_output=Q,
            gap=y - x,
            relative_gap=str(F(y - x, x)),
            equal=x == y,
        )
        if (q, c) == (3, 1):
            row['D_input'] = full_D(x)
            row['D_output'] = full_D(y)
        if rows:
            old = rows[-1]
            require(r > old['s'] and y > old['y'], "r > old['s'] and y > old['y']")
            iu = prefix(old['x'], t - old['t'], q, c)
            ov = prefix(old['y'], r - old['s'], q, c)
            pi, Ci, Mi, _ = branch(iu[3], q, c)
            po, Co, Mo, _ = branch(ov[3], q, c)
            g = old['gap']
            expected = (
                F(po, Mo) * g
                + (F(po, Mo) - F(pi, Mi)) * old['x']
                + F(Co, Mo)
                - F(Ci, Mi)
            )
            require(expected == row['gap'], "expected == row['gap']")
            row['advance_input'] = iu[3]
            row['advance_output'] = ov[3]
        rows.append(row)
        s = r
    return dict(rows=rows, prescribed_cuts_complete=True)


def group_sizes():
    out = {}
    for name, words in LANGS.items():
        p, _, M, _ = branch(words[0])
        k = 1
        while F(p, M) ** k <= F(3, 2):
            k += 1
        out[name] = dict(blocks=k, ratio=str(F(p, M) ** k))
    require(
        {k: v['blocks'] for k, v in out.items()} == {'GE': 1, 'A': 4, 'B': 7},
        "{k: v['blocks'] for k, v in out.items()} == {'GE': 1, 'A': 4, 'B': 7}",
    )
    return out


def forward_price_and_inverse_test():
    data = {}
    for w in LANGS['GE']:
        slopes = [F(branch(w[:r])[0], 2**r) for r in range(8)]
        require(min(slopes) == 1, 'min(slopes) == 1')
        require(
            all((branch(w[:r])[1] >= 0 for r in range(8))),
            'all((branch(w[:r])[1] >= 0 for r in range(8)))',
        )
        data[w] = [str(x) for x in slopes]
    u, d = order(ENTRY)
    require(
        d == 3 and prefix(ENTRY, 4)[3] == '1110',
        "d == 3 and prefix(ENTRY, 4)[3] == '1110'",
    )
    require(
        prefix(ENTRY, 4)[0] == (27 * u - 1) // 2,
        'prefix(ENTRY, 4)[0] == (27 * u - 1) // 2',
    )
    require(F(27 * u + 1, 16) > u, 'F(27 * u + 1, 16) > u')
    require(243 * LEAF + 251 == 128 * ENTRY, '243 * LEAF + 251 == 128 * ENTRY')
    require(prefix(LEAF, 7)[0] == ENTRY, 'prefix(LEAF, 7)[0] == ENTRY')
    require(prefix(LEAF, 7)[3] == '1110110', "prefix(LEAF, 7)[3] == '1110110'")
    require(order(LEAF) < order(ENTRY), 'order(LEAF) < order(ENTRY)')
    require(
        LEAF not in {ENTRY >> j for j in range(1, ENTRY.bit_length())},
        'LEAF not in {ENTRY >> j for j in range(1, ENTRY.bit_length())}',
    )
    require(LEAF % 3 == 0, 'LEAF % 3 == 0')
    for k in range(1, 101):
        a = 2**k * LEAF
        require(order(a) > order(LEAF), 'order(a) > order(LEAF)')
        require(prefix(a, k)[0] == LEAF, 'prefix(a, k)[0] == LEAF')
    return dict(
        prefix_slopes=data,
        entry_u=u,
        lower_bound_after_entry=str(F(27 * u + 1, 16)),
        inverse=dict(
            source=ENTRY,
            predecessor=LEAF,
            predecessor_price=order(LEAF),
            word='1110110',
            is_literal_prefix=False,
            leaf_mod3=LEAF % 3,
        ),
    )


def native_controls():
    out = {}
    for q, c in ((3, 1), (3, -1), (5, 1)):
        lang = {name: [branch(w, q, c) for w in words] for name, words in LANGS.items()}
        values = {}
        for name, n in (('entry', ENTRY), ('leaf', LEAF), ('seed', 270271)):
            j = 5 if name == 'seed' else 1
            values[name] = dict(
                n=n,
                m=n >> j,
                price_n=order(n),
                price_m=order(n >> j),
                input_first_11=prefix(n, 11, q, c)[3],
                literal_at_137_136=[
                    prefix(n, 137, q, c)[0],
                    prefix(n >> j, 136, q, c)[0],
                ],
            )
        out[f'{q},{c}'] = dict(branches=lang, fixed=values)
    require(prefix(5, 3, 3, -1)[0] == 5, 'prefix(5, 3, 3, -1)[0] == 5')
    require(prefix(5, 3, 3, -1)[3] == '110', "prefix(5, 3, 3, -1)[3] == '110'")
    require(prefix(17, 11, 3, -1)[0] == 17, 'prefix(17, 11, 3, -1)[0] == 17')
    require(
        prefix(17, 11, 3, -1)[3] == '11110111000',
        "prefix(17, 11, 3, -1)[3] == '11110111000'",
    )
    require(
        [branch(w, 5, 1)[1] for w in LANGS['A']] == [7, 9],
        "[branch(w, 5, 1)[1] for w in LANGS['A']] == [7, 9]",
    )
    ys, yc = orbit(LEAF >> 1, 5, 1, 2000)
    scans = []
    for t in (0, 11, 18, 109, 116, 137):
        x = prefix(LEAF, t, 5, 1)[0]
        r = next((s for s, y in enumerate(ys) if y >= x), None)
        if r is not None:
            require(
                r > 0 and ys[r - 1] < x and ys[r - 1] & 1,
                'r > 0 and ys[r - 1] < x and ys[r - 1] & 1',
            )
            require(2 * ys[r] <= 5 * (x - 1) + 1, '2 * ys[r] <= 5 * (x - 1) + 1')
        scans.append(dict(t=t, s=r, found=r is not None))
    out['5,1']['crossing_scans'] = dict(cap=2000, cycle_start=yc, rows=scans)
    return out


def frozen_gate(n, j, t, s):
    """The original-source collision form at the two literal word cuts."""
    x, O, Cx, _ = prefix(n, t)
    y, Q, Cy, _ = prefix(n >> j, s)
    r = n % (1 << j)
    A = 2**t * 3**Q - 2 ** (s + j) * 3**O
    B = 2 ** (s + j) * Cx + 2**t * 3**Q * r - 2 ** (t + j) * Cy
    require(
        A * n - B == 2 ** (s + t + j) * (y - x),
        'A * n - B == 2 ** (s + t + j) * (y - x)',
    )
    g = gcd(A, B)
    a, b = (A // g, -B // g) if g else (0, 0)
    modulus = 2 ** max(t, s + j)
    evaluations = {}
    for name in ('y0', 'zeta', 'L4292_positive'):
        N = FIXTURES[name]
        value = a * N + b
        evaluations[name] = dict(
            value=value, vanishes=value == 0, in_domain=(N - n) % modulus == 0
        )
    return dict(
        coordinate='original positive source N',
        source=n,
        j=j,
        t=t,
        s=s,
        domain_modulus=modulus,
        domain_residue=n % modulus,
        primitive_linear=a,
        primitive_constant=b,
        evaluations=evaluations,
    )


def run():
    require(
        prefix(FIXTURES['GE_long'], 3)[0] == ENTRY,
        "prefix(FIXTURES['GE_long'], 3)[0] == ENTRY",
    )
    banks = {'entry': paid_bank(ENTRY, 4, 130), 'leaf': paid_bank(LEAF, 11, 137)}
    require(
        banks['entry']['greatest_output']['peak'] == 1033393144493048690469978237161924,
        "banks['entry']['greatest_output']['peak'] == 1033393144493048690469978237161924",
    )
    require(
        banks['leaf']['greatest_output']['peak'] == 688928762995365793646652158107952,
        "banks['leaf']['greatest_output']['peak'] == 688928762995365793646652158107952",
    )
    require(
        banks['entry']['first_price_loss'] == 157,
        "banks['entry']['first_price_loss'] == 157",
    )
    require(
        banks['leaf']['first_price_loss'] == 164,
        "banks['leaf']['first_price_loss'] == 164",
    )
    returns = dict(
        entry=height_returns(ENTRY, 1, [0, 4] + list(range(11, 131, 7))),
        leaf=height_returns(LEAF, 1, [0, 11] + list(range(18, 138, 7))),
        A=height_returns(FIXTURES['A_long'], 1, list(range(0, 49, 12))),
        B=height_returns(FIXTURES['B_long'], 1, [0, 77, 154]),
    )
    gates = []
    source_by_name = {
        'entry': ENTRY,
        'leaf': LEAF,
        'A': FIXTURES['A_long'],
        'B': FIXTURES['B_long'],
    }
    for name, return_result in returns.items():
        for row in return_result['rows']:
            form = frozen_gate(source_by_name[name], 1, row['t'], row['s'])
            form['history'] = name
            gates.append(form)
    require(
        all((not e['vanishes'] for f in gates for e in f['evaluations'].values())),
        "all((not e['vanishes'] for f in gates for e in f['evaluations'].values()))",
    )
    report = dict(
        groups=group_sizes(),
        banks=banks,
        height_returns=returns,
        minimum_repair=forward_price_and_inverse_test(),
        controls=native_controls(),
        frozen_height_gates=gates,
    )
    return report
