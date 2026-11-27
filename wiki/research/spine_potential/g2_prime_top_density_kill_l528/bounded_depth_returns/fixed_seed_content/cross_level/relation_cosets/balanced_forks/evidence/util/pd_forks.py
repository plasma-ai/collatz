"""Actual pd transitions and adjacent-pair combs, including both failures.

Checks only finite convergent sources. Infinite occurrence is a written
conditional theorem; these finite histories are its controls, not a proof.
"""

import itertools
import json
import sys
from fractions import Fraction
from math import gcd
from pathlib import Path

sys.path.insert(0, sys.argv[1])
from util.checks import require
from util.relations import history, v2
from util.cosets import image
from balanced_shifts import measure


def all_pd(hist):
    require(hist[0][-1] in (2, 3), 'pd_forks: hist[0][-1] in (2, 3)')
    ds = [v2(z) for z in hist[0]]
    return [
        t
        for t in range(len(hist[1]) - 2)
        if all(3 * ds[s] - 2 * (s - t) <= 3 * ds[t] for s in range(t, len(ds)))
    ]


def verify_transitions(z0):
    hist = history(z0)
    pd = all_pd(hist)
    ds = [v2(z) for z in hist[0]]
    for t, s in zip(pd, pd[1:]):
        drop = 3 * ds[t] - 2 * t - (3 * ds[s] - 2 * s)
        require(
            0 <= drop <= (2 if ds[t] == 0 else 5),
            'pd_forks: 0 <= drop <= (2 if ds[t] == 0 else 5)',
        )
        if ds[s] < ds[t]:
            require(
                s == t + 1 and ds[s] == ds[t] - 1,
                'pd_forks: s == t + 1 and ds[s] == ds[t] - 1',
            )
        if ds[s] == ds[t]:
            require(
                s - t <= (1 if ds[t] == 0 else 2),
                'pd_forks: s - t <= (1 if ds[t] == 0 else 2)',
            )
    return len(pd) - 1


def canonical(z0, hist, d, a, b, c):
    ea, eb, ec = [hist[0][t + d] for t in (a, b, c)]
    r, s = v2(ea - eb), v2(eb - ec)
    if s < r + 2:
        return None
    require(r >= 2 and v2(ea - ec) == r, 'pd_forks: r >= 2 and v2(ea - ec) == r')
    ts = [a, b, b + 1, c + 1]
    N, M = c + 1, c + 1 + d
    if N + d + 1 >= len(hist[0]):
        return None
    vals = [hist[0][t + d] for t in ts]
    require(
        vals == [ea, eb, 3 * eb // 2, 3 * ec // 2],
        'pd_forks: vals == [ea, eb, 3 * eb // 2, 3 * ec // 2]',
    )
    de, do = ea - eb, 3 * (eb - ec) // 2
    g = gcd(de, do)
    cc = [do // g, -do // g, -de // g, de // g]
    require(cc[-1] % 2, 'pd_forks: cc[-1] % 2')
    require(v2(cc[0]) == s - r - 1, 'pd_forks: v2(cc[0]) == s - r - 1')
    require(
        sum(map(abs, cc)) >= 2 ** (s - r) + 2,
        'pd_forks: sum(map(abs, cc)) >= 2 ** (s - r) + 2',
    )
    require(
        sum(cc) == sum((x * y for x, y in zip(cc, vals))) == 0,
        'pd_forks: sum(cc) == sum((x * y for x, y in zip(cc, vals))) == 0',
    )
    initial = image(hist, ts, cc, 0)
    require(
        initial[0] % 2 and initial[0] * z0 + initial[1] == 0,
        'pd_forks: initial[0] % 2 and initial[0] * z0 + initial[1] == 0',
    )
    first_raw = image(hist, ts, cc, d + 1)
    first = measure(first_raw, z0)
    require(first['content'] % 2, "pd_forks: first['content'] % 2")
    require(
        first['precision'] == N + d + s, "pd_forks: first['precision'] == N + d + s"
    )
    if N + d + r + 1 < len(hist[0]):
        j = r + 1
        bb = hist[1][b + d + r]
        aa = hist[1][a + d + r]
        require(aa == 1 - bb, 'pd_forks: aa == 1 - bb')
        q = hist[1][b + d + r + 1]
        oe = sum(hist[1][b + d : b + d + r + 1])
        multiplier = 3 ** (oe - 1)
        require(oe >= 1, 'pd_forks: oe >= 1')
        baseline = (
            [multiplier * x for x in first_raw]
            if q == 0
            else [3**oe * x for x in image(hist, ts, cc, d)]
        )
        t = a + d + r
        W = [
            2 ** (M + r - t) * 2 * hist[2][t],
            2 ** (M + r - t) * (2 * hist[3][t] - 2**t),
        ]
        alpha = cc[0]
        raw_second = image(hist, ts, cc, d + j)
        require(
            raw_second == [x + (aa - bb) * alpha * y for x, y in zip(baseline, W)],
            'pd_forks: raw_second == [x + (aa - bb) * alpha * y for x, y in zip(baseline, W)]',
        )
        second = measure(raw_second, z0)
        require(
            second['precision'] == N + d + s - 1,
            "pd_forks: second['precision'] == N + d + s - 1",
        )
        determinant = first_raw[0] * raw_second[1] - first_raw[1] * raw_second[0]
        require(
            v2(determinant) == N + d + s - 1,
            'pd_forks: v2(determinant) == N + d + s - 1',
        )
    # Before either pair separates, all nonzero rows have one primitive
    # direction. The two group words are neighboring shifts of b's word.
    plateaus = []
    for j in range(1, min(r, len(hist[1]) - N - d) + 1):
        oe = sum(hist[1][b + d : b + d + j])
        oo = sum(hist[1][b + d + 1 : b + d + 1 + j])
        require(
            oe - oo == 1 - hist[1][b + d + j],
            'pd_forks: oe - oo == 1 - hist[1][b + d + j]',
        )
        f = measure(image(hist, ts, cc, d + j), z0)
        if oe != oo:
            require(
                f['primitive'] == first['primitive'],
                "pd_forks: f['primitive'] == first['primitive']",
            )
        else:
            require(f['value'] == 0, "pd_forks: f['value'] == 0")
        plateaus.append(dict(j=j, net_ones=oe - oo, form=f))
    after = []
    for j in range(r + 1, min(r + 13, len(hist[1]) - N - d) + 1):
        raw = image(hist, ts, cc, d + j)
        f = measure(raw, z0)
        require(
            raw[0] % 2 and f['content'] % 2, "pd_forks: raw[0] % 2 and f['content'] % 2"
        )
        if f['value'] and f['primitive'] != first['primitive']:
            after.append(
                dict(j=j, form=f, ratio=str(Fraction(f['Q']) / Fraction(first['Q'])))
            )
    best = max(after, key=lambda x: Fraction(x['ratio'])) if after else None
    return dict(
        seed=z0,
        d=d,
        starts=[a, b, c],
        cuts=ts,
        split_values=vals,
        contacts=[r, s],
        coefficients=cc,
        initial_multiplier=initial[0],
        first=first,
        plateau=plateaus,
        later=after,
        best=best,
    )


def main():
    transitions = sum(verify_transitions(z) for z in range(2, 1002))
    examples = []
    improvements = []
    top = None
    tested = 0
    padding = {}
    padded_matches = 0
    for z0 in (28, 704, 837800, 63728128, 4092, 27, 63728127):
        hist = history(z0)
        pd = set(all_pd(hist))
        count = 0
        for d in range(4):
            starts = [t for t in sorted(pd) if t + 1 in pd and v2(hist[0][t]) == d + 1]
            for a, b, c in itertools.combinations(starts, 3):
                if c + 1 + d + 2 >= len(hist[0]):
                    continue
                rec = canonical(z0, hist, d, a, b, c)
                if rec is None:
                    continue
                tested += 1
                count += 1
                key = (z0, a + d, b + d, c + d)
                if key in padding:
                    prior = padding[key]
                    require(
                        rec['coefficients'] == prior['coefficients'],
                        "pd_forks: rec['coefficients'] == prior['coefficients']",
                    )
                    require(
                        rec['first'] == prior['first'],
                        "pd_forks: rec['first'] == prior['first']",
                    )
                    require(
                        rec['plateau'] == prior['plateau'],
                        "pd_forks: rec['plateau'] == prior['plateau']",
                    )
                    require(
                        rec['later'] == prior['later'],
                        "pd_forks: rec['later'] == prior['later']",
                    )
                    padded_matches += 1
                else:
                    padding[key] = rec
                if len(examples) < 4:
                    examples.append(rec)
                if rec['best'] and Fraction(rec['best']['ratio']) > 1:
                    if len(improvements) < 4:
                        improvements.append(rec)
                    if top is None or Fraction(rec['best']['ratio']) > Fraction(
                        top['best']['ratio']
                    ):
                        top = rec
        print('source', z0, 'canonical banks', count, flush=True)
    Path(sys.argv[2]).write_text(
        json.dumps(
            dict(
                transition_sources=1000,
                transitions=transitions,
                canonical_banks=tested,
                padded_matches=padded_matches,
                examples=examples,
                improvements=improvements,
                best=top,
            ),
            indent=2,
        )
    )
    print('transition checks', transitions, 'canonical banks', tested)
    print('identical full-row depth paddings', padded_matches)
    print(
        'best later improvement',
        None
        if top is None
        else (top['seed'], top['starts'], top['best']['j'], top['best']['ratio']),
    )


if __name__ == '__main__':
    main()
