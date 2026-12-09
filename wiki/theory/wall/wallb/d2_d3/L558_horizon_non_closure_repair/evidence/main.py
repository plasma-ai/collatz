#!/usr/bin/env python3
"""Machine evidence for L558 (qualified horizon non-closure).

The script checks, in exact integer/rational arithmetic:

1. The rational enclosure of log2(3) by its two integer power comparisons.
2. Both closed 2-adic formulas for 3^j - 1 and 3^j + 1.
3. At EVERY t in one contiguous range (quick: 2..120; full: 2..300),
   direct forward simulation with ``tools.core.maps.collatz_t`` gives the
   JUMP_X1 word, endpoint, and GENERAL read vector

       (-1, 1, 1+Lm(t-1), 1+Lp(t-1), 1+Lm(t)).

   The assertion is not specialized to odd t: its fourth coordinate is
   checked as 2 on odd t and 3 on even t through the parity-split formula.
4. The observed C(eps,v) classes partition the whole tested range, each
   carries its predicted vector, and distinct observed classes carry distinct
   vectors. A symmetric finite integer range separately checks that 0 and 1
   are exactly the two omitted parameters in the global class partition.
   Global partition/maximality is an algebraic proof in _proof.md; the machine
   check is honestly bounded to the ranges named in its labels and JSON.
5. Contiguous family coverage where the statement quantifies universally:
   ANCHOR at every t and JUMP_X at every odd t in the same contiguous
   ranges as JUMP_X1, DESC at every t and DESC_CLIMB at every (t, g) in a
   full grid (quick: [1,20]; full: [1,40]) plus one deep member, each from
   its smallest admissible parameter. In full mode every defined response
   family is explicitly gated beyond 2^190 by ``bit_length() > 190`` and
   direct comparison with 2^190.
6. The C(1,1) constant-read data, exact rational bounds for the coefficient
   L3-1, two witnesses for the conditional necessary cone, and a concrete
   B1-domination ladder.

No L301 evidence module is imported. The map comes from the shared tools
package and every family/read formula is implemented here.

Expected runtime: --quick under 2 seconds; full under 5 seconds.
The default is full mode. A structured deterministic summary is written to
``output/l558_evidence.json``. Exit 0 means every named check passed.
"""

from __future__ import annotations

import importlib.util
import itertools
import json
import sys
import types
from collections import defaultdict
from fractions import Fraction
from pathlib import Path


def _find_repo_root(start: Path) -> Path:
    """Locate the repository root containing tools/core."""
    for candidate in (start, *start.parents):
        if (candidate / 'tools' / 'core').is_dir():
            return candidate
    raise RuntimeError(f'cannot locate repository root above {start}')


HERE = Path(__file__).resolve().parent
ROOT = _find_repo_root(HERE)


def load_shared_core() -> tuple[object, object, object, object]:
    """Load tracked tools/core modules without importing unrelated CLI deps."""
    core_dir = ROOT / 'tools' / 'core'
    package_name = '_l558_shared_core'
    package = types.ModuleType(package_name)
    package.__path__ = [str(core_dir)]
    sys.modules[package_name] = package

    loaded: dict[str, object] = {}
    for short_name in ('dyadic', 'harness', 'maps'):
        module_name = f'{package_name}.{short_name}'
        spec = importlib.util.spec_from_file_location(
            module_name, core_dir / f'{short_name}.py'
        )
        if spec is None or spec.loader is None:
            raise RuntimeError(f'cannot load tracked shared module {short_name}')
        module = importlib.util.module_from_spec(spec)
        sys.modules[module_name] = module
        spec.loader.exec_module(module)
        loaded[short_name] = module
    return (
        loaded['harness'].Checker,
        loaded['harness'].evidence_parser,
        loaded['dyadic'].v2,
        loaded['maps'].collatz_t,
    )


Checker, evidence_parser, v2, collatz_t = load_shared_core()


U_LABELS = ('x', 'x+1', 'x-1', 'x+3', '3x+1')
OUT = HERE / 'output'


def u_values(x: int) -> tuple[int, int, int, int, int]:
    """Evaluate U_PRIMARY in its statement order."""
    return (x, x + 1, x - 1, x + 3, 3 * x + 1)


def window_profile(
    x0: int, k: int
) -> tuple[str, int, int, tuple[int, int, int, int, int]]:
    """Return parity word, odd count, endpoint, and endpoint read increments."""
    x = x0
    letters: list[str] = []
    odd_count = 0
    for _ in range(k):
        odd = x & 1
        letters.append('1' if odd else '0')
        odd_count += odd
        x = collatz_t(x)
    start_reads = u_values(x0)
    end_reads = u_values(x)
    if 0 in start_reads or 0 in end_reads:
        raise ValueError('nu2(0) is outside the MARF read domain')
    increments = tuple(v2(b) - v2(a) for a, b in zip(start_reads, end_reads))
    return ''.join(letters), odd_count, x, increments


def endpoint_only(x0: int, k: int) -> tuple[str, int]:
    """Return word and endpoint even when a U_PRIMARY endpoint read vanishes."""
    x = x0
    letters: list[str] = []
    for _ in range(k):
        letters.append('1' if x & 1 else '0')
        x = collatz_t(x)
    return ''.join(letters), x


def horizon_k(x: int) -> int:
    """Compute horizon k."""
    return x.bit_length() - 1


def lm(j: int) -> int:
    """Compute lm."""
    if not (j >= 1):
        raise AssertionError('check failed: j >= 1')
    return 1 if j & 1 else 2 + v2(j)


def lp(j: int) -> int:
    """Compute lp."""
    if not (j >= 1):
        raise AssertionError('check failed: j >= 1')
    return 2 if j & 1 else 1


def anchor(t: int) -> int:
    """Compute anchor."""
    if not (t >= 2):
        raise AssertionError('check failed: t >= 2')
    return (1 << t) - 1


def jump_x1(t: int) -> int:
    """Compute jump x1."""
    if not (t >= 2):
        raise AssertionError('check failed: t >= 2')
    return 2 * ((1 << t) - 1)


def jump_x(t: int) -> int:
    """Compute jump x."""
    if not (t >= 3 and t & 1):
        raise AssertionError('check failed: t >= 3 and t & 1')
    z, remainder = divmod((1 << (t + 1)) - 1, 3)
    if not (remainder == 0):
        raise AssertionError('check failed: remainder == 0')
    return 2 * z


def desc_climb(t: int, g: int) -> int:
    """Compute desc climb."""
    if not (t >= 1 and g >= 1):
        raise AssertionError('check failed: t >= 1 and g >= 1')
    return (1 << t) * ((1 << (g + 1)) - 1)


def jump_x1_expected(t: int) -> tuple[int, int, int, int, int]:
    """General all-parity closed form; never an odd-grid specialization."""
    return (-1, 1, 1 + lm(t - 1), 1 + lp(t - 1), 1 + lm(t))


def class_key(t: int) -> tuple[int, int]:
    """Unique (eps,v) for t outside {0,1}."""
    eps = t % 2
    return eps, v2(t - eps)


def in_class(t: int, eps: int, valuation: int) -> bool:
    """Compute in class."""
    modulus = 1 << (valuation + 1)
    return (t - (eps + (1 << valuation))) % modulus == 0


def main() -> int:
    """Run the evidence verification suite."""
    args = evidence_parser(
        'L558: qualified JUMP_X1 constancy classes, horizon-family '
        'responses, and the nonempty necessary cone.'
    ).parse_args()
    quick = args.quick
    checker = Checker()

    # A. L3 enclosure: no floating-point logarithm participates.
    checker.check('2^84 < 3^53', 2**84 < 3**53)
    checker.check('3^306 < 2^485', 3**306 < 2**485)
    lower_slope = Fraction(84, 53) - 1
    upper_slope = Fraction(485, 306) - 1
    checker.check(
        'L3-1 is bracketed by positive rationals 31/53 and 179/306',
        lower_slope == Fraction(31, 53)
        and upper_slope == Fraction(179, 306)
        and 0 < lower_slope < upper_slope,
    )

    # B. LTE formulas.
    jmax = 200 if quick else 1200
    checker.check(
        f'Lm(j) closed form for every 1 <= j <= {jmax}',
        all(v2(3**j - 1) == lm(j) for j in range(1, jmax + 1)),
    )
    checker.check(
        f'Lp(j) closed form for every 1 <= j <= {jmax}',
        all(v2(3**j + 1) == lp(j) for j in range(1, jmax + 1)),
    )

    # C. JUMP_X1 on EVERY parameter in a contiguous all-parity range.
    tmax = 120 if quick else 300
    jump_rows: dict[int, tuple[int, int, int, int, int]] = {}
    structure_ok = True
    formula_ok = True
    parity_split_ok = True
    for t in range(2, tmax + 1):
        x0 = jump_x1(t)
        k0 = horizon_k(x0)
        word, odd_count, endpoint, increments = window_profile(x0, k0)
        jump_rows[t] = increments
        structure_ok &= (
            k0 == t
            and word == '0' + '1' * (t - 1)
            and odd_count == t - 1
            and endpoint == 2 * 3 ** (t - 1) - 1
        )
        formula_ok &= increments == jump_x1_expected(t)
        if t & 1:
            valuation = v2(t - 1)
            parity_split_ok &= increments == (-1, 1, 3 + valuation, 2, 2)
        else:
            valuation = v2(t)
            parity_split_ok &= increments == (-1, 1, 2, 3, 3 + valuation)
    checker.check(
        f'JUMP_X1 structure at every t in [2,{tmax}]',
        structure_ok,
    )
    checker.check(
        f'general JUMP_X1 vector at every t in [2,{tmax}]',
        formula_ok,
    )
    checker.check(
        'parity split is explicit: D_{x+3}=2 on odd t and 3 on even t',
        parity_split_ok
        and all(jump_rows[t][3] == 2 for t in range(3, tmax + 1, 2))
        and all(jump_rows[t][3] == 3 for t in range(2, tmax + 1, 2)),
    )

    # D. The constancy fibers, with bounded scope stated in every label.
    by_class: dict[tuple[int, int], list[int]] = defaultdict(list)
    for t in range(2, tmax + 1):
        key = class_key(t)
        by_class[key].append(t)
    checker.check(
        f'each t in [2,{tmax}] belongs to its unique C(eps,v), v>=1',
        all(
            valuation >= 1 and in_class(t, eps, valuation)
            for (eps, valuation), ts in by_class.items()
            for t in ts
        )
        and sorted(t for ts in by_class.values() for t in ts)
        == list(range(2, tmax + 1)),
    )
    class_vectors: dict[tuple[int, int], tuple[int, int, int, int, int]] = {}
    fibers_ok = True
    for (eps, valuation), ts in sorted(by_class.items()):
        expected = (
            (-1, 1, 3 + valuation, 2, 2) if eps == 1 else (-1, 1, 2, 3, 3 + valuation)
        )
        vectors = {jump_rows[t] for t in ts}
        fibers_ok &= vectors == {expected}
        class_vectors[(eps, valuation)] = expected
    checker.check(
        f'each observed C(eps,v) in [2,{tmax}] has its predicted vector',
        fibers_ok,
    )
    checker.check(
        f'distinct observed C(eps,v) in [2,{tmax}] carry distinct vectors',
        len(set(class_vectors.values())) == len(class_vectors),
    )
    symmetric_bound = 300 if quick else 1000
    missing: list[int] = []
    global_window_ok = True
    for t in range(-symmetric_bound, symmetric_bound + 1):
        memberships = [
            (eps, valuation)
            for eps in (0, 1)
            for valuation in range(1, 12)
            if in_class(t, eps, valuation)
        ]
        if not memberships:
            missing.append(t)
        else:
            global_window_ok &= (
                t not in (0, 1)
                and len(memberships) == 1
                and memberships[0] == class_key(t)
            )
    checker.check(
        f'on [-{symmetric_bound},{symmetric_bound}], C(eps,v) omit exactly '
        '0 and 1 and otherwise partition',
        global_window_ok and missing == [0, 1],
    )
    vmax = max(valuation for _, valuation in by_class)
    density_partial = 2 * sum(
        (Fraction(1, 1 << (valuation + 1)) for valuation in range(1, vmax + 1)),
        start=Fraction(0),
    )
    checker.check(
        f'exact density sum through v={vmax} is 1-2^-{vmax}',
        density_partial == 1 - Fraction(1, 1 << vmax),
    )
    c11 = [t for t in range(2, tmax + 1) if in_class(t, 1, 1)]
    checker.check(
        'C(1,1) is exactly t == 3 mod 4 and D=(-1,1,4,2,2)',
        c11 == [t for t in range(2, tmax + 1) if t % 4 == 3]
        and all(jump_rows[t] == (-1, 1, 4, 2, 2) for t in c11),
    )
    checker.check(
        f'D(t) fibers equal (parity,nu2(t(t-1))) fibers on [2,{tmax}]',
        all(class_key(t) == (t % 2, v2(t * (t - 1))) for t in range(2, tmax + 1)),
    )

    # E. The remaining exact families, including their lower boundaries.
    high_base = 63 if quick else 195  # deep DESC_CLIMB base for the reach gate
    grid_max = 20 if quick else 40  # contiguous DESC / DESC_CLIMB coverage
    anchor_ts = list(range(2, tmax + 1))
    anchor_ok = True
    for t in anchor_ts:
        word, odd_count, endpoint, increments = window_profile(
            anchor(t), horizon_k(anchor(t))
        )
        anchor_ok &= (
            word == '1' * (t - 1)
            and odd_count == t - 1
            and endpoint == 2 * 3 ** (t - 1) - 1
            and increments == (0, 1 - t, lm(t - 1), lp(t - 1), lm(t))
        )
    checker.check(
        'ANCHOR exact word, endpoint, and general all-parity read vector '
        f'at every t in [2,{tmax}]',
        anchor_ok,
    )

    # t itself is 2^s on these ladders, so modest s already exercises
    # thousands of exact map steps; keep the advertised finite scope explicit.
    ladder_smax = 9 if quick else 12
    checker.check(
        f'ANCHOR ladders have reads 2+s for every 1 <= s <= {ladder_smax}',
        all(
            window_profile(anchor(1 + (1 << s)), 1 << s)[3][2] == 2 + s
            and window_profile(anchor(1 << s), (1 << s) - 1)[3][4] == 2 + s
            for s in range(1, ladder_smax + 1)
        ),
    )

    jump_ts = list(range(3, tmax + 1, 2))
    jump_ok = True
    for t in jump_ts:
        x0 = jump_x(t)
        word, odd_count, endpoint, increments = window_profile(x0, horizon_k(x0))
        jump_ok &= (
            horizon_k(x0) == t
            and word == '01' + '0' * (t - 2)
            and odd_count == 1
            and endpoint == 4
            and increments == (1, 0, 0, 0, 0)
        )
    checker.check(
        f'JUMP_X exact formula at every odd t in [3,{tmax}], including the '
        't=3 boundary',
        jump_ok,
    )
    word_t1, endpoint_t1 = endpoint_only(2, 1)
    checker.check(
        'JUMP_X t=1 is correctly excluded: 2 has word 0 and endpoint 1',
        word_t1 == '0' and endpoint_t1 == 1 and u_values(endpoint_t1)[2] == 0,
    )

    desc_ok = True
    for t in [*range(1, grid_max + 1), high_base]:
        word, endpoint = endpoint_only(1 << t, t)
        desc_ok &= word == '0' * t and endpoint == 1 and (endpoint - 1) == 0
    checker.check(
        f'DESC reaches 1 on [1,{grid_max}] and its endpoint x-1 read is '
        'zero (no MARF row)',
        desc_ok,
    )

    desc_pairs = [
        (t, g) for t in range(1, grid_max + 1) for g in range(1, grid_max + 1)
    ] + [(high_base, 11)]
    desc_climb_ok = True
    for t, g in desc_pairs:
        x0 = desc_climb(t, g)
        word, odd_count, endpoint, increments = window_profile(x0, horizon_k(x0))
        desc_climb_ok &= (
            horizon_k(x0) == t + g
            and word == '0' * t + '1' * g
            and odd_count == g
            and endpoint == 2 * 3**g - 1
            and increments == (-t, 1, 1 + lm(g), 1 + lp(g), 1 + lm(g + 1))
        )
    checker.check(
        f'DESC_CLIMB exact formula on all of [1,{grid_max}]^2 plus '
        f'(t,g)=({high_base},11), including t=g=1',
        desc_climb_ok,
    )

    advertised_power = 60 if quick else 190
    high_members = {
        'ANCHOR': anchor(anchor_ts[-1]),
        'JUMP_X1': jump_x1(tmax),
        'JUMP_X': jump_x(jump_ts[-1]),
        'DESC_CLIMB': desc_climb(high_base, 11),
    }
    checker.check(
        f'every defined response family has a member beyond 2^{advertised_power}',
        all(
            value.bit_length() > advertised_power and value > (1 << advertised_power)
            for value in high_members.values()
        ),
    )

    # F. Qualified slope data and cone consistency.
    checker.check(
        'selected C(1,1) grid has constant reads while the unqualified '
        'JUMP_X1 range varies',
        len(c11) >= 2
        and {jump_rows[t] for t in c11} == {(-1, 1, 4, 2, 2)}
        and len({jump_rows[t] for t in range(2, tmax + 1)}) > 1,
    )

    # Rows: alpha<=0, -alpha<=0, -B1<=0, -B0<=0, and the beta pair
    # only on the B1=0 face.
    alpha, b0, b1, bx_minus, b3x_plus = 0, 1, 1, 0, 0
    relative_interior_rows = (
        alpha <= 0,
        -alpha <= 0,
        -b1 < 0,
        -b0 < 0,
        (b1 != 0) or (bx_minus <= 0 and b3x_plus <= 0),
    )
    checker.check(
        'relative-interior cone witness (alpha,B0,B1,b_x-1,b_3x+1)=(0,1,1,0,0)',
        all(relative_interior_rows),
    )
    alpha, b0, b1, bx_minus, b3x_plus = 0, 1, 0, -1, -1
    boundary_rows = (
        alpha <= 0,
        -alpha <= 0,
        -b1 <= 0,
        -b0 <= 0,
        (b1 != 0) or (bx_minus <= 0 and b3x_plus <= 0),
    )
    checker.check(
        'B1=0 face witness activates and satisfies both conditional beta rows',
        all(boundary_rows),
    )
    # One deliberately hostile positive ladder coefficient and a bounded
    # remainder: -2^s + 7(s+2) + 13 is eventually negative and decreasing.
    domination_values = [-(1 << s) + 7 * (s + 2) + 13 for s in range(10, 81)]
    checker.check(
        'B1-domination: -2^s + 7(s+2) + 13 is negative and strictly '
        'decreasing for 10<=s<=80',
        domination_values[0] < 0
        and all(a > b for a, b in itertools.pairwise(domination_values)),
    )

    failures = checker.failures
    summary = {
        'claim': 'L558',
        'mode': 'quick' if quick else 'full',
        'arithmetic': 'exact integers and fractions; no floating point',
        'checks': {
            'L3_enclosure': ['2^84 < 3^53', '3^306 < 2^485'],
            'LTE_j_range': [1, jmax],
            'JUMP_X1_t_range_every_integer': [2, tmax],
            'ANCHOR_t_range_every_integer': [2, tmax],
            'JUMP_X_t_range_every_odd': [3, tmax],
            'DESC_and_DESC_CLIMB_grid_range': [1, grid_max],
            'class_partition_finite_window': [-symmetric_bound, symmetric_bound],
            'observed_class_v_range': [1, vmax],
            'family_reach_strictly_beyond_power': advertised_power,
            'C_1_1_vector': [-1, 1, 4, 2, 2],
        },
        'scope': {
            'global_partition_proved_in': '_proof.md',
            'class_union': 'Z \\ {0,1}; all admissible t>=2 are covered',
            'JUMP_X_domain': 'odd t>=3',
            'part_iii': (
                'proof citation to L198/L199 (tiers read off their live '
                'ledger rows); no machine re-proof and no '
                'certificate-validity claim'
            ),
        },
        'high_member_bit_lengths': {
            name: value.bit_length() for name, value in high_members.items()
        },
        'failures': failures,
    }
    OUT.mkdir(exist_ok=True)
    (OUT / 'l558_evidence.json').write_text(
        json.dumps(summary, indent=2, sort_keys=True) + '\n',
        encoding='utf-8',
    )
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
