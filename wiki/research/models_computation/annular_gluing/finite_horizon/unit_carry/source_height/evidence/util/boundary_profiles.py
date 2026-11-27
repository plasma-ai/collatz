"""Exact first tests of a boundary-rank transfer and two-anchor repair."""

import json
from util.deep_sources import analyse, H, require, test_rank

SOURCES = (
    51173735510107,
    3542887,
    30957503,
    21146727,
    1224961663,
    1837442495,
    3743559068799,
    100759293214567,
    104899295810901231,
    268360655214719480367,
    6852539645233079741799,
    7219136416377236271195,
)


def row(m, mult=3, add=1):
    d = analyse(m, mult=mult, add=add, detail=True)
    ns, A, w = list(map(int, d['ns'])), d['As'], d['ws']
    p, T = d['J0'] + 1, d['T']
    mu = d['mus']
    first = d['first_rank_drop']
    s1 = d['argmax'][1]
    ans = dict(
        m=m,
        mult=mult,
        add=add,
        p=p,
        T=T,
        first=first,
        y=ns[p],
        A=A[p],
        s1=s1,
        support1=ns[s1],
        first_support_smaller=ns[s1] < m,
        exit_smaller=ns[p] < m,
        first_drop=first == 1,
        exit_drop=p <= T and test_rank(m, ns[p], A[p], p, mu[p] - mu[0]),
        old_mu=mu[0],
        exit_w=w[p],
    )
    # Transfer a known endpoint's full finite rank to every original horizon.
    y = ns[p]
    dy = analyse(y, mult=mult, add=add, detail=True)
    lam = dy['mus'][0]
    Kp = A[p] + H(y, 16)
    certs = []
    for t in range(1, min(p, T) + 1):
        Kt = A[t] + H(ns[t], 16)
        observed = max(w[s] for s in range(t, p + 1) if A[s] <= Kt)
        # A complete rank at y covers all the tail through Kp.  When Kt>Kp,
        # at most 9 per extra valuation unit can be gained after that horizon.
        bound = max(observed, w[p] + lam + 9 * max(0, Kt - Kp))
        require(bound >= mu[t], ('cut upper bound', m, t))
        if test_rank(m, ns[t], A[t], t, bound - mu[0]):
            certs.append(t)
    ans['cut_first_certificate'] = min(certs, default=None)
    ans['lambda_y'] = lam
    ans['endpoint_rank_bits'] = (y**10).bit_length() + lam
    ans['source_rank_bits'] = (m**10).bit_length() + mu[0]
    return ans


def run_checks():
    out = []
    for m in SOURCES:
        r = row(m)
        require(r['cut_first_certificate'] is not None, 'literal splice calibration')
        out.append(r)
        print(json.dumps(r), flush=True)
    for d, b, m in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 27)):
        r = row(m, d, b)
        require(r['first'] is None and not r['exit_drop'], 'native retained')
        out.append(r)
        print(json.dumps(r), flush=True)

    return {'boundary_tests': out}
