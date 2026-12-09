#!/usr/bin/env python3
"""Evidence for L206 (completion criterion and the general-q completion-failure map).

What this checks
----------------
1. Canonical-checker gate: the L167 evidence checker is imported at
   runtime from its landed home (custody: cited, never copied); its
   log2(3) enclosure witnesses are re-proved and its Farkas
   cancellation logic passes a known-answer test with an armed
   negative control.
2. The chart: for every cell (q, r, c) of the grid
   q in {3, 5, 7, 9, 11, 13, 17, 25, 27} x r <= 8 x c in {+1, -1}
   (144 cells; --quick restricts to r <= 4, 72 cells), three
   independent legs -- (A) criterion membership u*^d == 1 mod q^r
   with d = ord_{q^r}(2), cross-checked against the same test on the
   target c*bar_q(r); (B) on attaining cells, the minimal valid E by
   Pohlig-Hellman discrete log, the exact congruence certificate
   pow(2, E, q^r) == c*bar_q(r) % q^r, and -- within the replay cap
   E <= 120000 bits -- the explicit witness v_0 = (2^E - c*bar_q(r))/q^r
   with a FULL forward replay under the map verifying word
   ORBIT (1^{r-1}, E-(r-1)), rho = bar, and the margin identity;
   (C) on FAIL cells, a group-theory-free exhaustive scan of the full
   period {2^E mod q^r : 0 <= E < d} confirming the target never
   occurs.
3. Statement numerics (full mode): FAIL cells are exactly
   (7, r, -1), r = 1..8; replay/cap/FAIL counts are 87 + 49 + 8 = 144;
   the largest FAIL-cell period is 3 * 7^7 = 2470629; the identity
   c*bar_q(r) == u*_q(c) * 2^r mod q^r on every cell; Lemma C
   monotonicity (failure sets are final segments in r); both Lemma B
   bridging identities across the grid.
4. Theorem D inputs: w_p = nu_p(2^{ord_p(2)} - 1) = 1 at every window
   base prime p in {3, 5, 7, 11, 13, 17}; -1 in <2> mod q exactly for
   q != 7 in the window; 2^e mod 7 cycles {1, 2, 4} and never hits 6;
   and the two known 2-Wieferich primes 1093, 3511 do satisfy
   p^2 | 2^{p-1} - 1 (the exemplar sanity leg -- their cells are
   L210's terrain, not charted here).
5. Cross-checks against committed pair data: the L185 minimal
   witnesses v_0 = 1, 3, 151, 26512143 (q = 3, c = +1, r = 1..4,
   E-minimality included), the wallk witness-family replay r <= 6,
   the q = 9, r = 2 chain 101 -> 455 -> 1 ORBIT (1, 12) with
   rho = 11 = bar_9(2), the q = 7, r = 2 chain 167 -> 585 -> 1
   ORBIT (1, 12) with rho = 9 = bar_7(2), and the c = -1 all-ones
   1-loop at q = 3.
6. Artifacts: output/completion_map.json and output/completion_map.md
   (byte-stable, no timestamps; written by FULL runs only -- a
   --quick run scans r <= 4 and skips the write so it never
   truncates the committed full chart) with every capped cell
   listed with its E_min. Committed outputs carry zero evidentiary
   weight; the run is the warrant.

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick, r <= 4), ~0.3 s (default = full chart
r <= 8).
"""

from __future__ import annotations

import json
import os
import sys
from typing import Any

from tools import Checker, evidence_parser
from tools.core.dyadic import v2

Q_LIST = [3, 5, 7, 9, 11, 13, 17, 25, 27]
REPLAY_CAP_BITS = 120_000
HERE = os.path.dirname(os.path.abspath(__file__))
MATH_ROOT = os.path.abspath(os.path.join(HERE, *(['..'] * 5)))
L167_UTIL = os.path.join(
    MATH_ROOT, 'g0_cycles', 'L167_marf_no_decrease_certificate', 'evidence', 'util'
)


def factorize(n: Any) -> Any:
    """Compute factorize."""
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


def prime_power_base(q: Any) -> Any:
    """Compute prime power base."""
    ((p, a),) = factorize(q).items()
    return p, a


def mult_order(a: Any, modulus: Any, phi: Any, phi_prime_factors: Any) -> Any:
    """Compute mult order."""
    if not (pow(a, phi, modulus) == 1):
        raise AssertionError('check failed: pow(a, phi, modulus) == 1')
    order = phi
    for f in phi_prime_factors:
        while order % f == 0 and pow(a, order // f, modulus) == 1:
            order //= f
    return order


def order_2(q: Any, r: Any) -> Any:
    """ord_{q^r}(2) for an odd prime power q, exactly."""
    p, a = prime_power_base(q)
    k = a * r
    phi = p ** (k - 1) * (p - 1)
    fac = sorted(set(list(factorize(p - 1)) + ([p] if k > 1 else [])))
    return mult_order(2, q**r, phi, fac)


def crt(residues: Any) -> Any:
    """Compute crt."""
    x, m = 0, 1
    for xi, mi in residues:
        g = pow(m, -1, mi)
        x = x + m * ((xi - x) * g % mi)
        m *= mi
    return x % m, m


def pohlig_hellman(target: Any, modulus: Any, d: Any) -> Any:
    """Solve 2^x == target (mod modulus) for x mod d = ord(2); raises if a digit is missing (target outside <2> -- contradicts leg A)."""
    inv2 = pow(2, -1, modulus)
    parts = []
    for qi, ei in sorted(factorize(d).items()):
        gamma = pow(2, d // qi, modulus)
        table, g = {}, 1
        for exponent in range(qi):
            table[g] = exponent
            g = (g * gamma) % modulus
        xi, cur = 0, target
        for j in range(ei):
            h = pow(cur, d // (qi ** (j + 1)), modulus)
            digit = table[h]
            xi += digit * (qi**j)
            cur = (cur * pow(inv2, digit * (qi**j), modulus)) % modulus
        parts.append((xi, qi**ei))
    x, mod = crt(parts)
    if not (mod == d and pow(2, x, modulus) == target % modulus):
        raise AssertionError(
            'check failed: mod == d and pow(2, x, modulus) == target % modulus'
        )
    return x


def replay_chain(q: Any, c: Any, v0: Any, r: Any) -> Any:
    """R steps of v -> (q v + c)/2^e, e = nu_2(q v + c); ORBIT word."""
    v, word = v0, []
    for _ in range(r):
        if not (v % 2 == 1 and v >= 1):
            raise AssertionError('check failed: v % 2 == 1 and v >= 1')
        s = q * v + c
        e = v2(s)
        word.append(e)
        v = s >> e
    return word, v


def rho_of_word(q: Any, word: Any) -> Any:
    """rho(V) = sum_{i<r} q^{r-1-i} 2^{E_{i-1}}, E_{-1} = 0."""
    rho, e_prefix = 0, 0
    r = len(word)
    for i in range(r):
        rho += q ** (r - 1 - i) * (1 << e_prefix)
        e_prefix += word[i]
    return rho


def bar_q(q: Any, r: Any) -> Any:
    """Compute bar q."""
    numerator = q**r - 2**r
    if not (numerator % (q - 2) == 0):
        raise AssertionError('check failed: numerator % (q - 2) == 0')
    return numerator // (q - 2)


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'L206: completion criterion + Theorem D dichotomy; the '
        'general-q completion-failure chart.'
    ).parse_args()
    checker = Checker()
    r_max = 4 if arguments.quick else 8

    # -- 1. canonical-checker gate (runtime import from L167's home) --
    sys.path.insert(0, L167_UTIL)
    import marf

    checker.check(
        'gate: L167 checker enclosure witnesses re-proved',
        marf.enclosure_witnesses_hold(),
    )
    killing = [
        marf.Row(marf.Qt.of(1), {}, {}, marf.Qt.of(-1)),
        marf.Row(marf.Qt.of(-1), {}, {}, marf.Qt.of(0)),
    ]
    checker.check(
        'gate: Farkas cancellation known-answer kills',
        marf.combination_kills(killing, [1, 1]),
    )
    checker.check(
        'gate: armed negative control (uncancelled alpha) refused',
        not marf.combination_kills(killing, [1, 2]),
    )

    # -- 2. the chart: three legs per cell ----------------------------
    rows = []
    replays_done, capped, e_min_by_cell = 0, [], {}
    for q in Q_LIST:
        for r in range(1, r_max + 1):
            modulus = q**r
            d = order_2(q, r)
            bar = bar_q(q, r)
            for c in (1, -1):
                target = (c * bar) % modulus
                u_star = (-c * pow(q - 2, -1, modulus)) % modulus
                identity_ok = target == (u_star * pow(2, r, modulus)) % modulus
                member_u = pow(u_star, d, modulus) == 1
                member_t = pow(target, d, modulus) == 1
                row = {
                    'q': q,
                    'r': r,
                    'c': c,
                    'ord2': d,
                    'identity_ok': identity_ok,
                    'legA_consistent': member_u == member_t,
                    'verdict': 'ATTAINS' if member_u else 'FAILS',
                }
                if member_u:
                    # leg B: minimal valid E, certificate, replay in cap
                    x0 = pohlig_hellman(target, modulus, d)
                    E = x0 if x0 > 0 else d
                    threshold = (modulus + bar).bit_length()
                    while r > E or (threshold > E and (1 << E) - c * bar < modulus):
                        E += d
                    row['E_min'] = E
                    row['certificate'] = pow(2, E, modulus) == target
                    e_min_by_cell[(q, r, c)] = E
                    if E <= REPLAY_CAP_BITS:
                        numerator = (1 << E) - c * bar
                        if not (numerator % modulus == 0):
                            raise AssertionError(
                                'check failed: numerator % modulus == 0'
                            )
                        v0 = numerator // modulus
                        word, v_final = replay_chain(q, c, v0, r)
                        row['replay'] = (
                            v_final == 1
                            and word == [1] * (r - 1) + [E - (r - 1)]
                            and rho_of_word(q, word) == bar
                            and (1 << E) - modulus * v0 == c * bar
                        )
                        replays_done += 1
                    else:
                        row['replay'] = 'capped'
                        capped.append((q, r, c, E))
                else:
                    # leg C: group-theory-free full-period scan
                    x, hit = 1, False
                    for _ in range(d):
                        if x == target:
                            hit = True
                            break
                        x = (x * 2) % modulus
                    row['scan_empty'] = not hit
                rows.append(row)

    checker.check(
        f'chart populated: {len(rows)} cells at r <= {r_max}',
        len(rows) == len(Q_LIST) * r_max * 2,
    )
    checker.check(
        'identity c*bar == u* * 2^r mod q^r on every cell',
        all(x['identity_ok'] for x in rows),
    )
    checker.check(
        'leg A: membership of u* and of the target agree everywhere',
        all(x['legA_consistent'] for x in rows),
    )
    checker.check(
        'leg B: congruence certificate on every attaining cell',
        all(x.get('certificate') is True for x in rows if x['verdict'] == 'ATTAINS'),
    )
    checker.check(
        'leg B: full forward replay green on every in-cap cell',
        all(
            x['replay'] is True
            for x in rows
            if x['verdict'] == 'ATTAINS' and x['replay'] != 'capped'
        ),
    )
    checker.check(
        'leg C: full-period scan confirms emptiness on every FAIL cell',
        all(x.get('scan_empty') is True for x in rows if x['verdict'] == 'FAILS'),
    )

    fails = sorted((x['q'], x['r'], x['c']) for x in rows if x['verdict'] == 'FAILS')
    checker.check(
        f'FAIL cells are exactly (7, r, -1), r = 1..{r_max}',
        fails == [(7, r, -1) for r in range(1, r_max + 1)],
    )
    if not arguments.quick:
        checker.check(
            'cell accounting: 87 replayed + 49 capped + 8 FAIL = 144',
            replays_done == 87
            and len(capped) == 49
            and len(fails) == 8
            and len(rows) == 144,
        )
        checker.check(
            'largest FAIL-cell scan period is 3 * 7^7 = 2470629',
            max(x['ord2'] for x in rows if x['verdict'] == 'FAILS')
            == 3 * 7**7
            == 2470629,
        )
        checker.check(
            'q = 7 capped-cell fence values: E_min = 189039 (r=7), '
            '541987 (r=8) at c = +1',
            e_min_by_cell[(7, 7, 1)] == 189039 and e_min_by_cell[(7, 8, 1)] == 541987,
        )

    monotone = True
    for q in Q_LIST:
        for c in (1, -1):
            verdicts = [x['verdict'] for x in rows if x['q'] == q and x['c'] == c]
            seen_fail = False
            for v in verdicts:
                seen_fail = seen_fail or v == 'FAILS'
                if seen_fail and v == 'ATTAINS':
                    monotone = False
    checker.check('Lemma C: failure sets are final segments in r', monotone)

    identities = True
    for q in Q_LIST:
        for r in range(1, r_max + 1):
            for i in range(1, r):
                if bar_q(q, r) != q ** (r - i) * bar_q(q, i) + 2**i * bar_q(q, r - i):
                    identities = False
            previous = bar_q(q, r - 1) if r >= 2 else 0
            if bar_q(q, r) - 2 * previous != q ** (r - 1):
                identities = False
    checker.check(
        'Lemma B bridging identities hold exactly across the grid', identities
    )

    # -- 3. Theorem D inputs ------------------------------------------
    checker.check(
        '2^e mod 7 cycles {1, 2, 4}; -1 == 6 is never hit',
        sorted({pow(2, e, 7) for e in range(1, 4)}) == [1, 2, 4],
    )
    for p in [3, 5, 7, 11, 13, 17]:
        d1 = mult_order(2, p, p - 1, sorted(factorize(p - 1)))
        checker.check(
            f'non-Wieferich window base p = {p}: w_p = 1', pow(2, d1, p * p) != 1
        )
    checker.check(
        'Wieferich exemplars: p^2 | 2^(p-1) - 1 at 1093 and 3511',
        pow(2, 1092, 1093**2) == 1 and pow(2, 3510, 3511**2) == 1,
    )
    minus_one = {}
    for q in Q_LIST:
        dq = order_2(q, 1)
        minus_one[q] = dq % 2 == 0 and pow(2, dq // 2, q) == q - 1
    checker.check(
        '-1 in <2> mod q exactly for q != 7 in the window',
        all(minus_one[q] == (q != 7) for q in Q_LIST),
    )

    # -- 4. cross-checks against committed pair data -------------------
    for r, v0_known in {1: 1, 2: 3, 3: 151, 4: 26512143}.items():
        E = e_min_by_cell[(3, r, 1)]
        v0 = ((1 << E) - bar_q(3, r)) // 3**r
        word, v_final = replay_chain(3, 1, v0, r)
        checker.check(
            f'pair witness q=3 c=+1 r={r}: minimal v0 = {v0_known}',
            v0 == v0_known
            and v_final == 1
            and word[: r - 1] == [1] * (r - 1)
            and rho_of_word(3, word) == bar_q(3, r),
        )
    family_ok = True
    for r in range(1, 7):
        numerator = (1 << (3 ** (r - 1))) + 1
        family_ok = family_ok and numerator % 3**r == 0
        v0 = (1 << r) * (numerator // 3**r) - 1
        word, v_final = replay_chain(3, 1, v0, r)
        family_ok = (
            family_ok
            and v_final == 1
            and word[: r - 1] == [1] * (r - 1)
            and rho_of_word(3, word) == bar_q(3, r)
        )
    checker.check('wallk witness family attains the bar at r = 1..6', family_ok)
    word, v_final = replay_chain(9, 1, 101, 2)
    checker.check(
        'q=9 r=2 chain 101 -> 455 -> 1, ORBIT (1, 12), rho = 11',
        v_final == 1 and word == [1, 12] and rho_of_word(9, word) == 11 == bar_q(9, 2),
    )
    word, v_final = replay_chain(7, 1, 167, 2)
    checker.check(
        'q=7 r=2 chain 167 -> 585 -> 1, ORBIT (1, 12), rho = 9',
        v_final == 1 and word == [1, 12] and rho_of_word(7, word) == 9 == bar_q(7, 2),
    )
    word, v_final = replay_chain(3, -1, 1, 5)
    checker.check(
        'q=3 c=-1 all-ones 1-loop attains the bar at r = 5',
        v_final == 1 and word == [1] * 5 and rho_of_word(3, word) == bar_q(3, 5),
    )

    # -- 5. byte-stable artifacts (full mode only: a --quick run scans
    # r <= 4 and would truncate the committed full-chart files) --------
    if arguments.quick:
        return checker.finish()
    output_dir = os.path.join(HERE, 'output')
    os.makedirs(output_dir, exist_ok=True)
    chart = {
        'q_list': Q_LIST,
        'r_max': r_max,
        'replay_cap_bits': REPLAY_CAP_BITS,
        'criterion': 'attain(q, r, c) <=> u* = -c*(q-2)^{-1} mod q^r in <2>',
        'rows': rows,
    }
    with open(os.path.join(output_dir, 'completion_map.json'), 'w') as f:
        json.dump(chart, f, indent=1, sort_keys=True)
        f.write('\n')
    lines = [
        '# L206 completion-failure map (machine-generated)',
        '',
        '| q | r | c | verdict | E_min | replay |',
        '|---|---|---|---|---|---|',
    ]
    for x in rows:
        lines.append(
            f'| {x["q"]} | {x["r"]} | {x["c"]:+d} | {x["verdict"]} '
            f'| {x.get("E_min", "-")} | {x.get("replay", "-")} |'
        )
    lines += [
        '',
        f'replays done: {replays_done}; '
        f'capped (E_min bits > {REPLAY_CAP_BITS}): {len(capped)}',
    ]
    lines += [
        f'  CAP: (q={q}, r={r}, c={c:+d}) E_min = {E}' for q, r, c, E in capped
    ] + ['']
    with open(os.path.join(output_dir, 'completion_map.md'), 'w') as f:
        f.write('\n'.join(lines))

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
