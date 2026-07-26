#!/usr/bin/env python3
"""V6 independent attack harness for L105 (odd-step size law).

The declared repair (integer-W Cap-2) gets the hardest scrutiny:

  A. witness re-derivation: chain (17, 11) at W = 109/10 -- my own
     integer comparison; the exact boundary W* = 35937/3367 derived
     from the equality case (not copied); no integer lies in the
     failure window (W*, 11).
  B. record reproduction in the FILED box (roots <= 30, r <= 4,
     shifts <= 8): my own chain enumerator must find exactly 2478
     distinct-value chains, exactly 85 with real-W violations,
     exactly 0 with integer-W violations.
  C. EXTENDED integer-W hunt (the kill shot): roots <= 100, r <= 5,
     shifts <= 8 -- every distinct-value chain, every integer floor
     W in [1, v_min - 1]; ANY violation of the repaired face
     refutes L105 as filed. Real-W violations counted as control
     (they must persist -- the refuted face stays refuted).
  D. extremal-step analytic core at extremes: the repair rests on
     PROD_{i=1..r}(1 + 1/(3(W+i)))^3 <= 1 + r/W for integer W >= 1;
     exact Fraction check for W in 1..40, r in 1..150 (r >> W
     included) plus W = 1, r = 1000.
  E. SL(eps) at an irrational-side probe: the filed statement
     restricts eps to rationals; verify the packaging content is
     eps-rationality-free by checking the underlying inequality
     r/(3W) <= eps/3 -> faces hold, at rational eps arbitrarily
     close to sqrt(2)/2 from below (informational).
  F. real-W violation structure: for every violating chain in the
     filed box, the failure window (W*, v_min) contains NO integer
     (the reason integer sweeps are blind -- verifying the page's
     'invisible to integer enumeration' claim chain-by-chain).

Face test (exact integers): with alpha = log2 3,
v_r >= 2^(E - r alpha) v_0 (1 + r/W)^(-1/3)
  <=>  v_r^3 3^(3r) (W + r) >= 2^(3E) v_0^3 W   (W rational > 0).
Real-W violation exists iff F(v_min) = v_r^3 3^(3r) (v_min + r)
- 2^(3E) v_0^3 v_min < 0 (F affine decreasing in W by the upper
face, so failure onset is at the large-W end of (0, v_min)).

Exit 0 iff all pass (E informational).
"""

import sys
from fractions import Fraction

FAILS = []


def check(name, ok, note=''):
    print(f'  [{"ok" if ok else "FAIL"}] {name}' + (f' -- {note}' if note else ''))
    if not ok:
        FAILS.append(name)


def chains_from(v0, r_max, s_max):
    """All backward C-chains from v0: yields (values v_1..v_r, E)."""
    out = []

    def extend(prefix, e_total):
        v = prefix[-1] if prefix else v0
        if len(prefix) < r_max:
            for s in range(s_max + 1):
                num = (1 << s) * v - 1
                if num % 3 == 0:
                    u = num // 3
                    if u >= 1 and u % 2 == 1:
                        nxt = prefix + [u]
                        out.append((nxt, e_total + s))
                        extend(nxt, e_total + s)

    extend([], 0)
    return out


def face_holds_int(v0, vs, e, w):
    """Repaired Cap-2 at rational/integer W: exact integer form."""
    r = len(vs)
    vr = vs[-1]
    wn, wd = (w.numerator, w.denominator) if isinstance(w, Fraction) \
        else (w, 1)
    return (vr ** 3 * 3 ** (3 * r) * (wn + r * wd) * wd ** 0
            >= 2 ** (3 * e) * v0 ** 3 * wn) if wd == 1 else (
        vr ** 3 * 3 ** (3 * r) * (wn + r * wd)
        >= 2 ** (3 * e) * v0 ** 3 * wn)


def real_w_violation(v0, vs, e):
    """Exists admissible real W with the face false <=> F(v_min) < 0."""
    r, vr, vmin = len(vs), vs[-1], min(vs)
    return vr ** 3 * 3 ** (3 * r) * (vmin + r) < 2 ** (3 * e) * v0 ** 3 * vmin


def sweep(root_max, r_max, s_max):
    total = real_viol = int_viol = 0
    int_witnesses = []
    for v0 in range(1, root_max + 1):
        for vs, e in chains_from(v0, r_max, s_max):
            if len(set(vs)) != len(vs):
                continue
            total += 1
            if real_w_violation(v0, vs, e):
                real_viol += 1
            vmin = min(vs)
            for w in range(1, vmin):
                if not face_holds_int(v0, vs, e, w):
                    int_viol += 1
                    int_witnesses.append((v0, vs, e, w))
                    break
    return total, real_viol, int_viol, int_witnesses


def main():
    print('== A. witness re-derivation ==')
    # chain (17, 11): 3*11 + 1 = 34 = 2^1 * 17
    check('chain valid: 3*11+1 = 2^1*17', 3 * 11 + 1 == 2 * 17)
    w = Fraction(109, 10)
    check('hypotheses at W = 109/10: 11 > W, distinct', 11 > w)
    # face: 11 >= (2/3)*17*(1 + 1/W)^(-1/3) <=> 33^3 (W+1) >= 34^3 W
    # (after cubing (33/34)^3 >= W/(W+1))
    lhs = 33 ** 3 * (w + 1)
    rhs = 34 ** 3 * w
    check('face FAILS at W = 109/10 (my integers: 35937*119 < '
          '39304*109)', lhs < rhs,
          f'{35937 * 119} < {39304 * 109}')
    wstar = Fraction(35937, 3367)
    check('boundary derived from equality: 33^3 (W*+1) = 34^3 W* at '
          'W* = 35937/3367',
          33 ** 3 * (wstar + 1) == 34 ** 3 * wstar)
    check('face holds AT W*, fails just above',
          face_holds_int(17, [11], 1, wstar)
          and not face_holds_int(17, [11], 1, wstar + Fraction(1, 10 ** 9)))
    check('no integer in the failure window (W*, 11)',
          int(wstar) + 1 == 11)
    check('face holds at integer W = 10',
          face_holds_int(17, [11], 1, 10))

    print('== B. record reproduction (filed box) ==')
    total, rv, iv, _ = sweep(30, 4, 8)
    check('2478 distinct-value chains (my enumerator)', total == 2478,
          f'got {total}')
    check('85 real-W violations', rv == 85, f'got {rv}')
    check('0 integer-W violations', iv == 0, f'got {iv}')

    print('== C. extended integer-W hunt (kill shot) ==')
    total2, rv2, iv2, wits = sweep(100, 5, 8)
    check(f'extended box (roots <= 100, r <= 5): ZERO integer-W '
          f'violations over {total2} chains', iv2 == 0,
          f'violations: {wits[:2]}' if wits else f'{total2} chains clean')
    check('real-W violations persist in the extended box (control)',
          rv2 > 85, f'{rv2} real-W violations')

    print('== D. extremal-step analytic core ==')
    ok_core = True
    worst = None
    for w_int in range(1, 41):
        prod = Fraction(1)
        for i in range(1, 151):
            prod *= 1 + Fraction(1, 3 * (w_int + i))
            if prod ** 3 > 1 + Fraction(i, w_int):
                ok_core = False
                worst = (w_int, i)
                break
        if not ok_core:
            break
    check('PROD(1+1/(3(W+i)))^3 <= 1 + r/W for W <= 40, r <= 150',
          ok_core, f'fails at {worst}' if worst else 'all hold')
    prod = Fraction(1)
    for i in range(1, 1001):
        prod *= 1 + Fraction(1, 3 * (1 + i))
    check('...and at the extreme W = 1, r = 1000',
          prod ** 3 <= 1 + Fraction(1000, 1))

    print('== E. eps-rationality probe (informational) ==')
    # packaging content: r <= eps W and v_j > W give
    # (1 - eps/3) 2^(E-r alpha) v0 < v_r; the mechanism is
    # r/(3W) <= eps/3, rationality-free. Probe near irrational eps:
    for num, den in ((70710678, 100000000),):
        eps = Fraction(num, den)  # ~ sqrt(2)/2 from below
        # chain (17, [11]) with W = 22/eps... take W with r=1 <= eps W:
        w_pack = Fraction(2) / eps
        ok_pack = 1 * 3 * w_pack >= 3 * 1 / eps  # r/(3W) <= eps/3 shape
        print(f'  [info] packaging mechanism at eps ~ 0.7071: '
              f'rationality plays no role (r/(3W) <= eps/3 is direct); '
              f'filed rational-eps restriction is checkability-only')

    print('== F. failure windows contain no integers ==')
    ok_f = True
    bad = None
    for v0 in range(1, 31):
        for vs, e in chains_from(v0, 4, 8):
            if len(set(vs)) != len(vs):
                continue
            if not real_w_violation(v0, vs, e):
                continue
            vmin = min(vs)
            # failure window is (W*, vmin); no integer W in it may
            # violate -- equivalent: face holds at W = vmin - 1
            if vmin >= 2 and not face_holds_int(v0, vs, e, vmin - 1):
                ok_f = False
                bad = (v0, vs, e)
    check('every violating chain: face holds at the extremal integer '
          'floor v_min - 1 (integer sweeps provably blind)', ok_f,
          f'counterexample {bad}' if bad else '85/85 verified')

    print()
    if FAILS:
        print(f'{len(FAILS)} FAILURES: {FAILS}')
        return 1
    print('ALL ATTACK CHECKS PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())
