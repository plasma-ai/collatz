#!/usr/bin/env python3
"""Evidence for L33 (T-minus cycle-exclusion kill).

What this checks
----------------
1. Lemma M word counts, exhaustively on residues: for the genuine
   shortcut map T (j = 1, b = +1), the 3n-1 system T_minus (j = 1,
   b = -1), a genuinely mixed j = 2 system with offsets b(1) = 1,
   b(3) = 5, and a genuinely mixed j = 3 system with offsets
   b(1) = 1, b(3) = 1, b(5) = 7, b(7) = 3 (each table's (Nd)
   injectivity is checked explicitly), EVERY word w of depth k is
   realized by exactly 2^j residue classes mod 2^(k+j), for all
   k <= 6 (--quick) / 9 (default).
2. Degenerate negative control: the j = 2 offset table b(1) = 1,
   b(3) = 3 collides mod 4 ((Nd) fails, exhibited), and its uniform
   word count BREAKS -- so (Nd) is not removable from Lemma M and
   the counting scanner can find breaks.
3. The three T_minus cycles by exact orbit arithmetic ({1},
   {5, 7, 10}, the 11-cycle at 17), their pairwise disjointness,
   and the infinite family {5 * 2^m} subset B(T_minus): each member
   descends through pure halvings to 5 and locks into the 5-cycle,
   never hitting 1.
4. Ax3 in the tight form on integer ranges, by DIRECT orbit
   computation (not via the residue theorem): for T and T_minus,
   every depth-k word count over 1..N satisfies |count(w, N) -
   N 2^(-k)| <= 2^j, and each word's realizers fill exactly the
   residue classes the level-map theorem predicts.
5. The consistency remark: sigma(10) = 1 under T_minus (the cycle
   lives inside the finite-stopping-time set).

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~0.3 s (default = full; the cost is the
exhaustive k = 9 residue sweep and the N = 2^16 direct word pass).
"""

import sys

from tools import Checker, evidence_parser

# ------------------------------------------------------ Level-M steps

T_PLUS = (1, {1: 1})          # genuine shortcut T: j = 1, b = +1
T_MINUS = (1, {1: -1})        # the 3n-1 system: j = 1, b = -1
J2_MIXED = (2, {1: 1, 3: 5})  # mixed offsets, (Nd) holds
J3_MIXED = (3, {1: 1, 3: 1, 5: 7, 7: 3})  # mixed j = 3, (Nd) holds
J2_DEGENERATE = (2, {1: 1, 3: 3})  # offsets collide mod 4: (Nd) fails


def tb_step(n, system):
    """One step of the Level-M system T_b."""
    j, b = system
    if n % 2 == 0:
        return n // 2
    return (3 * n + b[n % 2 ** j]) // 2


def nd_images(system):
    """The (Nd) map: odd residues mod 2^(j+1) -> Z/2^j."""
    j, b = system
    return [(3 * r + b[r % 2 ** j]) // 2 % 2 ** j
            for r in range(1, 2 ** (j + 1), 2)]


def residue_word(r, k, system):
    """V_k of the class r mod 2^(k+j), by the level maps tau_m
    descending from modulus 2^(k+j) to 2^j."""
    j, b = system
    bits = []
    for m in range(k + j - 1, j - 1, -1):
        bit = r % 2
        bits.append(bit)
        if bit == 0:
            r = (r // 2) % 2 ** m
        else:
            r = ((3 * r + b[r % 2 ** j]) // 2) % 2 ** m
    return tuple(bits)


def residue_word_counts(k, system):
    """word -> set of residue classes mod 2^(k+j) realizing it."""
    j, _ = system
    realized = {}
    for r in range(2 ** (k + j)):
        realized.setdefault(residue_word(r, k, system), set()).add(r)
    return realized


def orbit_word(n, k, system):
    """V_k of the integer n by direct iteration."""
    bits = []
    for _ in range(k):
        bits.append(n % 2)
        n = tb_step(n, system)
    return tuple(bits)


# --------------------------------------------------------------- main

def main():
    arguments = evidence_parser(
        'Verify the load-bearing computations of L33: Lemma-M word '
        'counts on both signs and mixed j = 2 and j = 3 systems, the '
        'degenerate (Nd) negative control, the three T_minus cycles '
        'and the infinite non-reaching-1 family, and the tight Ax3 '
        'on integer ranges.').parse_args()
    checker = Checker()
    k_max = 6 if arguments.quick else 9

    # -- leg 1: uniform word counts on residues, four (Nd) systems
    checker.check('(Nd) holds for the mixed j = 2 system (images distinct)',
                  len(set(nd_images(J2_MIXED))) == 2 ** 2)
    checker.check('(Nd) holds for the mixed j = 3 system (images distinct)',
                  len(set(nd_images(J3_MIXED))) == 2 ** 3)
    for name, system in (('T (+1)', T_PLUS), ('T_minus (-1)', T_MINUS),
                         ('j = 2 mixed', J2_MIXED), ('j = 3 mixed', J3_MIXED)):
        j, _ = system
        ok = all(len(realized) == 2 ** k and
                 all(len(classes) == 2 ** j for classes in realized.values())
                 for k in range(0, k_max + 1)
                 for realized in [residue_word_counts(k, system)])
        checker.check(f'Lemma M count = 2^j for {name}, all k <= {k_max}',
                      ok)

    # -- leg 2: degenerate control
    checker.check('degenerate j = 2 table collides mod 4 ((Nd) fails)',
                  len(set(nd_images(J2_DEGENERATE))) < 2 ** 2)
    broken = any(
        any(len(classes) != 2 ** 2
            for classes in residue_word_counts(k, J2_DEGENERATE).values())
        or len(residue_word_counts(k, J2_DEGENERATE)) != 2 ** k
        for k in range(1, k_max + 1))
    checker.check('degenerate control: uniform count BREAKS without (Nd)',
                  broken)

    # -- leg 3: the T_minus cycles and the non-reaching-1 family
    def orbit_from(n, steps):
        out = [n]
        for _ in range(steps):
            n = tb_step(n, T_MINUS)
            out.append(n)
        return out

    checker.check('fixed point: T_minus(1) = 1', tb_step(1, T_MINUS) == 1)
    checker.check('3-cycle 5 -> 7 -> 10 -> 5', orbit_from(5, 3) == [5, 7, 10, 5])
    eleven = [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34, 17]
    checker.check('11-cycle at 17 exact', orbit_from(17, 11) == eleven)
    cycles = [{1}, {5, 7, 10}, set(eleven)]
    checker.check('the three cycles are pairwise disjoint',
                  not (cycles[0] & cycles[1]) and not (cycles[0] & cycles[2])
                  and not (cycles[1] & cycles[2]))
    m_max = 50 if arguments.quick else 200
    family_ok = True
    for m in range(m_max + 1):
        orbit = orbit_from(5 * 2 ** m, m + 40)
        family_ok = (family_ok and 1 not in orbit
                     and orbit[:m + 1] == [5 * 2 ** i for i in range(m, -1, -1)]
                     and orbit[m] == 5)
    checker.check(f'{{5 * 2^m}} in B(T_minus) for m <= {m_max} '
                  '(halves to 5, locks into the 5-cycle, never 1)', family_ok)

    # -- leg 4: tight Ax3 on integer ranges, direct orbit computation
    N = 2 ** 12 if arguments.quick else 2 ** 16
    k_direct = 6 if arguments.quick else 8
    for name, system in (('T (+1)', T_PLUS), ('T_minus (-1)', T_MINUS)):
        j, _ = system
        counts = {}
        residues = {}
        for n in range(1, N + 1):
            w = orbit_word(n, k_direct, system)
            counts[w] = counts.get(w, 0) + 1
            residues.setdefault(w, set()).add(n % 2 ** (k_direct + j - 1))
        checker.check(
            f'tight Ax3 for {name}: |count(w, N) - N 2^-k| <= 2^j at '
            f'k = {k_direct}, N = {N}',
            len(counts) == 2 ** k_direct and
            all(abs(2 ** k_direct * c - N) <= 2 ** k_direct * 2 ** j
                for c in counts.values()))
        predicted = residue_word_counts(k_direct, system)
        checker.check(
            f'realizers match the level-map prediction for {name}',
            all(residues[w] == predicted[w] for w in counts))

    # -- leg 5: consistency remark
    checker.check('sigma(10) = 1 under T_minus (10 -> 5 dips immediately)',
                  tb_step(10, T_MINUS) == 5 and 5 < 10)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
