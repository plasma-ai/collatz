"""Check signed tail combinations, three-coordinate minors and inverse norms.

Four literal natural-prefix combinations include a zero formal relation.
Nine trace minors reuse the exact companion polynomial inputs. A 38-row
literal ramp checks the real and integer-weighted inverse recurrences and
one stronger rank-dependent residue comparison. All arithmetic is exact;
the infinite identities and failures have written author proofs. These
finite controls establish no natural H1 exclusion or universal upper bound.
"""

from __future__ import annotations

import json
from fractions import Fraction
from math import gcd, prod
from pathlib import Path

from util.companion_checks import (
    evaluation,
    exact_determinant,
    hankel_odd,
    multiply,
    require,
    v2,
    v3,
    zero_coefficients,
)
from util.depth_checks import interpolation_coefficients, residual, step

from tools import Checker


def orbit_prefix(seed: int, length: int) -> tuple[list[int], list[int], list[int]]:
    """Return actual endpoints, prefix zero counts and literal coefficients."""
    require(seed > 0 and length >= 0, 'joint natural prefix domain')
    states, zeros, coefficients = [seed], [0], []
    for _ in range(length):
        x, z = states[-1], zeros[-1]
        coefficients.append(0 if x % 2 else 3**z)
        zeros.append(z + 1 - x % 2)
        states.append(step(x))
    return states, zeros, coefficients


def add_shift(target: list[int], source: list[int], shift: int, scale: int) -> None:
    """Add a scaled monomial multiple without truncating a nonzero term."""
    for j, value in enumerate(source):
        if value:
            require(j + shift < len(target), 'joint polynomial degree bound')
            target[j + shift] += scale * value


def check_joint_combinations(checks: Checker, items: list[dict]) -> None:
    """Compare directly constructed polynomials with the exact content formula."""
    require(
        [(item['seed'], item['times']) for item in items]
        == [(6, [1]), (25, [0, 2]), (27, [1, 5, 9]), (25, [0, 2])],
        'declared signed tail controls',
    )
    nonzero, zero = 0, 0
    for item in items:
        seed, times, d = item['seed'], item['times'], item['degree']
        m, p, qs = item['contact'], item['numerator'], item['denominators']
        t, degree = max(times), max(times) + d
        require(m == d + 1 and len(qs) == len(times), 'joint contact and arity')
        require(len(p) == d + 1 and all(len(q) == d + 1 for q in qs), 'joint degrees')
        states, zeros, c = orbit_prefix(seed, t + m + 2)
        local_residual = [-value for value in p] + [0] * (m + 2)
        pp, qq = [0] * (degree + 1), [0] * (degree + 1)
        add_shift(pp, p, t, 3 ** zeros[t])
        for ti, qi in zip(times, qs, strict=True):
            local = zero_coefficients({'family': 'natural', 'seed': states[ti]}, m)
            require(
                all(
                    c[ti + k] == 3 ** zeros[ti] * value for k, value in enumerate(local)
                ),
                'literal shifted coefficients',
            )
            product = multiply(qi, local)
            for k in range(m):
                local_residual[k] += product[k]
            scale = 3 ** (zeros[t] - zeros[ti])
            add_shift(qq, qi, t - ti, scale)
            if ti:
                add_shift(pp, multiply(qi, c[:ti]), t - ti, scale)
        require(not any(local_residual[:m]), 'complete local linear contact')
        global_residual = multiply(qq, c)
        for k, value in enumerate(pp):
            global_residual[k] -= value
        require(not any(global_residual[: t + m]), 'complete transported contact')

        bs = [evaluation(qi, d) for qi in qs]
        e = evaluation(p, d) + sum(
            (states[ti] + 1) * bi for ti, bi in zip(times, bs, strict=True)
        )
        hh = sum(
            3 ** (ti - zeros[ti]) * 2 ** (t - ti) * bi
            for ti, bi in zip(times, bs, strict=True)
        )
        theta = 2 * sum(p) + sum(map(sum, qs))
        av, bv, trace = (
            evaluation(pp, degree),
            evaluation(qq, degree),
            2 * sum(pp) + sum(qq),
        )
        require(
            [av, bv]
            == [3 ** zeros[t] * (2**t * e - (seed + 1) * hh), 3 ** zeros[t] * hh],
            'joint evaluated-coordinate identity',
        )
        require(trace == 3 ** zeros[t] * theta, 'joint trace identity')
        require(e % 2**m == 0, 'joint natural target contact')
        common = gcd(av, bv)
        require(common == 3 ** zeros[t] * gcd(2**t * e, hh), 'full joint content')
        primitive = [av // common, bv // common] if common else [0, 0]
        observed = {
            'zeros': zeros[t],
            'E': e,
            'H': hh,
            'theta': theta,
            'values': [av, bv],
            'content': common,
            'primitive_values': primitive,
            'trace': trace,
        }
        require(observed == item['expected'], 'retained signed joint witness')
        if common:
            nonzero += 1
            require(
                primitive[0] + (seed + 1) * primitive[1]
                == 2**t * e // gcd(2**t * e, hh),
                'same primitive target value',
            )
        else:
            zero += 1
            require(
                not any(pp) and not any(qq), 'formal zero relation is not a certificate'
            )
    require((nonzero, zero) == (3, 1), 'nonzero and zero joint coverage')
    checks.check(
        'signed joint-tail content',
        True,
        'three nonzero controls and one zero relation',
    )


def check_trace_minors(checks: Checker, controls: list[dict], assets: Path) -> None:
    """Check the factorization by independent polynomial and matrix arithmetic."""
    pairs = json.loads((assets / 'companion_pairs.json').read_text())['witnesses']
    require(len(controls) == len(pairs) == 9, 'declared three-coordinate coverage')
    for control, item in zip(controls, pairs, strict=True):
        r, h = item['order'], item['denominator']
        m = 2 * r - 1
        require(
            (control['family'], control['seed'], control['order'])
            == (item['family'], item.get('seed'), r),
            'trace minor input identity',
        )
        p0, q0 = item['polynomials'][0]
        p1, q1 = item['polynomials'][1]
        c = zero_coefficients(item, 2 * r + 1)
        require(h % 2 == 1 and hankel_odd(c, r), 'odd Hankel construction premise')
        cross = [a - b for a, b in zip(multiply(p0, q1), multiply(p1, q0), strict=True)]
        require(cross == [0] * m + [h * h], 'original exact monomial minor')
        alpha, beta = q0[r], q1[r]
        require(alpha != 0 or beta != 0, 'nonzero leading denominator pair')
        cp = [beta * p0[k] - alpha * p1[k] for k in range(r)]
        cq = [beta * q0[k] - alpha * q1[k] for k in range(r + 1)]
        require(cq[-1] == 0, 'degree lowering at polynomial level')
        gc = gcd(*cp, *cq)
        require(gc > 0, 'nonzero degree-lowered pair')
        cp, cq = [v // gc for v in cp], [v // gc for v in cq[:-1]]
        ep, eq = (p0, q0) if alpha else (p1, q1)
        kc = (alpha if alpha else beta) * h * h
        require(kc % gc == 0, 'integral monomial coefficient after polynomial content')
        kappa = kc // gc
        left, right = multiply(cp, eq), multiply(ep, cq)
        right += [0] * (len(left) - len(right))
        require(
            [a - b for a, b in zip(left, right, strict=True)] == [0] * m + [kappa],
            'degree-lowered exact monomial minor',
        )
        constructed = [(cp, cq), ([0, *cp], [0, *cq]), (ep, eq)]
        rows = []
        for p, q in constructed:
            error = multiply(q, c)
            for k, value in enumerate(p):
                error[k] -= value
            require(not any(error[:m]), 'complete three-row contact')
            rows.append([evaluation(p, r), evaluation(q, r), 2 * sum(p) + sum(q)])
        tau = 2 * sum(cp) + sum(cq)
        determinant = exact_determinant(rows)
        require(determinant == -(2**m) * kappa * tau, 'mixed determinant factorization')
        contents = [gcd(*row) for row in rows]
        require(all(contents), 'nonzero evaluated rows')
        primitive = [
            [value // g for value in row] for row, g in zip(rows, contents, strict=True)
        ]
        value = exact_determinant(primitive)
        require(
            value * prod(contents) == determinant, 'complete evaluated row contents'
        )
        require(value != 0, 'retained trace minor is nonzero')
        require(
            v2(value) == m + v2(kappa) + v2(tau) - sum(map(v2, contents)),
            'exact primitive binary content',
        )
        require(
            v3(value) == v3(kappa) + v3(tau) - sum(map(v3, contents)),
            'exact primitive ternary content',
        )
        core = abs(value) // (2 ** v2(value) * 3 ** v3(value))
        require(core > 0 and gcd(core, 6) == 1, 'fully stripped integer determinant')
        observed = {
            'family': item['family'],
            'seed': item.get('seed'),
            'order': r,
            'coefficient_content': gc,
            'kappa': kappa,
            'trace': tau,
            'row_contents': contents,
            'primitive_determinant': value,
            'v2': v2(value),
            'v3': v3(value),
            'core': core,
        }
        require(observed == control, 'retained trace determinant witness')
        if item['family'] == 'natural':
            target_rows = [[a + (item['seed'] + 1) * b, b, tr] for a, b, tr in rows]
            require(
                all(row[0] % 2**m == 0 for row in target_rows), 'natural column divisor'
            )
            require(
                exact_determinant(target_rows) == determinant,
                'same integer after target substitution',
            )
    checks.check(
        'three-coordinate trace minors',
        True,
        'nine full contents and exact factorizations',
    )


def check_inverse_weights(checks: Checker, item: dict, assets: Path) -> None:
    """Check the two norms on independently reconstructed literal ramp rows."""
    n, start = item['count'], item['start_depth']
    require((start, n) == (5, 38), 'declared inverse coverage')
    depths = list(range(start, start + n))
    starts = [6 * i + i * (i - 1) // 2 for i in range(n)]
    c = zero_coefficients({'family': 'ramp'}, starts[-1] + depths[-1] + 1)
    require(
        all(
            c[t + k] % 3**i == 0
            for i, t in enumerate(starts)
            for k in range(depths[-1] + 1)
        ),
        'exact restart of literal ternary coefficients',
    )
    coefficients = [
        [c[t + k] // 3**i for k in range(depths[-1] + 1)] for i, t in enumerate(starts)
    ]
    rr = residual(coefficients, depths)
    cc = interpolation_coefficients(rr, depths)
    require(
        all(value % 2**i == 0 for i, value in enumerate(cc)),
        'exact binary normalization of inverse coefficients',
    )
    q = Fraction(2, 3)
    aa = [Fraction(v, 3**i) for i, v in enumerate(cc)]
    bb = [v // 2**i for i, v in enumerate(cc)]
    real = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    integer = [[0] * n for _ in range(n)]
    covered = 0
    for i in range(n):
        require(coefficients[i][depths[i]] == 1, 'literal inverse diagonal')
        for j in range(i + 1, n):
            interval = range(depths[j - 1] + 1, depths[j] + 1)
            real[i][j] = sum(
                coefficients[i][k] * q ** (k - depths[i]) for k in interval
            )
            integer[i][j] = sum(
                coefficients[i][k] * 2 ** (k - depths[i] + i - j) * 3 ** (depths[j] - k)
                for k in interval
            )
            require(
                real[i][j]
                == Fraction(rr[i][j], 3 ** (depths[j] - depths[i]))
                - Fraction(rr[i][j - 1], 3 ** (depths[j - 1] - depths[i])),
                'real inverse difference',
            )
            require(
                integer[i][j]
                == real[i][j] * Fraction(3 ** (depths[j] - depths[i]), 2 ** (j - i)),
                'exact conjugation by the integer weight',
            )
            require(
                integer[i][j] >= 0 and integer[i][j] % 3 == 0,
                'nonnegative ternary transfers',
            )
            require(
                not integer[i][j] or integer[i][j] >= 3,
                'nonzero transfer costs at least three',
            )
            covered += 1
    require(covered == n * (n - 1) // 2, 'complete triangular inverse coverage')
    for j in range(1, n):
        require(
            aa[j] == -sum(aa[i] * real[i][j] for i in range(j)),
            'signed real inverse recurrence',
        )
        require(
            bb[j] == -sum(bb[i] * integer[i][j] for i in range(j)),
            'signed integer inverse recurrence',
        )
    kappa = Fraction(*item['real_row_majorant'])
    require(
        kappa == 3 * q**7 / (1 - 3 * q**8) < Fraction(1, 5), 'exact real row majorant'
    )
    require(all(sum(row) <= kappa for row in real), 'finite real transfer row bounds')
    norm = Fraction(*item['real_inverse_majorant'])
    require(norm == 1 / (1 - kappa) < Fraction(5, 4), 'geometric inverse estimate')
    require(sum(map(abs, aa)) <= norm, 'actual finite real inverse norm')
    checks.check(
        'real triangular inverse norm', True, '38 rows and the exact geometric majorant'
    )

    i, j = item['first_transfer']
    require(
        real[i][j] == Fraction(*item['first_real_transfer']) == 3 * q**7,
        'retained first real transfer',
    )
    require(
        integer[i][j] == item['first_integer_transfer'] == 3 and bb[j] == -3,
        'retained first integer transfer',
    )
    require(
        sum(integer[0]) == item['first_row_mass'] == 120, 'retained arithmetic row mass'
    )
    old = json.loads((assets / 'depth_panels.json').read_text())[
        'ramp_nonzero_scaled_coefficients'
    ]
    require(
        [[i, value] for i, value in enumerate(bb) if value] == old,
        'same full ramp coefficient witness',
    )
    checks.check(
        'integer inverse weight cost',
        True,
        '703 transfers and both signs of the inverse',
    )

    rank = item['rank_control']
    r, modulus = rank['rank'], rank['modulus']
    require(r == 8 and modulus == 3**start, 'rank comparison domain')
    residue = pow(2**r, -1, modulus)
    require(residue == rank['residue'] == 187, 'exact ternary residue')
    least = min(residue, modulus - residue)
    require(least == rank['lower_bound'] == 56, 'stronger integer lower bound')
    floor = Fraction(1 + modulus * sum(map(abs, cc[:r])), 2**r)
    require(
        floor == Fraction(*rank['absolute_floor']) > least,
        'absolute inverse estimate exceeds the stronger threshold',
    )
    checks.check(
        'rank-dependent residue comparison',
        True,
        'exact rank-eight bound; no natural H1 claim',
    )


def check_joint_tail_norms(checks: Checker) -> None:
    """Replay every new control; written proofs carry the universal scope."""
    assets = Path(__file__).resolve().parents[1] / 'assets'
    data = json.loads((assets / 'joint_tail_norms.json').read_text())
    check_joint_combinations(checks, data['joint_controls'])
    check_trace_minors(checks, data['trace_determinants'], assets)
    check_inverse_weights(checks, data['ramp_inverse'], assets)
