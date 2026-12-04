"""Disjoint root first-dip test on the original A=512 panel only."""

from __future__ import annotations

import bisect
import json
from collections import Counter, defaultdict
from fractions import Fraction as F
from pathlib import Path

from util import complete_pairs as cp
from util.fractional_price import energy, power

OUT = Path(__file__).resolve().parents[1] / 'output' / 'residue'
OUT.mkdir(parents=True, exist_ok=True)
A, B, t = 512, 1024, F(10, 21)


def need(test, why):
    if not test:
        raise ValueError(why)


def encode(value):
    if isinstance(value, F):
        return dict(exact=str(value), decimal=float(value))
    raise TypeError(type(value))


def run(q, c):
    records, done, _, peak = cp.trajectories(q, c)
    top = 2**22 if q == 5 else 1 << peak.bit_length()

    def step(n):
        return n // 2 if n % 2 == 0 else (q * n + c) // 2

    def label(n, H):
        k = bisect.bisect_left(records[n], H)
        if k < len(records[n]):
            return records[n][k]
        need(done[n], ('unresolved height', q, c, n, H))
        return 0

    roots = [n for n in range(1, B, 2) if step(n) >= B]
    prefixes = {}
    landing_roots = defaultdict(list)
    for n in roots:
        # First dip AFTER the initial root exit, so this also works for 5x+1.
        x, seen, highs = step(n), set(), []
        for _ in range(100000):
            if x < A:
                status, landing = 'dip', x
                need(A // 2 <= x < A, 'first dip is an even-step landing')
                landing_roots[x].append(n)
                break
            if x in seen:
                status, landing = 'repeat_above_A', None
                break
            seen.add(x)
            if not highs or x > highs[-1]:
                highs.append(x)
            if q == 5 and x >= cp.CEILING:
                status, landing = 'unresolved_above_A', None
                break
            x = step(x)
        else:
            raise AssertionError(('unresolved time cap', q, c, n))
        prefixes[n] = dict(status=status, landing=landing, highs=highs)

    prices = {
        key: [F(0), F(0)]
        for key in [
            'root',
            'pre',
            'post',
            'old_shift',
            'landing_discount',
            'weighted_landing',
        ]
    }
    levels, first_cross, max_mask_load = [], None, 0
    for j in range((top // B).bit_length()):
        H = B * 2**j
        direct = Counter(label(n, H) for n in roots)
        direct.pop(0, None)
        pre, post, mask = Counter(), Counter(), Counter()
        pre_roots, post_roots = defaultdict(list), defaultdict(list)
        for n in roots:
            pr = prefixes[n]
            k = bisect.bisect_left(pr['highs'], H)
            if k < len(pr['highs']):
                e = pr['highs'][k]
                pre[e] += 1
                pre_roots[e].append(n)
            elif pr['status'] == 'dip':
                y = pr['landing']
                mask[y] += 1
                e = label(y, H)
                if e:
                    post[e] += 1
                    post_roots[e].append(n)
            else:
                need(
                    pr['status'] == 'repeat_above_A',
                    'quinary unresolved root must cross every evaluated H',
                )
        need(direct == pre + post, ('disjoint first-dip vector identity', q, c, H))
        max_mask_load = max(max_mask_load, max(mask.values(), default=0))
        old = Counter(label(n, H) for n in range(1, A))
        old.pop(0, None)
        max_landing = max((len(v) for v in landing_roots.values()), default=0)
        need(
            all(post[e] <= max_landing * old[e] for e in post),
            'weighted old-source inclusion',
        )
        es = {
            key: energy(cnt)
            for key, cnt in [
                ('root', direct),
                ('pre', pre),
                ('post', post),
                ('old_shift', old),
            ]
        }
        # This is a FIRST-DIP-ONLY price: it does not include later mergers.
        es['landing_discount'] = energy(mask)
        # Repair: pay the number of distinct landings that subsequently merge.
        groups = Counter(label(y, H) for y in mask if label(y, H))
        weighted = [F(0), F(0)]
        for y, load in mask.items():
            e = label(y, H)
            if e:
                d = groups[e]
                load_power, d_power = power(load), power(d)
                for i in (0, 1):
                    weighted[i] += load_power[i] * d_power[i] / d
        need(es['post'][0] <= weighted[1], 'Holder weighted-landing bound')
        es['weighted_landing'] = weighted
        for key, bounds in es.items():
            for i in (0, 1):
                prices[key][i] += t**j * bounds[i] / A
        cross = [
            es['root'][0] - es['pre'][1] - es['post'][1],
            es['root'][1] - es['pre'][0] - es['post'][0],
        ]
        overlap = sorted(set(pre) & set(post))
        if overlap and first_cross is None:
            e = max(overlap, key=lambda e: pre[e] + post[e])
            first_cross = dict(
                H=H,
                exit=e,
                pre=pre[e],
                post=post[e],
                pre_roots=pre_roots[e],
                post_roots=post_roots[e],
            )
        levels.append(
            dict(
                j=j,
                H=H,
                survivors=sum(direct.values()),
                pre_count=sum(pre.values()),
                post_count=sum(post.values()),
                mask_count=sum(mask.values()),
                mask_max=max(mask.values(), default=0),
                root_energy=es['root'],
                pre_energy=es['pre'],
                post_energy=es['post'],
                cross_energy=cross,
                pre_post_overlap=len(overlap),
            )
        )
    tail = t ** len(levels) / (1 - t) * power(levels[-1]['survivors'])[1] / A
    need(q == 5 or tail == 0, 'complete ternary tail')
    # The landing-only proxy remains nonzero after all actual roots absorb.
    # Complete that proxy's tail explicitly on the two terminating panels.
    landing_proxy = None
    if q == 3:
        need(
            all(
                pr['status'] == 'dip' and pr['highs'][-1] < top
                for pr in prefixes.values()
            ),
            'all landing masks have stabilized',
        )
        final_landing = Counter({y: len(ns) for y, ns in landing_roots.items()})
        landing_tail = energy(final_landing)
        landing_proxy = [
            prices['landing_discount'][i]
            + t ** len(levels) / (1 - t) * landing_tail[i] / A
            for i in (0, 1)
        ]
    gap = [
        prices['root'][0] - prices['pre'][1] - prices['post'][1],
        prices['root'][1] - prices['pre'][0] - prices['post'][0],
    ]
    largest = max(landing_roots, key=lambda y: len(landing_roots[y]), default=None)
    report = dict(
        q=q,
        c=c,
        A=A,
        roots=len(roots),
        prefix_status=dict(Counter(pr['status'] for pr in prefixes.values())),
        distinct_landings=len(landing_roots),
        largest_landing=dict(y=largest, roots=landing_roots[largest])
        if largest
        else None,
        landing_histogram=dict(Counter(map(len, landing_roots.values()))),
        prices_over_A=prices,
        complete_landing_proxy_over_A=landing_proxy,
        omitted_cross_price_over_A=gap,
        remaining_root_price_upper_over_A=tail,
        first_cross=first_cross,
        levels=levels,
        prefixes=prefixes,
    )
    (OUT / f'root_dip_{q}_{c}.json').write_text(
        json.dumps(report, default=encode, indent=2) + '\n'
    )
    print(
        json.dumps(
            {
                key: value
                for key, value in report.items()
                if key not in ['levels', 'prefixes']
            },
            default=encode,
        ),
        flush=True,
    )


if __name__ == '__main__':
    for q, c in [(3, 1), (3, -1), (5, 1)]:
        run(q, c)
