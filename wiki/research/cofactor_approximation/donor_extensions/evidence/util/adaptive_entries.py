"""Exact-price repair: keep all ordinary entries cheaper than the original."""

from common import require, OUTPUT
from gmpy2 import mpz
import json
from entries import entry

HERE = OUTPUT


def step(x):
    if x % 2:
        return ((3 * x + 1) // 2, 1, 1)
    if x % 4 == 0:
        return (3 * x // 4, 1, 2)
    return ((x - 2) // 4, 0, 2)


def complete(x, targets):
    a = b = t = 0
    match = None
    while x:
        if x in targets and match is None:
            match = dict(target_letters=targets[x], donor_letters=t)
        x, da, db = step(x)
        a += da
        b += db
        t += 1
        require(t < 2000000, 't < 2000000')
    return dict(J=b - 2 * a, a=a, b=b, t=t, match=match)


records = []
for h in range(2, 13, 2):
    H, r = (h + 2, (1 << h) - 1)
    A = mpz(9) ** (r + 1) - 1 >> H + 1
    n = 12 * mpz(8) ** r - 3
    z = mpz(3) ** H * A - 1
    targets = {}
    x = z
    while x >= n:
        targets[x] = len(targets)
        x, _, _ = step(x)
    target = complete(z, {})
    rows = []
    cache = {}
    for D in range(1, (r + 3) // 4 + 1):
        en = entry(A, D)
        require(en['kind'] == 'integer', "en['kind'] == 'integer'")
        m = en['m']
        if m >= n:
            rows.append(dict(D=D, priced=False, b_entry=en['b'], m_bits=m.bit_length()))
            continue
        if m not in cache:
            cache[m] = complete(m, targets)
        end = cache[m]
        delta = target['J'] - 2 * H - en['b'] - end['J']
        rows.append(
            dict(
                D=D,
                priced=True,
                b_entry=en['b'],
                m_bits=m.bit_length(),
                m_small=int(m) if m.bit_length() <= 63 else None,
                clock_delta=delta,
                formal=delta == 0,
                pre_descent_meeting=end['match'],
            )
        )
    paid = [v for v in rows if v['priced']]
    forms = [v for v in paid if v['formal']]
    meets = [v for v in paid if v['pre_descent_meeting'] is not None]
    summary = dict(
        h=h,
        number=len(rows),
        priced=len(paid),
        first_priced_D=paid[0]['D'] if paid else None,
        formal_count=len(forms),
        pre_descent_count=len(meets),
        formal_examples=forms[:8],
        pre_descent_examples=meets[:8],
        min_delta=min((v['clock_delta'] for v in paid)) if paid else None,
        max_delta=max((v['clock_delta'] for v in paid)) if paid else None,
    )
    print(json.dumps(summary), flush=True)
    records.append(dict(summary=summary, rows=rows))
(HERE / 'adaptive_entries.json').write_text(json.dumps(records, indent=2) + '\n')

require(
    [
        (
            v['summary']['number'],
            v['summary']['priced'],
            v['summary']['first_priced_D'],
            v['summary']['formal_count'],
        )
        for v in records
    ]
    == [
        (1, 1, 1, 0),
        (4, 4, 1, 0),
        (16, 16, 1, 0),
        (64, 48, 11, 0),
        (256, 172, 77, 10),
        (1024, 664, 353, 50),
    ],
    'exact-price domain and counts',
)
require(
    all(v['summary']['pre_descent_count'] == 0 for v in records),
    'no pre-descent meeting in exact-price tests',
)
