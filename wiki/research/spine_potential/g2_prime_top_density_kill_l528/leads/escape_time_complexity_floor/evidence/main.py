"""Exact-arithmetic battery for the escape-time complexity floor.

Evidence, not proof.  It checks, in exact integer arithmetic only:

* the factor/residue identification  (equal length-N factors <=> equal
  residues mod 2^N) on real shortcut-T orbit prefixes with distinct values;
* the ESCAPE FLOOR  p_w(N) >= tau(N),  tau(N) = min{ j : x_j + 1 > 2^N },
  by certifying that the length-N factors at positions 0..tau(N)-1 are
  pairwise distinct;
* its SHARPNESS: position tau(N) does collide with an earlier one, so the
  cutoff cannot be moved up by one in general;
* DOMINANCE over the kappa floor  1 + floor((N-C)/alpha)  of the constant-
  seam dossier, with the measured slack;
* the COUNTING form  p_w(N) >= (J+1) / ceil(X_J / 2^N)  for arbitrary J;
* the exact pole identity  (x_j + 1) * 2^j = (x_0 + 1) * 3^{O_j} * Q_j;
* repair controls for the CAP quantifier, memberwise transport, and the
  Theorem-B convention 1/0=+infinity;
* the bounded-depth growth ceiling table, by integer power comparisons;
* the FINITE FORM: LEMMA Q's explicit correction bound
  1 <= Q_j,  Q_j^2 <= 2 E_j + 1  (with Q_j = 1 attained and Q_j > 2
  witnessed, so no constant replaces the square root), the DOMINATION step
  (r-th smallest distinct even value >= 2r), the WORST-CASE SHARPNESS
  (2E+3)/3 <= W_E^2 <= 2E+1 for W_E = prod (1 + 1/(2m+1)), the TWO-SIDED
  EXCHANGE (U_0 3^O_j)^2 <= (U_j 2^j)^2 <= (U_0 3^O_j)^2 (2 E_j + 1), the
  word-intrinsic FINITE FLOOR criterion ((U_0 3^O_i)^2 (2j+1) <= 4^{n+i}
  for all i <= j forces max_{i<=j}(x_i+1) <= 2^n, hence p_w(n) >= j+1),
  the sharp BOUNDED-DEPTH BUDGET (A+1) O_j <= A (j+1) with equality
  witnessed, and the A = 1 EXTINCTION bound 4*4^j <= 3 U_0^2 3^j (2j+1).

No floating point anywhere.  Stdlib only.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from pathlib import Path


def t_plus(n: int) -> int:
    """Return one shortcut Collatz step T(n)."""
    return (3 * n + 1) // 2 if n & 1 else n // 2


def pre_repeat_orbit(seed: int, max_steps: int) -> tuple[list[int], list[int]]:
    """Shortcut-T states up to the first repeat, and the parity word."""
    states = [seed]
    bits: list[int] = []
    seen = {seed}
    for _ in range(max_steps):
        bits.append(states[-1] & 1)
        nxt = t_plus(states[-1])
        if nxt in seen:
            break
        states.append(nxt)
        seen.add(nxt)
    if len(bits) >= len(states):
        bits.pop()
    if len(bits) + 1 != len(states):
        raise AssertionError('bits/states length mismatch')
    if len(states) != len(set(states)):
        raise AssertionError('prefix values must be distinct')
    return states, bits


def kappa_floor(seed: int, n: int) -> int:
    """1 + max{ m >= 0 : (seed+1) 3^m <= 2^(n+m) }, or 0 when none.

    This is the dossier's floor  1 + floor((N - C)/alpha),  C = log2(seed+1),
    written as an exact integer power comparison.
    """
    m = -1
    candidate = 0
    while (seed + 1) * 3**candidate <= 2 ** (n + candidate):
        m = candidate
        candidate += 1
        if candidate > 4096:
            # Fail loudly: this helper's contract is the exact floor, and a
            # capped value (e.g. 4097 where the exact answer is 17093 at
            # (2, 10000)) must never be returned as if certified.
            raise AssertionError(
                f'kappa_floor(seed={seed}, n={n}) exceeded the iteration cap; '
                'result would be uncertified'
            )
    return m + 1


def escape_time(states: list[int], n: int) -> int | None:
    """min{ j : states[j] + 1 > 2^n }, or None if the prefix never escapes."""
    bound = 2**n
    for j, x in enumerate(states):
        if x + 1 > bound:
            return j
    return None


def factor_leg(max_seed: int, max_steps: int, max_n: int) -> dict[str, int]:
    """Run factor/residue identification, escape floor, dominance, and counting checks."""
    identification_checks = 0
    identification_failures = 0
    escape_windows = 0
    distinct_prefix_factors = 0
    dominance_checks = 0
    dominance_failures = 0
    strict_dominance = 0
    ratios: list[tuple[int, int]] = []  # (tau, kappa_floor) per escape window
    sharpness_witnesses = 0
    counting_checks = 0
    counting_failures = 0

    for seed in range(2, max_seed + 1):
        states, bits = pre_repeat_orbit(seed, max_steps)
        if len(bits) < 4:
            continue

        for n in range(1, max_n + 1):
            positions = range(0, len(bits) - n + 1)
            if len(bits) - n + 1 <= 0:
                break

            # (1) factor <-> residue identification on this prefix.
            factor_of = {}
            residue_of = {}
            for p in positions:
                factor_of[p] = tuple(bits[p : p + n])
                residue_of[p] = states[p] % 2**n
            for p in positions:
                for q in positions:
                    if q <= p:
                        continue
                    same_factor = factor_of[p] == factor_of[q]
                    same_residue = residue_of[p] == residue_of[q]
                    if same_factor != same_residue:
                        identification_failures += 1
                    identification_checks += 1

            # (2) escape floor: factors at 0..tau-1 are pairwise distinct.
            tau = escape_time(states, n)
            if tau is None or tau < 1:
                continue
            # Need n letters available from position tau-1.
            if tau - 1 + n > len(bits):
                continue
            escape_windows += 1
            prefix_factors = {factor_of[p] for p in range(tau)}
            if len(prefix_factors) != tau:
                raise AssertionError((seed, n, tau))
            distinct_prefix_factors += tau

            # (3) dominance over the dossier's kappa floor.
            kf = kappa_floor(seed, n)
            dominance_checks += 1
            if tau < kf:
                dominance_failures += 1
            if tau > kf:
                strict_dominance += 1
            if kf > 0:
                ratios.append((tau, kf))

            # (4) sharpness: does position tau collide with an earlier one?
            if tau + n <= len(bits):
                if factor_of[tau] in prefix_factors:
                    sharpness_witnesses += 1

            # (5) counting form, at the full available J.
            j_max = len(bits) - n
            x_max = max(states[: j_max + 1])
            cap = -(-x_max // 2**n)  # ceil
            distinct = len({factor_of[p] for p in range(j_max + 1)})
            counting_checks += 1
            if distinct * cap < j_max + 1:
                counting_failures += 1

    if identification_failures != 0:
        raise AssertionError(f'identification failures: {identification_failures}')
    if dominance_failures != 0:
        raise AssertionError(f'dominance failures: {dominance_failures}')
    if counting_failures != 0:
        raise AssertionError(f'counting failures: {counting_failures}')
    if escape_windows <= 0:
        raise AssertionError('no escape windows tested')
    if strict_dominance <= 0:
        raise AssertionError('no strict dominance witnesses')
    if sharpness_witnesses <= 0:
        raise AssertionError('no sharpness witnesses')

    # The ratio tau/kappa_floor, reported so that a trivial window (kappa
    # floor 1, i.e. N barely above C) cannot flatter the measurement: the
    # median over all windows, and the median over the deep windows only.
    def median_x1000(pairs: list[tuple[int, int]]) -> int:
        scaled = sorted(1000 * t // k for t, k in pairs)
        return scaled[len(scaled) // 2] if scaled else 0

    deep = [(t, k) for t, k in ratios if k >= 8]
    if not deep:
        raise AssertionError('no window with a nontrivial kappa floor')
    return {
        'factor_residue_identification_checks': identification_checks,
        'factor_residue_identification_failures': identification_failures,
        'escape_windows': escape_windows,
        'distinct_prefix_factors_certified': distinct_prefix_factors,
        'kappa_dominance_checks': dominance_checks,
        'kappa_dominance_failures': dominance_failures,
        'strictly_above_kappa_floor': strict_dominance,
        'median_tau_over_kappa_floor_x1000': median_x1000(ratios),
        'deep_windows_kappa_floor_ge_8': len(deep),
        'median_deep_tau_over_kappa_floor_x1000': median_x1000(deep),
        'max_kappa_floor_window_tau': max(deep, key=lambda p: p[1])[0],
        'max_kappa_floor_window_floor': max(deep, key=lambda p: p[1])[1],
        'cutoff_sharpness_witnesses': sharpness_witnesses,
        'counting_form_checks': counting_checks,
        'counting_form_failures': counting_failures,
    }


def pole_identity_leg(max_seed: int, max_steps: int) -> dict[str, int]:
    """(x_j + 1) 2^j = (x_0 + 1) 3^{O_j} Q_j, exactly, with Q_j >= 1."""
    checks = 0
    q_below_one = 0
    for seed in range(2, max_seed + 1):
        states, bits = pre_repeat_orbit(seed, max_steps)
        odd = 0
        q = Fraction(1)
        for j, bit in enumerate(bits):
            u = states[j] + 1
            if bit:
                odd += 1
            else:
                q *= 1 + Fraction(1, u)
            lhs = Fraction(states[j + 1] + 1) * 2 ** (j + 1)
            rhs = Fraction(seed + 1) * 3**odd * q
            if lhs != rhs:
                raise AssertionError((seed, j))
            checks += 1
            if q < 1:
                q_below_one += 1
    if checks <= 0:
        raise AssertionError('no pole identity checks executed')
    if q_below_one != 0:
        raise AssertionError(f'q_below_one={q_below_one}')
    return {'pole_identity_checks': checks, 'q_below_one': q_below_one}


def bounded_depth_leg() -> dict[str, str]:
    """Growth ceiling g <= (A/(A+1)) log2 3 - 1 and the floor slope 1/g.

    Certified by integer power comparisons only:
      g < p/q   <=>   3^(A q) < 2^((A+1)(q + p))
    """
    out: dict[str, str] = {}
    for a in (1, 2, 3, 5, 10):
        # Find the least integer numerator p (over q = 10**4) with g < p/q.
        q = 10**4
        lo, hi = -q, 2 * q
        while lo < hi:
            mid = (lo + hi) // 2
            if 3 ** (a * q) < 2 ** ((a + 1) * (q + mid)):
                hi = mid
            else:
                lo = mid + 1
        # g < lo/q, and (for lo > 0) the slope 1/g > q/lo.
        if lo <= 0:
            out[f'A{a}_growth_ceiling_lt'] = f'{lo}/{q} (nonpositive: no divergence)'
        else:
            out[f'A{a}_growth_ceiling_lt'] = f'{lo}/{q}'
            out[f'A{a}_complexity_slope_gt'] = f'{q}/{lo}'
        if not (3 ** (a * q) < 2 ** ((a + 1) * (q + lo))):
            raise AssertionError(f'upper bound failed for A={a}, lo={lo}')
        if 3 ** (a * q) < 2 ** ((a + 1) * (q + lo - 1)):
            raise AssertionError(f'minimality failed for A={a}, lo={lo}')
    return out


def v2(n: int) -> int:
    """Return the 2-adic valuation of positive integer ``n``."""
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def per_prefix_legs(seeds: list[int], max_steps: int) -> dict[str, int]:
    """Verify Lemma Q, domination, two-sided exchange, budget, and A=1 extinction."""
    lemma_q_checks = 0
    q_equals_one_witnesses = 0
    q_gt_2_witnesses = 0
    max_q_x1000 = 0
    domination_checks = 0
    exchange_checks = 0
    budget_checks = 0
    budget_equality_witnesses = 0
    extinction_checks = 0
    max_all_depth1_prefix = 0

    for seed in seeds:
        states, bits = pre_repeat_orbit(seed, max_steps)
        u0 = seed + 1

        # Incremental word data.
        odd = 0
        evens_seen: list[int] = []
        q = Fraction(1)
        max_t = 0  # maximal t-value among odd states seen so far
        depth1_len = None  # length of the maximal all-depth-1 prefix
        for j, bit in enumerate(bits):
            x = states[j]
            if bit:
                odd += 1
                t = v2(x + 1)
                if t > max_t:
                    max_t = t
                if t >= 2 and depth1_len is None:
                    depth1_len = j
            else:
                evens_seen.append(x)
                q *= 1 + Fraction(1, x + 1)

            jj = j + 1  # letters consumed
            e_count = len(evens_seen)
            uj = states[jj] + 1

            # LEMMA Q, Fraction form.
            if q < 1:
                raise AssertionError((seed, jj))
            if q * q > 2 * e_count + 1:
                raise AssertionError((seed, jj))
            lemma_q_checks += 1
            if q == 1:
                q_equals_one_witnesses += 1
            if q > 2:
                q_gt_2_witnesses += 1
            scaled = (1000 * q.numerator) // q.denominator
            if scaled > max_q_x1000:
                max_q_x1000 = scaled

            # TWO-SIDED EXCHANGE, pure integers.
            lhs = (u0 * 3**odd) ** 2
            mid = (uj * 2**jj) ** 2
            if not (lhs <= mid <= lhs * (2 * e_count + 1)):
                raise AssertionError((seed, jj))
            exchange_checks += 1

            # BOUNDED-DEPTH BUDGET, sharp form.
            if max_t >= 1:
                if (max_t + 1) * odd > max_t * (jj + 1):
                    raise AssertionError((seed, jj))
                budget_checks += 1
                if (max_t + 1) * odd == max_t * (jj + 1):
                    budget_equality_witnesses += 1

        # DOMINATION: r-th smallest distinct even value >= 2r.
        for r, val in enumerate(sorted(evens_seen), start=1):
            if val < 2 * r:
                raise AssertionError((seed, r, val))
            domination_checks += 1

        # A = 1 EXTINCTION: the all-depth-1 prefix obeys the explicit bound.
        if depth1_len is None:
            depth1_len = len(bits)
        if depth1_len > max_all_depth1_prefix:
            max_all_depth1_prefix = depth1_len
        if 4 * 4**depth1_len > 3 * u0 * u0 * 3**depth1_len * (2 * depth1_len + 1):
            raise AssertionError((seed, depth1_len))
        extinction_checks += 1

    if lemma_q_checks <= 0:
        raise AssertionError('no Lemma Q checks executed')
    if q_equals_one_witnesses <= 0:
        raise AssertionError('lower constant never attained')
    if q_gt_2_witnesses <= 0:
        raise AssertionError('no witness against a constant bound')
    if budget_equality_witnesses <= 0:
        raise AssertionError('sharp budget never attained')
    return {
        'lemma_q_checks': lemma_q_checks,
        'q_equals_one_witnesses': q_equals_one_witnesses,
        'q_gt_2_witnesses': q_gt_2_witnesses,
        'max_q_x1000': max_q_x1000,
        'domination_checks': domination_checks,
        'two_sided_exchange_checks': exchange_checks,
        'bounded_depth_budget_checks': budget_checks,
        'budget_equality_witnesses': budget_equality_witnesses,
        'extinction_checks': extinction_checks,
        'max_all_depth1_prefix': max_all_depth1_prefix,
    }


def worst_case_leg(max_e: int) -> dict[str, int]:
    """(2E+3)/3 <= W_E^2 <= 2E+1 for the extremal configuration 2,4,...,2E."""
    checks = 0
    w = Fraction(1)
    for e in range(1, max_e + 1):
        w *= 1 + Fraction(1, 2 * e + 1)
        ww = w * w
        if ww > 2 * e + 1:
            raise AssertionError(e)
        if 3 * ww < 2 * e + 3:
            raise AssertionError(e)
        checks += 1
    if checks != max_e:
        raise AssertionError(f'expected {max_e} checks, got {checks}')
    return {'worst_case_sharpness_checks': checks}


def finite_floor_leg(
    seeds: list[int],
    max_steps: int,
    max_n: int,
) -> dict[str, int]:
    """Check the word-side finite floor criterion against value-side heights.

    Verifies that ``(U_0 3^{O_i})^2 (2j+1) <= 4^{n+i}`` for all ``i <= j``
    forces ``max_{i<=j} (x_i + 1) <= 2^n``.
    """
    criteria_certified = 0
    floors_certified = 0
    escaped_ratios: list[tuple[int, int]] = []  # (tau, j*+1), escape observed
    capped_windows = 0  # no escape within the prefix

    for seed in seeds:
        states, bits = pre_repeat_orbit(seed, max_steps)
        u0 = seed + 1
        # R_i = (U_0 3^{O_i})^2 / 4^i as a Fraction; criterion at (j):
        # max_{i<=j} R_i <= 4^n / (2j+1).
        r_running: list[Fraction] = []
        odd = 0
        r_max = Fraction((u0 * 3**odd) ** 2, 1)  # i = 0 term
        r_running.append(r_max)
        for j, bit in enumerate(bits):
            if bit:
                odd += 1
            r_i = Fraction((u0 * 3**odd) ** 2, 4 ** (j + 1))
            r_max = max(r_max, r_i)
            r_running.append(r_max)

        for n in range(1, max_n + 1):
            bound = 4**n
            j_star = -1
            for j in range(len(states)):
                if r_running[j] * (2 * j + 1) <= bound:
                    j_star = j
                else:
                    break
            if j_star < 1:
                continue
            criteria_certified += 1
            height_ok = max(states[i] + 1 for i in range(j_star + 1)) <= 2**n
            if not height_ok:
                raise AssertionError((seed, n, j_star))
            floors_certified += 1
            # Measured conservatism: actual escape time vs certified floor,
            # reported only where the escape is observed inside the prefix
            # (a capped window has tau = certified floor = prefix length by
            # construction and would flatter the ratio).
            tau = next((i for i, x in enumerate(states) if x + 1 > 2**n), None)
            if tau is None:
                capped_windows += 1
            else:
                escaped_ratios.append((tau, j_star + 1))

    if floors_certified != criteria_certified:
        raise AssertionError((floors_certified, criteria_certified))
    if floors_certified <= 0:
        raise AssertionError('no finite floors certified')
    if not escaped_ratios:
        raise AssertionError('no escape observed inside any certified window')
    scaled = sorted(1000 * t // f for t, f in escaped_ratios)
    median_ratio = scaled[len(scaled) // 2]
    return {
        'finite_floor_criteria_certified': criteria_certified,
        'finite_floor_heights_certified': floors_certified,
        'escaped_windows': len(escaped_ratios),
        'capped_windows': capped_windows,
        'median_tau_over_certified_floor_x1000_escaped': median_ratio,
    }


def render(name: str, values: dict[str, int | str]) -> list[str]:
    """Render one named output section as key=value lines."""
    lines = [f'[{name}]']
    lines.extend(f'{k}={v}' for k, v in values.items())
    return lines


def repair_controls_leg() -> dict[str, int | str]:
    """Exact controls for the repaired CAP and family/member boundary."""
    # Phi(n)=2^(1+n/4), p(K)=2^K at (gamma,h,K)=(1/4,1,1); fourth powers stay
    # in integers: Phi(p(1))^4 = 2^(4(1+p(1)/4)) against (2^1+2)^4.
    cap_exponent = 4 * (1 + Fraction(1, 4) * 2**1)
    if cap_exponent.denominator != 1:
        raise AssertionError(f'non-integer cap exponent: {cap_exponent}')
    cap_lhs = 2**cap_exponent.numerator
    cap_rhs = (2**1 + 2) ** 4
    if cap_lhs >= cap_rhs:  # the every-K claim fails at K=1
        raise AssertionError((cap_lhs, cap_rhs))
    boundary_lhs = 2 ** (2**1)  # Phi(n)=2^n at n=p(1)=2^1
    boundary_rhs = 2**1 + 2
    if boundary_lhs != boundary_rhs:  # strict boundary mutation
        raise AssertionError((boundary_lhs, boundary_rhs))
    period = '10' + '110' * 3
    if not (len(period) == 11 and period.count('1') == 7):
        raise AssertionError(f'unexpected period: {period}')
    if 3 ** period.count('1') <= 2 ** len(period):
        raise AssertionError('period not supercritical')
    for k in range(1, 40):
        cyclic = period * (k // len(period) + 2)
        if len({cyclic[i : i + k] for i in range(len(period))}) > 11:
            raise AssertionError(f'periodic complexity exceeded 11 at k={k}')
    return {
        'cap_every_K_counterexample_fourth_power_lhs': cap_lhs,
        'cap_every_K_counterexample_fourth_power_rhs': cap_rhs,
        'cap_strict_boundary': f'{boundary_lhs}={boundary_rhs}',
        'period_length': 11,
        'period_ones': 7,
        'period_complexity_upper_bound': 11,
        'G_zero_convention': '1/0=+infinity',
        'surviving_cap': 'eventual finite localization only',
    }


def main() -> int:
    """Run all escape-time complexity floor legs and write the summary output."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        '--output',
        type=Path,
        default=Path(__file__).parent / 'output' / 'main.out',
    )
    parser.add_argument('--max-seed', type=int, default=120)
    parser.add_argument('--max-steps', type=int, default=200)
    parser.add_argument('--max-n', type=int, default=14)
    parser.add_argument('--finite-max-seed', type=int, default=300)
    parser.add_argument('--finite-max-steps', type=int, default=400)
    parser.add_argument('--max-worst-e', type=int, default=2000)
    parser.add_argument(
        '--extra-seeds',
        type=str,
        default='1048577,1073741851,847288609443',
        help='comma-separated large seeds joined to the finite-form sweep',
    )
    args = parser.parse_args()

    finite_seeds = list(range(2, args.finite_max_seed + 1))
    finite_seeds += [int(s) for s in args.extra_seeds.split(',') if s]

    sections: list[tuple[str, dict[str, int | str]]] = [
        ('factor_and_escape', factor_leg(args.max_seed, args.max_steps, args.max_n)),
        ('pole_identity', pole_identity_leg(args.max_seed, args.max_steps)),
        ('bounded_depth', bounded_depth_leg()),
        (
            'finite_form_prefix_legs',
            per_prefix_legs(finite_seeds, args.finite_max_steps),
        ),
        ('worst_case_sharpness', worst_case_leg(args.max_worst_e)),
        (
            'finite_floor',
            finite_floor_leg(finite_seeds, args.finite_max_steps, args.max_n),
        ),
        ('repair_controls', repair_controls_leg()),
    ]
    lines = ['OVERALL=PASS']
    for name, values in sections:
        lines.append('')
        lines.extend(render(name, values))
    text = '\n'.join(lines) + '\n'
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(text, encoding='utf-8')
    print(text, end='')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
