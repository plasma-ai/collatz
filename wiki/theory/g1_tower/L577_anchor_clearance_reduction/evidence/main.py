#!/usr/bin/env python3
"""Weakest-joint probe for the anchor-clearance reduction of L527's H1.

This script re-proves no cited row.  It checks, in exact integer arithmetic,
that the reduction's own statements hold on every orbit it examines, and that
each check is capable of failing.

Definitions are L527's, taken from its statement module:

    T(y) = (3y+1)//2 for odd y, y//2 for even y
    a_k  = v2(x_k + 1)                                (checkpoint depth)
    D3(x_k) = max_{t>=0} (3 a_{k+t} - 2t)             (an attained max)
    pd(k) iff D3(x_k) = 3 a_k

An ANCHOR is a maximal-odd-run start: a_r >= 1 and (r = 0 or a_{r-1} = 0).  For
an anchor r with d = a_r, the first even exit is e(r) = r + d and the clearance
is Q_r = D3(x_{e(r)}).

Checks:

  A  pd is an anchor-only record: for EVERY time k, pd(k) iff
     3a_k - 2k >= 3a_rho - 2rho for every anchor rho > k.  pd is computed here
     straight from L527's definition (an explicit max over the future), so this
     check does not presuppose the record reformulation.
  B  closed anchor form of the clearance:
     Q_r = max(0, max over anchors rho > r of [3a_rho - 2(rho - e(r))]).
  C  one-block recursion: for consecutive anchors r < r' with d' = a_{r'} and
     g = r' - e(r),  Q_r = max(0, 3d' - 2g, Q_{r'} - 2(d' + g)).
  C2 carry/reset dichotomy: if Q_r > max(0, 3d' - 2g) then
     Q_{r'} = Q_r + 2(d' + g) exactly.
  D  THEOREM U in anchor coordinates, plus autonomy: with x_r + 1 = 2^d m,
     the hop lands on the orbit's next anchor at time r + d + g with
     m' 2^{d'+g} = 3^d m + (2^g - 1), and d' >= 1.
  E  the minimum pd depth in a pd-anchor block is 0 when Q_r = 0 and
     ceil(Q_r / 5) when Q_r > 0.

Domain: every seed in [1, 5000) -- EVEN seeds included, so the initial even
segment that belongs to no anchor block is exercised -- plus a long-orbit
sample.  Orbits are followed exactly to their first 1; the truncation is exact
because the 1,2 cycle's depths are 1,0,1,0,... whose scores 3-2t, -2t, ... never
exceed the score at the first 1, and check T below verifies that arithmetic.

Mutation controls: every check above is re-run against a deliberately perturbed
prediction and MUST fail.  A check that cannot fail proves nothing, so a
control that does not fail makes the whole run red.

Standard library only, integers only, no floating point, deterministic, seconds.
Exit 0 iff every check passes AND every mutation control fails as designed.
Writes output/results.json.  A failure is a defect in the reduction, never in
the cited rows.
"""

from __future__ import annotations

import json
from pathlib import Path

STEP_CAP = 100_000
SEEDS = [
    *list(range(1, 5000)),
    2**17 - 1,
    2**20 - 1,
    27,
    703,
    9663,
    77671,
    113383,
    159487,
    626331,
    837799,
    1117065,
    1501353,
    1723519,
    2298025,
    3064033,
]


def v2(n: int) -> int:
    """Compute v2."""
    if not (n > 0):
        raise AssertionError('v2 expects a positive integer')
    return (n & -n).bit_length() - 1


def shortcut_t(n: int) -> int:
    """Compute shortcut t."""
    return (3 * n + 1) // 2 if n & 1 else n // 2


def orbit_to_one(seed: int) -> list[int]:
    """Compute orbit to one."""
    orbit = [seed]
    while orbit[-1] != 1:
        if len(orbit) > STEP_CAP:
            raise RuntimeError(f'seed {seed} did not reach 1 within {STEP_CAP}')
        orbit.append(shortcut_t(orbit[-1]))
    return orbit


def truncation_is_exact() -> bool:
    """The 1,2-cycle tail never beats the score at the first 1."""
    tail = [1 if i % 2 == 0 else 0 for i in range(512)]
    terms = [3 * tail[i] - 2 * i for i in range(len(tail))]
    return all(term <= terms[0] for term in terms)


def sweep(mutate: str | None) -> tuple[dict[str, int], dict[str, int]]:
    """Run every check over the domain.  `mutate` names a check to perturb."""
    fails = dict.fromkeys(('A', 'B', 'C', 'C2', 'D', 'E'), 0)
    work = {'times': 0, 'anchors': 0, 'blocks': 0, 'hops': 0, 'carries': 0, 'inner': 0}

    for seed in SEEDS:
        orbit = orbit_to_one(seed)
        n = len(orbit)
        dep = [v2(x + 1) for x in orbit]
        score = [3 * dep[k] - 2 * k for k in range(n)]

        # pd and D3 straight from L527's definition (explicit future max)
        d3 = [0] * n
        best = None
        for k in range(n - 1, -1, -1):
            best = score[k] if best is None else max(best, score[k])
            d3[k] = best + 2 * k
        pd = [d3[k] == 3 * dep[k] for k in range(n)]

        anchors = [k for k in range(n) if dep[k] >= 1 and (k == 0 or dep[k - 1] == 0)]
        anchor_set = set(anchors)
        work['times'] += n
        work['anchors'] += len(anchors)

        # ---- A: pd as an anchor-only record ----
        best_anchor_at_or_after: list[int | None] = [None] * (n + 1)
        running: int | None = None
        for k in range(n - 1, -1, -1):
            if k in anchor_set:
                running = score[k] if running is None else max(running, score[k])
            best_anchor_at_or_after[k] = running
        for k in range(n):
            work['inner'] += 1
            strict = best_anchor_at_or_after[k + 1] if k + 1 < n else None
            bump = 1 if mutate == 'A' else 0
            predicted = strict is None or score[k] >= strict + bump
            if predicted != pd[k]:
                fails['A'] += 1

        for idx, r in enumerate(anchors):
            d = dep[r]
            e = r + d
            if e >= n:
                continue
            work['blocks'] += 1
            q = d3[e]

            # ---- B: closed anchor form ----
            later = [score[rho] + 2 * e for rho in anchors if rho > r]
            work['inner'] += len(later)
            pred_b = max([0, *later]) + (1 if mutate == 'B' else 0)
            if pred_b != q:
                fails['B'] += 1

            # ---- E: minimum pd depth over the whole block ----
            nxt = anchors[idx + 1] if idx + 1 < len(anchors) else n
            if pd[r]:
                block = [dep[k] for k in range(r, nxt) if pd[k]]
                divisor = 5 if mutate != 'E' else 4
                expected = 0 if q == 0 else -(-q // divisor)
                if block and min(block) != expected:
                    fails['E'] += 1

            if idx + 1 >= len(anchors):
                continue
            rp = anchors[idx + 1]
            dp = dep[rp]
            g = rp - e
            ep = rp + dp
            work['hops'] += 1

            # ---- D: THEOREM U in anchor coordinates, and autonomy ----
            m = (orbit[r] + 1) >> d
            xe = 3**d * m - 1
            g_auto = v2(xe)
            u = xe >> g_auto
            dp_auto = v2(u + 1)
            mp = (u + 1) >> dp_auto
            carry = (2**g - 1) * (1 if mutate != 'D' else 2)
            autonomy_ok = (
                g_auto == g
                and u == orbit[rp]
                and dp_auto == dp
                and r + d + g == rp
                and dp_auto >= 1
            )
            if not autonomy_ok or mp * 2 ** (dp + g) != 3**d * m + carry:
                fails['D'] += 1

            if ep >= n:
                continue
            qp = d3[ep]

            # ---- C: one-block recursion ----
            coef = 3 if mutate != 'C' else 2
            pred_c = max(0, coef * dp - 2 * g, qp - 2 * (dp + g))
            if pred_c != q:
                fails['C'] += 1

            # ---- C2: carry/reset dichotomy ----
            if q > max(0, 3 * dp - 2 * g):
                work['carries'] += 1
                rate = 2 if mutate != 'C2' else 3
                if qp != q + rate * (dp + g):
                    fails['C2'] += 1

    return fails, work


def main() -> int:
    """Run the evidence verification suite."""
    checks: dict[str, bool] = {}
    checks['tail_truncation_exact'] = truncation_is_exact()

    base, work = sweep(None)
    for key, count in base.items():
        checks[f'check_{key}'] = count == 0

    controls: dict[str, bool] = {}
    for key in ('A', 'B', 'C', 'C2', 'D', 'E'):
        mutated, _ = sweep(key)
        controls[f'control_{key}_detects_mutation'] = mutated[key] > 0

    # the sweep must have done real work; an empty sweep is not a pass
    checks['domain_nonempty'] = (
        work['times'] > 100_000
        and work['blocks'] > 10_000
        and work['hops'] > 10_000
        and work['carries'] > 100
        and work['inner'] > 100_000
    )

    all_checks = {**checks, **controls}
    ok = all(all_checks.values())

    out_dir = Path(__file__).parent / 'output'
    out_dir.mkdir(exist_ok=True)
    (out_dir / 'results.json').write_text(
        json.dumps(
            {'checks': all_checks, 'work': work, 'failures': base, 'all_pass': ok},
            indent=2,
        )
        + '\n'
    )

    for name, good in all_checks.items():
        print(f'{"PASS" if good else "FAIL"}  {name}')
    print(
        'work: times={times} anchors={anchors} blocks={blocks} hops={hops} '
        'carries={carries} inner={inner}'.format(**work)
    )
    print('anchor reduction holds on every tested orbit' if ok else 'REDUCTION DEFECT')
    return 0 if ok else 1


if __name__ == '__main__':
    raise SystemExit(main())
