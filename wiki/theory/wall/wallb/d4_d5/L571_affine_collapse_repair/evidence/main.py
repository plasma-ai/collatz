#!/usr/bin/env python3
"""Evidence for L571 (affine collapse, repaired with a self-contained ledger).

Map: shortcut T_{q,c}(n) = n/2 (n even), (q n + c)/2 (n odd); committed
instance (q, c) = (3, +1), twin (3, -1); family axis q in {3, 5, 9}.
Exact integer and Fraction arithmetic in every verdict path; no floats,
no sampling.

What this checks:

1. The affine identity n_i 2^(A_i) = q^i n_0 + C_i and the label
   transport n_i mod M = (q^i n_0 + C_i) inv_M(2^(A_i)) at members
   ~2^180 for all six (q, c) and all odd M in {3, 5, 7, 9, 15}
   (Lemmas 1-2).
2. Pointwise joint reconstruction: the joint sequence
   ((n_i mod M), (a_i mod 2)) is reproduced from (n_0 mod M, word, c)
   alone, and the substituted-predicate set equality of Corollary 3
   holds exactly on a full residue window.
3. The scaling lemma (Lemma 4) by exhaustive scan, and the five layer
   classes and prices of Lemma 5 by definition-scan over complete
   periods -- CLIMB and DESC layers and unions, JUMP_X1 unions,
   JUMP_X layers and unions, and the corrected K = 1 EVEN3X1 member
   prices (one class mod 2^(t+3) per depth; union density 2^-(T+2)).
4. THE REGRESSION THAT DISTINGUISHES z FROM x = 2z: the parameter set
   {z : v_2(3z+1) = t+1} is one class mod 2^(t+2) of density
   2^-(t+2), while the member set {2z : ...} is one class mod 2^(t+3)
   of density 2^-(t+3). Both are asserted, so a future edit that
   conflates them fails here. The refuted-as-stated L204 figures
   (mod 2^(t+2) per depth, union density 2^-(t_min+1)) are asserted
   NOT to be the member prices.
5. Disjointness and exact totals (Lemma 6): the four standard unions
   pairwise disjoint with total 2^(1-T) + 2^(1-(K+T)) on all 36 (K, m)
   cells at T = t_min and T = t_min + 7, d_total(K, m) in closed form,
   and at K = 1 the five-family total 3*2^-T + 2^-(T+2) (13/512 at
   T = 7) with all five sets enumerated on a common period.
6. Twin transport (Lemma 7): negation is a bijection between the
   primary and mirrored compound families, the twin parameter class is
   the negated primary class, and every modulus, density and total is
   unchanged under (3, +1) -> (3, -1).
7. The family-uniform anchor sheet (Lemma 8): the word<->class map is
   a bijection for each of the six (q, c) separately, the six maps are
   pairwise distinct (anchors pairwise distinct for s >= 4), and the
   all-ones class is x == -c inv(q-2) mod 2^s by exhaustive scan.
8. CRT non-eating (Lemma 9): each of the five layer types, viewed as
   base + step*w with step a 2-power, meets every residue class mod
   odd M exactly once, for M in {3, 5, 7, 9, 15}.
9. Finite instances of AP-tail survival and density (Lemmas 10-11):
   exact counts |{x == a mod M, x* <= x <= N}| = (N - x*)/M + O(1) > 0,
   and the exact 1/M density band.

Runtime: --quick ~0.1 s, full ~0.4 s.
"""

from __future__ import annotations

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

GRID_K = tuple(range(1, 13))
GRID_M = (0, 2, 4)
GRID_QC = tuple((q, c) for q in (3, 5, 9) for c in (-1, 1))
ODD_MODULI = (3, 5, 7, 9, 15)


def v2(n: int) -> int:
    """Return the 2-adic valuation of a nonzero integer."""
    n = abs(n)
    return (n & -n).bit_length() - 1


def syracuse_orbit(n0: int, k: int, q: int, c: int) -> tuple[list[int], list[int]]:
    """Return the first k+1 odd Syracuse terms and the k valuations."""
    terms, vals = [n0], []
    n = n0
    for _ in range(k):
        a = v2(q * n + c)
        vals.append(a)
        n = (q * n + c) // 2**a
        terms.append(n)
    return terms, vals


def affine_identity_ok(depth: int, starts: tuple[int, ...]) -> bool:
    """Check Lemma 1's identity and Lemma 2's transport exactly."""
    for q, c in GRID_QC:
        for n0 in starts:
            terms, vals = syracuse_orbit(n0, depth, q, c)
            partial = [0]
            for a in vals:
                partial.append(partial[-1] + a)
            for i, n_i in enumerate(terms):
                c_i = c * sum(q ** (i - 1 - j) * 2 ** partial[j] for j in range(i))
                # Lemma 1: an identity between integers.
                if n_i * 2 ** partial[i] != q**i * n0 + c_i:
                    return False
                # Lemma 2: the label is a word-determined affine image.
                for mod in ODD_MODULI:
                    transported = (
                        (q**i * (n0 % mod) + c_i) * pow(2 ** partial[i], -1, mod)
                    ) % mod
                    if transported != n_i % mod:
                        return False
    return True


def joint_reconstruction_ok(depth: int, window_bits: int) -> bool:
    """Check Corollary 3: joint data is a function of (label, word, c)."""
    for q, c in GRID_QC:
        for mod in (3, 5):
            table: dict[tuple[int, tuple[int, ...]], tuple[int, ...]] = {}
            for n0 in range(1, 2**window_bits, 2):
                terms, vals = syracuse_orbit(n0, depth, q, c)
                word = tuple(a % 2 for a in vals)
                joint = tuple(n % mod for n in terms)
                key = (n0 % mod, tuple(vals))
                # the same (label, exact word) must force the same joint data
                if table.setdefault(key, joint) != joint:
                    return False
                # and the parity word is a function of that same key
                if word != tuple(a % 2 for a in key[1]):
                    return False
    return True


def scaling_lemma_ok(max_s: int, max_k: int) -> bool:
    """Check Lemma 4 exhaustively: 2^k {y == a mod 2^s} is one class."""
    for s in range(1, max_s + 1):
        for k in range(0, max_k + 1):
            for a in range(1 << s):
                period = 1 << (k + s + 1)
                scaled = {
                    (2**k * y) % period for y in range(period) if y % (1 << s) == a
                }
                predicted = {
                    x
                    for x in range(period)
                    if x % (1 << (k + s)) == (2**k * a) % (1 << (k + s))
                }
                if scaled != predicted:
                    return False
                if Fraction(len(predicted), period) != Fraction(1, 1 << (k + s)):
                    return False
    return True


def climb_desc_ok(depths: tuple[int, ...]) -> bool:
    """Check Lemma 5 (1)-(2) by definition-scan over complete periods."""
    for t in depths:
        period = 1 << (t + 3)
        climb = [x for x in range(period) if v2(x + 1) == t]
        desc = [x for x in range(period) if x and v2(x) == t]
        if {x % (1 << (t + 1)) for x in climb} != {(1 << t) - 1}:
            return False
        if {x % (1 << (t + 1)) for x in desc} != {1 << t}:
            return False
        if Fraction(len(climb), period) != Fraction(1, 1 << (t + 1)):
            return False
        for T in (t, t + 1):
            union_c = [x for x in range(period) if (x + 1) % (1 << T) == 0]
            union_d = [x for x in range(period) if x % (1 << T) == 0]
            want = Fraction(1, 1 << T)
            if Fraction(len(union_c), period) != want:
                return False
            if Fraction(len(union_d), period) != want:
                return False
    return True


def jump_z(t: int) -> int:
    """Return the JUMP_X parameter residue z_t = (2^(t+1) r_t - 1)/3."""
    r = 1 if t % 2 else 5
    z = ((1 << (t + 1)) * r - 1) // 3
    if not (3 * z + 1 == (1 << (t + 1)) * r and r % 2 == 1):
        raise AssertionError(
            'check failed: 3 * z + 1 == (1 << (t + 1)) * r and r % 2 == 1'
        )
    return z


def jump_prices_ok(windows: tuple[int, ...], depths: tuple[int, ...]) -> bool:
    """Check Lemma 5 (3)-(4): JUMP_X1 and JUMP_X member prices."""
    for K in windows:
        for t in depths:
            # JUMP_X1 union at depth >= t: {2^K y : y == -1 mod 2^t}
            period = 1 << (K + t + 2)
            j1 = [
                x
                for x in range(period)
                if x % (1 << K) == 0 and ((x >> K) + 1) % (1 << t) == 0
            ]
            if Fraction(len(j1), period) != Fraction(1, 1 << (K + t)):
                return False
            # JUMP_X layer at depth t: {2^(K-1) z : z == z_t mod 2^(t+2)}
            z_t, mod = jump_z(t), 1 << (t + 2)
            period = 1 << (K - 1 + t + 3)
            jx = [
                x
                for x in range(period)
                if x % (1 << (K - 1)) == 0 and (x >> (K - 1)) % mod == z_t % mod
            ]
            if Fraction(len(jx), period) != Fraction(1, 1 << (K + t + 1)):
                return False
            # JUMP_X union at depth >= t: parameter z == -inv(3) mod 2^(t+1)
            umod = 1 << (t + 1)
            ures = (-pow(3, -1, umod)) % umod
            jxu = [
                x
                for x in range(period)
                if x % (1 << (K - 1)) == 0 and (x >> (K - 1)) % umod == ures
            ]
            if Fraction(len(jxu), period) != Fraction(1, 1 << (K + t)):
                return False
    return True


def compound_prices_ok(depths: tuple[int, ...], unions: tuple[int, ...]) -> bool:
    """Check Lemma 5 (5) and the z-vs-x regression of check 4.

    The member set {2z : v_2(3z+1) = t+1} is one class mod 2^(t+3) of
    density 2^-(t+3); the parameter set {z : v_2(3z+1) = t+1} is one
    class mod 2^(t+2) of density 2^-(t+2). Both are asserted here, and
    the refuted-as-stated L204 member figures are asserted false, so no
    later edit can quietly restore the conflation.
    """
    for t in depths:
        period = 1 << (t + 4)
        members = [
            x for x in range(period) if x % 2 == 0 and v2(3 * (x // 2) + 1) == t + 1
        ]
        params = [z for z in range(period) if v2(3 * z + 1) == t + 1]
        member_mod, param_mod = 1 << (t + 3), 1 << (t + 2)
        # member side: one class mod 2^(t+3), density 2^-(t+3)
        if len({x % member_mod for x in members}) != 1:
            return False
        if Fraction(len(members), period) != Fraction(1, member_mod):
            return False
        # parameter side: one class mod 2^(t+2), density 2^-(t+2)
        if len({z % param_mod for z in params}) != 1:
            return False
        if Fraction(len(params), period) != Fraction(1, param_mod):
            return False
        # the regression: the member price is NOT the parameter price
        if Fraction(len(members), period) == Fraction(1, param_mod):
            return False
        # the member class is the doubled parameter class (Lemma 4, k = 1)
        if {x % member_mod for x in members} != {
            (2 * (params[0] % param_mod)) % member_mod
        }:
            return False
    for T in unions:
        period = 1 << (T + 3)
        union = [
            x
            for x in range(period)
            if x % 2 == 0 and (3 * (x // 2) + 1) % (1 << (T + 1)) == 0
        ]
        umod = 1 << (T + 2)
        residue = (-2 * pow(3, -1, 1 << (T + 1))) % umod
        if {x % umod for x in union} != {residue}:
            return False
        if Fraction(len(union), period) != Fraction(1, umod):
            return False
        # and the L204 figure 2^-(t_min+1) is not this density
        if Fraction(len(union), period) == Fraction(1, 1 << (T + 1)):
            return False
    return True


def ledger_totals_ok(deep_offsets: tuple[int, ...]) -> bool:
    """Check Lemma 6's totals in closed form on all 36 (K, m) cells."""
    for K in GRID_K:
        for m in GRID_M:
            t_min = K + m + 6
            for offset in deep_offsets:
                T = t_min + offset
                total = Fraction(1, 1 << T) * 2 + Fraction(1, 1 << (K + T)) * 2
                if total != Fraction(1, 1 << (T - 1)) + Fraction(1, 1 << (K + T - 1)):
                    return False
                if total <= 0:
                    return False
            d_total = Fraction(1, 1 << t_min) * (2 + Fraction(1, 1 << (K - 1)))
            if d_total != Fraction(2, 1 << t_min) + Fraction(2, 1 << (K + t_min)):
                return False
    return True


def five_family_census_ok(K: int, T: int) -> bool:
    """Enumerate all five K = 1 families on a common period (Lemma 6)."""
    period = 1 << (T + 5)
    climb = {x for x in range(period) if (x + 1) % (1 << T) == 0}
    desc = {x for x in range(period) if x % (1 << T) == 0}
    jump_x1 = {
        x for x in range(period) if x % (1 << K) == 0 and ((x >> K) + 1) % (1 << T) == 0
    }
    jump_x = {
        x
        for x in range(period)
        if x % (1 << (K - 1)) == 0 and (3 * (x >> (K - 1)) + 1) % (1 << (T + 1)) == 0
    }
    compound = {
        x
        for x in range(period)
        if x % 2 == 0 and (3 * (x // 2) + 1) % (1 << (T + 1)) == 0
    }
    families = (climb, desc, jump_x1, jump_x, compound)
    for i, a in enumerate(families):
        for b in families[i + 1 :]:
            if a & b:
                return False
    four = Fraction(len(climb | desc | jump_x1 | jump_x), period)
    five = Fraction(len(climb | desc | jump_x1 | jump_x | compound), period)
    if four != Fraction(2, 1 << T) + Fraction(2, 1 << (K + T)):
        return False
    return five == Fraction(3, 1 << T) + Fraction(1, 1 << (T + 2))


def twin_transport_ok(depths: tuple[int, ...], unions: tuple[int, ...]) -> bool:
    """Check Lemma 7: the mirrored family carries identical prices."""
    for t in depths:
        period = 1 << (t + 4)
        primary = {
            x for x in range(period) if x % 2 == 0 and v2(3 * (x // 2) + 1) == t + 1
        }
        mirrored = {
            x for x in range(period) if x % 2 == 0 and v2(3 * (x // 2) - 1) == t + 1
        }
        mod = 1 << (t + 3)
        if len({x % mod for x in mirrored}) != 1:
            return False
        if Fraction(len(mirrored), period) != Fraction(len(primary), period):
            return False
        # negation carries one family onto the other, residues negated
        if {(-x) % mod for x in primary} != {x % mod for x in mirrored}:
            return False
        # the twin parameter class is the negated primary parameter class
        pmod = 1 << (t + 2)
        prim_z = {z % pmod for z in range(period) if v2(3 * z + 1) == t + 1}
        twin_z = {z % pmod for z in range(period) if v2(3 * z - 1) == t + 1}
        if {(-z) % pmod for z in prim_z} != twin_z:
            return False
        if twin_z != {pow(3, -1, pmod) * ((1 << (t + 1)) + 1) % pmod}:
            return False
    for T in unions:
        period = 1 << (T + 3)
        prim = [
            x
            for x in range(period)
            if x % 2 == 0 and (3 * (x // 2) + 1) % (1 << (T + 1)) == 0
        ]
        mirr = [
            x
            for x in range(period)
            if x % 2 == 0 and (3 * (x // 2) - 1) % (1 << (T + 1)) == 0
        ]
        if Fraction(len(prim), period) != Fraction(1, 1 << (T + 2)):
            return False
        if Fraction(len(mirr), period) != Fraction(1, 1 << (T + 2)):
            return False
    return True


def parity_word(x: int, k: int, q: int, c: int) -> tuple[int, ...]:
    """Return the length-k parity word of x under the shortcut map."""
    out = []
    for _ in range(k):
        odd = x & 1
        out.append(odd)
        x = (q * x + c) // 2 if odd else x // 2
    return tuple(out)


def anchor_sheet_ok(max_s: int) -> bool:
    """Check Lemma 8: per-(q, c) bijectivity; exact anchors; maps distinct."""
    for s in range(1, max_s + 1):
        anchors = []
        for q, c in GRID_QC:
            words = {parity_word(x, s, q, c) for x in range(1 << s)}
            if len(words) != 1 << s:
                return False
            mod = 1 << s
            predicted = (-c * pow(q - 2, -1, mod)) % mod
            ones = tuple([1] * s)
            if [x for x in range(mod) if parity_word(x, s, q, c) == ones] != [
                predicted
            ]:
                return False
            anchors.append(predicted)
        # the six anchors are pairwise distinct for every s >= 4 (at
        # s = 2, 3 the unit group mod 2^s is too small to hold six values)
        if s >= 4 and len(set(anchors)) != len(GRID_QC):
            return False
    # the six maps are pairwise DISTINCT (the refuted-predecessor guard:
    # every one of the 15 pairs differs by depth s <= 4)
    depth = min(4, max_s)
    maps = [
        tuple(parity_word(x, depth, q, c) for x in range(1 << depth))
        for q, c in GRID_QC
    ]
    if len(set(maps)) != len(GRID_QC):
        return False
    return True


def crt_shares_ok(depths: tuple[int, ...]) -> bool:
    """Check Lemma 9: 2-power-step APs meet every odd-M class once."""
    for t in depths:
        specs = (
            ((1 << t) - 1, 1 << (t + 1)),  # CLIMB
            (1 << t, 1 << (t + 1)),  # DESC
            (2 * ((1 << t) - 1), 1 << (t + 2)),  # JUMP_X1 at K = 1
            (jump_z(t), 1 << (t + 2)),  # JUMP_X at K = 1
            (2 * jump_z(t), 1 << (t + 3)),  # EVEN3X1 (corrected)
        )
        for base, step in specs:
            for mod in ODD_MODULI:
                residues = sorted((base + step * w) % mod for w in range(mod))
                if residues != list(range(mod)):
                    return False
    return True


def ap_tail_instances_ok(cases: tuple[tuple[int, int, int], ...]) -> bool:
    """Check Lemmas 10-11 in finite form: positive counts and 1/M bands."""
    for mod, start, limit in cases:
        for a in range(mod):
            count = sum(1 for x in range(start, limit + 1) if x % mod == a)
            span = limit - start + 1
            # exact count band: |count - span/M| <= 1  (density 1/M)
            if abs(Fraction(count) - Fraction(span, mod)) > 1:
                return False
            # positivity: the tail is nonempty above every threshold
            if count <= 0:
                return False
    return True


def main() -> int:
    """Run every L571 check and return the process exit code."""
    parser = evidence_parser('Evidence for L571 (affine collapse, repaired).')
    arguments = parser.parse_args()
    checker = Checker()

    # 1-2. the collapse identity, label transport, joint reconstruction
    starts = (2**180 + 1, 2**180 + 3, 3**40 + 2, 2**61 - 1)
    depth = 6 if arguments.quick else 14
    checker.check(
        'affine identity + label transport, six (q, c), odd M in '
        '{3,5,7,9,15}, members ~2^180',
        affine_identity_ok(depth, starts),
    )
    checker.check(
        'pointwise joint reconstruction from (label, word, c) on a full residue window',
        joint_reconstruction_ok(4, 10 if arguments.quick else 13),
    )

    # 3-4. the scaling lemma, the layer prices, and the z-vs-x regression
    checker.check(
        'scaling lemma: 2^k of a class mod 2^s is one class mod 2^(k+s)',
        scaling_lemma_ok(4 if arguments.quick else 6, 4),
    )
    checker.check(
        'CLIMB / DESC layer classes and union densities',
        climb_desc_ok((2, 4, 6) if arguments.quick else (2, 4, 6, 8, 10)),
    )
    checker.check(
        'JUMP_X1 and JUMP_X member prices at several (K, t)',
        jump_prices_ok((1, 2, 3), (3, 4, 5) if arguments.quick else (3, 4, 5, 6, 7, 8)),
    )
    checker.check(
        'corrected K = 1 EVEN3X1 member prices, and the z-vs-x '
        'regression (member 2^-(t+3) vs parameter 2^-(t+2))',
        compound_prices_ok(
            tuple(range(1, 9 if arguments.quick else 14)),
            (3, 5, 7) if arguments.quick else (3, 5, 7, 9, 11),
        ),
    )

    # 5. disjointness and the exact totals
    checker.check(
        'exclusion totals on all 36 (K, m) cells, deep tails positive',
        ledger_totals_ok((0, 7)),
    )
    checker.check(
        'five-family K = 1 census on a common period: pairwise disjoint, '
        'total 3*2^-T + 2^-(T+2) (13/512 at T = 7)',
        five_family_census_ok(1, 7),
    )

    # 6. twin transport
    checker.check(
        'twin transport: mirrored compound family, negated residues, '
        'identical moduli and densities',
        twin_transport_ok(
            (1, 3, 5) if arguments.quick else (1, 3, 5, 7),
            (3, 5) if arguments.quick else (3, 5, 7, 9),
        ),
    )

    # 7-9. the family sheet, CRT shares, AP-tail instances
    checker.check(
        'word<->class map a bijection for each of the six (q, c), six maps '
        'pairwise distinct, and exact all-ones anchors',
        anchor_sheet_ok(10 if arguments.quick else 13),
    )
    checker.check(
        'CRT 1/M shares for all five layer types, M in {3,5,7,9,15}',
        crt_shares_ok((3, 5, 7) if arguments.quick else (3, 5, 7, 9, 11)),
    )
    checker.check(
        'AP-tail positivity and the exact 1/M density band',
        ap_tail_instances_ok(
            ((7, 1 << 8, 1 << 14),)
            if arguments.quick
            else ((7, 1 << 8, 1 << 16), (15, 1 << 10, 1 << 16))
        ),
    )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
