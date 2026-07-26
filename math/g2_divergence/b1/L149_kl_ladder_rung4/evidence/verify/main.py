#!/usr/bin/env python3
"""V6 independent attack harness for L149 (ladder rung 4, 41/64).

Independence design: all pinned data (term tables, class vector,
weights, c_4) is parsed FROM THE FILED _proof.md TEXT, never from
evidence/main.py. All derivations are re-implemented from scratch.

Legs:
  A. residue infrastructure: powers of 2 / 4 mod 81 as printed;
     ord_81(2) = 54, ord_81(4) = 27; O81 orbit; sterile residues.
  B. term tables: independent re-derivation from D4's rules vs the
     PROOF text tables (54 x 18 pairs).
  C. PINNED weights: integer soundness (Q = 64; s = 1 at Q = 2048)
     AND the PROOF's 1e-9 relative tightness claim (via two-sided
     2^-80 enclosures) -- the filed evidence checks NEITHER (it uses
     its own weights).
  D. certificate: margins with PINNED weights + PINNED class vector
     all positive; printed float margins match to printed precision;
     cmin argmin table as printed; c_79 = min = 1; c_71 = max.
  E. c_4 certification, both arms + tightness (c_4 within 1e-9 of
     Delta (3/64)^(41/64) from below).
  F. SUP-WEIGHT frontier (original leg): with certified UPPER-bound
     weights at theta = 42/64 all 54 classes must STILL fail, and at
     theta = 1029/1600 at least one class must fail -- this closes
     the one-sidedness of the evidence's frontier control (an
     under-estimated weight cannot fake a failure verdict there).
  G. two-sided feasibility echo at 41/64: my own lower weights at
     2^-64 reproduce all-positive margins (independent of both the
     pinned and the evidence weights).

Exit 0 iff every leg passes.
"""

import re
import sys
from fractions import Fraction
from pathlib import Path

QUICK = '--quick' in sys.argv[1:]

PROOF = Path(__file__).resolve().parents[2] / '_proof.md'
TEXT = PROOF.read_text()

FAILS = []


def check(name, ok, note=''):
    print(f'  [{"ok" if ok else "FAIL"}] {name}' + (f' -- {note}' if note else ''))
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------------------- parsing

def parse_tables():
    """54 class rows of (s, r27) pairs from the PROOF text block."""
    block = TEXT.split('Dropping the sterile\nterms', 1)[1]
    block = block.split('(One-line derivation', 1)[0]
    rows = {}
    for m_str, k0_str, body in re.findall(
            r'm= ?(\d+) \(k0=(\d)\):((?:[^m]|m(?!=))*)', block):
        pairs = [(int(a), int(b))
                 for a, b in re.findall(r'\((\d+), ?(\d+)\)', body)]
        rows[int(m_str)] = (int(k0_str), pairs)
    return rows


def parse_class_vector():
    block = TEXT.split('Class vector (min-normalized', 1)[1]
    block = block.split('so the eighteen min-groups', 1)[0]
    vec = {}
    for m_str, num, den in re.findall(
            r'c_(\d+) *= *(\d+)/(\d+)', block):
        vec[int(m_str)] = Fraction(int(num), int(den))
    # c_79 printed as "1/1 = 1"
    assert 79 in vec and vec[79] == 1, 'c_79 parse'
    return vec


def parse_weights():
    block = TEXT.split('Weights (PINNED', 1)[1]
    block = block.split('Lower bounds SUFFICE', 1)[0]
    w = {}
    for s_str, num, den in re.findall(
            r'w\( ?(\d+)\) *= *(\d+)/(\d+)', block):
        w[int(s_str)] = Fraction(int(num), int(den))
    return w


def parse_cmin_argmin():
    block = TEXT.split('so the eighteen min-groups', 1)[1]
    block = block.split('Weights (PINNED', 1)[0]
    out = {}
    for g_str, tail in re.findall(r'cmin_(\d+) *= *min\([^)]*\) *= *c_(\d+)',
                                  block):
        out[int(g_str)] = int(tail)
    return out


def parse_printed_margins():
    block = TEXT.split('exact positive margin\nrhs_m - c_m', 1)[1]
    block = block.split('-- all positive', 1)[0]
    out = {}
    for m_str, val in re.findall(r'm=(\d+): ~([0-9.e-]+)', block):
        out[int(m_str)] = float(val)
    return out


def parse_c4():
    m = re.search(r'c_4 = (\d+) */ *(\d+)', TEXT)
    return Fraction(int(m.group(1)), int(m.group(2)))


# ---------------------------------------------- independent derivations

def inth_root(n, k):
    if n == 0:
        return 0
    x = 1 << ((n.bit_length() + k - 1) // k + 1)
    while True:
        y = ((k - 1) * x + n // x ** (k - 1)) // k
        if y >= x:
            return x
        x = y


def big_root_floor(bound, order, seed_bits):
    """floor(bound^(1/order)) for huge root orders: float-seeded,
    exactness restored by integer comparisons both directions."""
    a = int(2.0 ** (seed_bits)) if isinstance(seed_bits, float) else seed_bits
    while (a + 1) ** order <= bound:
        a += 1
    while a ** order > bound:
        a -= 1
    return a


def lam_neg_t_enclosure(p, q, s, delta_num, delta_den, prec):
    """Two-sided enclosure [lo, hi] of lambda^{-t(s)}, lambda = 2^{p/q},
    t(s) = s - log2(3) (untruncated) or delta (truncated s = 1),
    width 2^-prec. Truncation rule re-decided here: truncate iff
    3^delta_den >= 2^{delta_den*s - delta_num}."""
    if 3 ** delta_den >= 2 ** (delta_den * s - delta_num):
        order = q * delta_den
        bound = 1 << (order * prec - p * delta_num)
        if order > 4096:
            import math
            seed = int(2.0 ** (prec - p * delta_num / order))
            n = big_root_floor(bound, order, seed)
        else:
            n = inth_root(bound, order)
    else:
        order = q
        bound = 3 ** p * (1 << (q * prec - p * s))
        n = inth_root(bound, order)
    return Fraction(n, 1 << prec), Fraction(n + 1, 1 << prec)


def upper_weight(p, q, s, delta_num, delta_den, prec=48):
    """Certified UPPER bound W >= lambda^{-t(s)}: enclosure hi, plus a
    direct integer certification that hi is an upper bound."""
    lo, hi = lam_neg_t_enclosure(p, q, s, delta_num, delta_den, prec)
    if 3 ** delta_den >= 2 ** (delta_den * s - delta_num):
        order = q * delta_den
        assert (hi.numerator ** order * 2 ** (p * delta_num)
                >= hi.denominator ** order), 'upper cert s=1'
    else:
        assert hi.numerator ** q * 2 ** (p * s) >= 3 ** p * hi.denominator ** q, \
            'upper cert'
    return hi


def lower_weight(p, q, s, delta_num, delta_den, prec=64):
    lo, hi = lam_neg_t_enclosure(p, q, s, delta_num, delta_den, prec)
    if 3 ** delta_den >= 2 ** (delta_den * s - delta_num):
        order = q * delta_den
        assert lo.numerator ** order * 2 ** (p * delta_num) <= lo.denominator ** order
    else:
        assert lo.numerator ** q * 2 ** (p * s) <= 3 ** p * lo.denominator ** q
    return lo


def margins(vector, tables, weights):
    fr27 = [g for g in range(1, 27) if g % 3]
    cmin = {g: min(vector[g], vector[g + 27], vector[g + 54]) for g in fr27}
    return {m: sum(cmin[g] * weights[s] for s, g in pairs) - vector[m]
            for m, (_, pairs) in tables.items()}


def main():
    print('== A. residue infrastructure ==')
    pow2 = [pow(2, s, 81) for s in range(1, 55)]
    printed_pow2 = [int(x) for x in re.findall(
        r'\d+', TEXT.split('mod 81 for s = 1..54 are', 1)[1].split('--', 1)[0])]
    check('powers of 2 mod 81 (s=1..54) match printed list',
          pow2 == printed_pow2)
    check('ord_81(2) = 54', pow2.index(1) == 53 and len(set(pow2)) == 54)
    pow4 = [pow(4, i, 81) for i in range(1, 28)]
    printed_pow4 = [int(x) for x in re.findall(
        r'\d+', TEXT.split('4^1, 4^2, ..., 4^27 mod 81 are', 1)[1]
        .split('--', 1)[0])]
    check('powers of 4 mod 81 (i=1..27) match printed list',
          pow4 == printed_pow4)
    check('ord_81(4) = 27, orbit = O81',
          pow4.index(1) == 26
          and sorted(pow4) == [r for r in range(1, 81) if r % 3 == 1])
    steriles = sorted(r for r in range(1, 81) if r % 3 == 1 and r % 9 == 1)
    check('nine sterile branch residues are 1,10,...,73 (== 1 mod 9)',
          steriles == [1, 10, 19, 28, 37, 46, 55, 64, 73])

    print('== B. term tables ==')
    tables = parse_tables()
    check('54 classes parsed from PROOF text', len(tables) == 54)
    ok_k0 = all(k0 == (2 if m % 3 == 1 else 1)
                for m, (k0, _) in tables.items())
    check('k0 assignment: 2 iff m == 1 (mod 3)', ok_k0)
    ok_rows = True
    for m, (k0, pairs) in tables.items():
        mine = []
        for i in range(27):
            s = k0 + 2 * i
            z = (pow(2, s, 81) * m) % 81
            assert z % 3 == 1
            r27 = (z - 1) // 3
            if r27 % 3 != 0:
                mine.append((s, r27))
        if mine != pairs:
            ok_rows = False
            print(f'    class {m}: derived {mine[:3]}... != printed')
    check('all 54 rows re-derived independently == printed', ok_rows)
    check('each row: 18 terms, each fertile r27 exactly once',
          all(sorted(g for _, g in pairs)
              == [g for g in range(1, 27) if g % 3]
              for _, pairs in tables.values()))
    check('smax = 54 attained fertile in class 4',
          max(s for _, pairs in tables.values() for s, _ in pairs) == 54
          and (54, 1) in tables[4][1])

    print('== C. pinned weights ==')
    P, Q, DN, DD = 41, 64, 1, 32
    w = parse_weights()
    check('54 pinned weights parsed', len(w) == 54 and set(w) == set(range(1, 55)))
    sound = all(
        (w[s].numerator ** (Q * DD) * 2 ** (P * DN) <= w[s].denominator ** (Q * DD))
        if s == 1 else
        (w[s].numerator ** Q * 2 ** (P * s) <= 3 ** P * w[s].denominator ** Q)
        for s in w)
    check('all pinned weights integer-sound (Q=64; s=1 at Q=2048)', sound)
    worst_rel = Fraction(0)
    for s in w:
        lo, hi = lam_neg_t_enclosure(P, Q, s, DN, DD, 80)
        rel = (hi - w[s]) / lo
        worst_rel = max(worst_rel, rel)
    check('pinned weights within 1e-9 relative of target (PROOF claim)',
          worst_rel <= Fraction(1, 10 ** 9), f'worst rel deficit ~{float(worst_rel):.2e}')

    print('== D. certificate with pinned data ==')
    vec = parse_class_vector()
    check('54 class values parsed', len(vec) == 54)
    check('min-normalization: c_79 = 1 is min, c_71 is max',
          min(vec.values()) == vec[79] == 1 and max(vec.values()) == vec[71])
    argmin = parse_cmin_argmin()
    fr27 = [g for g in range(1, 27) if g % 3]
    ok_argmin = all(min(vec[g], vec[g + 27], vec[g + 54]) == vec[argmin[g]]
                    for g in fr27)
    check('18 printed cmin argmins correct', len(argmin) == 18 and ok_argmin)
    marg = margins(vec, tables, w)
    check('all 54 margins with PINNED weights strictly positive',
          all(v > 0 for v in marg.values()),
          f'min {float(min(marg.values())):.3e} max {float(max(marg.values())):.3e}')
    printed = parse_printed_margins()
    ok_printed = all(abs(float(marg[m]) - pm) <= 0.01 * pm + 1e-9
                     for m, pm in printed.items())
    check('printed float margins match exact values (54 rows, ~1%)',
          len(printed) == 54 and ok_printed)
    check('margin extremes at m=79 (min) and m=71 (max)',
          min(marg, key=marg.get) == 79 and max(marg, key=marg.get) == 71)

    print('== E. c_4 ==')
    c4 = parse_c4()
    cmax = vec[71]
    check('c_4 matches statement value',
          c4 == Fraction(236623599, 222935164968095780060))
    check('(c_4 c_max)^64 2^2460 <= 3^41 (Step F arm)',
          (c4 * cmax) ** 64 * 2 ** 2460 <= 3 ** 41)
    check('c_4^64 2^246 <= 3^41 (Step B arm)',
          c4 ** 64 * 2 ** 246 <= 3 ** 41)
    bumped = c4 * (1 + Fraction(1, 10 ** 9))
    check('c_4 tight: 1e-9 bump breaks the Step F arm',
          (bumped * cmax) ** 64 * 2 ** 2460 > 3 ** 41)
    check('exponent identities: 1107/32 = 54*41/64, 615/16 = 60*41/64',
          Fraction(54 * 41, 64) == Fraction(1107, 32)
          and Fraction(60 * 41, 64) == Fraction(615, 16))

    print('== F. SUP-WEIGHT frontier (original leg) ==')
    shifts = sorted({s for _, pairs in tables.values() for s, _ in pairs})
    frontiers = ((21, 32, True, '42/64'),
                 (1029, 1600, False, '1029/1600'))
    if QUICK:  # the q = 1600 enclosures dominate runtime; full mode only
        frontiers = frontiers[:1]
    for p, q, want_all, label in frontiers:
        sup = {s: upper_weight(p, q, s, DN, DD, 48) for s in shifts}
        m_sup = margins(vec, tables, sup)
        failing = [m for m, v in m_sup.items() if v < 0]
        ok = (len(failing) == 54) if want_all else bool(failing)
        check(f'theta = {label}: frontier failure GENUINE at certified '
              f'UPPER weights', ok, f'{len(failing)}/54 classes fail')

    print('== G. two-sided feasibility echo at 41/64 ==')
    my_lo = {s: lower_weight(P, Q, s, DN, DD, 64) for s in shifts}
    m_lo = margins(vec, tables, my_lo)
    check('own 2^-64 lower weights: all 54 margins positive',
          all(v > 0 for v in m_lo.values()),
          f'min {float(min(m_lo.values())):.3e}')

    print()
    if FAILS:
        print(f'{len(FAILS)} FAILURES: {FAILS}')
        return 1
    print('ALL ATTACK CHECKS PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())
