"""Complete-source first test for shifts that retain the missing conductor.

All proper shifts and every integer level giving both carry signs are
found by exact integer log brackets. The count-proportional subclass is
distinguished from shifts using another ratio.
"""

from __future__ import annotations

from math import gcd
from pathlib import Path
from fractions import Fraction as F
import json

from .arithmetic import rho, word, need
from .sources import sources
from .tall import ALPHA, BETA, balanced_tail

HERE = Path(__file__).resolve().parents[1] / 'output'


def floor_log_ratio(n, d):
    q = n.bit_length() - d.bit_length()
    if (n < d * (1 << q)) if q >= 0 else (n * (1 << -q) < d):
        q -= 1
    return q


def examine(name, w):
    K, A = len(w), sum(w)
    D = (1 << A) - 3**K
    ys = [rho(w)]
    for e in w:
        z = 3 * ys[-1] + D
        need(z % (1 << e) == 0 and (z >> e) % 2 == 1, 'native source')
        ys.append(z >> e)
    need(ys[-1] == ys[0], 'source closure')
    ys.pop()
    csrc = D // gcd(D, ys[0])
    pref = [0]
    for e in w * 2:
        pref.append(pref[-1] + e)
    rows = []
    for s in range(1, K):
        windows = [pref[i + s] - pref[i] for i in range(K)]
        logs = [windows[i] + floor_log_ratio(ys[(i + s) % K], ys[i]) for i in range(K)]
        for level in range(min(logs) + 1, max(logs) + 1):
            ds = [level - W for W in windows]
            carries = []
            expected_den = csrc // gcd(csrc, (1 << level) - 3**s)
            for i, d in enumerate(ds):
                X, Y = ys[i], ys[(i + s) % K]
                C = Y - (X << d) if d >= 0 else (Y << -d) - X
                need(C != 0, 'primitive rational phases cannot be dyadic multiples')
                need(D // gcd(D, C) == expected_den, 'all-phase shifted denominator')
                carries.append(C)
            need(min(carries) < 0 < max(carries), 'exact reversal-level census')
            events = []
            for i in range(K):
                if ds[i] != 0 or ds[(i + 1) % K] != 1 or carries[i] <= 0:
                    continue
                ell = 1
                while ds[(i + ell) % K] > 0:
                    ell += 1
                    need(ell < K, 'positive excursion closes')
                if ds[(i + ell) % K] == 0 and carries[(i + ell) % K] < 0:
                    events.append([i, ell])
            need(events, 'a varying sign supplies a reversing positive excursion')
            rows.append(
                dict(
                    s=s,
                    level=level,
                    proportional=K * level == s * A,
                    carry_denominator=str(expected_den),
                    events=events,
                )
            )
    g = gcd(K, A)
    for h in range(2, g + 1):
        if g % h == 0:
            need(
                any(r['s'] == K // h and r['level'] == A // h for r in rows),
                'every proper exact count subdivision has a reversal',
            )
    nonprop = [r for r in rows if not r['proportional']]
    return dict(
        name=name,
        K=K,
        A=A,
        source_denominator=str(csrc),
        minimum=str(F(min(ys), D)),
        levels=len(rows),
        nonproportional=len(nonprop),
        first_nonproportional=nonprop[0] if nonprop else None,
        proportional_rows=[r for r in rows if r['proportional']],
        rows=rows,
    )


def main():
    selected = [
        (name, w)
        for name, w in sources()
        if name.startswith('seeded/') or name == 'nonpaired_sigma/21'
    ]
    p, r = 16, 39
    tau = balanced_tail(p, r)
    selected.append(
        ('tall_468', word(list(map(int, ALPHA)) + tau + list(map(int, BETA)) + tau))
    )
    rows = [examine(name, w) for name, w in selected]
    need(
        len(rows) == 6
        and sum(row['levels'] for row in rows) == 3046
        and sum(row['nonproportional'] for row in rows) == 2996
        and sum(row['K'] * row['levels'] for row in rows) == 1040222,
        'complete stated shifted comparison domain',
    )
    (HERE / 'shifted_comparisons.json').write_text(json.dumps(rows, indent=2) + '\n')
    for row in rows:
        print(
            json.dumps(
                {
                    k: v
                    for k, v in row.items()
                    if k
                    not in (
                        'rows',
                        'proportional_rows',
                        'minimum',
                        'source_denominator',
                    )
                }
            )
        )


if __name__ == '__main__':
    main()
