#!/usr/bin/env python3
"""Evidence for L210 (Wieferich moduli: depth collapse at the
primes, sweep-restored attainment at their squares).

FENCE (loud): this file probes exactly the two known Wieferich
primes p in {1093, 3511} (p^2 | 2^{p-1} - 1; no other is known
below 2^64 -- an external bound, consumed as a fence only). The
prime-indexed lemmas are proved for all Wieferich primes; the cell
decisions are computed at the two known ones.

What this checks
----------------
1. Wieferich property and Lemma W1 at both primes: d = ord_p(2)
   (364, 1755 -- by divisor descent), ord_{p^2}(2) = d (the order
   stall), p^2 | 2^d - 1 on the exact integers.
2. Lemma W2 (c = +1): v_last = (2^{kd} - 1)/p is odd and == 0
   mod p for k = 1..3, on the exact integers.
3. The -1-in-<2> dichotomy, decided TWICE: cyclic order test
   (d even and 2^{d/2} == -1) AND a group-theory-free full-period
   scan. At 1093: -1 in <2> and mod p^2 too (Lemma W3's
   p^2 | 2^{d/2} + 1); at 3511: d odd -- 2^e == -1 mod p is
   unsolvable, the c = -1 inventory is EMPTY at every r >= 1.
4. THE r = 1 SIGN CONDITIONAL (the repaired statement clause):
   depth-1 chains exist at (1093, +1), (1093, -1), (3511, +1) --
   each witness replays forward to 1 in one step with rho = 1 =
   bar_p(1), attained -- and the depth-1 inventory at
   (3511, 1, -1) is EMPTY (full-period scan).
5. Theorem W depth collapse: the depth-2 predecessor congruence
   2^e v_last == c mod p is blocked for ALL e in [1, ord] at every
   sign whose depth-1 inventory is nonempty (direct scan).
6. Lemma W4 at q = p^2, r = 2: the order resumes above the stall
   (ord_{p^4}(2) = d p^2); the level-2 Fermat quotient b =
   (2^d - 1 mod p^4)/p^2 is a unit mod p (not super-Wieferich);
   sweep linearity 2^{kd} == 1 + k b p^2 mod p^4 exact on
   consecutive k; every one of the d predecessor letter targets is
   realized and DIRECTLY verified by modular exponentiation (no
   linearity assumed in the decision); the minimal witnesses are
   exactly e_1 = 200246592 at (1093^2, 2, +1), 417672710 at
   (1093^2, 2, -1), 19148594400 at (3511^2, 2, +1), each
   congruence-certified (integrality + letter-target legs;
   FENCE: these exceed any literal replay cap -- certificates, not
   replays); (3511^2, 2, -1) is EMPTY (no final step, and the
   L206 criterion agrees).
7. Lemma B consistency (independent legs): the inventory verdict
   equals L206's criterion verdict u* in <2> mod p^4 at all three
   nonempty cells; bar_{p^2}(2) = q + 2 identity.

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.07 s (--quick: linearity on 300 k, letter targets
sampled 1-in-8), ~0.08 s (default = full: linearity on 2000 k, all
letter targets realized and verified).
"""

import sys

from tools import Checker, evidence_parser
from tools.core.dyadic import v2

WIEFERICH_PRIMES = (1093, 3511)
COMMITTED_WITNESSES = {(1093, +1): 200246592, (1093, -1): 417672710,
                       (3511, +1): 19148594400}


def factorize(n):
    factors = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors[d] = factors.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    return factors


def mult_order(a, modulus, group_order, group_order_factors=None):
    """Multiplicative order by divisor descent from a known multiple."""
    if group_order_factors is None:
        group_order_factors = factorize(group_order)
    d = group_order
    for prime, multiplicity in group_order_factors.items():
        for _ in range(multiplicity):
            if pow(a, d // prime, modulus) == 1:
                d //= prime
            else:
                break
    return d


def main():
    arguments = evidence_parser(
        'L210: Wieferich depth collapse (Theorem W), Corollary P, '
        'and the W4 level-2 sweep at the two known Wieferich '
        'primes.').parse_args()
    checker = Checker()
    linearity_span = 300 if arguments.quick else 2000

    orders = {}
    minus1 = {}
    for p in WIEFERICH_PRIMES:
        p2 = p * p
        checker.check(f'p = {p}: Wieferich property 2^(p-1) == 1 mod p^2',
                      pow(2, p - 1, p2) == 1)
        d = mult_order(2, p, p - 1)
        d_level2 = mult_order(2, p2, p * (p - 1))
        orders[p] = d
        checker.check(
            f'p = {p}: d = ord_p(2) = {d} and ord_(p^2)(2) = d '
            f'(Lemma W1 order stall)', d_level2 == d)
        checker.check(
            f'p = {p}: p^2 | 2^d - 1 (Lemma W1 consequence, exact integer)',
            (2 ** d - 1) % p2 == 0)

        # Lemma W2, c = +1: v_last odd and divisible by p, k = 1..3.
        w2_ok = True
        for k in (1, 2, 3):
            v_last = (2 ** (k * d) - 1) // p
            w2_ok = w2_ok and (2 ** (k * d) - 1) % p == 0 \
                and v_last % p == 0 and v_last % 2 == 1
        checker.check(
            f'p = {p} c = +1: v_last = (2^(kd) - 1)/p odd and == 0 mod p '
            f'for k = 1..3 (Lemma W2)', w2_ok)

        # -1 in <2>? Cyclic test AND group-theory-free full-period scan.
        in_cyclic = d % 2 == 0 and pow(2, d // 2, p) == p - 1
        in_scan = False
        acc = 1
        for _ in range(d):
            acc = acc * 2 % p
            if acc == p - 1:
                in_scan = True
        minus1[p] = in_cyclic
        checker.check(
            f'p = {p}: -1-in-<2> cyclic test ({in_cyclic}) agrees with '
            f'the full-period scan ({in_scan})', in_cyclic == in_scan)

        if in_cyclic:
            checker.check(
                f'p = {p} c = -1: p^2 | 2^(d/2) + 1 (Lemma W3)',
                (2 ** (d // 2) + 1) % p2 == 0)
            w3_ok = True
            for k in (0, 1, 2):
                e = d // 2 + k * d
                v_last = (2 ** e + 1) // p
                w3_ok = w3_ok and (2 ** e + 1) % p == 0 \
                    and v_last % p == 0 and v_last % 2 == 1
            checker.check(
                f'p = {p} c = -1: v_last = (2^e + 1)/p odd and == 0 mod p '
                f'for e = d/2 + kd, k = 0..2 (Lemma W3)', w3_ok)
        else:
            checker.check(
                f'p = {p} c = -1: d = {d} is odd, 2^e == -1 mod p '
                f'unsolvable -- the inventory is EMPTY at every r >= 1 '
                f'(the r = 1 sign conditional at its failing cell)',
                d % 2 == 1 and not in_scan)

        # The r = 1 sign conditional, nonempty side: a depth-1 chain
        # replays forward to 1 with rho = 1 = bar_p(1) (attained).
        for c in (+1, -1):
            if c == -1 and not in_cyclic:
                continue
            e1 = d if c == +1 else d // 2
            v_last = (2 ** e1 - c) // p
            s = p * v_last + c
            e_replay = v2(s)
            checker.check(
                f'p = {p} c = {c:+d}: depth-1 witness v_last = '
                f'(2^{e1} - c)/p is odd and replays to 1 in one step '
                f'(rho = 1 = bar_p(1), attained)',
                v_last % 2 == 1 and (s >> e_replay) == 1 and e_replay == e1)

        # Theorem W: depth-2 predecessor congruence blocked, direct scan.
        for c in (+1, -1):
            if c == -1 and not in_cyclic:
                continue
            v_last = (2 ** d - 1) // p if c == +1 \
                else (2 ** (d // 2) + 1) // p
            blocked = all(pow(2, e, p) * v_last % p != c % p
                          for e in range(1, d + 1))
            checker.check(
                f'p = {p} c = {c:+d}: depth-2 predecessor congruence '
                f'2^e v_last == c mod p blocked for ALL e in [1, ord] '
                f'(Theorem W, direct scan)', blocked)

    # -- Lemma W4: the first confined cells, q = p^2, r = 2 ------------
    for p in WIEFERICH_PRIMES:
        d = orders[p]
        q = p * p
        p2, p4 = p * p, p ** 4
        checker.check(
            f'q = {p}^2: bar_q(2) = (q^2 - 4)/(q - 2) = q + 2 (identity)',
            (q * q - 4) // (q - 2) == q + 2 and (q * q - 4) % (q - 2) == 0)
        phi4_factors = dict(factorize(p - 1))
        phi4_factors[p] = phi4_factors.get(p, 0) + 3
        d4 = mult_order(2, p4, p ** 3 * (p - 1), phi4_factors)
        checker.check(
            f'q = {p}^2: ord_(p^4)(2) = d p^2 (the order resumes growing '
            f'above the Wieferich stall)', d4 == d * p2)
        b = (pow(2, d, p4) - 1) // p2
        checker.check(
            f'q = {p}^2: level-2 Fermat quotient b = (2^d - 1)/p^2 is a '
            f'unit mod p (not super-Wieferich; the sweep step is '
            f'invertible)', b % p != 0)
        step = pow(2, d, p4)
        acc = 1
        linear_ok = True
        for k in range(linearity_span):
            linear_ok = linear_ok and acc == (1 + k * b * p2) % p4
            acc = acc * step % p4
        checker.check(
            f'q = {p}^2: sweep linearity 2^(kd) == 1 + k b p^2 mod p^4 '
            f'exact on {linearity_span} consecutive k', linear_ok)

        for c in (+1, -1):
            if c == -1 and not (orders[p] % 2 == 0
                                and pow(2, orders[p] // 2, p2) == p2 - 1):
                # No final step at all: 2^e == -1 mod p^2 unsolvable.
                u_star = (-c * pow(q - 2, -1, p4)) % p4
                criterion = pow(u_star, d4, p4) == 1
                checker.check(
                    f'q = {p}^2 r = 2 c = -1: the final congruence is '
                    f'unsolvable mod p^2 -- inventory EMPTY at every '
                    f'r >= 1, and the L206 criterion agrees (u* not in '
                    f'<2> mod p^4)', not criterion)
                continue
            e0 = d if c == +1 else d // 2
            v0_sweep = (pow(2, e0, p4) - c) % p4 // q % p2
            difference = pow(2, e0, p2) * b % p2
            difference_inverse = pow(difference, -1, p2)
            inverse2 = pow(2, -1, p2)
            sample = 1 if not arguments.quick else 8
            realized = []
            target = c % p2
            for e_pred in range(1, d + 1):
                target = target * inverse2 % p2
                if arguments.quick and e_pred % sample != 1:
                    continue
                k = (target - v0_sweep) * difference_inverse % p2
                e_witness = e0 + k * d
                v_mod = (pow(2, e_witness, p4) - c) % p4 // q % p2
                if v_mod == target and v_mod % p != 0:
                    realized.append((e_pred, e_witness))
            expected = d if not arguments.quick else len(
                [e for e in range(1, d + 1) if e % sample == 1])
            checker.check(
                f'q = {p}^2 r = 2 c = {c:+d}: {expected} predecessor letter '
                f'targets realized and DIRECTLY verified by pow (sweep '
                f'hits every 2-power coset member'
                f'{"; 1-in-8 sample" if arguments.quick else ""})',
                len(realized) == expected)
            min_e_pred, e1 = realized[0]
            checker.check(
                f'q = {p}^2 r = 2 c = {c:+d}: minimal predecessor letter '
                f'is e_0 = 1, so rho = q + 2 = bar (attained), with the '
                f'committed witness e_1 = {COMMITTED_WITNESSES[(p, c)]}',
                min_e_pred == 1 and e1 == COMMITTED_WITNESSES[(p, c)])
            # FENCE (loud): e_1 exceeds any literal replay cap --
            # congruence certificate instead of replay.
            integrality = pow(2, e1, q) == c % q
            letter_target = (pow(2, e1, p4) - c) % p4 // q % p2 == \
                c * pow(2, -1, p2) % p2
            checker.check(
                f'q = {p}^2 r = 2 c = {c:+d}: witness congruence-certified '
                f'(integrality leg 2^e1 == c mod q; letter-target leg '
                f'v_last == c 2^-1 mod p^2)', integrality and letter_target)
            u_star = (-c * pow(q - 2, -1, p4)) % p4
            criterion = pow(u_star, d4, p4) == 1
            checker.check(
                f'q = {p}^2 r = 2 c = {c:+d}: inventory verdict (NONEMPTY '
                f'ATTAINED) == L206 criterion verdict (u* in <2> mod p^4, '
                f'independent legs -- Lemma B consistency)', criterion)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
