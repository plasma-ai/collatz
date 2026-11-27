"""Exact suffix/rank inequalities and native arithmetic controls."""

from util.anchored_forward import strict_log_ratio
from util.source_cells import analyse
from util.deep_sources import require


def shifted_less(p, e, q):
    return p << e < q if e >= 0 else p < q << -e


def check(m, d=3, b=1):
    data = analyse(m, mult=d, add=b, detail=True)
    ns = list(map(int, data['ns']))
    A, w, mu = data['As'], data['ws'], data['mus']
    s = data['argmax'][1]
    g = mu[1] - mu[0]
    premises = (
        all(33 * (d * x + b) < 100 * x for x in ns[:s])
        and data['H0'] < A[s] <= data['H0'] + 11
        and 4 <= g <= 99
    )
    out = dict(
        m=str(m),
        mult=d,
        add=b,
        s=s,
        g=g,
        premises=premises,
        first_drop=data['first_rank_drop'],
    )
    if not premises:
        return out
    Rm = m**10 << mu[0]
    G = 99
    Q = None
    cut_depths = []
    for j in range(s):
        t = s - j
        x = ns[t]
        B = A[s] - A[t]
        c = 19 * j - 10 * B
        if B >= 11:
            G = min(G, c)
        require(g <= G, 'actual shared gain retained')
        Rt = x**10 << (mu[t] - w[t])
        Q = Rt if Q is None else min(Q, Rt)
        require(
            shifted_less(x**10, c + 3 * t - g, Rm),
            ('exact suffix time lower bound', m, j),
        )
        require(
            shifted_less(m**225 * x**95, 152 * j - 95 * B - 8 * g, Rm**8),
            ('exact suffix height lower bound', m, j),
        )
        D = j + (strict_log_ratio(Q << G, x**10) - c) // 3
        size_fails = not shifted_less(m**225 * x**95, 152 * j - 95 * B - 8 * G, Q**8)
        if s > D or size_fails:
            require(Q < Rm, ('suffix exclusion implies a literal rank drop', m, j))
            cut_depths.append(j)
        if (d, b) == (3, -1):
            require(s <= D and not size_fails, 'native minus cycle retained')
    out.update(cuts=len(cut_depths), first_cut=min(cut_depths) if cut_depths else None)
    return out


def run_checks():
    for p in range(1, 120):
        for q in range(1, 120):
            e = strict_log_ratio(p, q)
            require(shifted_less(q, e, p), 'strict ratio lower side')
            require(not shifted_less(q, e + 1, p), 'strict ratio upper side')
    rows = []
    for m in (
        30957503,
        21146727,
        1224961663,
        51173735510107,
        100759293214567,
        6852539645233079741799,
        7219136416377236271195,
        2081751768559,
    ):
        rows.append(check(m))
    for d, b, m in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 27)):
        row = check(m, d, b)
        require(row['first_drop'] is None, 'native rank-minimum cycle control')
        if d == 5:
            require(
                not row['premises'], 'five violates literal core drift or source shell'
            )
        rows.append(row)
    return dict(checks=rows)
