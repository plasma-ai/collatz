"""Fixed-source odd-count returns, point mergers and native controls."""

from fractions import Fraction as F
from .arithmetic import FIXED, T, branch, joint_at, orbit, require

LANGS = {
    'GE': ('1101110', '1110110'),
    'A': ('110', '101'),
    'B': ('11110111000', '11110110100'),
}
FIXTURES = FIXED['ordinary_sources']


def order(n):
    d = (n + 1 & -(n + 1)).bit_length() - 1
    return (n + 1 >> d, d)


def full_D(n):
    z = n
    out = 0
    for t in range(13 * (n + 1).bit_length() + 1):
        out = max(out, 3 * order(z)[1] - 2 * t)
        z = T(z)
    return out


def prefix(n, t, q=3, c=1):
    x = n
    o = 0
    carry = 0
    word = ''
    for i in range(t):
        e = x & 1
        word += str(e)
        o += e
        carry = q**e * carry + c * e * 2**i
        x = T(x, q, c)
    require(2**t * x == q**o * n + carry, '2 ** t * x == q ** o * n + carry')
    return (x, o, carry, word)


def scheduler(n, j, blocks, L=7, q=3, c=1, input_lengths=None):
    m = n >> j
    require(m > 0, 'm > 0')
    x, y, t, s, O, Q = (n, m, 0, 0, 0, 0)
    rows = []
    for k in range(blocks + 1):
        h = s + j - t
        scale = F(2) ** h
        b = F(x) - scale * y
        if k:
            old = rows[-1]
            r = old['advance_input']
            v = old['advance_output']
            ai, bi, Mi, ri = branch(r, q, c)
            ao, bo, Mo, ro = branch(v, q, c)
            require(ai == ao, 'ai == ao')
            require(h == old['h'] + len(v) - len(r), "h == old['h'] + len(v) - len(r)")
            require(
                b == (ai * F(old['b']) + bi - F(2) ** old['h'] * bo) / Mi,
                "b == (ai * F(old['b']) + bi - F(2) ** old['h'] * bo) / Mi",
            )
            require(s > old['s'], "s > old['s']")
        rows.append(dict(k=k, t=t, s=s, odd=O, x=x, y=y, h=h, b=str(b)))
        if k == blocks:
            break
        iw = ow = ''
        for _ in range(L if input_lengths is None else input_lengths[k]):
            e = x & 1
            iw += str(e)
            O += e
            x = T(x, q, c)
            t += 1
        while Q < O:
            e = y & 1
            ow += str(e)
            Q += e
            y = T(y, q, c)
            s += 1
        if not ow:
            raise ValueError('input window with no odd letter')
        rows[-1]['advance_input'] = iw
        rows[-1]['advance_output'] = ow
    return dict(n=n, m=m, j=j, order_n=order(n), order_m=order(m), rows=rows)


def literal_collision(n, j, q=3, c=1, cap=10000):
    x, xc = orbit(n, q, c, cap)
    y, yc = orbit(n >> j, q, c, cap)
    yi = {v: s for s, v in enumerate(y)}
    hit = next(((t, yi[v], v) for t, v in enumerate(x) if v in yi), None)
    out = dict(
        n=n,
        m=n >> j,
        j=j,
        input_repeat=xc,
        output_repeat=yc,
        input_points=len(x),
        output_points=len(y),
        hit=hit,
        input_peak=max(x),
        output_peak=max(y),
    )
    if hit:
        t, s, z = hit
        out['odd_counts'] = [prefix(n, t, q, c)[1], prefix(n >> j, s, q, c)[1]]
        if t and s:
            out['predecessors'] = [x[t - 1], y[s - 1]]
    return out


def first_tests():
    report = {'maps': {}, 'fixed': {}, 'schedulers': {}, 'drift_controls': {}}
    for q, c in ((3, 1), (3, -1), (5, 1)):
        key = f'{q},{c}'
        report['maps'][key] = {
            name: [branch(w, q, c) for w in words] for name, words in LANGS.items()
        }
        pairs = []
        for name, n in FIXTURES.items():
            j = 5 if name == 'seed' else 1
            joint_at(n, j, n.bit_length() + 50, q, c)
            pairs.append(dict(name=name, **literal_collision(n, j, q, c, 2000)))
        report['fixed'][key] = pairs
    for name, lang, L in (
        ('GE_long', 'GE', 7),
        ('A_long', 'A', 3),
        ('B_long', 'B', 11),
        ('L4292_positive', 'GE', 7),
    ):
        n = FIXTURES[name]
        rws = {a[3]: a for a in [branch(w) for w in LANGS[lang]]}
        K = 0
        x = n
        while x % (1 << L) in rws:
            a, b, M, r = rws[x % (1 << L)]
            x = (a * x + b) // M
            K += 1
        require(K > 0, 'K > 0')
        test = scheduler(n, 1, K, L)
        test['blocks'] = K
        for k, row in enumerate(test['rows']):
            require(
                row['x'] // 3 ** row['odd'] == n >> L * k,
                "row['x'] // 3 ** row['odd'] == n >> L * k",
            )
        test['positive_quotient_blocks'] = (n.bit_length() - 1) // L
        test['first_nongrowing_output'] = next(
            (
                r['k']
                for p, r in zip(test['rows'], test['rows'][1:])
                if r['y'] <= p['y']
            ),
            None,
        )
        test['first_postbit_nongrowing_output'] = next(
            (
                r['k']
                for p, r in zip(test['rows'], test['rows'][1:])
                if p['t'] >= n.bit_length()
                and p['s'] >= (n >> 1).bit_length()
                and (r['y'] <= p['y'])
            ),
            None,
        )
        xs, xc = orbit(n)
        test['first_order_loss'] = next(
            (t for t, x in enumerate(xs) if order(x) < order(n)), None
        )
        report['schedulers'][name] = test
    report['schedulers']['seed'] = scheduler(270271, 5, 40)
    N = prefix(FIXTURES['GE_long'], 3)[0]
    entry = scheduler(N, 1, 19, input_lengths=[4] + [7] * 18)
    xs, xc = orbit(N)
    entry['first_order_loss'] = next(
        (t for t, x in enumerate(xs) if order(x) < order(N))
    )
    entry['entry_word'] = prefix(N, 4)[3]
    entry['input_exit_cut'] = 130
    entry['collision'] = literal_collision(N, 1)
    entry['first_postbit_nongrowing_output'] = next(
        (
            r['k']
            for p, r in zip(entry['rows'], entry['rows'][1:])
            if p['t'] >= N.bit_length()
            and p['s'] >= (N >> 1).bit_length()
            and (r['y'] <= p['y'])
        ),
        None,
    )
    require(
        (entry['first_order_loss'], entry['entry_word']) == (157, '1110'),
        "(entry['first_order_loss'], entry['entry_word']) == (157, '1110')",
    )
    require(
        all((r['advance_input'] in LANGS['GE'] for r in entry['rows'][1:-1])),
        "all((r['advance_input'] in LANGS['GE'] for r in entry['rows'][1:-1]))",
    )
    require(
        all((order(x) >= order(N) for x in xs[:157])),
        'all((order(x) >= order(N) for x in xs[:157]))',
    )
    require(
        entry['collision']['hit'] == (562, 485, 425),
        "entry['collision']['hit'] == (562, 485, 425)",
    )
    ys, yc = orbit(N >> 1)
    require(yc is not None, 'yc is not None')
    entry['last_peak_test'] = dict(
        s=160,
        value=ys[160],
        complete_later_max=max(ys[161:]),
        cycle_start=yc,
        first_repeat=len(ys),
    )
    require(max(ys[161:]) < ys[160], 'max(ys[161:]) < ys[160]')
    for row in entry['rows']:
        if row['t'] >= N.bit_length():
            row['full_D_input'] = full_D(row['x'])
            row['full_D_output'] = full_D(row['y'])
    entry['native_controls'] = {
        f'{q},{c}': joint_at(N, 1, 135, q, c) for q, c in ((3, -1), (5, 1))
    }
    report['schedulers']['GE_entry_min'] = entry
    for n, q, c in ((5, 3, -1), (13, 5, 1)):
        t = 601
        j = 1
        r = joint_at(n, j, t, q, c)
        report['drift_controls'][f'{q},{c}'] = r
    for name, words in LANGS.items():
        a, b0, M, _ = branch(words[0])
        _, b1, _, _ = branch(words[1])
        report.setdefault('inverse_differences', {})[name] = dict(
            multiplier=a, modulus=M, deposit_difference=b0 - b1
        )
    report['point_mergers'] = []
    for n, j, t, s in ((9, 1, 12, 11), (270271, 5, 250, 104)):
        x, O, Cx, iw = prefix(n, t)
        y, Q, Cy, ow = prefix(n >> j, s)
        A = 2**t * 3**Q - 2 ** (s + j) * 3**O
        B = 2 ** (s + j) * Cx + 2**t * 3**Q * (n % (1 << j)) - 2 ** (t + j) * Cy
        require(A and B == A * n and (x == y), 'A and B == A * n and (x == y)')
        controls = {}
        for q, c in ((3, 1), (3, -1), (5, 1)):
            controls[f'{q},{c}'] = [prefix(n, t, q, c)[0], prefix(n >> j, s, q, c)[0]]
        report['point_mergers'].append(
            dict(
                n=n,
                m=n >> j,
                j=j,
                t=t,
                s=s,
                value=x,
                odd_counts=[O, Q],
                clock_lag=t - s,
                domain_modulus=2 ** max(t, s + j),
                primitive_form=f'N - {n}',
                original_coefficient=A,
                evaluations={
                    name: dict(
                        N=FIXTURES[name],
                        value=FIXTURES[name] - n,
                        in_word_cylinder=(FIXTURES[name] - n) % 2 ** max(t, s + j) == 0,
                    )
                    for name in ('y0', 'zeta', 'L4292_positive')
                },
                controls=controls,
                input_word=iw,
                output_word=ow,
            )
        )
    return report
