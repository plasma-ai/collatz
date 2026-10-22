"""Exact complete-span and scalar controls for binary contact selection.

Both default and --quick reconstruct all prescribed cases. The original
complete-prefix implementation is imported at its public path. Arithmetic
is integral or rational, with one python-flint thread. No search, private
packet, cached basis or cached successful output is consumed. No files are
written. These controls do not prove the arbitrary-word cofinal supplier.
"""

from __future__ import annotations

import importlib.util
import json
import sys
from fractions import Fraction
from itertools import pairwise
from math import gcd, isqrt
from pathlib import Path

from flint import fmpq_mat, fmpq_poly, fmpz_poly

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE.parent.parent / 'evidence' / 'main.py'
SPEC = importlib.util.spec_from_file_location('complete_contact_input', ORIGINAL)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError('original complete-prefix module unavailable')
base = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = base
SPEC.loader.exec_module(base)


def padded(values: list[int], size: int) -> list[int]:
    """Pad a coefficient vector without silently truncating a polynomial."""
    base.require(len(values) <= size, 'polynomial within its declared cap')
    return values + [0] * (size - len(values))


def pair(p: list[int], q: list[int], cap: int) -> list[int]:
    """An ordinary joint coefficient row."""
    return padded(p, cap + 1) + padded(q, cap + 1)


def row_polynomials(row: list[int], cap: int) -> tuple[fmpz_poly, fmpz_poly]:
    """Split a row into exact integer polynomials."""
    return fmpz_poly(row[: cap + 1]), fmpz_poly(row[cap + 1 :])


def full_contact(row: list[int], c: list[int], cap: int) -> bool:
    """Check the entire convolution using exact polynomial multiplication."""
    if len(row) != 2 * (cap + 1):
        return False
    pp, qq = row_polynomials(row, cap)
    return not (qq * fmpz_poly(c) - pp).truncate(len(c))


def point(depth: int) -> tuple[int, int, int, Fraction]:
    """The prescribed power-of-two / power-of-three evaluation point."""
    den = 3**depth
    exponent = den.bit_length() - 3
    x = 2**exponent
    return den, exponent, x, Fraction(x, den)


def image(row: list[int], cap: int, q: Fraction) -> tuple[Fraction, Fraction]:
    """The evaluated numerator and denominator, in that order."""
    return base.evaluate(row[: cap + 1], q), base.evaluate(row[cap + 1 :], q)


def determinant(first: tuple, second: tuple) -> Fraction | fmpz_poly:
    """A two by two determinant over either Q or Z[z]."""
    return first[0] * second[1] - first[1] * second[0]


def ranks(rows: list[list[int]], cap: int, q: Fraction) -> tuple[int, int]:
    """Compute formal and evaluated ranks, without a floating tolerance."""
    formal = [row_polynomials(row, cap) for row in rows]
    evaluated = [image(row, cap, q) for row in rows]
    formal_rank = 1 + int(any(determinant(formal[0], row) for row in formal[1:]))
    nonzero = [row for row in evaluated if any(row)]
    evaluated_rank = 0
    if nonzero:
        evaluated_rank = 1 + int(
            any(determinant(nonzero[0], row) for row in nonzero[1:])
        )
    return formal_rank, evaluated_rank


def selected(
    c: list[int], cap: int, depth: int, height_override: int | None = None
) -> tuple[list, int, int, int]:
    """Reconstruct saturation, exact reduction and the last affordable cutoff."""
    rows, _ = base.basis(c, cap)
    lengths = base.orthogonal_lengths(rows)
    den, _, _, _ = point(depth)
    height = den ** (len(c) // 4) if height_override is None else height_override
    cutoff = 2 * (cap + 1) * height**2
    last = max((i + 1 for i, value in enumerate(lengths) if value <= cutoff), default=0)
    base.require(last > 0, 'nonempty complete prefix in this control')
    base.require(all(value > cutoff for value in lengths[last:]), 'last cutoff')
    price = 2 * (cap + 1) * 2 ** ((len(rows) + 1) // 2) * height
    result = rows[:last]
    base.require(all(max(map(abs, row)) <= price for row in result), 'priced prefix')
    return result, len(rows), height, price


def primitive_full_contact(row: list[int], c: list[int], cap: int) -> tuple:
    """Reduce the model, measure its actual lost contact, then restore it."""
    pp, qq = row_polynomials(row, cap)
    common = pp.gcd(qq)
    pp, qq = pp // common, qq // common
    error = qq * fmpz_poly(c) - pp
    contact = next((n for n in range(len(c)) if error[n]), len(c))
    valuation = len(c) - contact
    z_power = fmpz_poly([0] * valuation + [1])
    restored = pair(list(map(int, z_power * pp)), list(map(int, z_power * qq)), cap)
    return restored, pp, qq, valuation, contact


def same_row(
    checks: Checker,
    label: str,
    row: list[int],
    c: list[int],
    cap: int,
    depth: int,
    price: int,
    y: Fraction,
    require_nonzero: bool,
) -> int:
    """Every contact, error, literal and weight check is on this one row."""
    den, exponent, _, q = point(depth)
    pq, qq = image(row, cap, q)
    p_coeff, q_coeff = row[: cap + 1], row[cap + 1 :]
    height = max(map(abs, row))
    error = qq * base.evaluate(c, q) - pq
    weights = [c[cap + 1 - j] * q_coeff[j] for j in range(cap + 1)]
    active_weights = [(j, weight) for j, weight in enumerate(weights) if weight]
    checks.check(
        label + ': full contact and joint price',
        full_contact(row, c, cap) and height <= price,
    )
    checks.check(
        label + ': actual error bound',
        abs(error) <= base.norm(q_coeff) * (2 * q) ** len(c) / (1 - 2 * q),
    )
    checks.check(
        label + ': all normalized integer equations',
        all(
            sum(
                (c[cap + 1 + h - j] // c[cap + 1 - j]) * weight
                for j, weight in active_weights
            )
            == 0
            for h in range(len(c) - cap - 1)
        ),
    )
    scalar = c[cap + 1]
    checks.check(
        label + ': reverse weight lift paid on both entries',
        scalar <= 2 ** (cap + 1)
        and all(
            scalar * weights[j] // c[cap + 1 - j] == scalar * q_coeff[j]
            for j in range(cap + 1)
        )
        and full_contact([scalar * value for value in p_coeff + q_coeff], c, cap),
    )
    literal = y * qq + (1 - Fraction(2**depth, den)) * pq
    integer = y.denominator * den ** (cap + 1) * literal
    checks.check(label + ': literal integer', integer.denominator == 1)
    value = integer.numerator
    checks.check(
        label + ': exact literal valuation and size',
        (not value or base.v2(value) >= exponent * len(c))
        and abs(value)
        <= 4 * max(abs(y.numerator), y.denominator) * height * den ** (cap + 1),
    )
    if require_nonzero:
        checks.check(label + ': same-row signed literal nonvanishing', value != 0)
    return value


def finite_literals(
    checks: Checker,
    label: str,
    rows: list,
    c: list[int],
    cap: int,
    depth: int,
    price: int,
) -> None:
    """Two rational cylinders test the same-row interface, not a fixed seed."""
    den, _, _, q = point(depth)
    j_value = base.evaluate(c, q)
    evaluations = [image(row, cap, q) for row in rows]
    for tail in (1, 3):
        y = -(1 - Fraction(2**depth, den)) * j_value + q ** len(c) * c[-1] * tail
        choices = [
            i
            for i, (pq, qq) in enumerate(evaluations)
            if y * qq + (1 - Fraction(2**depth, den)) * pq
        ]
        base.require(
            bool(choices), 'an original paid generator separates this cylinder'
        )
        same_row(
            checks,
            f'{label}, tail {tail}',
            rows[choices[0]],
            c,
            cap,
            depth,
            price,
            y,
            True,
        )


def inherited_controls(checks: Checker) -> None:
    """Classify all seven complete paid spans at their original public inputs."""
    items = json.loads(base.ASSET.read_text())['cases']
    expected = {
        'three_run': (18, 18, 1, 1),
        'proper_affordable_span': (34, 33, 1, 1),
        'punctured_period': (18, 18, 2, 2),
        'quadratic_delay': (41, 41, 1, 1),
        'overlap': (9, 9, 2, 2),
        'unbiased_prefix128': (34, 34, 2, 2),
        'changing_bias_prefix128': (34, 34, 2, 2),
    }
    base.require(
        len(items) == 7 and {item['label'] for item in items} == set(expected),
        'seven prescribed original controls',
    )
    for item in items:
        label, cap, depth = item['label'], item['cap'], item['depth']
        c = base.prefix(item['bits'])
        rows, full, height, price = selected(c, cap, depth)
        _, _, _, q = point(depth)
        formal, evaluated = ranks(rows, cap, q)
        checks.check(
            label + ': complete formal and evaluated ranks',
            (full, len(rows), formal, evaluated) == expected[label],
        )
        evaluations = [image(row, cap, q) for row in rows]
        checks.check(
            label + ': no discarded common evaluation zero',
            all(any(row) for row in evaluations),
        )
        cube_side = 2 ** len(c)
        core_height = (cap + 1) * c[cap + 1] * cube_side
        core, _, _, core_price = selected(c, cap, depth, core_height)
        checks.check(
            label + ': cheaper complete core is in the original price',
            core_price <= height and all(max(map(abs, row)) <= height for row in core),
        )
        checks.check(
            label + ': exact formal rank of cheaper complete core',
            ranks(core, cap, q)[0] == formal,
        )
        if evaluated == 1:
            pq, qq = next(row for row in evaluations if any(row))
            base.require(qq != 0, 'denominator nonzero in this scalar control')
            comparison = pq / qq
            rho = base.evaluate(c, q) - comparison
            checks.check(
                label + ': exact bounded common scalar',
                1 <= comparison <= 2 and -1 < rho < 0,
            )
            checks.check(
                label + ': every original generator has that comparison',
                all(pv == comparison * qv for pv, qv in evaluations),
            )
            restored, pp, qq, valuation, contact = primitive_full_contact(
                core[0], c, cap
            )
            ell = max(pp.degree(), qq.degree()) + valuation
            tail_rows = len(c) - cap - 1
            checks.check(
                label + ': exact cube fiber degree inequality',
                (cube_side + 1) ** max(0, ell - tail_rows)
                <= (2 * (cap + 1)) ** tail_rows
                * 2 ** (tail_rows * (tail_rows - 1) // 2),
            )
            primitive_price = 2**cap * (cap + 1) * core_price
            checks.check(
                label + ': restored primitive model keeps full original contact',
                base.contact(restored, c, cap)
                and contact == len(c) - valuation
                and max(map(abs, restored)) <= primitive_price <= height,
            )
            rp, rq = image(restored, cap, q)
            checks.check(
                label + ': restored primitive model keeps the exact scalar',
                rq != 0 and rp == comparison * rq,
            )
            state = hankel_state(c, pp, qq, contact)
            checks.check(
                label + ': exact finite-state identity and weighted certificate',
                state['identity'] and state['weighted_square'] <= 9 ** state['shift'],
            )
            checks.check(
                label + ': ordinary-norm negative control',
                (state['ordinary_square'] <= 16 ** state['shift'])
                == (label != 'three_run'),
            )
        finite_literals(checks, label, rows, c, cap, depth, price)


def pole_control(checks: Checker, item: dict) -> None:
    """A pole belongs to the whole lower-cap kernel; the larger cap is tested."""
    label = item['label']
    c = base.prefix(item['bits'])
    p, q_poly = item['numerator'], item['denominator']
    pp, qq = fmpz_poly(p), fmpz_poly(q_poly)
    low, high = item['model_cap'], item['target_cap']
    model = pair(p, q_poly, low)
    companion = pair(item['companion_numerator'], item['companion_denominator'], high)
    companion_polynomials = row_polynomials(companion, high)
    checks.check(
        label + ': primitive binary full-contact model',
        pp.gcd(qq).degree() == 0 and base.contact(model, c, low),
    )
    checks.check(
        label + ': whole lower-cap kernel must share the model',
        max(pp.degree(), qq.degree()) + low < len(c),
    )
    endpoints = [Fraction(*v) for v in item['pole_interval']]
    checks.check(
        label + ': uncancelled positive pole interval',
        base.evaluate(q_poly, endpoints[0]) * base.evaluate(q_poly, endpoints[1]) < 0,
    )
    state = hankel_state(c, pp, qq, len(c))
    checks.check(
        label + ': weighted finite-state test rejects the pole model',
        state['identity'] and state['weighted_square'] > 16 ** state['shift'],
    )
    checks.check(
        label + ': explicit paid companion and monomial determinant',
        base.contact(companion, c, high)
        and max(map(abs, companion)) == item['companion_height']
        and determinant((pp, qq), companion_polynomials)
        == fmpz_poly([0] * len(c) + [item['companion_determinant']]),
    )
    for depth in item['depths']:
        den, _, _, q = point(depth)
        rows, full, height, price = selected(c, low, depth)
        checks.check(
            f'{label}, d={depth}: complete low-cap lattice and evaluated line',
            full == len(rows) == 2
            and ranks(rows, low, q) == (1, 1)
            and all(max(map(abs, row)) <= height for row in rows),
        )
        pq, qv = base.evaluate(p, q), base.evaluate(q_poly, q)
        checks.check(
            f'{label}, d={depth}: exact denominator arithmetic and value bound',
            qv != 0
            and (den ** qq.degree() * qv).denominator == 1
            and abs(qv) >= Fraction(1, den ** qq.degree())
            and abs(pq / qv) <= max(map(abs, p)) * den ** qq.degree() / (1 - q),
        )
        checks.check(
            f'{label}, d={depth}: tested actual scalar',
            1 < pq / qv < 2 and abs(base.evaluate(c, q) - pq / qv) < 1,
        )
        if depth == item['depths'][0]:
            finite_literals(checks, label + ' lower cap', rows, c, low, depth, price)
            larger, full_large, large_height, large_price = selected(c, high, depth)
            checks.check(
                label + ': complete target-cap direct successor',
                len(larger) == full_large
                and ranks(larger, high, q) == (2, 2)
                and all(max(map(abs, row)) <= large_height for row in larger),
            )
            finite_literals(
                checks, label + ' target cap', larger, c, high, depth, large_price
            )
            checks.check(
                label + ': explicit companion lies inside the original price',
                max(map(abs, companion)) <= large_height,
            )
            finite_literals(
                checks,
                label + ' explicit companion',
                [companion],
                c,
                high,
                depth,
                large_height,
            )
    damaged = model.copy()
    damaged[0] += 1
    checks.check(
        label + ': wrong numerator mutation rejected', not base.contact(damaged, c, low)
    )


def valuation_control(checks: Checker, item: dict) -> None:
    """Removing a common z loses one contact; restoring it pays the real row."""
    c = base.prefix(item['bits'] + '1')
    cap, depth = 10, 6
    den, _, x, q = point(depth)
    p, q_poly = fmpz_poly(item['numerator']), fmpz_poly(item['denominator'])
    z, root = fmpz_poly([0, 1]), fmpz_poly([-x, den])
    original = pair(
        list(map(int, z * root * p)), list(map(int, z * root * q_poly)), cap
    )
    stripped = pair(list(map(int, z * z * p)), list(map(int, z * z * q_poly)), cap)
    restored = pair(list(map(int, z * p)), list(map(int, z * q_poly)), cap)
    primitive = pair(list(map(int, p)), list(map(int, q_poly)), cap)
    height = den ** (len(c) // 4)
    checks.check(
        'valuation: individually paid row with common evaluation zero',
        base.contact(original, c, cap)
        and image(original, cap, q) == (0, 0)
        and max(map(abs, original)) <= height,
    )
    checks.check(
        'valuation: integral root division preserves cap and contact',
        base.contact(stripped, c, cap)
        and max(map(abs, stripped)) * (den - x) <= max(map(abs, original))
        and all(
            a == b
            for a, b in zip(
                row_polynomials(stripped, cap), (z * z * p, z * z * q_poly), strict=True
            )
        ),
    )
    checks.check(
        'valuation: primitive contact loss is real',
        not base.contact(primitive, c, cap) and base.contact(primitive, c[:-1], cap),
    )
    checks.check(
        'valuation: restored full-contact primitive row is paid',
        base.contact(restored, c, cap)
        and max(map(abs, restored)) <= height
        and image(restored, cap, q) != (0, 0),
    )
    finite_literals(checks, 'valuation restored', [restored], c, cap, depth, height)


def overlap_control(checks: Checker, item: dict) -> None:
    """A spurious model glues, loses contact, then yields a paid exact pair."""
    periods = item['periods']
    bits = ''.join(
        '10' if any(n % p == p - 1 for p in periods) else '01'
        for n in range(item['pair_count'])
    )
    all_c = base.prefix(bits)
    z = fmpz_poly([0, 1])
    w = 2 * z * z
    first, second = periods
    a = (1 - w**first) // (1 - w)
    b = (1 - w**second) // (1 - w)
    denominator = (1 - w**first) * b
    numerator = (1 + z) * a * b + z * w ** (first - 1) * b + z * w ** (second - 1) * a
    error = denominator * fmpz_poly(all_c) - numerator
    tau = next(i for i in range(len(all_c)) if error[i])
    checks.check(
        'overlap: exact primitive model and first disagreement',
        numerator.gcd(denominator).degree() == 0
        and max(numerator.degree(), denominator.degree()) == item['model_degree']
        and tau == item['first_disagreement'],
    )
    # The inclusion-exclusion term also certifies the actual infinite binary
    # series, not merely the discovery prefix used to find the finite model.
    full_q = denominator * (1 - w ** (first * second))
    full_p = (
        numerator * (1 - w ** (first * second))
        - z * w ** (first * second - 1) * denominator
    )
    full_error = full_q * fmpz_poly(all_c) - full_p
    checks.check(
        'overlap: actual periodic binary continuation',
        all(full_error[i] == 0 for i in range(len(all_c))),
    )
    count, cap, depth = item['M'], item['cap'], item['depth']
    cube_side = 2**count
    tail_rows = count - cap - 1
    extra_images = (2 * (cap + 1)) ** tail_rows * 2 ** (
        tail_rows * (tail_rows - 1) // 2
    )
    bound = item['fiber_bound']
    checks.check(
        'overlap: exact integer cube-fiber degree bound',
        (cube_side + 1) ** (bound - tail_rows)
        <= extra_images
        < (cube_side + 1) ** (bound + 1 - tail_rows),
    )
    for start, expected in zip(item['starts'], item['expected_ranks'], strict=True):
        c = base.prefix(bits[start : start + count - 1])
        core_height = (cap + 1) * c[cap + 1] * cube_side
        core, full, _, core_price = selected(c, cap, depth, core_height)
        den, _, _, q = point(depth)
        original_height = den ** (count // 4)
        formal, evaluated = ranks(core, cap, q)
        label = f'overlap s={start}'
        checks.check(
            label + ': complete core formal and evaluated ranks',
            [full, len(core), formal, evaluated] == expected,
        )
        checks.check(
            label + ': all core generators lie in the original price',
            core_price <= original_height,
        )
        shifted = numerator - denominator * fmpz_poly(all_c[:start])
        z_power = z**start
        checks.check(label + ': exact shift division', shifted % z_power == 0)
        shifted //= z_power
        shifted_q = all_c[start] * denominator
        common = shifted.gcd(shifted_q)
        shifted, shifted_q = shifted // common, shifted_q // common
        primitive_error = shifted_q * fmpz_poly(c) - shifted
        contact = next((i for i in range(count) if primitive_error[i]), count)
        valuation = count - contact
        checks.check(
            label + ': exact contact loss and retained denominator degree',
            contact == min(count, tau - start)
            and shifted_q.degree() == item['model_degree'],
        )
        if formal == 1:
            restored, pp, qq, v, e = primitive_full_contact(core[0], c, cap)
            checks.check(
                label + ': complete common model is the exact shifted model',
                pp * shifted_q == qq * shifted
                and v == valuation
                and e == contact
                and base.contact(restored, c, cap),
            )
        else:
            finite_literals(checks, label, core, c, cap, depth, core_price)
    checks.check(
        'overlap: predicted deadline is reached by the tested cover',
        tau - count + bound - denominator.degree() < 40
        and item['innovation_start'] <= 40,
    )
    start = item['innovation_start']
    c = base.prefix(bits[start : start + count - 1])
    data = item['innovation']
    first_row = pair(data['first_numerator'], data['first_denominator'], cap)
    second_row = pair(data['second_numerator'], data['second_denominator'], cap)
    rows = [first_row, second_row]
    core_height = (cap + 1) * c[cap + 1] * cube_side
    checks.check(
        'overlap: both explicit innovations have full contact and core membership',
        all(
            base.contact(row, c, cap) and max(map(abs, row)) <= core_height
            for row in rows
        )
        and max(map(abs, first_row)) == data['first_height']
        and max(map(abs, second_row)) == data['second_height'],
    )
    checks.check(
        'overlap: monomial determinant separates at every nonzero point',
        determinant(row_polynomials(first_row, cap), row_polynomials(second_row, cap))
        == fmpz_poly([0] * count + [item['innovation_determinant']]),
    )
    finite_literals(
        checks, 'overlap explicit innovation', rows, c, cap, depth, core_height
    )


def periodic_construction(h: int, count: int) -> dict:
    """The small Bezout identity and exact integral reduction in L941."""
    z = fmpz_poly([0, 1])
    alpha = 2**h
    period = 2 * h + 1
    pp = fmpz_poly([min(2**j, alpha) for j in range(period)])
    qq = 1 - alpha * z**period
    aa = (1 - 2 * z) * (1 - z) * (1 + alpha * z**h)
    bb = (1 - 2 * z) * (1 + alpha * z**h) + alpha
    exponent = (count + h + 2) // period
    scale = alpha**exponent
    vv = fmpz_poly([])
    for j, coefficient in enumerate(aa):
        vv += (
            int(coefficient)
            * alpha ** (exponent - (count + j) // period)
            * z ** ((count + j) % period)
        )
    numerator = pp * vv - scale * z**count * (z - alpha)
    ww, remainder = divmod(numerator, qq)
    base.require(not remainder, 'integral full-contact periodic companion')
    big = 2 ** (h * (h + 1))
    divisor, rem = divmod(big - 1, (alpha - 1) * (2 * alpha - 1))
    base.require(rem == 0, 'odd common divisor is integral')
    return {
        'p': pp,
        'q': qq,
        'a': aa,
        'b': bb,
        'w': ww,
        'v': vv,
        'alpha': alpha,
        'period': period,
        'scale': scale,
        'divisor': divisor,
        'height_bound': 8 * (period + 1) * alpha ** (exponent + 2),
    }


def periodic_certificate(checks: Checker, h: int, count: int, cap: int) -> tuple:
    """Check the algebraic certificate without a large dense lattice reduction."""
    data = periodic_construction(h, count)
    pp, qq, ww, vv = (data[key] for key in ('p', 'q', 'w', 'v'))
    alpha, period, divisor = (data[key] for key in ('alpha', 'period', 'divisor'))
    z = fmpz_poly([0, 1])
    label = f'conductor h={h}, M={count}, L={cap}'
    word = '1' * h + '0' * (h + 1)
    bits = (word * ((count + period - 1) // period))[: count - 1]
    c = base.prefix(bits)
    rows = [
        pair(list(map(int, p)), list(map(int, q)), cap) for p, q in ((pp, qq), (ww, vv))
    ]
    checks.check(
        label + ': primitive binary model and Bezout identity',
        pp.gcd(qq).degree() == 0 and data['a'] * pp - data['b'] * qq == z - alpha,
    )
    checks.check(
        label + ': explicit integral pair has full original contact and price',
        all(
            base.contact(row, c, cap) and max(map(abs, row)) <= data['height_bound']
            for row in rows
        ),
    )
    checks.check(
        label + ': exact determinant with its actual degree',
        pp * vv - qq * ww == data['scale'] * z**count * (z - alpha)
        and max(ww.degree(), vv.degree()) == count - period + 1,
    )
    p_value = sum(int(value) * alpha**j for j, value in enumerate(pp))
    q_value = sum(int(value) * alpha**j for j, value in enumerate(qq))
    checks.check(
        label + ': odd common divisor of both model evaluations',
        divisor % 2 == 1 and p_value % divisor == q_value % divisor == 0,
    )
    return data, c, rows


def conductor_controls(checks: Checker, items: dict) -> None:
    """Finite full-span controls for the proved unbounded periodic family."""
    for h, count in items['small_models']:
        periodic_certificate(checks, h, count, count - 2 * h)
    for item in items['coupled_models']:
        n, extra = item['n'], item['extra_degree']
        k, depth = 2**n, n + 6
        count = (16 * k + depth - 1) // depth
        original_cap = 5 * count // 8
        original_cap -= (count - original_cap) % 2
        h = (count - original_cap) // 2
        cap = original_cap + extra
        data, c, rows = periodic_certificate(checks, h, count, cap)
        den, _, _, q = point(depth)
        height = den ** (count // 4)
        dimension = 2 * cap - count + 2
        inflation = 2 * (cap + 1) * 2 ** ((dimension + 1) // 2)
        upper = (
            2 * (data['period'] + 2) * data['alpha'] ** (extra + 2) * inflation * height
        )
        label = f'coupled n={n}, delta={extra}'
        checks.check(
            label + ': exact inflated-height hypothesis and its negative boundary',
            (upper < data['divisor']) == item['bound_holds'],
        )
        checks.check(
            label + ': explicit pair is inside the original height and separates',
            data['height_bound'] <= height and ranks(rows, cap, q) == (2, 2),
        )
        pq, qq = image(rows[0], cap, q)
        checks.check(label + ': independent bounded-model exit', 1 <= pq / qq < 2)
        generator_count = cap - data['period'] + 1 + extra + 1
        checks.check(
            label + ': exact codimension-one spanning count',
            generator_count == dimension - 1,
        )
        if item['reconstruct_prefix']:
            complete, full, _, price = selected(c, cap, depth)
            checks.check(
                label
                + ': reconstructed complete prefix is proper and evaluated-independent',
                [full, len(complete), *ranks(complete, cap, q)]
                == item['expected_ranks'],
            )
            core_height = (cap + 1) * c[cap + 1] * 2 ** (count * isqrt(depth))
            core, _, _, core_price = selected(c, cap, depth, core_height)
            checks.check(
                label + ': growing-cube core is paid and already evaluated-independent',
                len(core) == dimension - 1
                and core_price <= height
                and ranks(core, cap, q) == (2, 2),
            )
            finite_literals(
                checks, label + ' original prefix', complete, c, cap, depth, price
            )
        finite_literals(checks, label + ' explicit pair', rows, c, cap, depth, height)


def hankel_state(c: list[int], pp: fmpz_poly, qq: fmpz_poly, contact: int) -> dict:
    """Exact Hankel shift, independently checked in the polynomial quotient."""
    size = qq.degree()
    offset = max(0, pp.degree() - size + 1)
    shift = contact - offset - 2 * size + 1
    base.require(size >= 1 and qq[0] != 0 and shift >= 1, 'finite-state domain')
    matrix = fmpq_mat([[c[offset + i + j] for j in range(size)] for i in range(size)])
    shifted = fmpq_mat(
        [[c[offset + shift + i + j] for j in range(size)] for i in range(size)]
    )
    base.require(matrix.det() != 0, 'coprime proper tail has nonsingular Hankel block')
    state = matrix.inv() * shifted
    characteristic = fmpq_poly(list(map(int, qq))[::-1]) / int(qq[0])
    x_poly = fmpq_poly([0, 1])
    columns = [x_poly ** (shift + j) % characteristic for j in range(size)]
    expected = fmpq_mat([[columns[j][i] for j in range(size)] for i in range(size)])
    entries = [[Fraction(str(state[i, j])) for j in range(size)] for i in range(size)]
    return {
        'size': size,
        'offset': offset,
        'shift': shift,
        'identity': state == expected,
        'ordinary_square': sum(value**2 for row in entries for value in row),
        'weighted_square': sum(
            entries[i][j] ** 2 * Fraction(4**i, 4**j)
            for i in range(size)
            for j in range(size)
        ),
    }


def hankel_family(h: int, count: int) -> tuple:
    """The explicit two-period model and its binary prefix, without a search."""
    base.require(h >= 3 and 42 * h <= count <= 42 * h + 41, 'block-family domain')
    z = fmpz_poly([0, 1])
    alpha = 2 ** (h - 1)
    block = alpha * z**h
    aa = 1 + z + sum(2 ** (i - 1) * z**i for i in range(2, h))
    g7 = sum(block**i for i in range(7))
    g9 = sum(block**i for i in range(9))
    pp = aa * g7 * g9 + z * (block**6 * g9 + block**8 * g7)
    qq = g7 * (1 - block**9)
    c = []
    for index in range(count):
        j, i = divmod(index, h)
        if i == 0:
            value = alpha**j
        elif i == 1:
            value = alpha**j * (1 + (j % 7 == 6) + (j % 9 == 8))
        else:
            value = 2 ** (i - 1) * alpha**j
        c.append(value)
    return pp, qq, c


def sparse_hankel_norms(h: int, count: int, remainders: list) -> dict:
    """Reconstruct every state entry from the fixed polynomial quotient."""
    alpha, size, shift = 2 ** (h - 1), 15 * h, count - 30 * h + 1
    ordinary = 0
    weighted_ratio = Fraction(0)
    largest = 0
    for j in range(size):
        degree, _ = divmod(shift + j, h)
        for i, coefficient in enumerate(remainders[degree % 63]):
            if not coefficient:
                continue
            base.require(degree >= i, 'nonnegative block power in state entry')
            entry = int(coefficient) * alpha ** (degree - i)
            ordinary += entry * entry
            largest = max(largest, abs(entry))
            weighted_ratio += Fraction(int(coefficient) ** 2, 4 ** (degree - i))
    return {
        'shift': shift,
        'ordinary_square': ordinary,
        'weighted_square': weighted_ratio * 4**shift,
        'weighted_ratio': weighted_ratio,
        'largest_entry': largest,
    }


def hankel_controls(checks: Checker, data: dict) -> None:
    """Complete-span counterfamily and the weighted same-row scalar successor."""
    y_poly = fmpz_poly([0, 1])
    characteristic = (y_poly**7 - 1) * (y_poly**9 - 1) // (y_poly - 1)
    remainders = [y_poly**j % characteristic for j in range(63)]
    checks.check(
        'Hankel family: fixed remainder and periodicity identities',
        not (y_poly**63 - 1) % characteristic
        and remainders[25] == y_poly**11 + y_poly**9 + y_poly**7 - y_poly**2 - 1
        and all(abs(int(value)) <= 1 for rem in remainders for value in rem),
    )
    base.require(data['dense_blocks'] == [3, 4], 'two prescribed dense block controls')
    base.require(
        [item['n'] for item in data['coupled']] == [9, 10, 11, 12, 13],
        'five prescribed coupled block controls',
    )
    items = [
        {'h': h, 'count': 42 * h, 'depth': 6, 'extra_degree': 0, 'dense': True}
        for h in data['dense_blocks']
    ]
    for item in data['coupled']:
        n = item['n']
        depth = n + 6
        count = (16 * 2**n + depth - 1) // depth
        items.append(dict(item, h=count // 42, count=count, depth=depth, dense=False))
    for item in items:
        h, count, depth = (item[key] for key in ('h', 'count', 'depth'))
        cap = 5 * count // 8 + item['extra_degree']
        pp, qq, c = hankel_family(h, count)
        row = pair(list(map(int, pp)), list(map(int, qq)), cap)
        den, _, _, q = point(depth)
        height = den ** (count // 4)
        model_bound = 9 * 2 ** (15 * (h - 1))
        label = f'Hankel h={h}, M={count}, L={cap}'
        checks.check(
            label + ': binary prefix and all original contact coefficients',
            c[0] == 1
            and all(b in (a, 2 * a) for a, b in pairwise(c))
            and full_contact(row, c, cap),
        )
        checks.check(
            label + ': coprime model and entire saturated contact line',
            pp.gcd(qq) == 1
            and int(qq[0]) == 1
            and pp.degree() == 15 * h - 1
            and qq.degree() == 15 * h
            and cap + qq.degree() < count,
        )
        checks.check(
            label + ': full shift basis fits the original height',
            max(map(abs, row)) <= model_bound <= height,
        )
        value = base.evaluate(list(map(int, pp)), q) / base.evaluate(
            list(map(int, qq)), q
        )
        checks.check(label + ': bounded actual common comparison', 1 < value < 2)
        state = sparse_hankel_norms(h, count, remainders)
        checks.check(
            label + ': exact weighted state-norm certificate',
            state['weighted_ratio'] <= 225 * h
            and state['weighted_square'] <= 9 ** state['shift'],
        )
        if item['dense']:
            dense = hankel_state(c, pp, qq, count)
            checks.check(
                label + ': dense Hankel and sparse quotient identities agree',
                dense['identity']
                and dense['ordinary_square'] == state['ordinary_square']
                and dense['weighted_square'] == state['weighted_square'],
            )
            if h == 3:
                rows, full, _, price = selected(c, cap, depth)
                checks.check(
                    label + ': reconstructed complete prefix is the full contact line',
                    len(rows) == full == cap - qq.degree() + 1
                    and ranks(rows, cap, q) == (1, 1),
                )
                finite_literals(
                    checks, label + ' complete prefix', rows, c, cap, depth, price
                )
        else:
            failure = item['ordinary_failure']
            checks.check(
                label + ': exact ordinary-norm failure and its negative boundary',
                (state['ordinary_square'] > 16 ** state['shift']) == failure
                and (state['largest_entry'] > 4 ** state['shift']) == failure,
            )
            remainder = count - 42 * h
            checks.check(
                label + ': explicit exponential bad-entry inequality',
                (h > 27 + 2 * remainder) == failure,
            )
            if item['same_row']:
                finite_literals(
                    checks, label + ' explicit model', [row], c, cap, depth, height
                )
        damaged = row.copy()
        damaged[0] += 1
        checks.check(
            label + ': damaged contact rejected', not full_contact(damaged, c, cap)
        )


def integer_series(pp: fmpz_poly, qq: fmpz_poly, count: int) -> list[int]:
    """Expand a unit-constant rational function by its exact sparse recurrence."""
    base.require(qq[0] == 1, 'integer-series unit constant term')
    support = [(j, int(qq[j])) for j in range(1, qq.degree() + 1) if qq[j]]
    values: list[int] = []
    for n in range(count):
        values.append(int(pp[n]) - sum(v * values[n - j] for j, v in support if j <= n))
    return values


def sparse_profile(
    checks: Checker,
    label: str,
    pp: fmpz_poly,
    qq: fmpz_poly,
    c: list[int],
    contact: int,
) -> None:
    """Check surplus contact, support rank and the actual balanced middle row."""
    p, s = max(pp.degree(), qq.degree()), qq.degree()
    support = [j for j in range(s + 1) if qq[j]]
    size = len(support)
    checks.check(
        label + ': primitive sparse model with strict surplus contact',
        contact > p + s
        and size in (1, 2, 4)
        and qq[0] == 1
        and pp.gcd(qq) == 1
        and not (qq * fmpz_poly(c) - pp).truncate(contact),
    )
    rows = [[c[n - j] for j in support] for n in range(p + 1, contact)]
    rank = fmpq_mat(rows).rank() if rows else 0
    checks.check(label + ': exact support rank', rank == size - 1)
    checks.check(
        label + ': every consecutive binary split cancels separately',
        all(
            all(
                sum(
                    int(qq[j]) * left[i]
                    for i, j in enumerate(support)
                    if right[i] == multiplier * left[i]
                )
                == 0
                for multiplier in (1, 2)
            )
            for left, right in pairwise(rows)
        ),
    )
    if size == 4:
        representatives: list[list[int]] = []
        for row in rows:
            if not representatives or any(
                row[j] * representatives[-1][0] != row[0] * representatives[-1][j]
                for j in range(size)
            ):
                representatives.append(row)
        triple = next(
            (
                representatives[i : i + 3]
                for i in range(len(representatives) - 2)
                if fmpq_mat(representatives[i : i + 3]).rank() == 3
            ),
            None,
        )
        base.require(triple is not None, 'three independent consecutive classes')
        increments = [
            [Fraction(right[j], left[j]) for j in range(size)]
            for left, right in pairwise(triple)
        ]
        normalized = [[x / min(row) for x in row] for row in increments]
        profiles = {(normalized[0][j], normalized[1][j]) for j in range(size)}
        balances = [abs(int(qq[j])) * triple[1][i] for i, j in enumerate(support)]
        checks.check(
            label + ': four profiles and balanced actual middle row',
            profiles == {(1, 1), (1, 2), (2, 1), (2, 2)}
            and len(set(balances)) == 1
            and sum(qq[j] > 0 for j in support) == 2,
        )
    checks.check(
        label + ': dyadic coefficients and ordinary joint height',
        all(
            abs(int(qq[j])) <= 2**j and abs(int(qq[j])) & (abs(int(qq[j])) - 1) == 0
            for j in support
        )
        and max(abs(int(v)) for poly in (pp, qq) for v in poly) <= 4 * 2**p,
    )


def sparse_value(
    checks: Checker,
    label: str,
    pp: fmpz_poly,
    qq: fmpz_poly,
    c: list[int],
    contact: int,
    cap: int,
    depth: int,
) -> list[int]:
    """Restore precisely the lost contact and check the scalar and width bounds."""
    valuation = len(c) - contact
    z_power = fmpz_poly([0] * valuation + [1])
    row = pair(list(map(int, z_power * pp)), list(map(int, z_power * qq)), cap)
    _, _, _, q = point(depth)
    pv, qv = base.evaluate(list(map(int, pp)), q), base.evaluate(list(map(int, qq)), q)
    norm = base.norm(list(map(int, qq)))
    checks.check(
        label + ': nonzero value, exact scalar and restored width',
        qv >= Fraction(1, 4)
        and norm <= 4
        and abs(base.evaluate(c, q) - pv / qv) <= 16 * (2 * q) ** contact / (1 - 2 * q)
        and abs(image(row, cap, q)[1]) / base.norm(row[cap + 1 :])
        >= (2 * q) ** valuation / 16,
    )
    checks.check(
        label + ': restoration has full original contact and unchanged height',
        full_contact(row, c, cap)
        and max(map(abs, row)) == max(abs(int(v)) for poly in (pp, qq) for v in poly),
    )
    return row


def sparse_family(terms: int, h: int, count: int) -> tuple:
    """Construct four-term controls and the proved five-term counterfamily."""
    z = fmpz_poly([0, 1])
    if terms == 4:
        alpha = 2 ** (h - 1)
        block = alpha * z**h
        initial = fmpz_poly([1, 1] + [2 ** (i - 1) for i in range(2, h)])
        qq = (1 - block) * (1 + block**2)
        pp = initial * (1 + block**2) + z * block
        c = [
            alpha ** (i // h)
            * (
                1
                if i % h == 0
                else 1 + int(i // h % 4 in (1, 2))
                if i % h == 1
                else 2 ** (i % h - 1)
            )
            for i in range(count)
        ]
    else:
        base.require(terms == 5 and h >= 3, 'declared five-term family')
        alpha = 2**h
        qq = (1 - 2 * z) * (1 + alpha * z**h * (1 - z))
        pp = fmpz_poly([1] + [-1] * (h - 1) + [alpha - 1, -2 * alpha - 1])
        bits = '0' * (h + 1) + '1' * h + '0' + '1' * (h - 1)
        base.require(count <= 3 * h + 2, 'five-term binary contact interval')
        c = base.prefix(bits)[:count]
    return pp, qq, c


def sparse_family_control(checks: Checker, item: dict) -> None:
    """The whole cap lattice is paid; larger controls use a unit-triangular certificate."""
    terms, h, count, depth = (item[key] for key in ('terms', 'h', 'count', 'depth'))
    cap = 5 * count // 8 + item['extra_degree']
    pp, qq, c = sparse_family(terms, h, count)
    p = max(pp.degree(), qq.degree())
    row = pair(list(map(int, pp)), list(map(int, qq)), cap)
    den, _, _, q = point(depth)
    height = den ** (count // 4)
    label = f'{terms}-term h={h}, M={count}, L={cap}'
    checks.check(
        label + ': binary word, primitive full contact and complete-line degrees',
        c[0] == 1
        and all(b in (a, 2 * a) for a, b in pairwise(c))
        and full_contact(row, c, cap)
        and pp.gcd(qq) == 1
        and qq[0] == 1
        and p + cap < count
        and 8 * p <= 3 * count,
    )
    rank = cap - p + 1
    inverse = integer_series(fmpz_poly([1]), qq, rank)
    checks.check(
        label + ': integer right inverse of the shift-basis denominator block',
        (qq * fmpz_poly(inverse)).truncate(rank) == 1,
    )
    checks.check(
        label + ': every full shift-basis row fits the original price',
        max(map(abs, row)) <= height,
    )
    pv, qv = image(row, cap, q)
    checks.check(
        label + ': bounded actual common comparison and error',
        1 < pv / qv < 2 and abs(base.evaluate(c, q) - pv / qv) < 1,
    )
    if terms == 4:
        sparse_profile(checks, label, pp, qq, c, count)
        sparse_value(checks, label, pp, qq, c, count, cap, depth)
    else:
        values = integer_series(pp, qq, 3 * h + 3)
        expected = base.prefix('0' * (h + 1) + '1' * h + '0' + '1' * (h - 1))
        checks.check(
            label + ': exact first failure and false dyadic coefficient envelope',
            values[:-1] == expected
            and values[-1] == 4 * values[-2]
            and abs(int(qq[h + 1])) == 3 * 2**h > 2 ** (h + 1),
        )
        checks.check(
            label + ': factored successor has a strict radius-three certificate',
            qq
            == (1 - 2 * fmpz_poly([0, 1]))
            * (1 + 2**h * fmpz_poly([0, 1]) ** h * (1 - fmpz_poly([0, 1])))
            and Fraction(2, 3) ** h * Fraction(4, 3) < 1
            and qv > Fraction(1, 2),
        )
    if item['reconstruct']:
        rows, full, _, price = selected(c, cap, depth)
        checks.check(
            label + ': reconstructed complete paid lattice and evaluated line',
            len(rows) == full == rank
            and ranks(rows, cap, q) == (1, 1)
            and all(max(map(abs, candidate)) <= height for candidate in rows),
        )
        finite_literals(checks, label + ' complete prefix', rows, c, cap, depth, price)
    finite_literals(checks, label + ' original model', [row], c, cap, depth, height)
    damaged = row.copy()
    damaged[0] += 1
    checks.check(
        label + ': damaged contact rejected', not full_contact(damaged, c, cap)
    )


def sparse_controls(checks: Checker, data: dict) -> None:
    """Check the sparse theorem's strict boundary, contact loss and complete families."""
    boundary = data['boundary']
    c = base.prefix(boundary['bits'])
    pp, qq = fmpz_poly(boundary['numerator']), fmpz_poly(boundary['denominator'])
    checks.check(
        'sparse strict boundary: three terms and an interior pole at m=p+s',
        full_contact(pair(boundary['numerator'], boundary['denominator'], 2), c, 2)
        and pp.gcd(qq) == 1
        and len(c) == max(pp.degree(), qq.degree()) + qq.degree()
        and base.evaluate(boundary['denominator'], Fraction(1, 8))
        * base.evaluate(boundary['denominator'], Fraction(1, 7))
        < 0,
    )
    # This constant-denominator boundary has no tail equation and no fitting target cap.
    sparse_profile(
        checks,
        'constant sparse boundary',
        fmpz_poly([1, 1]),
        fmpz_poly([1]),
        [1, 1, 2],
        2,
    )
    for name in ('four_term', 'contact_loss'):
        item = data[name]
        c = base.prefix(item['bits'])
        pp, qq = fmpz_poly(item['numerator']), fmpz_poly(item['denominator'])
        contact = item.get('contact', len(c))
        cap, depth = item['cap'], item['depth']
        sparse_profile(checks, name, pp, qq, c, contact)
        row = sparse_value(checks, name, pp, qq, c, contact, cap, depth)
        if contact < len(c):
            checks.check(
                name + ': exact lost contact cannot be omitted',
                int((qq * fmpz_poly(c) - pp)[contact]) != 0
                and not full_contact(
                    pair(item['numerator'], item['denominator'], cap), c, cap
                ),
            )
        height = point(depth)[0] ** (len(c) // 4)
        finite_literals(checks, name, [row], c, cap, depth, height)
    items = list(data['small_families'])
    for item in data['coupled_families']:
        n = item['n']
        depth = n + 6
        count = (16 * 2**n + depth - 1) // depth
        for terms in (4, 5):
            items.append(
                dict(
                    item,
                    terms=terms,
                    h=count // (9 if terms == 4 else 3),
                    count=count,
                    depth=depth,
                    reconstruct=False,
                )
            )
    for item in items:
        sparse_family_control(checks, item)


def period_superposition(periods: list[int], count: int) -> tuple:
    """Build the integer model and an independently specified indicator prefix."""
    variable = fmpz_poly([0, 1])
    factors = [fmpz_poly([1] * period) for period in periods]
    product = fmpz_poly([1])
    for factor in factors:
        product *= factor
    numerator_sum = fmpz_poly([0])
    for period, factor in zip(periods, factors, strict=True):
        numerator_sum += variable ** (period - 1) * (product // factor)

    def lift(poly: fmpz_poly) -> fmpz_poly:
        result = [0] * (2 * poly.degree() + 1)
        for j in range(poly.degree() + 1):
            result[2 * j] = int(poly[j]) * 2**j
        return fmpz_poly(result)

    pp = (1 + variable) * lift(product) + variable * lift(numerator_sum)
    qq = lift((1 - variable) * product)
    c = [
        2 ** (i // 2)
        * (1 + sum((i // 2 + 1) % t == 0 for t in periods) if i % 2 else 1)
        for i in range(count)
    ]
    return pp, qq, c


def envelope_parameters(count: int) -> tuple[int, list[int]]:
    """The factorial construction uses integer arithmetic only."""
    size, factorial = 1, 1
    while (factorial * (size + 1)) ** 4 <= count:
        size += 1
        factorial *= size
    base.require(size >= 2, 'large-enough factorial construction')
    multiplier = count // (6 * size * factorial)
    periods = [multiplier * factorial + 1 + j * factorial for j in range(size)]
    return factorial, periods


def envelope_controls(checks: Checker, data: dict) -> None:
    """Check complete contact lines beyond every proposed fixed coefficient base."""
    for item in data['models']:
        periods = item['periods']
        size = len(periods)
        if 'n' in item:
            depth = item['n'] + 6
            count = (16 * 2 ** item['n'] + depth - 1) // depth
        else:
            count, depth = item['count'], item['depth']
        cap = 5 * count // 8 + item['extra_degree']
        first_failure = 2 * periods[0] * periods[1] - 1
        pp, qq, all_values = period_superposition(periods, first_failure + 1)
        c = all_values[:count]
        degree = max(pp.degree(), qq.degree())
        row = pair(list(map(int, pp)), list(map(int, qq)), cap)
        den, _, _, q = point(depth)
        height = den ** (count // 4)
        label = f'coefficient envelope r={size}, M={count}, L={cap}'
        checks.check(
            label + ': coprime periods and first binary failure',
            periods == sorted(periods)
            and periods[0] >= size + 2
            and all(
                gcd(a, b) == 1 for i, a in enumerate(periods) for b in periods[i + 1 :]
            )
            and all(b in (a, 2 * a) for a, b in pairwise(all_values[:-1]))
            and all_values[-1] == 3 * all_values[-2]
            and not (qq * fmpz_poly(all_values) - pp).truncate(first_failure + 1),
        )
        checks.check(
            label + ': primitive complete contact line and original price',
            count <= first_failure
            and pp.gcd(qq) == 1
            and qq[0] == 1
            and degree == 2 * (sum(periods) - size + 1)
            and degree + cap < count
            and 8 * degree <= 3 * count
            and max(map(abs, row)) <= (size + 2) * 2 ** sum(periods) <= height
            and full_contact(row, c, cap),
        )
        rank = cap - degree + 1
        inverse = integer_series(fmpz_poly([1]), qq, rank)
        checks.check(
            label + ': integer right inverse for the entire paid shift basis',
            (qq * fmpz_poly(inverse)).truncate(rank) == 1,
        )
        checks.check(
            label + ': exact early coefficient and failed fixed envelope',
            qq[2] == 2 * (size - 1)
            and (not item['failed_base'] or qq[2] > item['failed_base'] ** 2),
        )
        pv, qv = image(row, cap, q)
        block = 2 * q**2
        comparison = (1 + q) / (1 - block) + q * sum(
            block ** (t - 1) / (1 - block**t) for t in periods
        )
        checks.check(
            label + ': exact positive-factor comparison and paid width exit',
            pv == comparison * qv
            and 1 < comparison < 2
            and abs(base.evaluate(c, q) - comparison) < 1
            and qv > Fraction(7, 8)
            and base.norm(list(map(int, qq))) < Fraction(3, 2) * 2**size
            and qv / base.norm(list(map(int, qq))) > Fraction(7, 12 * 2**size),
        )
        if item['reconstruct']:
            rows, full, _, price = selected(c, cap, depth)
            checks.check(
                label + ': reconstructed complete original-height prefix',
                len(rows) == full == rank
                and ranks(rows, cap, q) == (1, 1)
                and all(max(map(abs, candidate)) <= height for candidate in rows),
            )
            finite_literals(
                checks, label + ' complete prefix', rows, c, cap, depth, price
            )
        finite_literals(checks, label + ' original model', [row], c, cap, depth, height)
        damaged = row.copy()
        damaged[0] += 1
        checks.check(
            label + ': damaged contact rejected', not full_contact(damaged, c, cap)
        )
    for n in data['parameter_only_n']:
        depth = n + 6
        count = (16 * 2**n + depth - 1) // depth
        factorial, periods = envelope_parameters(count)
        size = len(periods)
        degree = 2 * (sum(periods) - size + 1)
        checks.check(
            f'factorial parameters n={n}: exact degree, contact and price inequalities',
            factorial**4 <= count < (factorial * (size + 1)) ** 4
            and periods[0] >= size + 2
            and all(
                gcd(a, b) == 1 for i, a in enumerate(periods) for b in periods[i + 1 :]
            )
            and degree + 5 * count // 8 < count
            and count <= 2 * periods[0] * periods[1] - 1
            and sum(periods) + (size + 1).bit_length() <= depth * (count // 4),
        )


def main() -> int:
    """Run the declared finite domain, with no optional search path."""
    evidence_parser(__doc__ or '').parse_args()
    checks = Checker()
    data = json.loads((HERE / 'assets' / 'controls.json').read_text())
    items = data['models']
    base.require(
        len(items) == 2
        and [item['label'] for item in items] == ['interior_pole', 'small_pole'],
        'two prescribed model controls',
    )
    inherited_controls(checks)
    for item in items:
        pole_control(checks, item)
    valuation_control(checks, items[0])
    overlap_control(checks, data['overlap'])
    conductor_controls(checks, data['conductor'])
    hankel_controls(checks, json.loads((HERE / 'assets' / 'hankel.json').read_text()))
    sparse_controls(checks, json.loads((HERE / 'assets' / 'sparse.json').read_text()))
    envelope_controls(
        checks, json.loads((HERE / 'assets' / 'coefficient_envelopes.json').read_text())
    )
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
