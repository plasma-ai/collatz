"""Exact decoder and finite-horizon shadow diagnostics.

Rational endpoint deposits are finite inputs, not infinite tail certificates.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction

from .common import need
from .return_data import data, ideal, normalize, v2


def inverse(u, e, d, *, p=3, a0=0, r0=0, rule='collatz', sign=1):
    """Reconstruct until a residue-range or normalization failure.

    Normalization follows a separate w recursion, so the converse also checks
    the actual archimedean choice rather than just arbitrary residue levels.
    The generic quinary coordinate is z=3x+1, with epsilon=1-z mod 2.
    """
    a, r, w = a0, r0, Fraction(p**a0)
    aa, rr, zz, bb = [a], [r], [p**a * u[0] + r], []
    for t in range(len(e)):
        if rule == 'V':
            b, dep = 1, zz[-1] % 2
        else:
            b = (1 - u[t] - r) % 2
            dep = sign * (1 - b)
        an = a + b - e[t]
        if an < 0:
            return dict(
                ok=False,
                t=t,
                why='negative_level',
                a=an,
                states=aa,
                residues=rr,
                values=zz,
                branches=bb,
            )
        num = p**b * r + dep - p**an * d[t]
        need(num % 2 == 0, 'inverse parity makes residue integral')
        rn = num // 2
        if not 0 <= rn < p**an:
            return dict(
                ok=False,
                t=t,
                why='residue_range',
                a=an,
                attempted_r=rn,
                states=aa,
                residues=rr,
                values=zz,
                branches=bb,
            )
        zn = p**an * u[t + 1] + rn
        need(2 * zn == p**b * zz[-1] + dep, 'inverse reconstructs exact branch')
        wn = (p**b * w + dep) / 2
        if sign > 0 and not p**an <= wn < p ** (an + 1):
            return dict(
                ok=False,
                t=t,
                why='normalization_range',
                a=an,
                states=aa,
                residues=rr,
                values=zz,
                branches=bb,
            )
        a, r, w = an, rn, wn
        aa.append(a)
        rr.append(r)
        zz.append(zn)
        bb.append(b)
    return dict(ok=True, states=aa, residues=rr, values=zz, branches=bb)


def pd_indices(z):
    """Pd against this finite suffix only, never an infinite-H2 certificate."""
    best = -(10**9)
    out = []
    for t in range(len(z) - 1, -1, -1):
        score = 3 * v2(z[t]) - 2 * t
        if score >= best:
            out.append(t)
            best = score
    return sorted(out)


def conditional_counts(D, L, I, start, end):
    table = Counter()
    bins = defaultdict(Counter)
    for t in range(start, end):
        table[(I['ub'][t] % 2, L['r'][t] % 2)] += 1
        # Equal-width value bins avoid all floating point arithmetic.
        arc = min(7, int(8 * (I['yb'][t] / I['R'] - 1) / (D['p'] - 1)))
        bins[arc][(I['ub'][t] + L['r'][t]) % 2] += 1
    odd = sum(D['exps'][start:end])
    agree = table[(0, 0)] + table[(1, 1)]
    return dict(
        start=start,
        end=end,
        agreement=[agree, end - start],
        original_odd=[odd, end - start],
        joint={str(k): v for k, v in sorted(table.items())},
        value_bin_agreement={
            str(k): [c[0], sum(c.values())] for k, c in sorted(bins.items())
        },
    )


def test_inverse():
    out = []
    for tag, seed in [
        ('collatz', 27),
        ('collatz', 837799),
        ('collatz', 1980976057694848447),
        ('quinary', 7),
        ('V', 1),
        ('V', 27),
    ]:
        D = data(tag, seed, 700)
        L = normalize(D)
        inv = inverse(L['u'], L['e'], L['d'], p=D['p'], rule=tag)
        need(inv['ok'], 'actual normalized data reconstruct')
        need(inv['states'] == L['a'], 'inverse levels identical')
        need(inv['residues'] == L['r'], 'inverse residues identical')
        need(inv['values'] == D['vals'], 'inverse values identical')
        need(inv['branches'] == D['exps'], 'inverse branches identical')
        pd = pd_indices(D['vals'])
        need(pd == pd_indices(inv['values']), 'exact finite pd pullback')
        out.append(
            dict(map=tag, seed=seed, steps=700, inverse_exact=True, finite_pd=len(pd))
        )
    # A concrete normalized shadow with the correct initial u_0=2, but
    # without inverse admissibility: u=2,3,4,..., e=1,1,... .
    I = ideal(3, 2, Fraction(0), 30)
    inv = inverse(I['ub'], I['eb'], I['db'])
    need(
        I['ub'][:3] == [2, 3, 4] and I['db'][:2] == [0, -1],
        'exact legal-looking ideal code',
    )
    need(
        not inv['ok'] and inv['t'] == 1 and inv['why'] == 'negative_level',
        'ideal code fails original inverse immediately',
    )
    out.append(
        dict(
            map='ideal_shadow',
            seed=2,
            u=I['ub'][:6],
            e=I['eb'][:5],
            d=I['db'][:5],
            inverse_failure=inv,
        )
    )
    return out


def test_shadow_statistics():
    out = []
    for tag, seed in [
        ('collatz', 27),
        ('collatz', 837799),
        ('collatz', 1980976057694848447),
        ('quinary', 7),
        ('V', 27),
    ]:
        D = data(tag, seed, 1400)
        H = (
            max(range(len(D['vals'])), key=D['vals'].__getitem__)
            if tag == 'collatz'
            else 1200
        )
        end = H if tag == 'collatz' else 800
        L = normalize(D)
        I = ideal(D['p'], D['vals'][0], Fraction(D['E'][H], D['P'][H]), end + 1)
        events = [
            t for t in range(end) if L['O'][t] != I['Ob'][t] or L['u'][t] != I['ub'][t]
        ]
        start = max(events, default=-1) + 1
        need(
            all(
                (1 + I['ub'][t] + L['r'][t]) % 2 == D['exps'][t]
                for t in range(start, end)
            )
            if tag != 'V'
            else True,
            'agreement statistic exactly equals branch density off events',
        )
        stats = conditional_counts(D, L, I, start, end)
        # Suffix window already determines r_t once it contains a_t odds.
        memory = []
        for t in range(start, end):
            a = L['a'][t]
            if a == 0:
                j = t
            else:
                j = t
                while j > 0 and D['O'][t] - D['O'][j] < a:
                    j -= 1
            E = 0
            for k in range(j, t):
                E = D['p'] ** D['exps'][k] * E + 2 ** (k - j) * D['deps'][k]
            M = D['p'] ** a
            need(
                E * pow(2, -(t - j), M) % M == L['r'][t],
                'sufficient suffix memory exactly predicts residue',
            )
            memory.append(t - j)
        # A finite-history estimator, not a theorem about deterministic mixing.
        short = {}
        for k in (2, 4, 8):
            conditional = defaultdict(Counter)
            for t in range(max(start, k), end):
                conditional[tuple(D['exps'][t - k : t])][L['r'][t] % 2] += 1
            total = sum(sum(c.values()) for c in conditional.values())
            correct = sum(max(c.values()) for c in conditional.values())
            short[k] = dict(
                training_majority=[correct, total], distinct_words=len(conditional)
            )
        pd = [t for t in pd_indices(D['vals'][: end + 1]) if start <= t < end]
        dwell = Counter(L['a'][start:end])
        # Convergence of Q strengthens o(T) alignment to a uniform constant.
        # Here the rational endpoint is only a finite-horizon certificate.
        K = (
            next(
                t
                for t in range(end + 1)
                if (D['P'][end] + D['E'][end]) * D['P'][t]
                < 3 * (D['P'][t] + D['E'][t]) * D['P'][end]
            )
            if D['p'] == 3
            else None
        )
        spread_witness = None
        maxspread = 0
        if K is not None:
            for s in range(1, end - K + 1):
                counts = [L['O'][t + s] - L['O'][t] for t in range(K, end - s + 1)]
                spread = max(counts) - min(counts)
                need(
                    spread <= 2,
                    'all-start all-length tail alignment spread at most two',
                )
                if spread > maxspread:
                    maxspread = spread
                    spread_witness = dict(s=s, min=min(counts), max=max(counts))
        # Exact near-cycle identity for denominators of log_3(2).
        near = []
        denominators = (
            ((3, 2), (19, 12), (65, 41)) if D['p'] == 3 else ((2, 1), (7, 3), (65, 28))
        )
        for q, pow3 in denominators:
            pairs = []
            for t in range(start, end - q):
                if L['a'][t + q] != L['a'][t]:
                    continue
                h = D['O'][t + q] - D['O'][t]
                E = (D['E'][t + q] - D['p'] ** h * D['E'][t]) // 2**t
                need(
                    2**q * D['vals'][t + q] - D['p'] ** h * D['vals'][t] == E,
                    'near-cycle defect is the ordinary deposit',
                )
                pair = dict(
                    t=t,
                    level=L['a'][t],
                    odds=h,
                    delta=D['vals'][t + q] - D['vals'][t],
                    deposit=str(E),
                    q=q,
                    reference_odds=pow3,
                )
                pairs.append(pair)
            near.append(dict(q=q, count=len(pairs), examples=pairs[:3]))
        out.append(
            dict(
                map=tag,
                seed=seed,
                horizon=H,
                events=events,
                stats=stats,
                exact_suffix_memory=dict(min=min(memory), max=max(memory)),
                short_past=short,
                finite_pd_count=len(pd),
                uniform_alignment=dict(
                    tail_start=K, maxspread=maxspread, witness=spread_witness
                ),
                finite_pd_depths=dict(Counter(v2(D['vals'][t]) for t in pd)),
                levels=[dict(a=a, visits=n) for a, n in sorted(dwell.items())],
                near_cycles=near,
            )
        )
    return out
