"""Same-original companion merger and whole-progression first-descent certificates."""

from fractions import Fraction as F
from collections import Counter
from .common import require
from .core import T, rank, v2, v3, pi, Q


def affine_path(n, length):
    out = []
    a = c = 0
    x = n
    for t in range(length + 1):
        d = v2(x)
        u = x >> d
        s = v3(u + 1)
        slope = F(2, 3) ** s * F(3**a, 2 ** (t + d))
        out.append(dict(t=t, x=x, a=a, c=c, d=d, s=s, rank=rank(x), slope=slope))
        if x & 1:
            a += 1
            c = 3 * c + 2**t
        x = T(x)
    return out


def certificate(r):
    n, m = (r['n'], r['m'])
    R = n + 1
    ta, tb = (r['ta'], r['tb'])
    tau = r['tau']
    ps = affine_path(n, tau)
    pm = affine_path(m, tb)
    require(rank(n) == R, 'canonical original')
    require(rank(m) == (n + 5) // 2, 'same companion rank')
    require(ps[ta]['x'] == pm[tb]['x'], 'literal merger')
    require(all((p['rank'] >= R for p in ps[:tau])), 'no earlier rank decrease')
    require(all((p['slope'] >= 1 for p in ps[:tau])), 'pre-descent slopes')
    require(ps[tau]['slope'] < 1 and ps[tau]['rank'] < R, 'first descent persists')
    S = 1 + max((p['s'] for p in ps))
    E = max((p['t'] + p['d'] + 1 for p in ps))
    E = max(E, tb + 3)
    P = 3**S * 2**E
    for p in ps:
        delta = F(3 ** p['a'] * P, 2 ** (p['t'] + p['d']))
        require(delta.denominator == 1, 'integral source oddpart coefficient')
        require(v3(delta.numerator) > p['s'], 'ternary valuations fixed')
        require(delta.numerator % 2 == 0, 'binary valuation fixed')
        require(p['rank'] - R >= 0 if p['t'] < tau else p['rank'] < R, 'seed rank')
    words = []
    qp = []
    for path, end, start in ((ps, ta, n), (pm, tb, m)):
        w = ''.join(('O' if p['x'] & 1 else 'E' for p in path[:end]))
        words.append(w)
        q = sum((w[i] == 'E' and (i == 0 or w[i - 1] != 'E') for i in range(len(w))))
        st = pi(start)
        lst = [st]
        for _ in range(q):
            st = Q(*st)
            lst.append(st)
        require(st == pi(path[end]['x']), 'both Q clocks')
        qp.append(lst)
    qs = [len(p) - 1 for p in qp]
    g = sum(qs)
    c = Counter(qp[0][:-1])
    c.subtract(qp[1][:-1])
    exact = sum((abs(v) for v in c.values()))
    require(9**g * rank(m) ** 8 <= 8**g * R**8, 'eighth-power payment')
    src = ps[ta]
    comp = pm[tb]
    require(
        F(3 ** src['a'], 2**ta) == F(3 ** (comp['a'] + 1), 2 ** (tb + 2)),
        'merger slope identity',
    )
    require(
        F(src['c'], 2**ta) == F(11 * 3 ** comp['a'] + 4 * comp['c'], 2 ** (tb + 2)),
        'merger carry identity',
    )
    z = T(n)
    x = m
    d = -1
    e = F(5, 2)
    ts = 1
    tm = 0
    deep = []
    reentry = []
    rows = []
    while ts < ta:
        ga = v2(3 * z + 1)
        gb = v2(3 * x + 1)
        e = (3 * e + 1 - F(2) ** d) / 2**gb
        d += ga - gb
        z = 3 * z + 1 >> ga
        x = 3 * x + 1 >> gb
        ts += ga
        tm += gb
        if ts >= 54:
            rows.append([ts, tm, d, str(e), z, x])
        if d <= -5 and e > 0:
            deep.append([ts, tm, d, str(e)])
        if ts > 54 and x >= z:
            reentry.append([ts, tm, d, str(e)])
    require((ts, tm) == (ta, tb), 'matched common-odd endpoint')
    for u in (0, 1, 2, 7, 19):
        nn = n + P * u
        mm = (3 * nn + 11) // 4
        xx = nn
        for t in range(tau + 1):
            p = ps[t]
            require(xx * 2**t == 3 ** p['a'] * nn + p['c'], 'source affine replay')
            require(
                rank(xx) >= nn + 1 if t < tau else rank(xx) < nn + 1,
                'lifted first descent',
            )
            xx = T(xx)
        xx = nn
        yy = mm
        for _ in range(ta):
            xx = T(xx)
        for _ in range(tb):
            yy = T(yy)
        require(xx == yy, 'lifted merger')
    return dict(
        x=r['x'],
        n=n,
        m=m,
        ta=ta,
        tb=tb,
        tau=tau,
        Q_clocks=qs,
        norm_bound=g,
        seed_exact_norm=exact,
        S=S,
        E=E,
        period=P,
        words=words,
        rank_slopes_min=str(min((p['slope'] for p in ps[:tau]))),
        rank_slope_at_descent=str(ps[tau]['slope']),
        deep=deep,
        reentry=reentry[:3],
        exit_rows=rows,
        merger_coefficients=dict(
            source_a=src['a'],
            source_c=src['c'],
            companion_a=comp['a'],
            companion_c=comp['c'],
        ),
    )


def ancillary():
    """Small exact witnesses fixing the scope of earlier exit diagnostics."""
    from .core import N0, PERIOD, word, qclock
    from .certificates import first_descent

    n = N0
    R = n + 1
    m = (3 * n + 11) // 4
    require(16 * word(m, 56)[3] == word(n, 54)[3] + 9, 'prescribed original exit chart')
    target, y = first_descent(n)
    require(
        (target, qclock(n, y), rank(y)) == (154, 45, 876859201180),
        'original own-rank payment',
    )
    comp = [m]
    while comp[-1] != 1:
        comp.append(T(comp[-1]))
        require(len(comp) <= 10000, 'finite companion witness replay')
    dead = next(i for i in range(len(comp)) if max(comp[i:]) < R - 1)
    require(dead == 59, 'specified companion suffix is below original')
    source = n
    for _ in range(155):
        require(source not in comp, 'no original-prefix meeting before own descent')
        source = T(source)
    H = 2752071630847
    w, a, b, y = word(H, 65)
    require(
        (a, b) == (41, 46715212954948483171),
        'exact sixty-five-letter descent certificate',
    )
    require(2**65 - 3**41 == 420491770248316829, 'positive descent coefficient')
    t, yy = first_descent(H)
    require((t, qclock(H, yy)) == (63, 12), 'earlier seed descent clock')
    n = N0 + 180 * PERIOD
    z = word(n, 69)[3]
    sibling = (z - (4**3 - 1) // 3) // 4**3
    require(sibling == 657255242184831943433, 'positive sibling witness')
    require(3 * z + 1 == 4**3 * (3 * sibling + 1), 'sibling ladder affine identity')
    require(
        rank(sibling) == 292113440971036419304 < n + 1, 'sibling rank pays original'
    )
    meet = word(n, 77)[3]
    require(Q(*pi(sibling)) == pi(meet), 'sibling merger by the stated source clock')
    t, yy = first_descent(n)
    require(t == 85, 'sibling certificate precedes original descent')
    return dict(
        original_descent=154,
        companion_small_suffix=59,
        sibling_lift=180,
        sibling_meeting=77,
        sibling_first_descent=85,
    )
