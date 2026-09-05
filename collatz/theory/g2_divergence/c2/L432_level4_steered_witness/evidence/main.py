#!/usr/bin/env python3
"""Evidence for L432 (level-4 steered witness).

What this checks
----------------
The two pinned witnesses in assets/ (steered certificates, one per
sign) are re-verified from scratch -- every verification below is a
fresh implementation working from the claim's stated semantics.

Per sign (quick = eps = -1 only):
1. Rigidity by direct scan: lifts(a) = {b : 3b == 2a - eps (mod 81)}
   is nonempty iff a == 2 eps (mod 3); exactly 27 available classes,
   each with exactly 3 lifts spaced 27 apart forming one class
   mod 27, and the 81 lift values partition Z/81.
2. Integer realization: for each available class a, the three
   residues n == a, a + 81, a + 162 (mod 243) give odd-edge children
   (2n - eps)/3 realizing exactly the lift triple of a.
3. Schedule shape: sigma is defined on exactly the 27 available
   classes and each assigned value solves its lift congruence.
4. Certificate vector: v is 81 strictly positive integers.
5. Left Perron law, entrywise exact: (T_sigma v)[a] = (1/2) v[41a]
   + (3/2) sum of v over odd predecessors <= lam v[a] with
   lam = 44769/50000; the recorded raw ratio equals
   max_a (T v)[a]/v[a] and is <= lam; lam < 1 < 3/2.
6. No pure-odd divergence: the available-to-available odd-edge graph
   of sigma is acyclic, with longest all-available chain exactly 4.
7. Cap arithmetic: C0 = sum(v)/v[root], root_class = 1, and
   root_size = 5161302 = ceil(C0/(1 - lam)^2) >= C0/(1 - lam)^2,
   with size floor root_size/C0 > 91 > 1.
8. Anchor: 2 is a primitive root mod 81 (2^54 == 1, 2^27 != 1,
   2^18 != 1).

Whole-claim checks (full run only):
9. Mirror relation: sigma_{+1}(a) = -sigma_{-1}(-a) mod 81 and
   v_{+1}(a) = v_{-1}(-a), identical clean lam both signs.
10. Modelhood prefix: the eps = -1 unfolding (root class 1, root
    size 5161302) is generated exactly to depth 12 and checked
    node-by-node -- sizes >= 1 (the R1 size/class laws and
    odd-children placement hold by construction in the generator;
    they are verified non-tautologically by the independent
    second route), per-depth pushforward identity
    x_{L+1} = T_sigma x_L against the tree's weighted class counts,
    A(e, o) <= C0 lam^L F(e, o), and size >= root_size * F(e, o)
    with F(e, o) = 2^e (2/3)^o.

--quick verifies the eps = -1 witness (checks 1-8); the default full
run adds eps = +1, the mirror relation, and the modelhood prefix.
Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.05 s (--quick), ~0.1 s (default = full); the depth-12
prefix stays small because odd children exist only at available
classes.
"""

import json
import sys
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser

ASSETS = Path(__file__).resolve().parent / 'assets'
LAM = Fraction(44769, 50000)   # clean Perron certificate value
ROOT_SIZE = 5161302            # pinned root size c
PREFIX_DEPTH = 12              # modelhood prefix depth (full run)


def load(name):
    with open(ASSETS / name) as handle:
        return json.load(handle)


def lifts(a, eps):
    """{b in Z/81 : 3b == 2a - eps (mod 81)} -- odd-edge lifts."""
    return [b for b in range(81) if (3 * b - 2 * a + eps) % 81 == 0]


def rigidity_scan(checker, eps, tag):
    """Checks 1-2: availability, lift triples, partition, integer
    realization mod 243."""
    table = {a: lifts(a, eps) for a in range(81)}
    available = [a for a in table if table[a]]
    checker.check(
        f'{tag}: 27 available classes, exactly those a == 2 eps (mod 3)',
        len(available) == 27
        and all((a - 2 * eps) % 3 == 0 for a in available)
        and all(table[a] == [] for a in range(81) if (a - 2 * eps) % 3))
    checker.check(
        f'{tag}: each available class has exactly 3 lifts spaced 27 '
        '(one class mod 27), and the lifts partition Z/81',
        all(len(table[a]) == 3
            and table[a][1] - table[a][0] == 27
            and table[a][2] - table[a][1] == 27 for a in available)
        and sorted(b for a in available for b in table[a]) == list(range(81)))
    checker.check(
        f'{tag}: integer realization -- the three residues mod 243 over '
        'each available class realize exactly its lift triple',
        all(sorted(((2 * (a + 81 * t) - eps) // 3) % 81 for t in range(3))
            == table[a]
            and all((2 * (a + 81 * t) - eps) % 3 == 0 for t in range(3))
            for a in available))
    return table, set(available)


def steered_apply(schedule, available, vec):
    """(T_sigma w)[a] = (1/2) w[41a] + (3/2) sum over odd
    predecessors -- the predecessor-sum (left Perron) law."""
    out = [Fraction(0)] * 81
    for a in range(81):
        out[a] = Fraction(vec[41 * a % 81], 2)
    for a_prev in available:
        out[schedule[a_prev]] += Fraction(3, 2) * vec[a_prev]
    return out


def verify_witness(checker, cert, eps, tag):
    """Checks 3-8 on one pinned witness; returns (schedule, v)."""
    table, available = rigidity_scan(checker, eps, tag)
    schedule = {int(a): b for a, b in cert['schedule'].items()}
    checker.check(
        f'{tag}: schedule defined on exactly the 27 available classes, '
        'each value an admissible lift',
        set(schedule) == available
        and all(schedule[a] in table[a] for a in schedule))
    den = cert['v_den']
    v = [Fraction(num, den) for num in cert['v_num']]
    checker.check(
        f'{tag}: certificate vector has 81 strictly positive entries',
        len(v) == 81 and all(entry > 0 for entry in v))
    image = steered_apply(schedule, available, v)
    checker.check(
        f'{tag}: entrywise left Perron law (T_sigma v)[a] <= lam v[a] '
        'at lam = 44769/50000',
        all(image[a] <= LAM * v[a] for a in range(81)))
    raw = max(image[a] / v[a] for a in range(81))
    checker.check(
        f'{tag}: recorded raw Perron ratio matches the recomputed '
        'maximum and is <= the clean lam < 1 < 3/2',
        raw == Fraction(*cert['lam_raw']) and raw <= LAM < 1)
    # run(a) = number of consecutive odd edges startable from the
    # available class a: 1 + run(sigma(a)) when sigma(a) is
    # available, else 1. Follow each start until an unavailable or
    # already-solved class; revisiting the current path is a cycle.
    runs, acyclic = {}, True
    for start in sorted(available):
        path, a = [], start
        while a in available and a not in runs and a not in path:
            path.append(a)
            a = schedule[a]
        if a in path:
            acyclic = False
            break
        base = runs.get(a, 0)
        for length, b in zip(range(len(path), 0, -1), path):
            runs[b] = base + length
    checker.check(
        f'{tag}: available-to-available odd graph acyclic, longest '
        'pure-odd run exactly 4 odd edges',
        acyclic and max(runs.values()) == 4)
    c_zero = sum(v) / v[cert['root_class']]
    cap = c_zero / (1 - LAM) ** 2
    root_class = 1 if eps == -1 else 80          # mirror root: -1 mod 81
    checker.check(
        f'{tag}: root class {root_class} and root size 5161302 = '
        'ceil(C0/(1-lam)^2) >= C0/(1-lam)^2, size floor c/C0 > 91',
        cert['root_class'] == root_class and cert['root_size'] == ROOT_SIZE
        and ROOT_SIZE - 1 < cap <= ROOT_SIZE
        and Fraction(ROOT_SIZE) / c_zero > 91)
    checker.check(
        f'{tag}: 2 is a primitive root mod 81 '
        '(2^54 == 1, 2^27 != 1, 2^18 != 1)',
        pow(2, 54, 81) == 1 and pow(2, 27, 81) != 1
        and pow(2, 18, 81) != 1)
    return schedule, v


def verify_prefix(checker, schedule, available, v):
    """Check 10: depth-12 unfolding prefix vs Definition R1 and the
    pushforward identity."""
    c_zero = sum(v) / v[1]
    # nodes: (class, size, e, o); root at class 1, size ROOT_SIZE
    level = [(1, Fraction(ROOT_SIZE), 0, 0)]
    x_vec = [Fraction(0)] * 81
    x_vec[1] = Fraction(1)
    laws_ok = floor_ok = count_ok = push_ok = True
    for _ in range(PREFIX_DEPTH):
        nxt = []
        for a, s, e, o in level:
            nxt.append((2 * a % 81, 2 * s, e + 1, o))         # even child
            if a in available:                                 # odd child
                nxt.append((schedule[a], (2 * s + 1) / 3, e, o + 1))
        x_vec = steered_apply(schedule, available, x_vec)
        by_class = [Fraction(0)] * 81
        comps = {}
        for a, s, e, o in nxt:
            weight = Fraction(3 ** o, 2 ** (e + o))            # 2^-e (3/2)^o
            by_class[a] += weight
            comps[(e, o)] = comps.get((e, o), 0) + 1
            floor_ok &= s >= ROOT_SIZE * Fraction(2 ** e * 2 ** o, 3 ** o)
            laws_ok &= s >= 1
        push_ok &= by_class == x_vec
        count_ok &= all(
            n <= c_zero * LAM ** (e + o) * Fraction(2 ** e * 2 ** o, 3 ** o)
            for (e, o), n in comps.items())
        level = nxt
    checker.check(
        'prefix: sizes >= 1 at every node (size/class laws hold by '
        f'construction in the generator), to depth {PREFIX_DEPTH}', laws_ok)
    checker.check(
        'prefix: pushforward identity x_{L+1} = T_sigma x_L matches the '
        'weighted class counts at every depth', push_ok)
    checker.check(
        'prefix: A(e, o) <= C0 lam^L F(e, o) at every visited '
        'composition', count_ok)
    checker.check(
        'prefix: size >= root_size * F(e, o) at every visited node',
        floor_ok)


def main():
    arguments = evidence_parser(
        'Evidence for L432: fresh re-verification of the two pinned '
        'steered witnesses (rigidity scans, left Perron law, cap and '
        'anchor arithmetic, odd-graph acyclicity, mirror relation) '
        'plus a depth-12 modelhood prefix of the eps = -1 '
        'unfolding.').parse_args()
    checker = Checker()

    m1 = load('k4_m1_steer.json')
    sched_m1, v_m1 = verify_witness(checker, m1, -1, 'm1')

    if not arguments.quick:
        p1 = load('k4_p1_steer.json')
        sched_p1, v_p1 = verify_witness(checker, p1, +1, 'p1')
        checker.check(
            'mirror: sigma_{+1}(a) = -sigma_{-1}(-a) mod 81 and '
            'v_{+1}(a) = v_{-1}(-a), identical clean lam',
            all(sched_p1[(-a) % 81] == (-sched_m1[a]) % 81
                for a in sched_m1)
            and all(v_p1[(-a) % 81] == v_m1[a] for a in range(81))
            and m1['lam_clean'] == p1['lam_clean'] == [44769, 50000])
        available_m1 = set(sched_m1)
        verify_prefix(checker, sched_m1, available_m1, v_m1)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
