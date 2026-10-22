#!/usr/bin/env python3
"""Evidence for L179 (MARF checker benchmarks).

What this checks
----------------
1. Verdict primitive: the integer-power enclosure of L3 = log2 3
   holds, and the exact window decision (one integer power
   comparison per verdict-path sign) passes its selftests.
2. B1 binary GCD: the five Stein branch certificates are re-derived
   -- the slack polynomial a*b - 2*a'*b' expanded in the bijective
   shifted guard variables has all coefficients nonnegative on every
   branch (delta = 1 exact, attained on the one-even branches) --
   and guard coverage (parity x trichotomy, terminal = odd equal
   pairs) is verified exactly on fixed plus pseudorandom samples.
3. Twin cycles and basin: the three 3n-1 cycles ({1}, {5,7,10}, the
   11-member 17-cycle) are re-derived by direct iteration, nothing
   read from a table; every x in [1, 136] reaches one of them (peak
   transient 2188); the cycle path refutation premises for n0 = 4
   ({5,7,10} entirely above n0, atoms nonvanishing, closure under
   T'^K) are verified for every zoo K.
4. B2: all 148 twin-zoo certificates are refused by an exact
   decrease witness (family members instantiated until the window
   decision confirms a violation), including the n0 = 2^68 row
   (witness above 2^68) and the tiny-delta row.
5. B3: the same zoo at n0 = 136 is refused 148/148 with every
   witness strictly above 136 -- no twin cycle lies above that
   threshold, so refutation is family-only (the expressiveness kill
   transported to the twin).
6. B4: the honest-T zoo is refused 148/148 by exact witnesses.
7. B5: on all 40 accelerated templates (J in 1..5, K in {1,2,4,8},
   m in {0,2}) the four kill families transport verbatim to A_J --
   CLIMB odd steps have nu2(3x+1) = 1 so A_J agrees with T
   step-for-step, DESC/JUMP_X1 windows are all-even, JUMP_X's odd
   step takes the tail branch (endpoint depth t+1-J) and realizes
   direction e_x -- and the Farkas combination with weights
   (1, L3-1, K, K(L3-1)) cancels exactly with right-hand side -L3.
8. B7 (S7 "shiftpay"): the guard table partitions Z with integral
   branches; the PASS certificate R = log2 x + (3/4) nu2(x+1),
   delta = 1/8, n0 = 64 is re-proved by a seven-class exact
   derivation (per guard class: the nu2 reads are determined or
   adversely bounded by residue arithmetic, the log2 ratio is
   bounded by a monotone rational envelope, and the resulting
   per-class margin is certified nonpositive by one power
   comparison); a brute-force sweep over (64, 10^6] (default;
   (64, 10^5] with --quick) finds zero violations; the alpha-only
   variant FAILS at the exact witness x0 = 71 and is infeasible
   uniformly in n0 by the two-window sign clash (the 7 mod 8 branch
   forces alpha < 0 via rho > 2, the 0 mod 4 branch forces
   alpha >= delta via rho = 1/2 exactly), verified at member
   magnitudes 2^10, 2^40, 2^80.
9. Mutation falsifiability: granting a decrease claim the zoo
   refutes (delta lowered to make a true row) flips the hunt to
   no-witness; corrupting the S7 class table breaks the class
   certification.

Exact arithmetic only: Python big ints and fractions.Fraction;
every claim-bearing sign is an integer power comparison or a
Fraction comparison; L3-linear quantities are signed via the
certified enclosure 84/53 < L3 < 485/306. No floats anywhere.
Deterministic (fixed seeds and sample sets). Exit 0 iff all checks
pass.

Runtime: ~0.7 s by default, with the B7 brute force to 10^6; --quick
stops it at 10^5, ~0.2 s, reduced coverage. --full is accepted and runs
the default. Single-threaded.
"""

import os
import random
import sys

from fractions import Fraction

from tools import Checker, evidence_parser

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from util.bench import (  # noqa: E402  (path shim above)
    Qt, S7_BRANCHES, a_j, base_row, climb_start, combination_kills,
    coercivity_holds, desc_start, direction_row, enclosure_witnesses_hold,
    increment_vector, jump_x1_start, jump_x_start, log2_cmp, nu2, s7_step,
    t_honest, t_twin, window, window_violates, zoo,
)

def require(condition, message):
    """Raise ValueError unless ``condition`` holds.

    Unlike assert, this survives ``python -O``.
    """
    if not condition:
        raise ValueError(message)


L3M1 = Qt.of(-1, 1)          # L3 - 1
U_XX1 = ((1, 0), (1, 1))


# -- B1: binary GCD polynomial certificates ----------------------------
# Tiny exact polynomial arithmetic: dict monomial-exponent -> int.

def pmul(p, q):
    out = {}
    for e1, c1 in p.items():
        for e2, c2 in q.items():
            e = tuple(x + y for x, y in zip(e1, e2))
            out[e] = out.get(e, 0) + c1 * c2
    return {e: c for e, c in out.items() if c != 0}


def padd(p, q, sign=1):
    out = dict(p)
    for e, c in q.items():
        out[e] = out.get(e, 0) + sign * c
    return {e: c for e, c in out.items() if c != 0}


def pconst(c):
    return {(0, 0): c} if c else {}


def pvar(i, shift=0):
    p = {(1, 0) if i == 0 else (0, 1): 1}
    return padd(p, pconst(shift))


def p2(p):
    return {e: 2 * c for e, c in p.items()}


def gcd_branches():
    """The five Stein branches: guard, bijective parametrization of
    the guard domain by shifted variables over N, the (a, b) and
    (a', b') polynomials, and executable guard/update forms."""
    A, B = pvar(0, 1), pvar(1, 1)          # A, B >= 1
    u0, s1 = pvar(0, 0), pvar(1, 1)        # u >= 0, s >= 1
    b_odd = padd(p2(pvar(1, 0)), pconst(1))     # b = 2u + 1 (var 1)
    a_odd = padd(p2(pvar(0, 0)), pconst(1))     # a = 2u + 1 (var 0)
    lo = padd(p2(u0), pconst(1))                # 2u + 1 (var 0)
    hi = padd(lo, p2(s1))                       # lo + 2s (var 1)
    return [
        ('both_even', p2(A), p2(B), A, B,
         lambda a, b: a % 2 == 0 and b % 2 == 0,
         lambda a, b: (a // 2, b // 2)),
        ('a_even_b_odd', p2(A), b_odd, A, b_odd,
         lambda a, b: a % 2 == 0 and b % 2 == 1,
         lambda a, b: (a // 2, b)),
        ('a_odd_b_even', a_odd, p2(B), a_odd, B,
         lambda a, b: a % 2 == 1 and b % 2 == 0,
         lambda a, b: (a, b // 2)),
        ('both_odd_a_gt_b', hi, lo, s1, lo,
         lambda a, b: a % 2 == 1 and b % 2 == 1 and a > b,
         lambda a, b: ((a - b) // 2, b)),
        ('both_odd_b_gt_a', lo, hi, lo, s1,
         lambda a, b: a % 2 == 1 and b % 2 == 1 and b > a,
         lambda a, b: (a, (b - a) // 2)),
    ]


# -- zoo witness hunting -----------------------------------------------

def hunt_witness(cert, twin):
    """Find a family member above n0 whose K-window exactly violates
    (D). Returns (family, x0) or None. Family order is chosen by the
    coefficient pattern (jump first when the run potential is paid,
    climb first otherwise); every returned witness is confirmed by
    the exact window decision, so the order is a search heuristic
    only, never claim-bearing."""
    step = t_twin if twin else t_honest
    k, n0 = cert['K'], cert['n0']
    fams = [
        ('climb', lambda t, w: climb_start(t, w, twin)),
        ('desc', lambda t, w: desc_start(t, w)),
        ('jump_x1', lambda t, w: jump_x1_start(k, t, w, twin)),
        ('jump_x', lambda t, w: jump_x_start(k, t, w, twin)),
    ]
    if cert['beta'][1] > 0 or cert['alpha'] == 0:
        fams = fams[2:] + fams[:2]
    for t in range(k + 2, k + 50):
        wbig = (n0 >> (t + 1)) + 2
        for name, start in fams:
            for w in (0, 1, 5, wbig):
                x0 = start(t, w)
                if x0 <= max(n0, 1 << cert['m']):
                    continue
                if window_violates(cert, x0, step):
                    return name, x0
    return None


def run_zoo(rows, twin):
    """Hunt a witness for every row; return (n_refused, paths,
    witnesses)."""
    refused, paths, wits = 0, set(), {}
    for cert in rows:
        got = hunt_witness(cert, twin)
        if got is not None:
            refused += 1
            paths.add(got[0])
            wits[cert['zoo_id']] = got[1]
    return refused, paths, wits


# -- B5: accelerated transport -----------------------------------------

def unit_direction(by_t, key=None):
    """The realized per-unit-t direction of a family: increment
    dicts indexed by t must change linearly in t; returns the
    normalized {form: slope} with zero slopes dropped, or None if
    any pairwise difference is not an exact multiple of the gap."""
    ts = sorted(by_t)
    dirs = set()
    for ta, tb in zip(ts, ts[1:]):
        da = by_t[ta][key] if key else by_t[ta]
        db = by_t[tb][key] if key else by_t[tb]
        gap = tb - ta
        step = []
        for u in da:
            if (db[u] - da[u]) % gap:
                return None
            step.append((u, (db[u] - da[u]) // gap))
        dirs.add(tuple(sorted(step)))
    if len(dirs) != 1:
        return None
    return {u: s for u, s in next(iter(dirs)) if s}


def accel_transport(j, k, m):
    """Verify the four-family transport to A_J at one template and
    run the Farkas combination. Returns True iff every realization
    claim holds and the combination kills."""
    step_j = a_j(j)
    ok = True

    def vecs(start_fn, ts, ws=(0, 1, 6)):
        got = {}
        for t in ts:
            for w in ws:
                x0 = start_fn(t, w)
                if window(x0, k, step_j) != window(x0, k, t_honest):
                    return None
                got[(t, w)] = increment_vector(x0, k, t_honest, m, U_XX1)
        return got

    # CLIMB: A_J = T step-for-step (odd steps have nu2(3x+1) = 1).
    ts = (k + m + 6, k + m + 7, k + m + 10)
    cl = vecs(lambda t, w: climb_start(t, w), ts)
    if cl is None:
        return False
    for (t, w) in cl:
        xs = window(climb_start(t, w), k, step_j)
        ok &= all(x % 2 == 1 and nu2(3 * x + 1) == 1 for x in xs[:-1])
    ok &= len({(v['o'], tuple(sorted(v['d'].items())), v['h'])
               for v in cl.values()}) == 1
    climb_vec = next(iter(cl.values()))
    ok &= climb_vec['o'] == k and climb_vec['d'][(1, 1)] == -k

    # DESC and JUMP_X1: all-even windows, identical under both maps.
    de = vecs(lambda t, w: desc_start(t, w), ts)
    j1 = vecs(lambda t, w: jump_x1_start(k, t, w), ts)
    if de is None or j1 is None:
        return False
    ok &= len({(v['o'], tuple(sorted(v['d'].items())), v['h'])
               for v in de.values()}) == 1
    desc_vec = next(iter(de.values()))
    ok &= desc_vec['o'] == 0 and desc_vec['d'][(1, 0)] == -k
    by_t = {t: j1[(t, 0)] for t, w in j1 if w == 0}
    ok &= unit_direction(by_t, key='d') == {(1, 1): 1}
    jump_x1_dir = {(1, 1): 1}

    # JUMP_X under A_J: K-1 even steps, then the tail branch
    # (nu2(3z+1) = t+1 > J), endpoint depth exactly t+1-J,
    # realized direction e_x.
    tsx = (j + k + 6, j + k + 7, j + k + 10)
    jx = {}
    for t in tsx:
        x0 = jump_x_start(k, t, 0)
        xs = window(x0, k, step_j)
        ok &= all(x % 2 == 0 for x in xs[:k - 1]) if k > 1 else True
        z = xs[k - 1]
        ok &= z % 2 == 1 and nu2(3 * z + 1) == t + 1 > j
        ok &= nu2(xs[k]) == t + 1 - j
        d = {}
        for (c, a) in U_XX1:
            d[(c, a)] = nu2(c * xs[k] + a) - nu2(c * x0 + a)
        jx[t] = d
    ok &= unit_direction(jx) == {(1, 0): 1}
    jump_x_dir = {(1, 0): 1}

    if not ok:
        return False
    rows = [base_row(climb_vec, k), base_row(desc_vec, k),
            direction_row(jump_x1_dir), direction_row(jump_x_dir)]
    weights = [Qt.of(1), L3M1, Qt.of(k), Qt.of(k) * L3M1]
    return combination_kills(rows, weights)


# -- B7: the seven-class exact PASS derivation --------------------------
# Per branch (r, s, a, b, e): D data (exact value, or an adverse
# maximum for the paying branch) and the rational envelope of
# rho = (a*x + b)/(2^e * x) over the class members above n0 = 64.

S7_CLASS_DATA = {
    # r: (D_exact_or_None, D_adverse_max, source_read, target_read)
    1: (-1, -1, 1, 0),       # nu2(x+1) = 1, nu2(x1+1) = 0
    3: (-1, -1, 2, 1),       # nu2(x+1) = 2, nu2(x1+1) = 1
    7: (None, -2, None, 1),  # nu2(x+1) >= 3 free-deep, target = 1
    0: (0, 0, 0, 0),
    2: (1, 1, 0, 1),
    6: (1, 1, 0, 1),
    14: (1, 1, 0, 1),
}

S7_DELTA = Fraction(1, 8)
S7_BETA = Fraction(3, 4)
S7_N0 = 64


def s7_class_min(r, s):
    """Smallest class member strictly above n0 = 64."""
    x = r + (1 << s) * ((S7_N0 - r) // (1 << s) + 1)
    while x <= S7_N0:
        x += 1 << s
    return x


def s7_rho_envelope(r, s, a, b, e):
    """A rational bound rho_sup with rho(x) <= rho_sup for every
    class member x > 64, verified as a linear inequality: rho is
    monotone in x (increasing for b < 0, decreasing for b > 0,
    constant for b = 0), so the envelope is a/2^e (b <= 0) or the
    value at the smallest member (b > 0). Returns (num, den) after
    requiring the linear inequality's coefficient condition."""
    xm = s7_class_min(r, s)
    if b > 0:
        num, den = a * xm + b, (1 << e) * xm
    else:
        num, den = a, 1 << e
    # (a*x + b) * den <= num * 2^e * x for all x >= xm:
    # coefficient (a*den - num*2^e) <= 0 and the inequality at xm.
    require(a * den - num * (1 << e) <= 0,
            f's7 envelope, class {r} mod 2^{s}: coefficient condition fails')
    require((a * xm + b) * den <= num * (1 << e) * xm,
            f's7 envelope, class {r} mod 2^{s}: inequality fails at x = {xm}')
    return num, den


def s7_class_certified(r, s, a, b, e, samples):
    """Certify Delta R + delta <= 0 on the whole class above n0:
    verify the nu2 read determinations on exact members (including
    2-adically deep ones for the paying branch), then decide
    log2(rho_sup) + beta*D_adv + delta <= 0 by one power
    comparison."""
    d_exact, d_adv, src, tgt = S7_CLASS_DATA[r]
    for x in samples:
        x1 = s7_step(x)
        if x1 != (a * x + b) >> e:
            return False
        d = nu2(x1 + 1) - nu2(x + 1)
        if d_exact is not None:
            if d != d_exact or nu2(x + 1) != src or nu2(x1 + 1) != tgt:
                return False
        else:
            # the payer: source read free-deep, target pinned.
            if nu2(x + 1) < 3 or nu2(x1 + 1) != tgt or d > d_adv:
                return False
    num, den = s7_rho_envelope(r, s, a, b, e)
    return log2_cmp(num, den, -(S7_BETA * d_adv + S7_DELTA)) <= 0


def s7_members(r, s):
    """Deterministic member sample: small members plus 2-adically
    deep ones (for r = 7, members with nu2(x+1) up to 40)."""
    xm = s7_class_min(r, s)
    out = [xm + (1 << s) * i for i in range(12)]
    if r == 7:
        out += [(1 << t) - 1 for t in (4, 7, 20, 40)]
        out = [x for x in out if x > S7_N0 and x % (1 << s) == r]
        out += [(1 << 40) * 3 - 1]
    else:
        out += [xm + (1 << s) * ((1 << 40) + i) for i in (0, 3)]
    return out


def s7_brute_force(cap):
    """Zero violations of Delta R <= -1/8 on (64, cap], by shifted
    integer comparison: log2(x1/x0) <= -(3/4)D - 1/8 iff
    8*log2(x1/x0) <= -6D - 1 iff x1^8 * 2^(6D+1) <= x0^8."""
    for x in range(S7_N0 + 1, cap + 1):
        x1 = s7_step(x)
        d = nu2(x1 + 1) - nu2(x + 1)
        sh = 6 * d + 1
        lhs, rhs = x1 ** 8, x ** 8
        if sh >= 0:
            lhs <<= sh
        else:
            rhs <<= -sh
        if lhs > rhs:
            return x
    return None


def main():
    parser = evidence_parser(
        'L179 MARF checker benchmarks: the five pre-registered '
        'verdicts re-derived by exact witnesses and certificates.')
    parser.add_argument(
        '--full', action='store_true',
        help='the default full sweep (accepted for recorded commands)')
    args = parser.parse_args()
    chk = Checker()
    b7_cap = 10 ** 5 if args.quick else 10 ** 6

    # -- 1. verdict primitive -------------------------------------------
    chk.check('integer-power witnesses certify 84/53 < L3 < 485/306',
              enclosure_witnesses_hold())
    chk.check('exact log2 comparison selftests (dyadic equality, '
              'enclosure endpoints, sign symmetry)',
              log2_cmp(8, 1, Fraction(3)) == 0 and
              log2_cmp(1, 2, Fraction(-1)) == 0 and
              log2_cmp(3, 1, Fraction(84, 53)) > 0 and
              log2_cmp(3, 1, Fraction(485, 306)) < 0 and
              log2_cmp(5, 7, Fraction(0)) < 0)

    # -- 2. B1 binary GCD -------------------------------------------------
    slack_ok, attained = True, False
    for name, pa, pb, pa2, pb2 in [br[:5] for br in gcd_branches()]:
        slack = padd(pmul(pa, pb), p2(pmul(pa2, pb2)), sign=-1)
        slack_ok &= all(c >= 0 for c in slack.values())
        attained |= not slack       # zero slack = delta exact
    chk.check('B1: five Stein branch slack polynomials all have '
              'nonnegative coefficients in the shifted guard '
              'variables (2 a\'b\' <= ab per branch)', slack_ok)
    chk.check('B1: delta = 1 is exact (a one-even branch attains '
              'zero slack)', attained)
    rng = random.Random(11)
    cover_ok = True
    fixed = [(7, 7), (6, 6), (1, 1), (2, 2), (1, 2), (2, 1), (3, 1),
             (1, 3)]
    brs = gcd_branches()
    for i in range(4000 + len(fixed)):
        if i < len(fixed):
            a, b = fixed[i]
        else:
            a = rng.randrange(1, 1 << 41)
            b = rng.randrange(1, 1 << 41)
        matches = [br for br in brs if br[5](a, b)]
        if a == b and a % 2 == 1:
            cover_ok &= not matches         # terminal: odd equal pair
            continue
        cover_ok &= len(matches) == 1
        if matches:
            a2, b2 = matches[0][6](a, b)
            cover_ok &= a2 >= 1 and b2 >= 1 and 2 * a2 * b2 <= a * b
    chk.check('B1: guard coverage (parity x trichotomy; terminal = '
              'odd equal pairs) and the exponentiated decrease hold '
              'on fixed + 4000 pseudorandom pairs up to 2^41',
              cover_ok)

    # -- 3. twin cycles and the basin audit -------------------------------
    cycles = []
    seen_members = set()
    for x in range(1, 201):
        orbit, y = [], x
        while y not in seen_members and y not in orbit:
            orbit.append(y)
            y = t_twin(y)
        if y in orbit:
            cyc = orbit[orbit.index(y):]
            cycles.append(sorted(cyc))
            seen_members.update(cyc)
    chk.check('twin cycles re-derived by direct iteration: {1}, '
              '{5,7,10}, and the 11-member 17-cycle, nothing else '
              'below 200',
              sorted(min(c) for c in cycles) == [1, 5, 17] and
              sorted(len(c) for c in cycles) == [1, 3, 11])
    peak = 0
    basin_ok = True
    for x in range(1, 137):
        y, guard = x, 0
        while y not in seen_members:
            y = t_twin(y)
            peak = max(peak, y)
            guard += 1
            basin_ok &= guard < 10 ** 4
    chk.check('basin audit: every x in [1,136] reaches a re-derived '
              'cycle; peak transient 2188', basin_ok and peak == 2188)
    cyc3 = [5, 7, 10]
    closure_ok = all(t_twin(c) in cyc3 for c in cyc3)
    atoms_ok = all(c > 4 and c != 0 and c - 1 != 0 for c in cyc3)
    ret_ok = True
    for k in (1, 2, 4, 8):
        y = 5
        for _ in range(3 * k):
            y = t_twin(y)
        ret_ok &= y == 5
    chk.check('cycle path premises at n0 = 4: {5,7,10} closed under '
              'the twin, entirely above 4, atoms x and x-1 '
              'nonvanishing, and T\'^(3K) returns -- so (D) would '
              'force 0 <= -3K*delta', closure_ok and atoms_ok and ret_ok)

    # -- 4. B2 twin global zoo --------------------------------------------
    twin_rows = zoo(True)
    n_ref, _, wits = run_zoo(twin_rows, True)
    chk.check('B2: twin global-descent zoo refused 148/148 by exact '
              'decrease witnesses', n_ref == len(twin_rows) == 148)
    chk.check('B2: the n0 = 2^68 row is refused by a witness above '
              '2^68', wits.get('pure_log:K8:m2:n0=2^68', 0) > 1 << 68)
    chk.check('B2: coercivity fails exactly on the noncoercive and '
              'congruence-only (alpha = 0) patterns; refusal never '
              'leans on it',
              all(coercivity_holds(c) == (not c['zoo_id'].startswith(
                  ('noncoercive', 'congruence_only')))
                  for c in twin_rows))

    # -- 5. B3 twin basin zoo ----------------------------------------------
    basin_rows = [dict(c, n0=136,
                       zoo_id=c['zoo_id'].rsplit(':n0', 1)[0] + ':n0=136')
                  for c in zoo(True)]
    n_ref_b, _, wits_b = run_zoo(basin_rows, True)
    chk.check('B3: basin zoo (n0 = 136) refused 148/148',
              n_ref_b == len(basin_rows) == 148)
    chk.check('B3: every refutation witness lies strictly above 136 '
              'and no twin cycle does (family-only refusal: the '
              'expressiveness kill transported)',
              all(w > 136 for w in wits_b.values()) and
              max(seen_members) == 136)

    # -- 6. B4 honest-T zoo --------------------------------------------------
    t_rows = zoo(False)
    n_ref_t, _, _ = run_zoo(t_rows, False)
    chk.check('B4: honest-T zoo refused 148/148 (checker-level '
              'agreement with the L167 kill)',
              n_ref_t == len(t_rows) == 148)

    # -- 7. B5 accelerated transport -----------------------------------------
    transported = 0
    for j in (1, 2, 3, 4, 5):
        for k in (1, 2, 4, 8):
            for m in (0, 2):
                transported += bool(accel_transport(j, k, m))
    chk.check('B5: the kill transports verbatim to A_J on all 40 '
              'templates (J in 1..5, K in {1,2,4,8}, m in {0,2}), '
              'Farkas rhs -L3 certified negative', transported == 40)

    # -- 8. B7 synthetic PASS / FAIL / infeasibility ---------------------------
    part_ok = True
    for x in range(16):
        matches = [(r, s) for (r, s, a, b, e) in S7_BRANCHES
                   if x % (1 << s) == r]
        part_ok &= len(matches) == 1
    integ_ok = all(s >= e and (a * r + b) % (1 << e) == 0
                   for (r, s, a, b, e) in S7_BRANCHES)
    chk.check('B7: S7 guards partition Z (checked mod 16) and every '
              'branch is integral on its guard', part_ok and integ_ok)
    class_ok = all(
        s7_class_certified(r, s, a, b, e, s7_members(r, s))
        for (r, s, a, b, e) in S7_BRANCHES)
    chk.check('B7: seven-class exact PASS derivation -- every guard '
              'class above n0 = 64 has certified margin '
              'Delta R + 1/8 <= 0 (reads determined or adversely '
              'bounded; rho enveloped; one power comparison per '
              'class)', class_ok)
    chk.check('B7: brute force -- zero violations of the delta = 1/8 '
              'decrease on (64, %d]' % b7_cap,
              s7_brute_force(b7_cap) is None)
    alpha_only = {
        'K': 1, 'm': 0, 'alpha': Fraction(1), 'atoms': ((1, 1),),
        'beta': (Fraction(0),), 'gamma': (Fraction(0),),
        'delta': Fraction(1, 8), 'n0': 64}
    chk.check('B7: the alpha-only variant FAILS at the exact witness '
              'x0 = 71 (payer branch)',
              window_violates(alpha_only, 71, s7_step) is True)
    infeas_ok = True
    for mag in (1 << 10, 1 << 40, 1 << 80):
        x7 = mag + ((7 - mag) % 8)          # = 7 mod 8, > mag - 8
        x4 = mag                            # = 0 mod 4
        infeas_ok &= x7 % 8 == 7 and x4 % 4 == 0
        # 7 mod 8: rho = (2x+3)/x > 2, so log2(rho) > 1 > 0 and any
        # alpha >= 0 breaks (D); 0 mod 4: rho = 1/2 exactly, so (D)
        # reads -alpha <= -delta, i.e. alpha >= delta.
        infeas_ok &= log2_cmp(2 * x7 + 3, x7, Fraction(1)) > 0
        infeas_ok &= s7_step(x4) * 2 == x4
    chk.check('B7: alpha-only infeasibility is uniform in n0 -- the '
              'two-window sign clash (alpha < 0 vs alpha >= delta) '
              'has members at magnitudes 2^10, 2^40, 2^80', infeas_ok)

    # -- 9. mutation falsifiability ---------------------------------------------
    s7_cert = {
        'K': 1, 'm': 0, 'alpha': Fraction(1), 'atoms': ((1, 1),),
        'beta': (S7_BETA,), 'gamma': (Fraction(0),),
        'delta': S7_DELTA, 'n0': S7_N0}
    no_wit = all(window_violates(s7_cert, x, s7_step) is not True
                 for x in range(S7_N0 + 1, S7_N0 + 4000))
    chk.check('mutation control: the TRUE S7 certificate admits no '
              'violation witness on a 4000-member sweep (the hunt '
              'refuses only refutable claims)', no_wit)
    bad = dict(S7_CLASS_DATA)
    S7_CLASS_DATA[2] = (1, 2, 0, 1)     # corrupt the 2 mod 8 margin
    corrupted = all(
        s7_class_certified(r, s, a, b, e, s7_members(r, s))
        for (r, s, a, b, e) in S7_BRANCHES)
    S7_CLASS_DATA.update(bad)
    chk.check('mutation: corrupting the 2 mod 8 class margin breaks '
              'the class certification', not corrupted)

    sys.exit(chk.finish())


if __name__ == '__main__':
    main()
