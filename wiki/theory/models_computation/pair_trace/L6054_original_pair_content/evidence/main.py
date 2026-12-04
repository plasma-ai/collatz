"""Check original pair content and the guarded three-row counterexample.

From the repository root:
cd wiki/theory/models_computation/pair_trace/L6054_original_pair_content
uv run --no-sync python -O evidence/main.py
Full and quick modes run the same deterministic finite checks.
Normally under one minute and below 1 GiB. No cached output is read.
Infinite statements rely on the owning proof, not this finite domain.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from itertools import combinations
from math import gcd

from tools import Checker, evidence_parser


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def val(a, p):
    if not a:
        return None
    a = abs(a)
    result = 0
    while a % p == 0:
        a //= p
        result += 1
    return result


def affine(word, a=3, b=1):
    mul, carry, scale = 1, 0, 1
    for bit in word:
        if bit == '1':
            mul, carry = a * mul, a * carry + b * scale
        scale *= 2
    return mul, carry, scale


def step(x, a=3, b=1):
    x = F(x)
    require(x.denominator % 2 == 1, 'odd rational denominator')
    parity = x.numerator % 2
    return ((a * x + b) / 2 if parity else x / 2), str(parity)


def actual(n, a=3, b=1):
    states, bits = [n], ''
    seen = {n}
    for _ in range(10000):
        value, bit = step(states[-1], a, b)
        require(value.denominator == 1, 'actual integer orbit')
        states.append(int(value))
        bits += bit
        if value in seen:
            return states, bits
        seen.add(value)
    raise RuntimeError('uncertified finite actual orbit')


def clear(x, a=3, b=1):
    word, states = '', [x]
    for _ in range(10000):
        if states[-1].denominator == 1:
            return int(states[-1]), word, states
        nxt, bit = step(states[-1], a, b)
        states.append(nxt)
        word += bit
    raise RuntimeError('clearing calculation unfinished')


def records(n, a=3, b=1):
    xstates, xword = actual(n, a, b)
    h = (n - 1) // 2
    y, yword = F(h), ''
    rows = []
    floor = n
    for t in range(len(xword)):
        N = t + 1
        X = xstates[N]
        floor = min(floor, X)
        s, r = xword[:N].count('1'), yword.count('1')
        lag = s - r
        if lag > 0:
            kappa = y - F(X, a**lag)
            if kappa > 0 and kappa.denominator > 1:
                M, w, states = clear(kappa, a, b)
                k, K = len(w), t + len(w)
                pm, Cu, scale = affine(xword[:N], a, b)
                vm, Cv, vscale = affine(yword + w, a, b)
                require(
                    pm == vm == a**s and scale == 2**N and vscale == 2**K,
                    'whole counts and lengths',
                )
                require(w.count('1') == lag, 'all clearing odd steps')
                # The negative half boundary uses the positive-three
                # intercept identity; the native five-map has a different
                # half-boundary constant and is tested only through raw rows.
                if a == 3 and b == 1:
                    require(
                        2 * Cv - Cu - 3**s == 2 ** (K + 1) * M,
                        'original terminal identity',
                    )
                    require(3**s * n + Cu == 2**N * X, 'original source equation')
                    if k > val(X, 2):
                        require(
                            val(3**s * n + 2 * Cv - 3**s, 2) == N + val(X, 2),
                            'single clearing adds no useful precision',
                        )
                    else:
                        yy = y
                        for bit in w:
                            yy, literal = step(yy)
                            require(
                                bit == literal,
                                'clearing actually followed before return',
                            )
                        require(yy == M + F(X, 2**k), 'guarded return endpoint')
                rows.append(
                    dict(
                        n=n,
                        t=t,
                        N=N,
                        X=X,
                        Y=int(y),
                        s=s,
                        r=r,
                        a=lag,
                        k=k,
                        K=K,
                        M=M,
                        w=w,
                        Cu=Cu,
                        Cv=Cv,
                        original_floor=floor == n,
                        peak=str(max(states)),
                    )
                )
        y, bit = step(y, a, b)
        yword += bit
    return rows, xword


def suffix(u, v):
    k = 0
    while k < min(len(u), len(v)) and u[-1 - k] == v[-1 - k]:
        k += 1
    return u[-k:] if k else ''


def pair(i, j, word, a=3):
    n = i['n']
    HA = 2 ** j['K'] * a ** i['s'] - 2 ** i['K'] * a ** j['s']
    HB = 2 ** j['K'] * i['Cu'] - 2 ** i['K'] * j['Cu']
    if not HA and not HB:
        return None
    evaluation = HA * n + HB
    content = gcd(abs(HA), abs(HB))
    pa, pb = HA // content, HB // content
    odd_suffix = suffix(i['w'], j['w']).count('1')
    odd_content = content >> val(content, 2)
    require(odd_content % a**odd_suffix == 0, 'whole terminal odd content')
    result = dict(
        i=i['t'],
        j=j['t'],
        M=i['M'],
        primitive=[pa, pb],
        valuation=val(pa * n + pb, 2),
        height=abs(pa) + abs(pb),
        terminal_odds=odd_suffix,
        odd_content=str(odd_content),
    )
    if evaluation:
        result['quality'] = str(F(2 ** val(pa * n + pb, 2), abs(pa) + abs(pb)))
    else:
        result['cycle'] = True
    if j['s'] > i['s']:
        d = j['K'] - i['K']
        dp, dm = max(d, 0), max(-d, 0)
        odds = j['s'] - i['s']
        L = j['t'] - i['t']
        _, Cv, _ = affine(word[i['N'] : j['N']], a)
        common_K = min(i['K'], j['K'])
        DA = 2**dp - 2**dm * a**odds
        DB = DA * i['Cu'] - 2 ** (i['N'] + dm) * Cv
        require(HA // (2**common_K * a ** i['s']) == DA, 'paired first coefficient')
        require(HB // 2**common_K == DB, 'paired second coefficient')
        q = i['s'] if DB == 0 else min(i['s'], val(DB, a))
        extra_two = val(DA, 2) if DB == 0 else min(val(DA, 2), val(DB, 2))
        g0 = gcd(abs(DA) // 2 ** val(DA, 2), Cv)
        require(
            content == 2 ** (common_K + extra_two) * a**q * g0,
            'exact full content factorization',
        )
        lower = F(
            a**q * g0 * 2 ** (i['N'] + min(dp, L + dm)), a ** i['s'] * abs(DA) + abs(DB)
        )
        if evaluation:
            require(
                F(2 ** val(pa * n + pb, 2), abs(pa) + abs(pb)) >= lower,
                'full original priced quality',
            )
            require(
                F(2 ** val(pa * n + pb, 2), abs(pa) + abs(pb)) <= n,
                'actual-source nonzero size bound',
            )
        result.update(
            dK=d, O=odds, L=L, q=q, numerical_factor=str(g0), lower_quality=str(lower)
        )
    return result


def triple(i, j, k):
    rs = [i, j, k]
    n = i['n']
    terminal = [2 ** r['K'] for r in rs]
    values = [3 ** r['s'] * n + r['Cu'] for r in rs]
    c = [
        terminal[1] * values[2] - terminal[2] * values[1],
        terminal[2] * values[0] - terminal[0] * values[2],
        terminal[0] * values[1] - terminal[1] * values[0],
    ]
    g = gcd(*c)
    if not g:
        return None
    c = [v // g for v in c]
    if not all(c):
        return None
    A = sum(v * 3 ** r['s'] for v, r in zip(c, rs))
    B = sum(v * r['Cu'] for v, r in zip(c, rs))
    if not A and not B:
        return None
    require(sum(v * w for v, w in zip(c, terminal)) == 0, 'terminal cancels in triple')
    require(A * n + B == 0, 'nonzero triple can vanish at original')
    require(
        sum(v * (2 * r['Cv'] - 3 ** r['s']) for v, r in zip(c, rs)) == B,
        'cleared and raw triple agree',
    )
    return dict(
        n=n,
        cuts=[r['t'] for r in rs],
        M=i['M'],
        K=[r['K'] for r in rs],
        coefficients=c,
        row=[A, B],
        original_floor=all(r['original_floor'] for r in rs),
        norm=sum(abs(v) for v in c),
    )


def checked_rows():
    summary, witnesses, triples = [], {}, []
    count, factored, zero_evaluations = 0, 0, 0
    numerical = []
    for n in sorted(set(range(3, 128, 2)) | {2815}):
        rows, word = records(n)
        selected = []
        for i, j in combinations(rows, 2):
            if i['M'] != j['M']:
                continue
            p = pair(i, j, word)
            if p:
                count += 1
                zero_evaluations += bool(p.get('cycle', False))
                factored += 'numerical_factor' in p
                if int(p.get('numerical_factor', '1')) > 1 and len(numerical) < 6:
                    numerical.append(dict(n=n, **p))
                selected.append(p)
                if n in (27, 31, 111) and (i['t'], j['t']) in (
                    (18, 22),
                    (32, 39),
                    (17, 27),
                ):
                    witnesses[str(n)] = p
        banks = {}
        for r in rows:
            if r['original_floor']:
                banks.setdefault(r['M'], []).append(r)
        for group in banks.values():
            for a, b, c in combinations(group, 3):
                tr = triple(a, b, c)
                if tr:
                    triples.append(tr)
        if n in (27, 31, 111, 2815):
            summary.append(
                dict(
                    n=n,
                    centers=len(rows),
                    nonzero_pairs=len(selected),
                    best=max(
                        (p for p in selected if 'quality' in p),
                        key=lambda p: F(p['quality']),
                        default=None,
                    ),
                )
            )
    triples.sort(key=lambda r: (r['norm'], r['n'], r['cuts']))
    require(triples, 'test of attempted many-row nonvanishing has a witness')
    require(witnesses['27']['primitive'] == [295245, 416993], 'displayed row at 27')
    require(
        witnesses['31']['primitive'] == [-133660068705, -254584381249],
        'displayed row at 31',
    )
    require(
        witnesses['111']['primitive'] == [6908733, -28671859], 'displayed row at 111'
    )
    # Repair: put the positive weight at the largest normalized value.
    rows27, _ = records(27)
    chosen = [next(r for r in rows27 if r['t'] == t) for t in (6, 7, 9)]
    separated = [-8, 8, -1]
    normalized = [F(3 ** r['s'] * 27 + r['Cu'], 2 ** r['K']) for r in chosen]
    require(
        normalized[1] > max(normalized[0], normalized[2]), 'strict value separation'
    )
    require(
        sum(c * 2 ** r['K'] for c, r in zip(separated, chosen)) == 0,
        'sign-separated terminal cancellation',
    )
    sepA = sum(c * 3 ** r['s'] for c, r in zip(separated, chosen))
    sepB = sum(c * r['Cu'] for c, r in zip(separated, chosen))
    require(
        sepA == 5103 and sepB == 6603 and sepA * 27 + sepB == 144384,
        'sign-separated row is nonzero at the original',
    )
    # Control: any periodic orbit can give a nonzero pair row vanishing
    # at its original; this must remain exempt in the nondivergence proof.
    minus_word = '110'
    p, c, two = affine(minus_word, 3, -1)
    require(
        p * 5 + c == two * 5 and p - two != 0,
        'minus cycle has a nonzero cycle row vanishing at 5',
    )
    result = dict(
        summary=summary,
        pair_count=count,
        factorization_count=factored,
        nonzero_coefficient_zero_evaluations=zero_evaluations,
        displayed_rows=witnesses,
        triple_counterexamples=triples[:8],
        extra_numerical_content=numerical,
        separated_repair=dict(
            n=27,
            cuts=[6, 7, 9],
            coefficients=separated,
            row=[sepA, sepB],
            value=144384,
            primitive_quality='512/1951',
        ),
        minus_cycle=[p - two, c],
        all_original_sources_retained=True,
    )
    return result


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    result = checked_rows()
    checker.check(
        'complete coefficient content on all 6156 rows',
        result['pair_count'] == result['factorization_count'] == 6156,
    )
    checker.check(
        '105 eventual-periodicity zero controls',
        result['nonzero_coefficient_zero_evaluations'] == 105,
    )
    witness = result['triple_counterexamples'][0]
    checker.check(
        'full-guard original 27 counterexample',
        witness['n'] == 27
        and witness['cuts'] == [6, 7, 9]
        and witness['row'] == [-729, 19683],
    )
    checker.check(
        'sign-separated repair retains nonzero value',
        result['separated_repair']['value'] == 144384,
    )
    print(json.dumps(result, indent=2))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
