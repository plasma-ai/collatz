#!/usr/bin/env python3
"""Exhibit the general-finite-U citation-fit gap in frozen L571.

L167 explicitly says that the standard JUMP_X1 direction fails for a
window-tuned observable u_K(x)=x+2^K and requires a per-form augmented family.
L571 extends the L167 kill past an arbitrary upper-density-zero exceptional
set, but proves AP survival only for its four standard families (and the K=1
compound family).  This leg independently derives the tuned observable's
increment on JUMP_X1 and checks the two frozen proof texts for that boundary.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def v2(n: int) -> int:
    """Return v_2(n), refusing zero."""
    if n == 0:
        raise ValueError('v2(0) is undefined')
    n = abs(n)
    answer = 0
    while n % 2 == 0:
        n //= 2
        answer += 1
    return answer


def shortcut(x: int, q: int = 3, c: int = 1) -> int:
    """One shortcut-map step."""
    return (q * x + c) // 2 if x % 2 else x // 2


def gap_present(l571_text: str) -> bool:
    """A deliberately narrow detector for the missing discharge."""
    named = (
        'per-form family augmentation' in l571_text
        or 'window-length-tuned' in l571_text
    )
    survival = (
        'augmentation' in l571_text
        and 'AP-tail' in l571_text
        and 'x + 2^K' in l571_text
    )
    return not (named and survival)


def scope_is_general(l571_index: str) -> bool:
    """Detect the inherited unqualified L167 MARF scope."""
    imports_l167 = (
        'MARF and the killer' in l571_index
        and 'are those of L167' in l571_index
    )
    narrowed = (
        'U_PRIMARY' in l571_index
        or 'scale-independent' in l571_index
        or 'scale independent' in l571_index
    )
    return imports_l167 and not narrowed


def main() -> int:
    """Run the exact increment attack and frozen-text citation-fit check."""
    parser = argparse.ArgumentParser()
    parser.add_argument('--l571-index', type=Path, required=True)
    parser.add_argument('--l571-proof', type=Path, required=True)
    parser.add_argument('--l167-proof', type=Path, required=True)
    parser.add_argument('--max-k', type=int, default=12)
    parser.add_argument('--t-count', type=int, default=4)
    parser.add_argument('--w-count', type=int, default=64)
    args = parser.parse_args()
    if args.max_k < 1 or args.t_count < 2 or args.w_count < 1:
        parser.error('nondegenerate positive bounds required')

    l571_index = args.l571_index.read_text(encoding='utf-8')
    l571_proof = args.l571_proof.read_text(encoding='utf-8')
    l167_proof = args.l167_proof.read_text(encoding='utf-8')

    required_l167 = (
        'window-length-tuned forms such as u = c(x + 2^K)',
        'the linear program',
        'loses C3',
        'per-form family augmentation',
    )
    missing_l167 = [phrase for phrase in required_l167 if phrase not in l167_proof]
    if missing_l167:
        raise AssertionError(f'frozen L167 warning not found: {missing_l167}')
    if not scope_is_general(l571_index):
        raise AssertionError('L571 no longer has the unqualified L167 MARF scope')
    if not gap_present(l571_proof):
        raise AssertionError('L571 now appears to discharge the tuned-family boundary')

    windows = 0
    slope_pairs: set[tuple[int, int]] = set()
    for K in range(1, args.max_k + 1):
        increments: list[tuple[int, int, int]] = []
        for t in range(K + 6, K + 6 + args.t_count):
            for w in range(args.w_count):
                y = (1 << t) * (2 * w + 1) - 1
                x0 = (1 << K) * y
                endpoint = x0
                parities = []
                for _ in range(K):
                    parities.append(endpoint % 2)
                    endpoint = shortcut(endpoint)
                if parities != [0] * K or endpoint != y:
                    raise AssertionError('JUMP_X1 direct orbit construction failed')

                d_x_plus_1 = v2(endpoint + 1) - v2(x0 + 1)
                d_tuned = v2(endpoint + (1 << K)) - v2(x0 + (1 << K))
                if d_x_plus_1 != t or d_tuned != -(K + t):
                    raise AssertionError(
                        f'tuned increments failed at {(K, t, w)}: '
                        f'{(d_x_plus_1, d_tuned)}'
                    )
                increments.append((t, d_x_plus_1, d_tuned))
                windows += 1

        # Successive t values have recession direction (+1,-1), not pure +1.
        by_t = {}
        for t, d1, du in increments:
            by_t.setdefault(t, (d1, du))
        ordered = [by_t[t] for t in sorted(by_t)]
        for left, right in zip(ordered, ordered[1:], strict=False):
            slope_pairs.add((right[0] - left[0], right[1] - left[1]))
    if slope_pairs != {(1, -1)}:
        raise AssertionError(f'unexpected tuned recession direction: {slope_pairs}')

    # Concrete coefficient witness: beta_{x+1}=beta_u=1 makes the actual
    # JUMP_X1 recession zero, whereas the pure-C3 inference would demand
    # beta_{x+1}<=0.  Thus the standard family cannot supply C3 in this scope.
    beta_x_plus_1 = beta_tuned = 1
    actual_slope = beta_x_plus_1 - beta_tuned
    if actual_slope != 0 or beta_x_plus_1 <= 0:
        raise AssertionError('coefficient witness did not defeat the pure-C3 inference')

    # Mutation controls.  Adding an explicit AP-survival discharge to synthetic
    # text must turn the gap detector off.  Replacing x+2^K by x+2^K+1 must
    # destroy the exact -(K+t) collision on at least one bounded witness.
    repaired_text = l571_proof + (
        '\nper-form family augmentation: the x + 2^K augmentation is an '
        'AP-tail survivor.\nwindow-length-tuned\n'
    )
    if gap_present(repaired_text):
        raise AssertionError('synthetic-discharge mutation was not detected')
    narrowed_index = l571_index + '\nThe MARF scope is restricted to U_PRIMARY.\n'
    if scope_is_general(narrowed_index):
        raise AssertionError('synthetic U_PRIMARY restriction was not detected')
    offset_mutation_detected = False
    for K in range(1, args.max_k + 1):
        t = K + 6
        y = (1 << t) - 1
        x0 = (1 << K) * y
        mutated = v2(y + (1 << K) + 1) - v2(x0 + (1 << K) + 1)
        if mutated != -(K + t):
            offset_mutation_detected = True
            break
    if not offset_mutation_detected:
        raise AssertionError('tuned-form offset mutation was not detected')

    print(
        'PASS citation_fit_attack:',
        f'{windows} direct JUMP_X1 windows across K=1..{args.max_k};',
        'u_K=x+2^K recession direction is exactly (+1,-1)',
    )
    print(
        'ATTACK EXHIBITED:',
        'L167 names loss of C3 and a required per-form augmentation;',
        'L571 proves AP survival only for its standard/compound layers and',
        'contains no tuned-family survival discharge',
    )
    print(
        'PASS mutation controls:',
        'synthetic AP-survival discharge, U_PRIMARY restriction, and +1 offset',
        'all detected',
    )
    return 0


if __name__ == '__main__':
    sys.exit(main())
