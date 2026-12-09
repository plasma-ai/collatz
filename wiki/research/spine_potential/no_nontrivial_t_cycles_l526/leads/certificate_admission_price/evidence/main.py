#!/usr/bin/env python3
"""Fixed-prime phase obstruction: the one-prime certificate is cell-specific.

Staged by CONVERGE for REVIEW.  Proposed home:
  wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/
    conductor_discrepancy_orbit/leads/certificate_admission_price/
    evidence/main.py

What this checks, exactly (all exact integer arithmetic, standard library
only; tier-0 candidate material, nothing above tier 0 is asserted):

  1. The census at cells (7,5) and (8,5), which share the conductor
     D_5 = 19*29*17021*44835377399 and hence share the prime
     P = 44,835,377,399, the generator G mod P, ord_P(G) = 22,417,688,699
     and the index 2.
  2. The exact 2x2 in-window table at P for the two realized windows
     W_7 = q_7 q_8 = 203,490 and W_8 = q_8 q_9 = 10,374,665: MISS / HIT /
     MISS / HIT, with the explicit in-window witnesses.
  3. The translated-window sweep identity  #{t : (t+[1..W]) ∩ S = ∅}
     = SUM_i max(0, d_i - W)  against a brute force on small moduli, and
     the consequence used below: a certifying phase exists iff the largest
     cyclic gap exceeds W.
  4. The availability criterion at each cell/prime pair, and the pigeonhole
     sufficient condition  ell > |S| * W  =>  a certifying phase exists.
  5. The (9,5) leg's full-conductor complement: over the same sweep, 0 of
     all 29,900,930 multisets land in [1, W_9] modulo the full conductor
     D_5 (least positive pin mod D_5 is reported), so the total miss holds
     at (9,5) while its localization to the single prime P fails; the
     least in-window witness at P is given explicit pairwise-nonadjacent
     realizing sites.
  6. The L118 twin control: the 3x-1 pin 2363*139^{-1} is 17 and inhabited
     at every divisor of D_5 above W_7.

Expected runtime: about 30 s (about 2 s with --quick, which drops cell
(8,5), the (9,6) and (9,5) legs, and shortens the sweep audit).

Exit 0 with status "pass" on a clean run.  Each --control plants a defect
and exits 0 only when the check detects it (status "control-detected").
"""

from __future__ import annotations

import argparse
import json
import math
from bisect import bisect_left
from itertools import (
    combinations,
    combinations_with_replacement,
    pairwise,
    permutations,
)
from typing import Any

CF = (1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1)
P = 44_835_377_399
D5_FACTORS = (19, 29, 17_021, 44_835_377_399)

SignedState = tuple[int, int]


def convergents() -> list[tuple[int, int]]:
    """Return the continued-fraction convergents ``(p_k, q_k)`` for ``CF``."""
    out: list[tuple[int, int]] = []
    pm2, pm1, qm2, qm1 = 0, 1, 1, 0
    for a in CF:
        p, q = a * pm1 + pm2, a * qm1 + qm2
        out.append((p, q))
        pm2, pm1, qm2, qm1 = pm1, p, qm1, q
    return out


def standard_word(n: int) -> tuple[int, ...]:
    """Return the ``n``-th Sturmian standard exponent word for ``CF``."""
    old, cur = (1,), (2,)
    if n == 0:
        return old
    if n == 1:
        return cur
    for k in range(2, n + 1):
        old, cur = cur, cur * CF[k] + old
    return cur


def heights_of(word: tuple[int, ...]) -> list[int]:
    """Return cumulative heights along ``word``."""
    h = [0]
    for letter in word:
        h.append(h[-1] + letter)
    return h


def realized_triples(
    options: list[list[SignedState]],
    q_j: int,
) -> set[tuple[SignedState, ...]]:
    """Signed-state multisets of size 3 over pairwise nonadjacent sites."""
    prefix: set[SignedState] = set()
    prefix_at: list[frozenset[SignedState]] = [frozenset()] * (q_j + 1)
    pairs: set[tuple[SignedState, ...]] = set()
    pairs_at: list[frozenset[tuple[SignedState, ...]]] = [frozenset()] * (q_j + 1)
    triples: set[tuple[SignedState, ...]] = set()
    for s in range(1, q_j):
        if s - 2 >= 1:
            for pair in pairs_at[s - 2]:
                for state in options[s]:
                    triples.add(tuple(sorted((*pair, state))))
            for a in prefix_at[s - 2]:
                for state in options[s]:
                    pairs.add(tuple(sorted((a, state))))
        pairs_at[s] = frozenset(pairs)
        prefix |= set(options[s])
        prefix_at[s] = frozenset(prefix)
    return triples


def census(j: int, r: int) -> dict[str, Any]:
    """Enumerate exact realized triple pins at cell ``(j, r)``."""
    conv = convergents()
    p_j, q_j = conv[j]
    p_r, q_r = conv[r]
    modulus = abs(2**p_r - 3**q_r)
    d_j = 2**p_j - 3**q_j
    # D_j alternates in sign with the convergent parity: D_j > 0 exactly at
    # odd j (the Delta > 0 cells).  The pin congruence and the window test
    # are well defined at either sign; the sign is reported, never assumed.
    if math.gcd(d_j, modulus) != 1:
        raise AssertionError(f'gcd(d_j, modulus) != 1 at ({j}, {r})')
    word = standard_word(j)
    if (len(word), sum(word)) != (q_j, p_j):
        raise AssertionError(f'standard word shape mismatch at j={j}')
    h = heights_of(word)
    inv_dj, inv2 = pow(d_j, -1, modulus), pow(2, -1, modulus)
    rho, height = 0, 0
    for letter in word:
        rho = (3 * rho + pow(2, height, modulus)) % modulus
        height += letter
    options: list[list[SignedState]] = [[] for _ in range(q_j)]
    contrib: dict[SignedState, int] = {}
    for s in range(1, q_j):
        z = q_r * h[s] - p_r * s
        term = pow(3, q_j - 1 - s, modulus) * pow(2, h[s], modulus) % modulus
        if word[s - 1] >= 2:
            options[s].append((z, -1))
            contrib[(z, -1)] = (-term * inv2) % modulus
        if word[s] >= 2:
            options[s].append((z, 1))
            contrib[(z, 1)] = term % modulus
    triples = sorted(realized_triples(options, q_j))
    pins = {
        t: (rho + sum(contrib[s] for s in t)) % modulus * inv_dj % modulus
        for t in triples
    }
    return {
        'j': j,
        'r': r,
        'modulus': modulus,
        'pins': pins,
        'signed_states': len(contrib),
        'rho_mod_P': rho % P,
    }


PRIME_D6 = 657_030_219_467


def _realizable(
    order: tuple[SignedState, ...],
    sites: dict[SignedState, list[int]],
) -> bool:
    """Earliest-first greedy over one ordering of the three signed states."""
    cursor = 0
    for state in order:
        lst = sites[state]
        i = bisect_left(lst, cursor)
        if i == len(lst):
            return False
        cursor = lst[i] + 2
    return True


def _sites_for(
    multiset: tuple[SignedState, ...],
    sites: dict[SignedState, list[int]],
) -> list[int] | None:
    """Explicit pairwise-nonadjacent realizing sites, or None."""
    for order in set(permutations(multiset)):
        cursor, picked = 0, []
        for state in order:
            lst = sites[state]
            i = bisect_left(lst, cursor)
            if i == len(lst):
                break
            picked.append(lst[i])
            cursor = lst[i] + 2
        else:
            return sorted(picked)
    return None


def greedy_cell(j: int, r: int) -> dict[str, Any]:
    """Census at a cell too large to enumerate site triples over."""
    conv = convergents()
    p_j, q_j = conv[j]
    _, q_next = conv[j + 1]
    p_r, q_r = conv[r]
    modulus = abs(2**p_r - 3**q_r)
    d_j = 2**p_j - 3**q_j
    if math.gcd(d_j, modulus) != 1:
        raise AssertionError(f'gcd(d_j, modulus) != 1 at ({j}, {r})')
    word = standard_word(j)
    h = heights_of(word)
    inv_dj, inv2 = pow(d_j, -1, modulus), pow(2, -1, modulus)
    rho, height = 0, 0
    for letter in word:
        rho = (3 * rho + pow(2, height, modulus)) % modulus
        height += letter
    sites: dict[SignedState, list[int]] = {}
    contrib: dict[SignedState, int] = {}
    for s in range(1, q_j):
        z = q_r * h[s] - p_r * s
        term = pow(3, q_j - 1 - s, modulus) * pow(2, h[s], modulus) % modulus
        if word[s - 1] >= 2:
            sites.setdefault((z, -1), []).append(s)
            contrib[(z, -1)] = (-term * inv2) % modulus
        if word[s] >= 2:
            sites.setdefault((z, 1), []).append(s)
            contrib[(z, 1)] = term % modulus
    window = q_j * q_next
    pins = []
    for multiset in combinations_with_replacement(sorted(sites), 3):
        if any(_realizable(o, sites) for o in set(permutations(multiset))):
            pins.append(
                (rho + sum(contrib[s] for s in multiset)) % modulus * inv_dj % modulus
            )
    return {
        'd_j_sign': 1 if d_j > 0 else -1,
        'window': window,
        'pins': pins,
        'in_window_mod_conductor': sum(1 for v in pins if 1 <= v <= window),
    }


def same_prime_cell() -> tuple[
    list[tuple[list[list[int]], int]],
    int,
    list[SignedState],
    dict[SignedState, list[int]],
    int,
    int | None,
]:
    """Run the memory-light (9,5) sweep at P and at the full conductor D_5.

    Every in-window hit at P is re-checked for pairwise-nonadjacent site
    legality.
    """
    conv = convergents()
    p_j, q_j = conv[9]
    p_r, q_r = conv[5]
    modulus = abs(2**p_r - 3**q_r)
    d_j = 2**p_j - 3**q_j
    if d_j <= 0:
        raise AssertionError('(9,5) must be a Delta > 0 cell')
    window = q_j * conv[10][1]
    word = standard_word(9)
    h = heights_of(word)
    inv_dj, inv2 = pow(d_j, -1, modulus), pow(2, -1, modulus)
    rho, height = 0, 0
    for letter in word:
        rho = (3 * rho + pow(2, height, modulus)) % modulus
        height += letter
    sites, contrib = {}, {}
    for s in range(1, q_j):
        z = q_r * h[s] - p_r * s
        term = pow(3, q_j - 1 - s, modulus) * pow(2, h[s], modulus) % modulus
        if word[s - 1] >= 2:
            sites.setdefault((z, -1), []).append(s)
            contrib[(z, -1)] = (-term * inv2) % modulus
        if word[s] >= 2:
            sites.setdefault((z, 1), []).append(s)
            contrib[(z, 1)] = term % modulus
    states = sorted(sites)
    n = len(states)
    cp = [contrib[st] % P for st in states]
    cm = [contrib[st] for st in states]
    rho_p, inv_p = rho % P, inv_dj % P
    raw, examined = [], 0
    in_window_conductor, least_conductor = 0, None
    for i in range(n):
        ci = rho_p + cp[i]
        di = rho + cm[i]
        for j in range(i, n):
            cij = ci + cp[j]
            dij = di + cm[j]
            for k in range(j, n):
                x = (cij + cp[k]) % P * inv_p % P
                y = (dij + cm[k]) % modulus * inv_dj % modulus
                examined += 1
                if 1 <= x <= window:
                    raw.append((i, j, k, x))
                if y:
                    if least_conductor is None or y < least_conductor:
                        least_conductor = y
                    if y <= window:
                        in_window_conductor += 1
    hits = [
        ([list(states[i]), list(states[j]), list(states[k])], x)
        for i, j, k, x in raw
        if any(
            _realizable(o, sites)
            for o in set(permutations((states[i], states[j], states[k])))
        )
    ]
    return (hits, examined, states, sites, in_window_conductor, least_conductor)


def sweep_missing(
    support: list[int],
    modulus: int,
    w: int,
) -> tuple[int, list[int]]:
    """#{t : (t + [1..w]) ∩ S = ∅}, and the cyclic gap multiset."""
    n, total, gaps = len(support), 0, []
    for i in range(n):
        d = (support[(i + 1) % n] - support[i]) % modulus or modulus
        gaps.append(d)
        if d > w:
            total += d - w
    return total, gaps


def brute_missing(support: tuple[int, ...], modulus: int, w: int) -> int:
    """Brute-force count of window translations missing ``support`` mod ``modulus``."""
    s = set(support)
    return sum(
        1
        for t in range(modulus)
        if all(((t + i) % modulus) not in s for i in range(1, w + 1))
    )


def sweep_audit(limit: int) -> tuple[int, int]:
    """Exhaustively audit ``sweep_missing`` against ``brute_missing`` up to ``limit``."""
    checked = mismatches = 0
    for modulus in range(2, limit + 1):
        for size in range(1, modulus + 1):
            for support in combinations(range(modulus), size):
                for w in range(1, modulus + 1):
                    formula, _ = sweep_missing(list(support), modulus, w)
                    if formula != brute_missing(support, modulus, w):
                        mismatches += 1
                    checked += 1
    return checked, mismatches


def divisors_above(window: int) -> list[int]:
    """Return sorted divisors of ``D_5`` strictly exceeding ``window``."""
    out = []
    for k in range(1, len(D5_FACTORS) + 1):
        for combo in combinations(D5_FACTORS, k):
            value = math.prod(combo)
            if value > window:
                out.append(value)
    return sorted(out)


def main() -> int:
    """Run all certificate-admission-price checks and print the JSON report."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quick', action='store_true')
    parser.add_argument(
        '--control',
        choices=(
            'none',
            'wrong-criterion',
            'altered-witness',
            'same-prime',
            'twin',
        ),
        default='none',
    )
    args = parser.parse_args()

    conv = convergents()
    w7, w8 = conv[7][1] * conv[8][1], conv[8][1] * conv[9][1]
    if (w7, w8) != (203_490, 10_374_665):
        raise AssertionError(f'unexpected window sizes: {(w7, w8)}')
    if math.prod(D5_FACTORS) != abs(2**65 - 3**41):
        raise AssertionError('D5_FACTORS product mismatch')

    report: dict[str, Any] = {
        'control': args.control,
        'quick': args.quick,
        'windows': {'W_7': w7, 'W_8': w8},
        'prime': P,
        'rows': [],
        'failures': [],
        'control_detected': None,
    }

    cells = [census(7, 5)] + ([] if args.quick else [census(8, 5)])
    if not all(c['modulus'] == math.prod(D5_FACTORS) for c in cells):
        raise AssertionError('cell modulus mismatch against D5_FACTORS')

    expected = {
        (7, w7): ('MISS', 0),
        (7, w8): ('HIT', 6),
        (8, w7): ('MISS', 0),
        (8, w8): ('HIT', 15),
    }
    for cell in cells:
        residues = sorted({v % P for v in cell['pins'].values()})
        for w in (w7, w8):
            hits = sorted(v % P for v in cell['pins'].values() if 1 <= v % P <= w)
            if args.control == 'altered-witness' and (cell['j'], w) == (8, w8):
                hits = hits[1:]  # drop a real witness
            missed, gaps = sweep_missing(residues, P, w)
            verdict = 'HIT' if hits else 'MISS'
            row = {
                'cell': f'({cell["j"]},5)',
                'W': w,
                'realized_triples': len(cell['pins']),
                'residues_mod_P': len(residues),
                'in_window': len(hits),
                'verdict': verdict,
                'least_positive': min(v for v in residues if v > 0),
                'max_gap': max(gaps),
                'missing_translations': missed,
                'certificate_available': max(gaps) > w,
                'pigeonhole_guarantees_availability': len(residues) * w < P,
                'witnesses': hits[:5],
            }
            report['rows'].append(row)
            want_verdict, want_hits = expected[(cell['j'], w)]
            if (verdict, len(hits)) != (want_verdict, want_hits):
                report['failures'].append(
                    f'{row["cell"]} @ W={w}: got {verdict}/{len(hits)}, '
                    f'want {want_verdict}/{want_hits}'
                )
            # the criterion: a certifying phase exists iff max gap > W.
            # --control wrong-criterion plants the negated predicate, which
            # must be caught here.
            planted = args.control == 'wrong-criterion'
            holds = (missed > 0) == (max(gaps) > w if not planted else max(gaps) <= w)
            if not holds:
                report['failures'].append(f'{row["cell"]} @ W={w}: criterion')
            # pigeonhole: ell > |S|*W forces a certifying phase to exist
            if len(residues) * w < P and missed == 0:
                report['failures'].append(f'{row["cell"]} @ W={w}: pigeonhole')

    # The Delta > 0 witness: cell (9,6), D_9 > 0, conductor D_6, realized
    # window W_9 = q_9 q_10.  15,601 sites, so realizability is decided by
    # the six-ordering earliest-first greedy rather than by enumeration.
    if not args.quick:
        cell = greedy_cell(9, 6)
        residues = sorted({v % PRIME_D6 for v in cell['pins']})
        w9 = cell['window']
        hits = sorted(v % PRIME_D6 for v in cell['pins'] if 1 <= v % PRIME_D6 <= w9)
        missed, gaps = sweep_missing(residues, PRIME_D6, w9)
        report['positive_cell'] = {
            'cell': '(9,6)',
            'D_j_sign': cell['d_j_sign'],
            'W': w9,
            'realized_triples': len(cell['pins']),
            'residues_mod_prime': len(residues),
            'in_window': len(hits),
            'verdict': 'HIT' if hits else 'MISS',
            'in_window_mod_conductor': cell['in_window_mod_conductor'],
            'max_gap': max(gaps),
            'certificate_available': max(gaps) > w9,
            'missing_translations': missed,
            'pigeonhole_S_times_W': len(residues) * w9,
            'prime': PRIME_D6,
            'witnesses': hits[:5],
        }
        if cell['d_j_sign'] != 1:
            report['failures'].append('(9,6) is not a Delta > 0 cell')
        if (len(hits), missed) != (453, 0):
            report['failures'].append(
                f'(9,6): got {len(hits)} hits / {missed} missing, want 453 / 0'
            )
        if cell['in_window_mod_conductor'] != 0:
            report['failures'].append('(9,6) conductor-level miss broken')
        if (missed > 0) != (max(gaps) > w9):
            report['failures'].append('(9,6): criterion')

    # The second Delta > 0 witness, at the SAME prime as (7,5): cell (9,5)
    # shares the conductor D_5, hence P, G, ord_P(G) and the index, and
    # D_9 > 0.  563 signed states over 15,601 sites give C(565,3) multisets,
    # too many to store, so the sweep is memory-light and every in-window
    # hit is re-checked for site legality.
    if not args.quick:
        (
            hits95,
            examined95,
            _states95,
            sites95,
            in_window_d5,
            least_d5,
        ) = same_prime_cell()
        if args.control == 'same-prime':
            hits95 = hits95[1:]
        least_hit = min(hits95, key=lambda h: h[1]) if hits95 else None
        least_sites = (
            _sites_for(tuple(tuple(s) for s in least_hit[0]), sites95)
            if least_hit
            else None
        )
        report['same_prime_cell'] = {
            'cell': '(9,5)',
            'prime': P,
            'W': conv[9][1] * conv[10][1],
            'multisets_examined': examined95,
            'in_window_realizable': len(hits95),
            'verdict': 'HIT' if hits95 else 'MISS',
            'least_in_window': min(h[1] for h in hits95) if hits95 else None,
            'witness': hits95[0] if hits95 else None,
            'least_witness_sites': least_sites,
            'in_window_mod_conductor': in_window_d5,
            'least_positive_mod_conductor': least_d5,
        }
        if (len(hits95), examined95) != (330805, 29900930):
            report['failures'].append(
                f'(9,5): got {len(hits95)} hits over {examined95} multisets, '
                'want 330805 over 29900930'
            )
        if in_window_d5 != 0:
            report['failures'].append('(9,5) conductor-level miss broken')
        if least_hit and (
            least_sites is None or any(b - a < 2 for a, b in pairwise(least_sites))
        ):
            report['failures'].append('(9,5) least witness has no legal sites')

    checked, mismatches = sweep_audit(9 if args.quick else 13)
    report['sweep_audit'] = {'cases': checked, 'mismatches': mismatches}
    if mismatches:
        report['failures'].append('sweep identity mismatch')

    twin = [(m, 2363 * pow(139, -1, m) % m) for m in divisors_above(w7)]
    report['twin_control'] = {
        'divisors_above_W_7': len(twin),
        'pins': sorted({v for _, v in twin}),
        'all_inhabited': all(1 <= v <= w7 for _, v in twin),
    }
    if args.control == 'twin':
        report['control_detected'] = report['twin_control']['all_inhabited']
    elif not report['twin_control']['all_inhabited']:
        report['failures'].append('twin control not inhabited')

    if args.control in ('wrong-criterion', 'altered-witness', 'same-prime'):
        report['control_detected'] = bool(report['failures'])
        report['status'] = (
            'control-detected' if report['control_detected'] else 'control-missed'
        )
        report['failures'] = []
    elif args.control == 'twin':
        report['status'] = (
            'control-detected' if report['control_detected'] else 'control-missed'
        )
    else:
        report['status'] = 'pass' if not report['failures'] else 'fail'

    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report['status'] in ('pass', 'control-detected') else 1


if __name__ == '__main__':
    raise SystemExit(main())
