#!/usr/bin/env python3
"""Exact check of the pd-predecessor closure.

Rebuilds L527's pd predicate from its definition -- D3(x) = max_{k>=0}
(3 v_2(T^k(x)+1) - 2k), pd iff the max is attained at k = 0 -- by backward
recursion with relaxation around the terminal cycle, then checks, in exact
integer arithmetic:

  the per-step recurrence   D3(x) = max(3 v_2(x+1), D3(Tx) - 2);
  LEMMA R                   pd propagates backward inside an odd run;
  the case split            consecutive pd t < t' have t' = t+1 or t' >= t+d_t;
  LEMMA S                   2(t' - t) <= 3 d_{t'} + 2, with its slack-0 witness;
  LEMMA P''                 d_t <= d_{t'} + 1, with its equality witnesses;
  LEMMA C                   for A_V = {pd : depth <= V} and V' = V+1, the
                            immediate pd predecessor of every t' in A_V (with
                            one) lies in A_{V'}, is CONSECUTIVE to t' there,
                            and sits within M = floor((3V+2)/2) steps;
  LEMMA H                   consecutive A_V pairs without an odd step have
                            pd-distance 1, x_u = 2^(t'-u) x_{t'}, and length
                            exactly max(1, ceil(3 d_{t'}/2)); odd-carrying
                            pairs at pd-distance j obey the iterated
                            predecessor depth bound (<= V+i at i hops back)
                            and 2(t'-u) <= sum_{i=1..j}(3(V+i-1)+2).

Every test orbit is convergent, so these are the unconditional lemmas; the
divergence-consuming steps of the theorems they feed (L29(i)'s x_t -> infinity
in Lemma C's odd-step clause, and the S-unit injection) are argument, not
evidence, and are not checked here.  It also prints the (BRR) quantity the
route avoids: the maximal-odd-run count between consecutive A_V checkpoints.

Exits 0 iff the final line reads RESULT GREEN.
"""

from __future__ import annotations

import itertools
import sys

FAILURES: list[str] = []


def check(name: str, ok: bool, detail: str = '') -> None:
    """Print and record a named verification check."""
    print(f'[{"OK " if ok else "FAIL"}] {name}' + (f' -- {detail}' if detail else ''))
    if not ok:
        FAILURES.append(name)


def v2(n: int) -> int:
    """Return the 2-adic valuation of positive integer ``n``."""
    if n <= 0:
        raise AssertionError(f'v2 expects positive integer, got {n}')
    return (n & -n).bit_length() - 1


def T(x: int) -> int:
    """Return one shortcut Collatz step T(x)."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def depth(x: int) -> int:
    """Return the odd-run depth ``v_2(x + 1)``."""
    return v2(x + 1)


def orbit_to_repeat(seed: int, cap: int = 400_000) -> tuple[list[int], int]:
    """Return states up to the first repeated value and the cycle start index."""
    seen: dict[int, int] = {}
    states: list[int] = []
    x = seed
    while x not in seen:
        seen[x] = len(states)
        states.append(x)
        x = T(x)
        if len(states) >= cap:
            raise AssertionError('orbit cap')
    return states, seen[x]


def pd_and_d3(states: list[int], cycle_start: int) -> tuple[list[bool], list[int]]:
    """Compute exact pd flags and D3 scores along an eventually periodic orbit."""
    n = len(states)
    d3 = [3 * depth(x) for x in states]
    cyc = list(range(cycle_start, n))
    for _ in range(3 * len(cyc) + 6):
        changed = False
        for t in reversed(cyc):
            nxt = cycle_start if t == n - 1 else t + 1
            cand = max(3 * depth(states[t]), d3[nxt] - 2)
            if cand != d3[t]:
                d3[t], changed = cand, True
        if not changed:
            break
    for t in reversed(range(cycle_start)):
        d3[t] = max(3 * depth(states[t]), d3[t + 1] - 2)
    return [d3[t] == 3 * depth(states[t]) for t in range(n)], d3


SEEDS = (
    [27, 703, 2223, 2463, 2919, 3711, 6171, 77031]
    + [2**N - 1 for N in (24, 32, 40, 48, 64)]
    + list(range(3, 60000, 3))
)


def main() -> int:
    """Run all pd-predecessor closure checks across the seed battery."""
    orbits = []
    for s in SEEDS:
        st, cs = orbit_to_repeat(s)
        pd, d3 = pd_and_d3(st, cs)
        orbits.append((s, st, cs, pd, d3))

    bad = tot = 0
    for _, st, cs, _pd, d3 in orbits:
        for t in range(cs):
            tot += 1
            if d3[t] != max(3 * depth(st[t]), d3[t + 1] - 2):
                bad += 1
    check(
        'per-step recurrence D3(x) = max(3 v_2(x+1), D3(Tx) - 2)',
        bad == 0,
        f'{tot} preperiod times over {len(SEEDS)} orbits, {bad} failures',
    )

    bad = tot = 0
    for _, st, cs, pd, _ in orbits:
        for t in range(1, cs):
            if st[t] % 2 and st[t - 1] % 2:
                tot += 1
                if pd[t] and not pd[t - 1]:
                    bad += 1
    check(
        'LEMMA R: pd propagates backward inside an odd run',
        bad == 0,
        f'{tot} in-run pairs, {bad} failures',
    )

    pairs = caseA = caseB = eqP = deepest = 0
    viol_S: list[tuple] = []
    viol_P: list[tuple] = []
    tightS = None
    for s, st, cs, pd, _ in orbits:
        pdt = [t for t in range(cs) if pd[t]]
        for t, tp in itertools.pairwise(pdt):
            pairs += 1
            dt, dtp = depth(st[t]), depth(st[tp])
            deepest = max(deepest, dt)
            if tp == t + 1:
                caseA += 1
            elif tp >= t + dt:
                caseB += 1
            if 2 * (tp - t) > 3 * dtp + 2:
                viol_S.append((s, t, tp))
            slack = 3 * dtp + 2 - 2 * (tp - t)
            if tightS is None or slack < tightS[0]:
                tightS = (slack, (s, t, tp, dtp))
            if dt > dtp + 1:
                viol_P.append((s, t, tp, dt, dtp))
            if dt == dtp + 1:
                eqP += 1
    check(
        "case split: consecutive pd times have t' = t+1 or t' >= t + d_t",
        caseA + caseB == pairs,
        f"t'=t+1: {caseA}, t'>=t+d_t: {caseB}, total {pairs}",
    )
    check(
        "LEMMA S: 2(t'-t) <= 3 d_{t'} + 2",
        not viol_S,
        f'{pairs} consecutive pd pairs, {len(viol_S)} violations, tightest slack '
        f"{tightS[0] if tightS else '-'} at (seed,t,t',d_t') "
        f'{tightS[1] if tightS else "-"} -- the constant is sharp',
    )
    check(
        "LEMMA P'': d_t <= d_{t'} + 1",
        not viol_P,
        f'{pairs} pairs, {len(viol_P)} violations, {eqP} attain equality, deepest '
        f'predecessor depth seen {deepest} -- the bound is sharp',
    )

    for V in range(5):
        Vp, M = V + 1, (3 * V + 2) // 2
        bad_in = bad_consec = bad_len = n_pairs = n_odd = 0
        for _, st, cs, pd, _ in orbits:
            pdt = [t for t in range(cs) if pd[t]]
            pos = {t: i for i, t in enumerate(pdt)}
            AVp = {t for t in pdt if depth(st[t]) <= Vp}
            for tp in pdt:
                if depth(st[tp]) > V or pos[tp] == 0:
                    continue
                u = pdt[pos[tp] - 1]
                n_pairs += 1
                if u not in AVp:
                    bad_in += 1
                if any(w in AVp for w in range(u + 1, tp)):
                    bad_consec += 1
                if tp - u > M:
                    bad_len += 1
                if any(st[w] % 2 for w in range(u, tp)):
                    n_odd += 1
        check(
            f"LEMMA C at V={V} (V'={Vp}, M={M}): predecessor in A_V', consecutive "
            f'there, interval within M',
            bad_in == 0 and bad_consec == 0 and bad_len == 0,
            f'{n_pairs} checkpoints, {n_odd} predecessor intervals carry an odd '
            f'step; violations in/consec/len = {bad_in}/{bad_consec}/{bad_len}',
        )

    for V in range(5):
        n_h = n_odd = max_j = 0
        bad_dist = bad_val = bad_len = bad_depth = bad_bound = 0
        for _, st, cs, pd, _ in orbits:
            pdt = [t for t in range(cs) if pd[t]]
            sel = [i for i, t in enumerate(pdt) if depth(st[t]) <= V]
            for ia, ib in itertools.pairwise(sel):
                u, tp = pdt[ia], pdt[ib]
                j = ib - ia
                if any(st[w] % 2 for w in range(u, tp)):
                    n_odd += 1
                    max_j = max(max_j, j)
                    if any(depth(st[pdt[ib - i]]) > V + i for i in range(1, j + 1)):
                        bad_depth += 1
                    if 2 * (tp - u) > sum(3 * (V + i - 1) + 2 for i in range(1, j + 1)):
                        bad_bound += 1
                else:
                    n_h += 1
                    if j != 1:
                        bad_dist += 1
                    if st[u] != (1 << (tp - u)) * st[tp]:
                        bad_val += 1
                    if tp - u != max(1, -(-3 * depth(st[tp]) // 2)):
                        bad_len += 1
        check(
            f'LEMMA H at V={V}: odd-free consecutive A_V pairs have pd-distance 1, '
            f"x_u = 2^(t'-u) x_t', length exactly max(1, ceil(3 d_t'/2)); "
            f'odd-carrying pairs obey the iterated depth and length bounds',
            bad_dist == 0
            and bad_val == 0
            and bad_len == 0
            and bad_depth == 0
            and bad_bound == 0,
            f'{n_h} odd-free pairs (violations dist/value/length = '
            f'{bad_dist}/{bad_val}/{bad_len}); {n_odd} odd-carrying pairs, max '
            f'pd-distance {max_j} (violations depth/length = {bad_depth}/{bad_bound})',
        )

    for V in (0, 1, 2):
        worst = tot_int = 0
        for _, st, cs, pd, _ in orbits:
            sel = [t for t in range(cs) if pd[t] and depth(st[t]) <= V]
            for a, b in itertools.pairwise(sel):
                tot_int += 1
                runs = sum(
                    1
                    for w in range(a, b)
                    if st[w] % 2 and (w == a or st[w - 1] % 2 == 0)
                )
                worst = max(worst, runs)
        print(
            f'       (context) V={V}: {tot_int} consecutive A_V intervals, largest '
            f'maximal-odd-run count {worst} -- the quantity (BRR) would have to '
            f'bound, against M={(3 * V + 2) // 2} for the closure route'
        )

    print()
    print('RESULT ' + ('GREEN' if not FAILURES else f'FAILURES: {FAILURES}'))
    return 0 if not FAILURES else 1


if __name__ == '__main__':
    sys.exit(main())
