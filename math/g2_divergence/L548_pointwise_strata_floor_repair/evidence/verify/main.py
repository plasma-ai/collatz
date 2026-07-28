#!/usr/bin/env python3
"""Independent adversarial harness for the pinned L548 row (verify_l548).

Deterministic, exact-arithmetic re-verification of every finite-checkable
clause of the frozen L548 statement, built WITHOUT reading the author's
evidence routes into the checks:

* followers are generated end-first by 3-adic pullback (choose the end value
  in its class, pull the start back through 2^A y = 3^tau x + c, then verify
  by forward simulation) -- the author's evidence constructs the minimal
  follower with a closed-form 2-adic inverse; a bug in either construction
  cannot hide in the other;
* the census walks ascending odd starts with a visited-set and re-walk cycle
  extraction -- the author's uses a position-dict path slice;
* BTF's U_k is computed by the pure-integer closed form
  sgn(D)(3^{N_{k+1}} c_k + D_k c_out) and cross-checked against the
  statement's Fraction definition V_k W_k, and (V_k, U_k) are recomputed at
  several pivot multiplicities to test the claimed m_k-independence (the
  author's evidence never varies m_k);
* the DIV inequality and the F1 deficiency identity are checked as EXACT
  rational/integer statements (the logarithmic forms exponentiated back), with
  no floating point and no Decimal in any check; floats appear only in the
  `rng.random()` coin flips that select random test cases;
* the F1 end-class representative is computed by iterated modular map
  application, not the closed-form c 2^{-A}.

Scope printed at runtime.  Exit status 0 iff every check passed.  A falsifying
input makes the corresponding leg raise and the run exit nonzero.

`--falsify` runs one deliberate mutant per leg and exits 0 only if every
mutant is CAUGHT -- the demonstration that no leg is decoration.  Named
failing inputs per leg (each demonstrated by `--falsify`):
  algebra   : composition carry computed as 3^{|u|}c_s + 2^{A_s}c_u (swapped)
              fails on the first random split word.
  npt       : the floor stated with signed c_P instead of |c_P| fails for
              sigma=-1 (first failing case printed by the mutant).
  cycles    : the perturbed period carry c+D (shifting x* by 1) must break
              exact-word realization; if realization were not simulated, the
              fake fixed point would slip through.
  census    : the expected minus set without (5,7) fails; a genuinely new
              minus-cycle with least member in [quick bound, 2,000,000) would
              pass --quick and fail the full run -- the stated price of quick.
  btf       : U_k computed from the pivot's repeated carry c_{P^m} instead of
              the one-period c_P acquires m_k-dependence and fails.
  ktail_div : the contracting period P=(2) fed to the expanding leg fails the
              v>0 gate; over-claiming W as a multiple of 3^{Lambda+1} fails on
              the first follower whose W carries exactly Lambda threes.
  f1        : the conductor 3^{2 k_2} in place of 3^{2 k_1} fails at the
              first asymmetric point (k_1, k_2) = (1, 0), where the swapped
              conductor degenerates to 3^0 = 1.

Usage:
  python independent_check.py [--quick] [--falsify] [--seed N]
"""

from __future__ import annotations

import argparse
import random
import sys
from fractions import Fraction
from itertools import product

# ---------------------------------------------------------------------------
# Primitives (deliberately different shapes from the author's evidence leg).


def val2(n: int) -> int:
    """2-adic valuation by a trailing-zero loop."""

    if n <= 0:
        raise ValueError(n)
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def budgets(word):
    """Prefix budgets A_0..A_tau of a word."""

    acc = [0]
    for a in word:
        if a < 1:
            raise ValueError(word)
        acc.append(acc[-1] + a)
    return acc


def carry(word, sign):
    """c_w^sigma by the displayed sum (not the Horner recurrence)."""

    tau = len(word)
    pre = budgets(word)
    return sign * sum(3 ** (tau - i) * 2 ** pre[i - 1] for i in range(1, tau + 1))


def end_class(word, sign, depth):
    """gamma_w^sigma reduced modulo 3^depth, as the least nonnegative residue."""

    mod = 3**depth
    a_w = budgets(word)[-1]
    return carry(word, sign) * pow(2**a_w, -1, mod) % mod


def run_word(x, word, sign):
    """Forward-simulate; return all values iff every valuation is exact."""

    if x <= 0 or x % 2 == 0:
        return None
    values = [x]
    for a in word:
        n = 3 * x + sign
        if n <= 0 or val2(n) != a:
            return None
        x = n // 2**a
        values.append(x)
    return values


def follower_by_pullback(word, sign, index=0):
    """Actual follower constructed end-first: pick the index-th odd end value
    in the 3-adic end class above the positivity threshold, pull the start
    back, and verify the whole word by forward simulation."""

    tau = len(word)
    a_w = budgets(word)[-1]
    c_w = carry(word, sign)
    mod = 3**tau
    residue = end_class(word, sign, tau)
    if residue == 0:
        raise AssertionError(('end class not a unit', word, sign))
    # least y in class with 2^A y - c > 0, then step to the wanted parity/index
    y = residue
    while 2**a_w * y <= c_w:
        y += mod
    if y % 2 == 0:
        y += mod  # mod is odd, so parity flips
    y += 2 * mod * index
    x, rem = divmod(2**a_w * y - c_w, 3**tau)
    if rem != 0:
        raise AssertionError(('pullback not integral', word, sign, y))
    values = run_word(x, word, sign)
    if values is None or values[-1] != y:
        raise AssertionError(('pullback follower fails simulation', word, sign, x, y))
    return values


def period_data(period, sign):
    """(p, A_P, c_P, D_P) for a period word."""

    p = len(period)
    a_p = budgets(period)[-1]
    return p, a_p, carry(period, sign), 2**a_p - 3**p


def integer_fixed_point(period, sign):
    """x_P^* when it is a positive integer, else None (pure divisibility)."""

    _, _, c_p, d_p = period_data(period, sign)
    if c_p % d_p == 0:
        x = c_p // d_p
        if x > 0:
            return x
    return None


def random_word(rng, min_len, max_len, max_letter):
    return tuple(rng.randint(1, max_letter) for _ in range(rng.randint(min_len, max_len)))


# ---------------------------------------------------------------------------
# Checking scaffold.


class Leg:
    def __init__(self):
        self.checks = 0

    def need(self, condition, *context):
        if not condition:
            raise AssertionError(context)
        self.checks += 1


# ---------------------------------------------------------------------------
# Leg 1: fold algebra, composition, suffix pin.


def leg_algebra(quick, rng, mutant=None):
    leg = Leg()
    trials = 400 if quick else 1500
    for _ in range(trials):
        sign = rng.choice((-1, 1))
        u = random_word(rng, 1, 8, 7)
        s = random_word(rng, 1, 8, 7)
        w = u + s
        a_u, a_s = budgets(u)[-1], budgets(s)[-1]
        c_u, c_s = carry(u, sign), carry(s, sign)
        expected = 3 ** len(s) * c_u + 2**a_u * c_s
        if mutant == 'algebra':
            expected = 3 ** len(u) * c_s + 2**a_s * c_u
        leg.need(carry(w, sign) == expected, 'composition carry', u, s, sign)
        leg.need(budgets(w)[-1] == a_u + a_s)
        # suffix pin at every suffix depth of s
        leg.need(
            end_class(w, sign, len(s)) == end_class(s, sign, len(s)),
            'suffix pin', u, s, sign,
        )
        # the affine fold matches step composition on an exact rational
        x = Fraction(rng.randrange(1, 999, 2))
        via_word = (3 ** len(w) * x + carry(w, sign)) / Fraction(2 ** budgets(w)[-1])
        step = (3 ** len(u) * x + c_u) / Fraction(2**a_u)
        step = (3 ** len(s) * step + c_s) / Fraction(2**a_s)
        leg.need(via_word == step, 'fold composition', u, s)
        # sign covariance c_w^- = -c_w^+
        leg.need(carry(w, -1) == -carry(w, 1))
    return leg.checks, f'{trials} random split words, letters through 7, both signs'


# ---------------------------------------------------------------------------
# Leg 2: NPT trichotomy, floor content, and pullback followers.


def leg_npt(quick, rng, mutant=None):
    leg = Leg()
    periods = set()
    for length in range(1, 4):
        for period in product(range(1, 5), repeat=length):
            periods.add(period)
    for _ in range(60 if quick else 300):
        periods.add(random_word(rng, 1, 6, 8))
    max_reps = 5 if quick else 8
    tested = vacuous = exceptions = 0
    for sign in (-1, 1):
        for period in sorted(periods):
            p, _, c_p, d_p = period_data(period, sign)
            bound_c = c_p if mutant == 'npt' else abs(c_p)
            x_star = integer_fixed_point(period, sign)
            for m in range(1, max_reps + 1):
                mod = 3 ** (p * m)
                prefix = random_word(rng, 0, 3, 5) if rng.random() < 0.5 else ()
                word = prefix + period * m
                residue = end_class(word, sign, p * m)
                leg.need(residue != 0, 'unit class', word, sign)
                # floor numerator (may be nonpositive: vacuous case)
                floor_num = mod - bound_c
                if floor_num <= 0:
                    vacuous += 1
                # content: the least positive class member below the floor
                # must be exactly x_P^*, and it must be a realized cycle.
                if abs(d_p) * residue < floor_num:
                    leg.need(x_star == residue, 'sub-floor member is x*', period, sign, m, residue)
                if x_star is not None:
                    # (E) is realized: exact word, returns to itself
                    values = run_word(x_star, period, sign)
                    leg.need(values is not None and values[-1] == x_star,
                             'exception realized', period, sign)
                    leg.need(d_p * x_star - c_p == 0)
                    leg.need(x_star % mod == residue, 'x* in the end class', period, sign, m)
                    exceptions += 1
                # an actual follower's end value obeys the trichotomy
                values = follower_by_pullback(word, sign, index=rng.randint(0, 2))
                y = values[-1]
                leg.need((d_p * y - c_p) % mod == 0, 'NPT congruence', period, sign, m, y)
                if x_star is not None and y == x_star:
                    pass  # (E)
                else:
                    leg.need(abs(d_p) * y >= floor_num, 'NPT floor', period, sign, m, y)
                tested += 1
    return leg.checks, (
        f'{tested} (sign, period, m) NPT cases over {len(periods)} periods, '
        f'letters through 8, m through {max_reps}; {vacuous} vacuous floors; '
        f'{exceptions} exception hits'
    )


# ---------------------------------------------------------------------------
# Leg 3: fixed-point / realized-cycle classification by divisibility sweep.


def leg_cycles(quick, rng, mutant=None):
    leg = Leg()
    # length 7 is required in every mode: the 17-cycle's word has 7 letters
    max_len = 7
    max_budget = 16 if quick else 22
    max_letter = 8
    found = {-1: set(), 1: set()}
    words = 0

    def compositions(total_max, parts):
        # ordered words with budget <= total_max, letters 1..max_letter
        if parts == 0:
            yield ()
            return
        for first in range(1, max_letter + 1):
            if first > total_max - (parts - 1):
                break
            for rest in compositions(total_max - first, parts - 1):
                yield (first, *rest)

    for length in range(1, max_len + 1):
        for period in compositions(max_budget, length):
            words += 1
            for sign in (-1, 1):
                x_star = integer_fixed_point(period, sign)
                if x_star is None:
                    continue
                check_star = x_star + 1 if mutant == 'cycles' else x_star
                values = run_word(check_star, period, sign)
                if values is None or values[-1] != check_star:
                    raise AssertionError(
                        ('integer fixed point not realized', period, sign, check_star))
                leg.checks += 1
                # every intermediate is odd and positive (Section 3's content)
                leg.need(all(v > 0 and v % 2 == 1 for v in values))
                found[sign].add(x_star)
                # all rotations are also realized integer fixed points
                for r in range(1, len(period)):
                    rot = period[r:] + period[:r]
                    leg.need(integer_fixed_point(rot, sign) == values[r],
                             'rotation fixed point', period, sign, r)
    leg.need(found[1] == {1}, 'plus exceptional values', found[1])
    leg.need(found[-1] == {1, 5, 7, 17, 25, 37, 41, 55, 61, 91},
             'minus exceptional values', found[-1])
    return leg.checks, (
        f'{words} period words (length<={max_len}, budget<={max_budget}, '
        f'letters<={max_letter}) x both signs; integer fixed points: '
        f'plus={sorted(found[1])}, minus={sorted(found[-1])}'
    )


# ---------------------------------------------------------------------------
# Leg 4: the bounded census, by visited-set walk and re-walk extraction.


def census(bound, sign, guard=10_000):
    cycles = set()
    for start in range(1, bound, 2):
        x = start
        seen = set()
        steps = 0
        while x >= start and x not in seen:
            seen.add(x)
            n = 3 * x + sign
            x = n // 2 ** val2(n)
            steps += 1
            if steps > guard:
                raise AssertionError(('census guard', start, sign))
        if x >= start:
            # x repeats: x is on the cycle; re-walk to extract it
            cycle = [x]
            n = 3 * x + sign
            y = n // 2 ** val2(n)
            while y != x:
                cycle.append(y)
                n = 3 * y + sign
                y = n // 2 ** val2(n)
            least = min(cycle)
            at = cycle.index(least)
            cycles.add(tuple(cycle[at:] + cycle[:at]))
    return cycles


def leg_census(quick, rng, mutant=None):
    leg = Leg()
    bound = 100_000 if quick else 2_000_000
    plus = census(bound, 1)
    minus = census(bound, -1)
    expected_minus = {(1,), (5, 7), (17, 25, 37, 55, 41, 61, 91)}
    if mutant == 'census':
        expected_minus = {(1,), (17, 25, 37, 55, 41, 61, 91)}
    leg.need(plus == {(1,)}, 'plus census', sorted(plus))
    leg.need(minus == expected_minus, 'minus census', sorted(minus))

    words = {}
    for sign, cycles in ((1, plus), (-1, minus)):
        for cycle in cycles:
            # verify the cycle exactly and reconstruct its word
            word = []
            for i, v in enumerate(cycle):
                n = 3 * v + sign
                a = val2(n)
                leg.need(n // 2**a == cycle[(i + 1) % len(cycle)], 'cycle step', cycle, sign)
                word.append(a)
            words[cycle, sign] = tuple(word)
            # each member is the integer fixed point of its rotated word
            leg.need(integer_fixed_point(tuple(word), sign) == cycle[0])
    # the {1,2} restriction sentence
    plus_small = {v for c in plus if set(words[c, 1]) <= {1, 2} for v in c}
    minus_small = {v for c in minus if set(words[c, -1]) <= {1, 2} for v in c}
    leg.need(plus_small == {1}, 'plus {1,2} values', plus_small)
    leg.need(minus_small == {1, 5, 7}, 'minus {1,2} values', minus_small)
    # the displayed 17-cycle word
    leg.need(words[(17, 25, 37, 55, 41, 61, 91), -1] == (1, 1, 1, 2, 1, 1, 4))
    # the contracting witness: y=1 follows (2)^m and is the NPT exception
    for m in range(1, 12):
        leg.need(run_word(1, (2,) * m, 1) is not None)
    leg.need(integer_fixed_point((2,), 1) == 1)
    leg.need(3 - 4 < 0)  # (2) is contracting on the plus map
    return leg.checks, (
        f'exhaustive odd candidate minima below {bound}, both signs: '
        f'plus {sorted(plus)}, minus {sorted(minus)}'
    )


# ---------------------------------------------------------------------------
# Leg 5: BTF -- integrality, congruence, floor, m_k-independence, equality.


def btf_data(periods, mults, pivot, sign, mutant=None):
    """(V_k, U_k, N_k) from the pure-integer closed form."""

    p_word = periods[pivot]
    _, _, c_k, d_k = period_data(p_word, sign)
    if mutant == 'btf':
        rep = p_word * mults[pivot]
        _, _, c_k, d_k = period_data(rep, sign)  # wrong: folds m_k into the data
    outer = ()
    for i in range(pivot + 1, len(periods)):
        outer += periods[i] * mults[i]
    n_next = len(outer)
    f_k = budgets(outer)[-1]
    c_out = carry(outer, sign)
    sgn = 1 if d_k > 0 else -1
    u_k = sgn * (3**n_next * c_k + d_k * c_out)
    v_k = abs(d_k) * 2**f_k
    n_k = len(p_word) * mults[pivot] + n_next
    return v_k, u_k, n_k, outer


def leg_btf(quick, rng, mutant=None):
    leg = Leg()
    trials = 120 if quick else 500
    cases = equalities = 0

    def one_case(periods, mults, prefix, sign, engineered_start=None):
        nonlocal cases, equalities
        tail = ()
        for pw, m in zip(periods, mults):
            tail += pw * m
        word = prefix + tail
        if engineered_start is not None:
            values = run_word(engineered_start, word, sign)
            if values is None:
                return
        else:
            values = follower_by_pullback(word, sign, index=rng.randint(0, 1))
        y = values[-1]
        for pivot in range(len(periods)):
            v_k, u_k, n_k, outer = btf_data(periods, mults, pivot, sign, mutant)
            mod = 3**n_k
            # cross-check the statement's own definition U_k = V_k W_k
            p_word = periods[pivot]
            _, _, c_kk, d_kk = period_data(p_word, sign)
            w_k = Fraction(c_kk, d_kk)
            a_out = budgets(outer)[-1]
            w_k = (3 ** len(outer) * w_k + carry(outer, sign)) / Fraction(2**a_out)
            scaled = abs(d_kk) * 2**a_out * w_k
            leg.need(scaled.denominator == 1, 'U_k integral', periods, pivot, sign)
            if mutant != 'btf':
                leg.need(scaled.numerator == u_k, 'closed form == V_k W_k')
            # m_k-independence: V_k, U_k invariant under pivot multiplicity
            for other in (1, 2, mults[pivot] + 1):
                alt = list(mults)
                alt[pivot] = other
                v_alt, u_alt, _, _ = btf_data(periods, alt, pivot, sign, mutant)
                leg.need((v_alt, u_alt) == (v_k, u_k), 'm_k-independence', periods, pivot)
            # congruence and floor for the actual end value and class members
            residue = end_class(word, sign, n_k)
            for cand in (y, residue if residue > 0 else residue + mod, residue + mod):
                leg.need((v_k * cand - u_k) % mod == 0, 'BTF congruence', periods, pivot, cand)
                if v_k * cand != u_k:
                    leg.need(v_k * cand >= mod - abs(u_k), 'BTF floor', periods, pivot, cand)
            # equality case on the actual follower
            entering = values[
                len(prefix) + sum(len(periods[i]) * mults[i] for i in range(pivot))]
            x_star = integer_fixed_point(periods[pivot], sign)
            is_equal = v_k * y == u_k
            leg.need(is_equal == (x_star is not None and entering == x_star),
                     'equality iff entry at fixed point', periods, pivot, sign, entering)
            equalities += int(is_equal)
            cases += 1

    # random configurations
    for _ in range(trials):
        sign = rng.choice((-1, 1))
        count = rng.randint(2, 4)
        periods = [random_word(rng, 1, 3, 5) for _ in range(count)]
        mults = [rng.randint(1, 4) for _ in range(count)]
        prefix = random_word(rng, 0, 3, 5) if rng.random() < 0.6 else ()
        one_case(tuple(periods), tuple(mults), prefix, sign)
    # engineered exception configurations (equality must fire)
    engineered = [
        ((( 1,), (1,)), (2, 3), (1,), -1, 1),        # 3n-1 trivial cycle
        (((1, 2), (1, 2)), (2, 2), (), -1, 5),       # 3n-1 five-cycle
        (((2,), (2,)), (3, 2), (2,), 1, 1),          # 3n+1 contracting (2)-run
        (((1, 1, 1, 2, 1, 1, 4),), (2,), (), -1, 17),  # 17-cycle as pivot
    ]
    for periods, mults, prefix, sign, start in engineered:
        one_case(periods, mults, prefix, sign, engineered_start=start)
    return leg.checks, (
        f'{cases} (configuration, pivot) BTF cases ({trials} random + 4 engineered '
        f'exception configurations), both signs; {equalities} equality hits'
    )


# ---------------------------------------------------------------------------
# Leg 6: K-TAIL transport and exact-rational DIV (no logarithms anywhere).


def leg_ktail_div(quick, rng, mutant=None):
    leg = Leg()
    pool = []
    for length in range(1, 5):
        for period in product(range(1, 5), repeat=length):
            a_p = budgets(period)[-1]
            if 3**length > 2**a_p:
                pool.append(period)
    if mutant == 'ktail_contract':
        pool = [(2,)]
    trials = 200 if quick else 900
    tested = div_tested = 0
    for _ in range(trials):
        period = rng.choice(pool)
        ell = len(period)
        alpha, c_p = budgets(period)[-1], carry(period, 1)
        v = 3**ell - 2**alpha
        leg.need(v > 0 and c_p > 0, 'expanding period gate', period)
        k = rng.randint(1, 7)
        prefix = random_word(rng, 0, 4, 6) if rng.random() < 0.8 else ()
        tail = random_word(rng, 0, 4, 6) if rng.random() < 0.8 else ()
        word = prefix + period * k + tail
        values = follower_by_pullback(word, 1, index=rng.randint(0, 1))
        x0, y = values[0], values[-1]
        x_mid = values[len(prefix) + ell * k]
        t = len(tail)
        a_u, c_u = budgets(tail)[-1], carry(tail, 1)
        lam = ell * k + t
        # transport identity, positivity, divisibility, floor -- pure integers
        w_val = v * 2**a_u * y + 3**t * c_p - v * c_u
        leg.need(w_val == 3**t * (v * x_mid + c_p), 'W identity', word)
        leg.need(w_val > 0, 'W positive', word)
        leg.need(w_val % 3**lam == 0, 'W divisible by 3^Lambda', word)
        leg.need(v * 2**a_u * y >= 3**lam - 3**t * c_p + v * c_u, 'K-TAIL floor', word)
        # the run pin itself
        leg.need((v * x_mid + c_p) % 3 ** (ell * k) == 0, 'run pin', word)
        tested += 1
        # exact-rational DIV: 2^{A_q + alpha k} (1 - c_P 3^{-lk})
        #   <= x_0 3^{|q|} v (1 + Q_w/(3^n(x_0+1))) (1 + 1/x_0)
        if 3 ** (ell * k) > c_p:
            n = len(word)
            a_q = budgets(prefix)[-1]
            a_w = budgets(word)[-1]
            q_w = carry(word, 1) + 2**a_w - 3**n
            leg.need(q_w >= 0, 'Q_w nonnegative', word)
            leg.need(2**a_w * (y + 1) == 3**n * (x0 + 1) + q_w, 'shifted identity', word)
            lhs = Fraction(2 ** (a_q + alpha * k)) * (
                1 - Fraction(c_p, 3 ** (ell * k)))
            rhs = (Fraction(x0) * 3 ** len(prefix) * v
                   * (1 + Fraction(q_w, 3**n * (x0 + 1)))
                   * (1 + Fraction(1, x0)))
            leg.need(lhs <= rhs, 'exact DIV', word, lhs, rhs)
            div_tested += 1
        if mutant == 'ktail_div':
            # over-claimed divisibility: W a multiple of 3^{Lambda+1}
            leg.need(w_val % 3 ** (lam + 1) == 0, 'mutant divisibility', word)
    # subcritical epsilon caps, exact: 2^{eps} <= 2(1 + n 2^{c0-1}) etc.
    cap_general = cap_small = 0
    for length in range(1, 5 if quick else 6):
        for word in product(range(1, 6), repeat=length):
            for c0 in (2, 4):
                if any(2 ** budgets(word)[i] > 3**i * 2**c0 for i in range(1, length + 1)):
                    continue
                values = follower_by_pullback(word, 1)
                x0 = values[0]
                a_w = budgets(word)[-1]
                q_w = carry(word, 1) + 2**a_w - 3**length
                factor = (1 + Fraction(q_w, 3**length * (x0 + 1))) * (1 + Fraction(1, x0))
                leg.need(factor <= 2 * (1 + length * 2 ** (c0 - 1)), 'general eps cap', word, c0)
                cap_general += 1
                if set(word) <= {1, 2}:
                    leg.need(factor <= 2 * (1 + length * 2 ** (c0 - 2)), 'small eps cap', word, c0)
                    cap_small += 1
    # contracting witness stays outside the clause
    if mutant != 'ktail_contract':
        leg.need(3 ** 1 - 2 ** 2 < 0)
        leg.need(run_word(1, (2,) * 10, 1) is not None)
    return leg.checks, (
        f'{tested} expanding-run followers (letters through 6, k through 7), '
        f'{div_tested} exact-rational DIV instances, '
        f'{cap_general} general + {cap_small} {{1,2}} subcritical cap checks'
    )


# ---------------------------------------------------------------------------
# Leg 7: F1 identity weld, via iterated modular end classes.


def modular_end_class(word, depth):
    """gamma_w mod 3^depth by stepwise map application (plus map)."""

    mod = 3**depth
    g = 0
    for a in word:
        g = (3 * g + 1) * pow(2**a, -1, mod) % mod
    return g


def leg_f1(quick, rng, mutant=None):
    leg = Leg()
    limit = 12 if quick else 40
    points = 0
    for k1 in range(1, limit + 1):
        for_min = []
        rep_min = []
        for k2 in range(0, limit + 1):
            word = (1, 2) * k1 + (2,) + (1, 2) * k2
            g = k1 + k2
            tau = 2 * g + 1
            leg.need(budgets(word)[-1] == 3 * g + 2, 'A_w = 3g+2', k1, k2)
            mod = 3**tau
            m_w = modular_end_class(word, tau)
            leg.need(m_w != 0, 'unit end class', k1, k2)
            # cross-check the two computation routes agree
            leg.need(m_w == end_class(word, 1, tau), 'route agreement', k1, k2)
            e = 2 * k2 + 1
            d = 3 * k2 + 1
            cond = 3 ** (2 * (k2 if mutant == 'f1' else k1))
            m_val = pow(2, -d, cond) if cond > 1 else 1
            # congruence, integer identity, and the exact deficiency identity
            leg.need((m_w + 5 - 3**e * m_val) % mod == 0, 'F1 congruence', k1, k2)
            leg.need(m_w + 5 == 3**e * m_val, 'F1 integer identity', k1, k2)
            # deficiency display, exponentiated: (m+5) 3^{2k1} == M 3^{tau}
            leg.need((m_w + 5) * 3 ** (2 * k1) == m_val * 3**tau, 'deficiency identity', k1, k2)
            # coset data: M 2 8^{k2} == 1 and M in 4<8> (cubes-subgroup test)
            real_cond = 3 ** (2 * k1)
            m_true = pow(2, -d, real_cond)
            leg.need(m_true * 2 * pow(8, k2, real_cond) % real_cond == 1, 'M = 2^{-1}8^{-k2}')
            probe = m_true * pow(4, -1, real_cond) % real_cond
            leg.need(pow(probe, 2 * 3 ** (2 * k1 - 2), real_cond) == 1,
                     'M in 4<8>', k1, k2)
            for_min.append(Fraction(m_w + 5, 3**e))
            rep_min.append(m_val)
            points += 1
        # the coset-segment minimum identity over the whole grid and subsegments
        leg.need(min(for_min) == min(rep_min), 'segment minimum', k1)
        lo = rng.randint(0, limit // 2)
        hi = rng.randint(lo, limit)
        leg.need(min(for_min[lo:hi + 1]) == min(rep_min[lo:hi + 1]), 'subsegment minimum', k1)
    return leg.checks, f'{points} F1 points, k1 through {limit}, k2 from 0 through {limit}'


# ---------------------------------------------------------------------------
# Driver.

LEGS = [
    ('algebra', leg_algebra),
    ('npt', leg_npt),
    ('cycles', leg_cycles),
    ('census', leg_census),
    ('btf', leg_btf),
    ('ktail_div', leg_ktail_div),
    ('f1', leg_f1),
]

MUTANTS = [
    ('algebra', 'algebra', 'swapped composition carry'),
    ('npt', 'npt', 'floor with signed c_P instead of |c_P|'),
    ('cycles', 'cycles', 'fixed point perturbed by one'),
    ('census', 'census', 'expected minus census without (5,7)'),
    ('btf', 'btf', 'U_k folded over the pivot multiplicity'),
    ('ktail_div', 'ktail_contract', 'contracting period (2) fed to the expanding gate'),
    ('ktail_div', 'ktail_div', 'W over-claimed as a multiple of 3^{Lambda+1}'),
    ('f1', 'f1', 'conductor 3^{2k2} in place of 3^{2k1}'),
]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quick', action='store_true', help='reduced bounds')
    parser.add_argument('--falsify', action='store_true',
                        help='run one deliberate mutant per leg; pass iff every mutant is caught')
    parser.add_argument('--seed', type=int, default=0x1548)
    args = parser.parse_args()

    mode = 'quick' if args.quick else 'full'
    if args.falsify:
        print('falsification demonstration, mode=quick (mutants always run at quick bounds)')
        caught = 0
        for leg_name, mutant, description in MUTANTS:
            fn = dict(LEGS)[leg_name]
            rng = random.Random(args.seed)
            try:
                fn(True, rng, mutant=mutant)
            except (AssertionError, ValueError) as error:
                context = repr(error)
                print(f'  [caught] {leg_name}: {description} -> {context[:100]}')
                caught += 1
            else:
                print(f'  [MISSED] {leg_name}: {description} passed undetected')
        print(f'{caught}/{len(MUTANTS)} mutants caught')
        sys.exit(0 if caught == len(MUTANTS) else 1)

    print(f'independent L548 harness, mode={mode}, seed={args.seed:#x}')
    total = 0
    failures = 0
    for name, fn in LEGS:
        rng = random.Random(args.seed)
        try:
            checks, detail = fn(args.quick, rng)
        except (AssertionError, ValueError) as error:
            failures += 1
            print(f'  [FAIL] {name}: {error!r}')
        else:
            total += checks
            print(f'  [ok] {name}: {checks} checks; {detail}')
    print(f'{total} exact checks passed, {failures} legs failed, mode={mode}')
    sys.exit(1 if failures else 0)


if __name__ == '__main__':
    main()
