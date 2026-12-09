#!/usr/bin/env python3
"""Evidence for L217 (the Ostrowski battery negative).

What this checks
----------------
Re-executes the frozen battery (protocol.md) from first
principles and reproduces VERDICT NEGATIVE, plus the geography
headline facts. The target lists (the pre-registered extraction
output of the upstream straggler census) are held under assets/ and
read as committed; everything else -- the continued fraction
of alpha = log2(3), the offsets, every Ostrowski digit, the first
entrances, the control manifest, and every criterion -- is recomputed
here from scratch on certified enclosures.

Quick mode (--quick):
1.  Asset load: the three committed target lists are parsed.
2.  CF of alpha certified by interval floor-agreement (>= 100 terms,
    fail-loud), the charter denominators 1, 2, 5, 12, 41, 53, 306,
    665, 15601 a prefix of the convergent denominators, convergents
    unimodular, and the convergents with q < 2^20 (covering every
    charter denominator) cross-pinned by the direct power route
    (tools sign_log2_form side alternation); the power comparison is
    exponential in the term index, so deeper terms rest on the
    certified enclosure ladder alone.
3.  Target manifest: 49 base tuples (24 S-A + 13 S-B + 12 S-C),
    98 signed tables; k1 range 3..13; no target on-lattice.
4.  The target battery as frozen: C1 (periodicity), C2 (zero-run),
    C3 (alternating-maximal) -- 0 fires on all 98 tables; C4 -- 0
    aligned pairs; C6 -- 0 groups, and no >= 6-base near group.
5.  Twin table: all 49 pairs resolve; first-diff/k1 in [1, 17/8],
    both ends realized (the frozen record reports the exact maximum
    17/8 = 2.125 truncated as 2.12).
6.  Sign covariance: every eps = +1 target's first entrance is an
    ODD-k* record, every eps = -1 target's an EVEN-k* record.
7.  Geography spots: n*(103, 2, +) = 306 = q_7; n*(70313, 1, +) =
    79335 = q_11; n*(5, 3, +) = 29 = q_3 + 2 q_4; composite
    n*(5, 3, 2, +) = 17 = q_3 + q_4; and a direct-enumeration
    confirmation that no n < 29 enters the (5, 3, +) gap.
8.  Anchor-shadow depths: b*(103, 2, +) = 53/54/55 at anchors
    j0 = 0/-1/-2 (the S-A minimum); the composite (11, 1, 2)
    reaches b* = 3; both members of the deep colliding state
    (562537 and 1125001 at m = 2) share n* = q_13 = 190537 and
    b*(j0 = -2) = 190535.
9.  The on-lattice discovery: the control offset delta2_-(7, 1, 2)
    reduces to log2(9/8), its digits terminate on the exact integer
    path, and log2(9/8) = 2 alpha - 3 = beta_2 exactly; the row is
    excluded under strict admissibility.

Full mode (default) adds the control ensemble:
10. Control manifest re-derived from the frozen rule: 202 base
    tuples, 404 tables, deficits exactly {the 13 u = 5 bases at 2,
    (11, 1, 2) at 1}; exactly one on-lattice control -> 403
    admissible.
11. C1/C2/C3 -- 0 fires on all admissible controls; C4 -- 0 pairs.
12. C5 exact pooled counts: targets 2076/4018 zeros, controls
    8478/16523; z^2 < 1 exactly (z = 0.406) -- far below the
    |z| > 4 bar.
13. C6 on controls: exactly 8 groups fire (a calibration datum on
    the neighbor-clustered control ensemble -- no null model), the
    largest with 20 bases on key (t* = 0, 1, 0, 0).

Exact arithmetic only: every digit and every comparison is decided
by an exact integer path or a certified adaptive-precision rational
enclosure with a fail-loud cap (no floats anywhere). Deterministic.
Built on the shared ``tools`` harness and exact-log routines.
Exit 0 iff all checks pass.

Runtime: ~1 s with --quick; ~5 s full (default).
"""

from __future__ import annotations

import csv
import math
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any

from tools import Checker, evidence_parser, log2_enclosure, sign_log2_form

HERE = Path(__file__).parent
ASSETS = HERE / 'assets'
CHARTER_DENOMS = [1, 2, 5, 12, 41, 53, 306, 665, 15601]
WIN = 80  # window W(d) = [k1, k1 + 80]
NTERMS = 100  # certified CF terms required
PREC_LADDER = (512, 1024, 2048, 4096, 8192)


# ---------------------------------------------------------------- #
# The sign kernel: exact linear forms P + Q alpha + sum c*log2(A/B) #
# with integer coefficients; sign by exact integer path or          #
# certified enclosure (fail-loud precision cap).                    #
# ---------------------------------------------------------------- #

_L2_CACHE = {}


def _log2_int(n: Any, prec: Any) -> Any:
    key = (n, prec)
    if key not in _L2_CACHE:
        _L2_CACHE[key] = log2_enclosure(n, prec)
    return _L2_CACHE[key]


class LF:
    """P + Q*alpha + sum coef * log2(A/B); P, Q, coef integers."""

    __slots__ = ('P', 'Q', 'lr')

    def __init__(self, P: Any = 0, Q: Any = 0, lr: Any = ()) -> None:
        """Initialize the instance."""
        self.P, self.Q = P, Q
        self.lr = dict(lr)  # {(A, B): coef}

    def add(self, other: Any, scale: Any = 1) -> Any:
        """Compute add."""
        lr = dict(self.lr)
        for k, c in other.lr.items():
            lr[k] = lr.get(k, 0) + scale * c
        return LF(
            self.P + scale * other.P,
            self.Q + scale * other.Q,
            {k: c for k, c in lr.items() if c},
        )

    def is_zero_exact(self) -> Any:
        """Exact: 2^P * 3^Q * prod (A/B)^coef == 1? Decided by factoring the (small) rational part into 2^x2 * 3^x3 * rest: zero iff rest = 1, x2 = -P, x3 = -Q -- never exponentiating by the (astronomical) alpha coefficient."""
        num = den = 1
        for (A, B), c in self.lr.items():
            if c > 0:
                num *= A**c
                den *= B**c
            else:
                num *= B ** (-c)
                den *= A ** (-c)
        x2 = x3 = 0
        while num % 2 == 0:
            num //= 2
            x2 += 1
        while den % 2 == 0:
            den //= 2
            x2 -= 1
        while num % 3 == 0:
            num //= 3
            x3 += 1
        while den % 3 == 0:
            den //= 3
            x3 -= 1
        return num == den and x2 == -self.P and x3 == -self.Q

    def interval(self, prec: Any) -> Any:
        """Compute interval."""
        alo, ahi = _log2_int(3, prec)
        lo = hi = Fraction(self.P)
        if self.Q >= 0:
            lo, hi = lo + self.Q * alo, hi + self.Q * ahi
        else:
            lo, hi = lo + self.Q * ahi, hi + self.Q * alo
        for (A, B), c in self.lr.items():
            la_lo, la_hi = _log2_int(A, prec)
            lb_lo, lb_hi = _log2_int(B, prec)
            t_lo, t_hi = la_lo - lb_hi, la_hi - lb_lo
            if c >= 0:
                lo, hi = lo + c * t_lo, hi + c * t_hi
            else:
                lo, hi = lo + c * t_hi, hi + c * t_lo
        return lo, hi

    def sign(self) -> Any:
        """Exact sign: 0 only via the exact integer path."""
        if not self.lr and self.Q == 0:
            return (self.P > 0) - (self.P < 0)
        if self.is_zero_exact():
            return 0
        for prec in PREC_LADDER:
            lo, hi = self.interval(prec)
            if lo > 0:
                return 1
            if hi < 0:
                return -1
        raise AssertionError(f'sign unresolved at max precision: {self}')

    def mid(self, prec: Any = 512) -> Any:
        """Compute mid."""
        lo, hi = self.interval(prec)
        return (lo + hi) / 2


# ---------------------------------------------------------------- #
# Continued fraction of alpha (certified) and the beta ladder.      #
# ---------------------------------------------------------------- #


def certified_cf(nterms: Any, prec: Any = 4000) -> Any:
    """Partial quotients of alpha by interval floor-agreement on a certified enclosure; fail-loud below nterms."""
    lo, hi = log2_enclosure(3, prec)
    quotients = []
    while len(quotients) < nterms:
        flo = lo.numerator // lo.denominator
        fhi = hi.numerator // hi.denominator
        if flo != fhi:
            break
        quotients.append(flo)
        lo, hi = lo - flo, hi - flo
        if lo <= 0:
            break
        lo, hi = 1 / hi, 1 / lo
    if len(quotients) < nterms:
        raise AssertionError(f'only {len(quotients)} certified CF terms; need {nterms}')
    return quotients


class CFData:
    """Define CFData."""

    def __init__(self, a: Any) -> None:
        """Initialize the instance."""
        self.a = a  # a[k] = a_k, a[0] = 1
        p, q = [1, a[0]], [0, 1]  # p_-1, p_0; q_-1, q_0
        for k in range(1, len(a)):
            p.append(a[k] * p[-1] + p[-2])
            q.append(a[k] * q[-1] + q[-2])
        self.p = p[1:]  # p[k] = p_k
        self.q = q[1:]

    def beta(self, k: Any) -> Any:
        """beta_k = |q_k alpha - p_k| = (-1)^k (q_k alpha - p_k)."""
        s = 1 if k % 2 == 0 else -1
        return LF(P=-s * self.p[k], Q=s * self.q[k])


# ---------------------------------------------------------------- #
# Offsets, digit tables, first entrances.                           #
# ---------------------------------------------------------------- #


def abs_offset(u: Any, m: Any, mp: Any, eps: Any) -> Any:
    """|delta| as a positive LF: B = u 2^(m+mp'), c = 2^mp + 3 for composites (mp > 0), c = 1 for simple (mp = 0)."""
    if mp:
        B, c = u << (m + mp), (1 << mp) + 3
    else:
        B, c = u << m, 1
    if eps == 1:
        return LF(lr={(B, B - c): 1})
    return LF(lr={(B + c, B): 1})


def k1_of(d: Any, cf: Any) -> Any:
    """Compute k1 of."""
    for k in range(1, len(cf.a) - 2):
        if d.add(cf.beta(k), -1).sign() >= 0:  # beta_k <= d
            return k
    raise AssertionError('k1_of: exhausted the CF ladder')


def digit_table(u: Any, m: Any, mp: Any, eps: Any, cf: Any) -> Any:
    """One battery row: certified greedy digits over W(d), first entrance (n*, k*, t*), on-lattice flag."""
    d = abs_offset(u, m, mp, eps)
    k1 = k1_of(d, cf)
    kmax = k1 + WIN
    if not (kmax + 3 <= len(cf.a)):
        raise AssertionError((u, m, mp, kmax))
    digits = []
    r = d
    onlattice = False
    for k in range(1, kmax + 1):
        if r.is_zero_exact():
            onlattice = True
            digits.extend([0] * (kmax - len(digits)))
            break
        beta = cf.beta(k)
        c_cap = cf.a[k + 1]
        c = int(r.mid() / beta.mid())
        c = max(0, min(c, c_cap))
        while c < c_cap and r.add(beta, -(c + 1)).sign() >= 0:
            c += 1
        while c > 0 and r.add(beta, -c).sign() < 0:
            c -= 1
        if not (0 <= c <= c_cap):
            raise AssertionError((u, m, mp, eps, k, c))
        digits.append(c)
        r = r.add(beta, -c)
    if onlattice:
        A, B = next(iter(d.lr))
        g = math.gcd(A, B)
        n = (A // g) * (B // g)
        while n % 2 == 0:
            n //= 2
        while n % 3 == 0:
            n //= 3
        if not (n == 1):
            raise AssertionError('exact-zero row is NOT on-lattice -- investigate')
    sign = -eps
    n_star, k_star, t_star = first_entrance(d, sign, cf)
    return {
        'base': (u, m, mp),
        'eps': eps,
        'd': d,
        'k1': k1,
        'digits': digits,
        'onlattice': onlattice,
        'admissible': not onlattice,
        'n_star': n_star,
        'k_star': k_star,
        't_star': t_star,
    }


def first_entrance(d: Any, delta_sign: Any, cf: Any) -> Any:
    """Minimal n >= 1 with frac(n alpha) inside the gap of width d on the side named by delta_sign (+1: (0, d); -1: (1 - d, 1)).

    Minimality forces n onto the one-sided record family n = q_k + t q_{k+1} (k even for the positive side, odd for the negative); records are walked in n-order and the first with |eta| = beta_k - t beta_{k+1} < d is the entrance.
    """
    k = 0 if delta_sign > 0 else 1
    while k + 2 < len(cf.a):
        for t in range(cf.a[k + 2]):
            val = cf.beta(k).add(cf.beta(k + 1), -t)
            if val.add(d, -1).sign() < 0:  # val < d
                return cf.q[k] + t * cf.q[k + 1], k, t
        k += 2
    raise AssertionError('first_entrance: exhausted the CF ladder')


def b_star(table: Any, j0: Any, cf: Any) -> Any:
    """Anchor-separation depth: min |n + j0| over the first-entrance candidates of both directions (n > 0 from delta's side, n < 0 from the mirror side)."""
    sign = -table['eps']
    n_pos = table['n_star']
    n_neg, _, _ = first_entrance(table['d'], -sign, cf)
    best = None
    for n in (n_pos, -n_neg):
        j = n + j0
        if not (j != 0):
            raise AssertionError('b_star anchor collision -- extend the walk')
        if best is None or abs(j) < best:
            best = abs(j)
    return best


# ---------------------------------------------------------------- #
# Manifest: targets from the pinned extraction, controls from the   #
# frozen rule.                                                      #
# ---------------------------------------------------------------- #


def load_targets() -> Any:
    """Compute load targets."""
    out = []
    with open(ASSETS / 'sa_targets.csv') as f:
        for r in csv.DictReader(f):
            for u in (int(r['u1']), int(r['u2'])):
                out.append(('SA', u, int(r['m']), 0))
    with open(ASSETS / 'sb_targets.csv') as f:
        for r in csv.DictReader(f):
            for u in (int(r['u1']), int(r['u2'])):
                out.append(('SB', u, int(r['m']), int(r['mp'])))
    with open(ASSETS / 'sc_targets.csv') as f:
        for r in csv.DictReader(f):
            out.append(('SC', int(r['u']), int(r['m']), 0))
    seen, res = set(), []
    for cls, u, m, mp in out:
        if (u, m, mp) not in seen:
            seen.add((u, m, mp))
            res.append((cls, u, m, mp))
    return res


def neighbor_units(u: Any, forbidden: Any) -> Any:
    """Compute neighbor units."""
    ups, downs = [], []
    v = u + 2
    while len(ups) < 2:
        if v % 3 != 0 and v not in forbidden:
            ups.append(v)
        v += 2
    v = u - 2
    while len(downs) < 2 and v >= 5:
        if v % 3 != 0 and v not in forbidden:
            downs.append(v)
        v -= 2
    return ups, downs


def control_set(bases: Any) -> Any:
    """The frozen rule: 4 nearest-unit controls (outside the straggler u-set) + the same-u m+2 control; deficits recorded."""
    base_keys = {(u, m, mp) for _, u, m, mp in bases}
    sset = {u for _, u, m, mp in bases}
    controls, deficits = {}, []
    for _, u, m, mp in sorted(bases, key=lambda b: (b[1], b[2], b[3])):
        ups, downs = neighbor_units(u, sset)
        if len(ups) + len(downs) < 4:
            deficits.append(((u, m, mp), 4 - len(ups) - len(downs)))
        for v in ups + downs:
            if not ((v, m, mp) not in base_keys):
                raise AssertionError('check failed: (v, m, mp) not in base_keys')
            controls.setdefault((v, m, mp), []).append((u, m, mp))
        if (u, m + 2, mp) not in base_keys:
            controls.setdefault((u, m + 2, mp), []).append((u, m, mp))
    return controls, deficits


# ---------------------------------------------------------------- #
# Criteria (frozen parameters; see protocol.md).                    #
# ---------------------------------------------------------------- #


def eval_c1(digits: Any, k1: Any) -> Any:
    """Compute eval c1."""
    kend = k1 + WIN
    for p in range(1, 11):
        for k0 in range(1, k1 + 26):
            if kend - k0 < 3 * p:
                continue
            if all(digits[k + p - 1] == digits[k - 1] for k in range(k0, kend - p + 1)):
                return True
    return False


def eval_c2(digits: Any, k1: Any) -> Any:
    """Compute eval c2."""
    run = 0
    for k in range(k1, k1 + WIN + 1):
        run = run + 1 if digits[k - 1] == 0 else 0
        if run >= 25:
            return True
    return False


def eval_c3(digits: Any, k1: Any, a: Any) -> Any:
    """Compute eval c3."""
    for ka in range(k1, k1 + WIN - 23 + 1):
        if all(
            digits[ka + 2 * i - 1] == 0 and digits[ka + 2 * i] == a[ka + 2 * i + 2]
            for i in range(12)
        ):
            return True
    return False


def eval_c4(tables: Any) -> Any:
    """Compute eval c4."""
    fires = 0
    for i in range(len(tables)):
        for j in range(i + 1, len(tables)):
            A, B = tables[i], tables[j]
            if A['base'] == B['base']:
                continue
            if (
                A['digits'][A['k1'] - 1 : A['k1'] + 11]
                == B['digits'][B['k1'] - 1 : B['k1'] + 11]
            ):
                fires += 1
    return fires


def c5_counts(tables: Any) -> Any:
    """Compute c5 counts."""
    zeros = total = 0
    for t in tables:
        for i in range(5, 46):
            total += 1
            zeros += 1 if t['digits'][t['k1'] + i - 1] == 0 else 0
    return zeros, total


def eval_c6(tables: Any) -> Any:
    """Groups sharing (t*, c_k1, c_k1+1, c_k1+2) with >= 6 distinct bases; fired iff the exact d-ratio >= 4, else a near group."""
    groups = {}
    for t in tables:
        k1 = t['k1']
        key = (t['t_star'], t['digits'][k1 - 1], t['digits'][k1], t['digits'][k1 + 1])
        groups.setdefault(key, []).append(t)
    fired, near = [], []
    for key, g in sorted(groups.items()):
        bases = {t['base'] for t in g}
        if len(bases) < 6:
            continue
        dmax = dmin = g[0]['d']
        for t in g[1:]:
            if t['d'].add(dmax, -1).sign() > 0:
                dmax = t['d']
            if t['d'].add(dmin, -1).sign() < 0:
                dmin = t['d']
        ratio_ok = dmax.add(dmin, -4).sign() >= 0
        (fired if ratio_ok else near).append((key, len(bases)))
    return fired, near


def twin_first_diff(tp: Any, tm: Any) -> Any:
    """Compute twin first diff."""
    n = min(len(tp['digits']), len(tm['digits']))
    return next(
        (k for k in range(1, n + 1) if tp['digits'][k - 1] != tm['digits'][k - 1]), None
    )


# ---------------------------------------------------------------- #
# Checks.                                                          #
# ---------------------------------------------------------------- #


def check_cf(checker: Checker, cf: Any) -> None:
    """Check cf."""
    dedup = []
    for q in cf.q:
        if not dedup or q != dedup[-1]:
            dedup.append(q)
    ok = dedup[: len(CHARTER_DENOMS)] == CHARTER_DENOMS
    ok = ok and all(
        abs(cf.p[k + 1] * cf.q[k] - cf.p[k] * cf.q[k + 1]) == 1
        for k in range(len(cf.p) - 1)
    )
    # Cross-pin by the direct power route (3^q vs 2^p as integers) on
    # the prefix where that comparison is feasible: cost is the size of
    # 3^q_k, exponential in k, so the pin stops at q_k < 2^20 (~13
    # terms, well past every charter denominator); deeper terms rest on
    # the certified enclosure ladder alone.
    pin = [(p, q) for p, q in zip(cf.p[1:], cf.q[1:]) if q < 1 << 20]
    ok = ok and len(pin) >= len(CHARTER_DENOMS)
    sides = [sign_log2_form(-p, q) for p, q in pin]
    ok = ok and all(sides[i] != sides[i + 1] for i in range(len(sides) - 1))
    checker.check(
        f'CF of alpha: {len(cf.a)} certified terms; charter denominators '
        f'a prefix, unimodular, and the {len(pin)} convergents below '
        '2^20 cross-pinned by the direct power route (sides alternate)',
        ok,
    )


def check_target_battery(checker: Checker, targets: Any, tables: Any, cf: Any) -> None:
    """Check target battery."""
    ok = len(targets) == 49 and len(tables) == 98
    ok = ok and {c for c, *_ in targets} == {'SA', 'SB', 'SC'}
    counts = {}
    for cls, *_ in targets:
        counts[cls] = counts.get(cls, 0) + 1
    ok = ok and counts == {'SA': 24, 'SB': 13, 'SC': 12}
    ok = ok and all(3 <= t['k1'] <= 13 for t in tables)
    ok = ok and not any(t['onlattice'] for t in tables)
    checker.check(
        'target manifest: 49 bases (24 S-A + 13 S-B + 12 S-C), 98 signed '
        'tables, k1 in [3, 13], no target on-lattice',
        ok,
    )
    fires = sum(eval_c1(t['digits'], t['k1']) for t in tables)
    fires += sum(eval_c2(t['digits'], t['k1']) for t in tables)
    fires += sum(eval_c3(t['digits'], t['k1'], cf.a) for t in tables)
    checker.check('C1/C2/C3: zero fires on all 98 target tables', fires == 0)
    checker.check(
        'C4: zero aligned pairs among the target tables', eval_c4(tables) == 0
    )
    fired, near = eval_c6(tables)
    checker.check(
        'C6: zero target groups, and no >= 6-base near group', not fired and not near
    )


def check_twins(checker: Checker, tables: Any) -> None:
    """Check twins."""
    # The exact ratio band is [1, 17/8]: the maximum 17/8 = 2.125 is
    # realized at base (5, 12) (k1 = 8, first diff 17) and was
    # reported truncated as 2.12 in the frozen record.
    by_key = {(t['base'], t['eps']): t for t in tables}
    ok = True
    hit_min = hit_max = False
    for base in {t['base'] for t in tables}:
        tp, tm = by_key[(base, 1)], by_key[(base, -1)]
        fd = twin_first_diff(tp, tm)
        if fd is None:
            ok = False
            continue
        ok = ok and fd >= tp['k1'] and 8 * fd <= 17 * tp['k1']
        hit_min = hit_min or fd == tp['k1']
        hit_max = hit_max or 8 * fd == 17 * tp['k1']
    ok = ok and hit_min and hit_max
    checker.check(
        'twin table: all 49 pairs resolve, first-diff/k1 in [1, 17/8] '
        "with both ends realized (17/8 = 2.125, the frozen record's "
        'truncated 2.12; the magnitude-split prediction)',
        ok,
    )


def check_covariance(checker: Checker, tables: Any) -> None:
    """Check covariance."""
    ok = all((t['k_star'] % 2 == 1) == (t['eps'] == 1) for t in tables)
    checker.check(
        'sign covariance: eps = +1 targets enter on ODD-k* records, '
        'eps = -1 on EVEN-k* (opposite CF parity classes)',
        ok,
    )


def check_geography(checker: Checker, tables: Any, cf: Any) -> None:
    """Check geography."""
    by = {(t['base'], t['eps']): t for t in tables}
    t1 = by[((103, 2, 0), 1)]
    ok = (t1['n_star'], t1['k_star'], t1['t_star']) == (306, 7, 0)
    ok = ok and t1['n_star'] == cf.q[7]
    t2 = by[((70313, 1, 0), 1)]
    ok = ok and (t2['n_star'], t2['k_star']) == (79335, 11)
    ok = ok and t2['n_star'] == cf.q[11]
    t3 = by[((5, 3, 0), 1)]
    ok = ok and (t3['n_star'], t3['k_star'], t3['t_star']) == (29, 3, 2)
    ok = ok and t3['n_star'] == cf.q[3] + 2 * cf.q[4]
    t4 = by[((5, 3, 2), 1)]
    ok = ok and (t4['n_star'], t4['k_star'], t4['t_star']) == (17, 3, 1)
    checker.check(
        'first entrances on the record family: n*(103,2,+) = 306 = q_7, '
        'n*(70313,1,+) = 79335 = q_11, n*(5,3,+) = 29 = q_3 + 2 q_4, '
        'composite n*(5,3,2,+) = 17 = q_3 + q_4',
        ok,
    )
    # direct-enumeration confirmation for (5, 3, +): the gap is on the
    # negative side (frac(n alpha) in (1 - d, 1)); no n < 29 enters.
    d = t3['d']
    entered = []
    for n in range(1, 29):
        fl = int((LF(Q=n)).mid())  # floor(n alpha) candidate
        if not (LF(P=-fl, Q=n).sign() > 0 and LF(P=-(fl + 1), Q=n).sign() < 0):
            raise AssertionError(
                'check failed: LF(P=-fl, Q=n).sign() > 0 and LF(P=-(fl + 1), Q=n).sign() < 0'
            )
        # frac(n alpha) > 1 - d  <=>  n alpha - (fl + 1) + d > 0
        if LF(P=-(fl + 1), Q=n).add(d, 1).sign() > 0:
            entered.append(n)
    checker.check(
        'direct enumeration: no n < 29 enters the (5,3,+) gap '
        '(three-distance minimality confirmed on a spot case)',
        entered == [],
    )
    bs = [b_star(t1, j0, cf) for j0 in (0, -1, -2)]
    ok = bs == [53, 54, 55]
    t11 = by[((11, 1, 2), 1)]
    ok = ok and min(b_star(t11, j0, cf) for j0 in (0, -1, -2)) == 3
    tb1, tb2 = by[((562537, 2, 0), 1)], by[((1125001, 2, 0), 1)]
    ok = ok and tb1['n_star'] == tb2['n_star'] == 190537 == cf.q[13]
    ok = ok and b_star(tb1, -2, cf) == 190535 and b_star(tb2, -2, cf) == 190535
    checker.check(
        'anchor shadows: b*(103,2,+) = 53/54/55 at j0 = 0/-1/-2 (the S-A '
        "minimum); composite (11,1,2) reaches b* = 3; the deep state's "
        'members share n* = q_13 = 190537 with b*(j0=-2) = 190535',
        ok,
    )


def check_onlattice(checker: Checker, cf: Any) -> None:
    """Check onlattice."""
    t = digit_table(7, 1, 2, -1, cf)
    ok = t['onlattice'] and not t['admissible']
    # log2(9/8) = 2 alpha - 3 exactly, and it equals beta_2
    d = t['d']
    ok = ok and d.add(LF(P=-3, Q=2), -1).is_zero_exact()
    ok = ok and d.add(cf.beta(2), -1).is_zero_exact()
    checker.check(
        'on-lattice discovery: delta2_-(7,1,2) = log2(9/8) = '
        '2 alpha - 3 = beta_2 exactly; digits terminate on the exact '
        'path and the row is excluded under strict admissibility',
        ok,
    )


def check_controls(checker: Checker, targets: Any, tables_t: Any, cf: Any) -> None:
    """Check controls."""
    controls, deficits = control_set(targets)
    ok = len(controls) == 202
    exp_def = {((5, m, 0), 2) for m in range(1, 13)} | {((5, 3, 2), 2), ((11, 1, 2), 1)}
    ok = ok and set(map(tuple, deficits)) == exp_def
    tables_c = []
    for u, m, mp in sorted(controls):
        for eps in (1, -1):
            tables_c.append(digit_table(u, m, mp, eps, cf))
    onlat = [t for t in tables_c if t['onlattice']]
    ok = ok and len(tables_c) == 404
    ok = ok and [(t['base'], t['eps']) for t in onlat] == [((7, 1, 2), -1)]
    adm = [t for t in tables_c if t['admissible']]
    ok = ok and len(adm) == 403
    checker.check(
        'control manifest from the frozen rule: 202 bases, 404 tables, '
        'deficits exactly as recorded, one on-lattice row -> 403 '
        'admissible',
        ok,
    )
    fires = sum(eval_c1(t['digits'], t['k1']) for t in adm)
    fires += sum(eval_c2(t['digits'], t['k1']) for t in adm)
    fires += sum(eval_c3(t['digits'], t['k1'], cf.a) for t in adm)
    checker.check('C1/C2/C3: zero fires on all 403 admissible controls', fires == 0)
    checker.check(
        'C4: zero aligned pairs among the admissible controls', eval_c4(adm) == 0
    )
    zt, nt = c5_counts(tables_t)
    zc, nc = c5_counts(adm)
    ok = (zt, nt, zc, nc) == (2076, 4018, 8478, 16523)
    p1, p2 = Fraction(zt, nt), Fraction(zc, nc)
    p = Fraction(zt + zc, nt + nc)
    var = p * (1 - p) * (Fraction(1, nt) + Fraction(1, nc))
    ok = ok and (p1 - p2) ** 2 < var  # |z| < 1 (z = 0.406)
    ok = ok and (p1 - p2) ** 2 < 16 * var  # the |z| > 4 bar, exactly
    checker.check(
        'C5 exact pooled counts: targets 2076/4018 zeros vs controls '
        '8478/16523; z^2 < 1 exactly (z = 0.406), far below the '
        'pre-registered bar',
        ok,
    )
    fired, _near = eval_c6(adm)
    ok = len(fired) == 8
    ok = ok and max(nb for _k, nb in fired) == 20
    ok = ok and ((0, 1, 0, 0), 20) in fired
    checker.check(
        'C6 calibration datum (neighbor-clustered, no null model): '
        'exactly 8 control groups fire, '
        'the largest with 20 bases on key (t*=0, 1, 0, 0) -- no verdict '
        'weight',
        ok,
    )


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify L217 (the Ostrowski battery negative): re-execute the '
        'frozen battery from first principles and reproduce VERDICT '
        'NEGATIVE plus the geography headline facts.'
    ).parse_args()
    full = not arguments.quick
    checker = Checker()
    cf = CFData(certified_cf(NTERMS))
    check_cf(checker, cf)
    targets = load_targets()
    tables = []
    for _cls, u, m, mp in targets:
        for eps in (1, -1):
            tables.append(digit_table(u, m, mp, eps, cf))
    check_target_battery(checker, targets, tables, cf)
    check_twins(checker, tables)
    check_covariance(checker, tables)
    check_geography(checker, tables, cf)
    check_onlattice(checker, cf)
    if full:
        check_controls(checker, targets, tables, cf)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
