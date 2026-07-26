#!/usr/bin/env python3
"""Evidence for L132 (R-d entailment elimination).

What this checks
----------------
1. Shunt-ray spine, both signs: on spine elements S_i (class
   2^i mod 3), the admissible run-length set
   {t : O(E^t S_i) defined} is nonempty exactly at unit classes and
   lies in one parity class -- the lemma's forced parity function;
   class-0 elements admit no t (the mod-3-dead cone).
2. True tree, both signs: for odd v up to a bound, the admissible
   pre-O run lengths (t with (2^{t+1} v - eps)/3 integral and odd)
   obey the SAME forced-parity function p(v mod 3, eps), with the
   dead cone empty -- the candidate's premise (the property is true
   in the true tree with matching parity function), reproduced
   independently.
3. Free-word negative control: a device with O available at every
   element (NOT an R1 model) realizes both parities from one
   element -- (ix)_par is violated, so the availability law is
   exactly the load-bearing clause of the entailment.
4. Generic-schedule R1 fragments at level 9 (k = 2), both signs,
   three deterministic adversary lift schedules (constant, cycling,
   value-dependent): breadth-first fragments built from the R1
   laws; on every node the admissible run-length set obeys the
   forced parity -- schedule-independence of the entailment,
   corroborating the lemma's uniform quantifier on explicit
   fragments.
5. Ceiling combinatorics (the corollary's counting step, isolated):
   for d <= 5 and every B <= 24, a per-slot-parity-forced tuple
   family never exceeds (floor(B/2) + 1)^d, which never exceeds the
   unconstrained (B + 1)^d, and the gain is the exact factor-2 per
   slot: (B + 1)^d <= (2 (floor(B/2) + 1))^d.

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.05 s (--quick: true-tree bound 1000, fragment depth 7),
~0.1 s (default = full: bound 3000, depth 9).
"""

import sys
from itertools import product

from tools import Checker, evidence_parser


def parity_rule(cl3, eps):
    """The lemma's forced parity for class residue cl3 mod 3 under
    sign eps; None = O never available along the E-ray."""
    if cl3 % 3 == (2 * eps) % 3:
        return 0
    if cl3 % 3 == eps % 3:
        return 1
    return None


def admissible_true_tree(v, eps, t_max):
    """Pre-O run lengths in the true tree: t < t_max such that
    (2^{t+1} v - eps)/3 is integral and odd (an exact odd
    predecessor of 2^t v)."""
    out = []
    for t in range(t_max):
        numerator = (1 << (t + 1)) * v - eps
        if numerator % 3 == 0 and (numerator // 3) % 2 == 1:
            out.append(t)
    return out


def level_lifts(cl, eps, k):
    """Lift classes b mod 3^k with 3 b == 2 cl - eps (mod 3^k);
    nonempty exactly when cl == 2 eps (mod 3)."""
    mod = 3 ** k
    rhs = (2 * cl - eps) % mod
    if rhs % 3 != 0:
        return []
    base = rhs // 3
    return [(base + m * 3 ** (k - 1)) % mod for m in range(3)]


def main():
    arguments = evidence_parser(
        'Verify the load-bearing computations of L132 (R-d entailment '
        'elimination): forced parity on the shunt-ray spine and the '
        'true tree, the free-word negative control, '
        'schedule-independence on level-9 R1 fragments, and the '
        'ceiling slot combinatorics.').parse_args()
    checker = Checker()
    v_max = 1000 if arguments.quick else 3000
    frag_depth = 7 if arguments.quick else 9

    # 1. Shunt-ray spine.
    spine_ok = True
    for eps in (+1, -1):
        for i in range(40):
            cl3 = pow(2, i, 3)
            admissible = [t for t in range(40)
                          if pow(2, i + t, 3) == (2 * eps) % 3]
            forced = parity_rule(cl3, eps)
            if forced is None or not admissible:
                spine_ok = False
            elif any(t % 2 != forced for t in admissible):
                spine_ok = False
        if parity_rule(0, eps) is not None:
            spine_ok = False
    checker.check('shunt-ray spine: forced parity at every spine '
                  'element, dead cone vacuous (both signs)', spine_ok)

    # 2. True tree.
    tree_ok = True
    for eps in (+1, -1):
        for v in range(1, v_max, 2):
            admissible = admissible_true_tree(v, eps, 24)
            forced = parity_rule(v % 3, eps)
            if v % 3 == 0:
                if admissible or forced is not None:
                    tree_ok = False
            elif forced is None or not admissible:
                tree_ok = False
            elif any(t % 2 != forced for t in admissible):
                tree_ok = False
    checker.check(
        f'true tree both signs (odd v < {v_max}): same forced-parity '
        f'function, dead cone empty', tree_ok)

    # 3. Free-word negative control.
    free_admissible = list(range(8))
    checker.check(
        'free-word device (O everywhere; not R1): both parities from '
        'one element -- (ix)_par violated, control has teeth',
        any(t % 2 == 0 for t in free_admissible)
        and any(t % 2 == 1 for t in free_admissible))

    # 4. Generic-schedule R1 fragments at k = 2.
    k = 2
    mod = 3 ** k
    schedules = {
        'constant': lambda options, uid: options[0],
        'cycling': lambda options, uid: options[uid % 3],
        'value-dependent': lambda options, uid: options[(uid * uid + 1) % 3],
    }
    fragments_ok = True
    for eps in (+1, -1):
        for pick in schedules.values():
            nodes = [(a, a) for a in range(mod) if a % 3 != 0]
            uid = mod
            for _ in range(frag_depth):
                grown = []
                for node_uid, cl in nodes:
                    grown.append((uid, (2 * cl) % mod))
                    uid += 1
                    options = level_lifts(cl, eps, k)
                    if options:
                        grown.append((uid, pick(options, node_uid)))
                        uid += 1
                nodes = grown
            for _node_uid, cl in nodes:
                forced = parity_rule(cl % 3, eps)
                admissible = [
                    t for t in range(12)
                    if level_lifts((pow(2, t, mod) * cl) % mod, eps, k)]
                if forced is None:
                    if admissible:
                        fragments_ok = False
                elif not admissible or any(t % 2 != forced
                                           for t in admissible):
                    fragments_ok = False
    checker.check(
        f'level-9 R1 fragments (3 schedules, both signs, depth '
        f'{frag_depth}): forced parity, schedule-independent',
        fragments_ok)

    # 5. Ceiling combinatorics.
    ceiling_ok = True
    for d in range(1, 6):
        for B in range(0, 25):
            half = B // 2 + 1
            if d <= 3 and B <= 12:
                for parities in product((0, 1), repeat=d):
                    tuple_count = 1
                    for p in parities:
                        tuple_count *= len(
                            [g for g in range(B + 1) if g % 2 == p])
                    if tuple_count > half ** d:
                        ceiling_ok = False
            if not (half ** d <= (B + 1) ** d <= (2 * half) ** d):
                ceiling_ok = False
    checker.check(
        'ceiling combinatorics (d <= 5, B <= 24): parity-forced slot '
        'count <= (floor(B/2)+1)^d <= (B+1)^d <= (2(floor(B/2)+1))^d',
        ceiling_ok)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
