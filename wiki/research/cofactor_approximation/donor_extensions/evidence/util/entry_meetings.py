"""First-test a priced rational-entry band against actual normalized tails."""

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


def completed(x, targets):
    a = b = t = 0
    match = None
    while x:
        if x in targets and match is None:
            match = dict(target_letters=targets[x], donor_letters=t)
        x, da, db = step(x)
        a += da
        b += db
        t += 1
        if t >= 2000000:
            return dict(kind='censored', a=a, b=b, t=t, match=match)
    return dict(kind='complete', a=a, b=b, t=t, J=b - 2 * a, match=match)


records = []
for h in range(2, 15, 2):
    H, r = (h + 2, (1 << h) - 1)
    A = mpz(9) ** (r + 1) - 1 >> H + 1
    n = 12 * mpz(8) ** r - 3
    z = mpz(3) ** H * A - 1
    targets = {}
    x = z
    while x >= n:
        targets[x] = len(targets)
        x, _, _ = step(x)
        require(len(targets) < 2000000, 'len(targets) < 2000000')
    target = completed(z, {})
    require(target['kind'] == 'complete', "target['kind'] == 'complete'")
    depths = (
        range((r + 3) // 4, 5 * r + 1)
        if h <= 8
        else sorted(set([(r + 3) // 4, (r + 1) // 2, r, 2 * r, 3 * r, 4 * r, 5 * r]))
    )
    cache = {}
    rows = []
    for D in depths:
        en = entry(A, D)
        require(en['kind'] == 'integer', "en['kind'] == 'integer'")
        m = en['m']
        require(0 <= m < mpz(8) ** r - 1, '0 <= m < mpz(8) ** r - 1')
        if m not in cache:
            cache[m] = completed(m, targets)
        end = cache[m]
        require(end['kind'] == 'complete', "end['kind'] == 'complete'")
        clock_delta = target['J'] - 2 * H - en['b'] - end['J']
        rows.append(
            dict(
                D=D,
                b_entry=en['b'],
                m_bits=m.bit_length(),
                m_small=int(m) if m.bit_length() <= 63 else None,
                J_m=end['J'],
                formal=clock_delta == 0,
                clock_delta=clock_delta,
                pre_descent_meeting=end['match'],
            )
        )
    forms = [v for v in rows if v['formal']]
    meets = [v for v in rows if v['pre_descent_meeting'] is not None]
    report = dict(
        h=h,
        r=r,
        number=len(rows),
        distinct_entries=len(cache),
        target_J=target['J'],
        target_binary=target['b'],
        first_descent_letters=len(targets),
        formal_count=len(forms),
        pre_descent_meeting_count=len(meets),
        formal_examples=forms[:6],
        pre_descent_meeting_examples=meets[:6],
        min_clock_delta=min((v['clock_delta'] for v in rows)),
        max_clock_delta=max((v['clock_delta'] for v in rows)),
    )
    print(json.dumps(report), flush=True)
    records.append(dict(summary=report, rows=rows))
(HERE / 'entry_meetings.json').write_text(json.dumps(records, indent=2) + '\n')

require(
    [(v['summary']['number'], v['summary']['distinct_entries']) for v in records[:4]]
    == [(15, 6), (72, 15), (300, 30), (1212, 60)],
    'complete guaranteed bands',
)
require(
    all(
        v['summary']['formal_count'] == v['summary']['pre_descent_meeting_count'] == 0
        for v in records
    ),
    'band failures',
)
