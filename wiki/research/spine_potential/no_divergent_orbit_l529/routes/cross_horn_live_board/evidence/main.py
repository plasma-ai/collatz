#!/usr/bin/env python3
"""Weakest-joint probe for the cross-horn end-to-end map on L529.

The map's first open gap is entry 3, and its weakest joint is that gap's opening
move: the identification of L527's pd checkpoints with L379's canonical odd-run
anchors.  This probe re-proves no cited row.  It settles that joint exactly, on a
finite domain, and it does so in the direction that matters -- it FALSIFIES the
naive identification, so that no rate law is built on a false equality of
checkpoint sets.

Definitions are L527's, from its statement module:

    T(y) = (3y+1)//2 for odd y, y//2 for even y
    a_k  = v2(x_k + 1)                                (checkpoint depth)
    D3(x_k) = max_{t>=0} (3 a_{k+t} - 2t)             (an attained max)
    pd(k) iff D3(x_k) = 3 a_k

A CANONICAL ANCHOR, in L379's sense, is an odd point starting a maximal odd run:
the seed, or an odd point following an even point.  For an anchor r with
d = a_r, the first even exit is e = r + d and the clearance is Q_r = D3(x_e).

Checks:

  N   the naive bridge is FALSE: positive-depth pd times that are not canonical
      anchors exist, and the first witness is exactly seed 3, time 1, value 5,
      depth 1, whose run anchor is value 3 at time 0.
  P   every one of those noncanonical positive-depth pd times pulls back through
      its odd run to a canonical anchor that is itself pd, of depth at least the
      checkpoint's -- the pullback conclusion, on this finite domain.
  Q   the clearance characterization: on every complete odd-run block, a run
      point of depth a is pd iff 5a >= Q_r; the anchor is pd iff Q_r <= 5d; if
      Q_r = 0 the first even exit is pd, and if Q_r > 0 no even time before the
      next anchor is pd.
  C   the census the map quotes reproduces exactly: 499 seeds, 10,139
      positive-depth pd times, 4,606 of them noncanonical, 5,469 complete
      blocks, and a longest orbit of 113 shortcut steps.

Domain: all odd seeds in [3, 1000), each orbit followed exactly to its first 1,
fail-loud step cap 5000.  The truncation is exact because the 1,2 cycle's depths
are 1,0,1,0,... whose scores never exceed the score at the first 1; check T
verifies that arithmetic rather than assuming it.

Mutation controls: checks P and Q are re-run against deliberately perturbed
predictions and MUST fail, so a green run cannot be a vacuous one.

Standard library only, integers only, no floating point, deterministic, under a
second.  Exit 0 iff the naive bridge is falsified, the pullback and clearance
checks pass, the quoted census reproduces, and both controls fail as designed.
Writes output/results.json.  A failure is a defect in the map, never in the cited
rows.

What this probe cannot do: seek a divergent orbit.  It supports no asymptotic
claim, and the map's entry 3 stays a gap whatever this probe prints.
"""

from __future__ import annotations

import json
from pathlib import Path

STEP_CAP = 5000
START, STOP = 3, 1000

# the census the map's prose quotes, checked rather than restated
EXPECTED = {
    'seed_count': 499,
    'positive_depth_pd_times': 10139,
    'noncanonical_positive_depth_pd_times': 4606,
    'complete_blocks': 5469,
    'max_steps_to_first_one': 113,
}
EXPECTED_FIRST_WITNESS = {
    'seed': 3,
    'time': 1,
    'value': 5,
    'depth': 1,
    'anchor_time': 0,
    'anchor_value': 3,
    'anchor_depth': 2,
}


def v2(n: int) -> int:
    """Return the 2-adic valuation of a positive integer n."""
    if n <= 0:
        raise AssertionError('v2 expects a positive integer')
    return (n & -n).bit_length() - 1


def shortcut_t(n: int) -> int:
    """Return one shortcut Collatz step on integer n."""
    return (3 * n + 1) // 2 if n & 1 else n // 2


def orbit_to_one(seed: int) -> list[int]:
    """Follow the shortcut Collatz orbit from seed until it first reaches 1."""
    orbit = [seed]
    while orbit[-1] != 1:
        if len(orbit) > STEP_CAP:
            raise RuntimeError(f'seed {seed} did not reach 1 within {STEP_CAP}')
        orbit.append(shortcut_t(orbit[-1]))
    return orbit


def truncation_is_exact() -> bool:
    """Verify that the 1, 2 tail cycle cannot beat the score at the first 1."""
    tail = [1 if i % 2 == 0 else 0 for i in range(512)]
    terms = [3 * tail[i] - 2 * i for i in range(len(tail))]
    return all(term <= terms[0] for term in terms)


def sweep(mutate: str | None) -> dict[str, object]:
    """Sweep all odd seeds in [START, STOP) and collect census and failure counts."""
    census = {
        'seed_count': 0,
        'positive_depth_pd_times': 0,
        'noncanonical_positive_depth_pd_times': 0,
        'complete_blocks': 0,
        'max_steps_to_first_one': 0,
    }
    pullback_failures = 0
    clearance_failures = 0
    first_witness: dict[str, int] | None = None

    for seed in range(START, STOP):
        if not seed & 1:
            continue
        census['seed_count'] += 1
        orbit = orbit_to_one(seed)
        n = len(orbit)
        census['max_steps_to_first_one'] = max(census['max_steps_to_first_one'], n - 1)
        dep = [v2(x + 1) for x in orbit]
        score = [3 * dep[k] - 2 * k for k in range(n)]

        d3 = [0] * n
        best = None
        for k in range(n - 1, -1, -1):
            best = score[k] if best is None else max(best, score[k])
            d3[k] = best + 2 * k
        pd = [d3[k] == 3 * dep[k] for k in range(n)]

        canonical = [
            bool(x & 1) and (k == 0 or orbit[k - 1] % 2 == 0)
            for k, x in enumerate(orbit)
        ]

        # ---- N and P ----
        for k in range(n):
            if not (pd[k] and dep[k] > 0):
                continue
            census['positive_depth_pd_times'] += 1
            if canonical[k]:
                continue
            census['noncanonical_positive_depth_pd_times'] += 1
            r = k
            while r > 0 and orbit[r - 1] & 1:
                r -= 1
            # the control flips the load-bearing conclusion -- that the run
            # anchor is itself pd -- rather than a clause that holds trivially
            anchor_pd = pd[r] if mutate != 'P' else not pd[r]
            if not (canonical[r] and anchor_pd and dep[r] >= dep[k]):
                pullback_failures += 1
            if first_witness is None:
                first_witness = {
                    'seed': seed,
                    'time': k,
                    'value': orbit[k],
                    'depth': dep[k],
                    'anchor_time': r,
                    'anchor_value': orbit[r],
                    'anchor_depth': dep[r],
                }

        # ---- Q ----
        anchors = [k for k in range(n) if canonical[k]]
        for idx, r in enumerate(anchors):
            d = dep[r]
            e = r + d
            if e >= n:
                continue
            census['complete_blocks'] += 1
            q = d3[e]
            rate = 5 if mutate != 'Q' else 4
            for a in range(1, d + 1):
                if pd[e - a] != (rate * a >= q):
                    clearance_failures += 1
            if pd[r] != (q <= rate * d):
                clearance_failures += 1
            nxt = anchors[idx + 1] if idx + 1 < len(anchors) else n
            if q == 0 and not pd[e]:
                clearance_failures += 1
            if q > 0 and any(pd[k] for k in range(e, nxt)):
                clearance_failures += 1

    return {
        'census': census,
        'pullback_failures': pullback_failures,
        'clearance_failures': clearance_failures,
        'first_witness': first_witness,
    }


def main() -> int:
    """Execute base and mutated sweeps, verify all checks, and write results JSON."""
    base = sweep(None)
    census = base['census']
    if not isinstance(census, dict):
        raise AssertionError(f'expected dict census, got {type(census)}')

    checks = {
        'T_tail_truncation_exact': truncation_is_exact(),
        'N_naive_bridge_falsified': (
            census['noncanonical_positive_depth_pd_times'] > 0
        ),
        'N_first_witness_as_quoted': base['first_witness'] == EXPECTED_FIRST_WITNESS,
        'P_pullback_holds': base['pullback_failures'] == 0,
        'Q_clearance_characterization_holds': base['clearance_failures'] == 0,
        'C_quoted_census_reproduces': census == EXPECTED,
    }
    for tag, key in (('P', 'pullback_failures'), ('Q', 'clearance_failures')):
        mutated = sweep(tag)
        count = mutated[key]
        if not isinstance(count, int):
            raise AssertionError(f'expected int count for {key}, got {type(count)}')
        checks[f'control_{tag}_detects_mutation'] = count > 0

    ok = all(checks.values())

    out_dir = Path(__file__).parent / 'output'
    out_dir.mkdir(exist_ok=True)
    (out_dir / 'results.json').write_text(
        json.dumps(
            {
                'checks': checks,
                'census': census,
                'first_witness': base['first_witness'],
                'all_pass': ok,
            },
            indent=2,
        )
        + '\n'
    )

    for name, good in checks.items():
        print(f'{"PASS" if good else "FAIL"}  {name}')
    print('census: ' + '  '.join(f'{k}={v}' for k, v in census.items()))
    print(f'first witness: {base["first_witness"]}')
    print(
        'weakest joint settled: the naive pd/anchor bridge is false'
        if ok
        else 'PROBE FAILURE'
    )
    return 0 if ok else 1


if __name__ == '__main__':
    raise SystemExit(main())
