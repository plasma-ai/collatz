"""Finite formal-word and carry controls; infinite scope is in the proof."""

from __future__ import annotations

import importlib.util
import json
import math
from fractions import Fraction
from pathlib import Path

ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
)
CARRY = (
    ROOT
    / 'wiki/theory/g2_divergence/L4887_bounded_lag_formal_carry_controls/evidence/util/carry.py'
)
spec = importlib.util.spec_from_file_location('carry', CARRY)
carry = importlib.util.module_from_spec(spec)
spec.loader.exec_module(carry)


def ordinary_checks() -> dict[str, object]:
    """Replay complete ordinary pairs and nonlocking burst bounds."""
    rows = []
    valuation_count = 0
    for n in (27, 703, 6171, 23547, 17023, 5535):
        xs, ys, states, dx, dy = carry.complete_pair(n)
        K = max((abs(a) for a, c in states))
        count = 0
        best = None
        for t, ((a, c), x, y) in enumerate(zip(states, xs, ys)):
            if c:
                ddx, ddy = (carry.depth(x), carry.depth(y))
                v = (abs(c) & -abs(c)).bit_length() - 1
                if not v >= min(ddx, ddy):
                    raise ArithmeticError('v >= min(ddx, ddy)')
                if ddx != ddy:
                    if not v == min(ddx, ddy):
                        raise ArithmeticError('v == min(ddx, ddy)')
                valuation_count += 1
            if not y & 1 or (t and ys[t - 1] & 1):
                continue
            ell = carry.depth(y)
            if t + ell >= len(states):
                continue
            if any((not cc for aa, cc in states[t : t + ell + 1])):
                continue
            local_K = max((abs(aa) for aa, cc in states[t : t + ell + 1]))
            interruptions = sum(not xx & 1 for xx in xs[t : t + ell])
            if not interruptions <= 2 * local_K:
                raise ArithmeticError('interruptions <= 2 * local_K')
            A = (Fraction(8, 5) ** (2 * local_K + 1) - 1) / Fraction(3, 5)
            bound = 2 * local_K + A * (
                (abs(c) + 3**local_K).bit_length() + Fraction(6, 5) * local_K
            )
            if not ell <= bound:
                raise ArithmeticError('ell <= bound')
            count += 1
            ratio = ell / math.log2(abs(c) + 3**local_K)
            entry = {
                't': t,
                'ell': ell,
                'a': a,
                'c': c,
                'local_K': local_K,
                'interruptions': interruptions,
                'ratio': ratio,
                'D_X': dx[t],
                'D_Y': dy[t],
            }
            if best is None or ratio > best['ratio']:
                best = entry
        rows.append(
            {
                'n': n,
                'clocks': len(states),
                'K': K,
                'nonlocking_complete_runs': count,
                'largest_ratio': best,
            }
        )
    return {'valuation_checks': valuation_count, 'sources': rows}


def floor_log_ratio(num: int, den: int) -> int:
    """Return the exact floor of log2(num / den) for positive integers."""
    k = num.bit_length() - den.bit_length()
    if k >= 0:
        return k - (num < den << k)
    return k - (num << -k < den)


def formal_h1_blocks(N: int = 4096, J: int = 256) -> dict[str, object]:
    """Check exact valley bounds, ordinary witnesses and finite lag controls."""
    bits, starts, blocks = ([], [], [])
    one_count, zero_count, power3 = (0, 0, 1)
    for j in range(1, N + 1):
        R = j + J
        ell = (R.bit_length() - 1) // 2
        one_count += ell
        power3 *= 3**ell
        new_zero_count = floor_log_ratio(power3 * J * J, R * R << one_count)
        b = new_zero_count - zero_count
        if not (b >= 1 and 2 ** (b - 1 + ell) <= 3**ell):
            raise ArithmeticError('b >= 1 and 2 ** (b - 1 + ell) <= 3 ** ell')
        zero_count = new_zero_count
        num = power3 * J * J
        den = R * R << one_count + zero_count
        if not den <= num < 2 * den:
            raise ArithmeticError('den <= num < 2 * den')
        starts.append(len(bits))
        bits.extend([1] * ell + [0] * b)
        blocks.append((ell, b))
    F = [0.0] * (len(bits) + 1)
    D = [0] * (len(bits) + 1)
    d = 0
    for t in range(len(bits) - 1, -1, -1):
        d = d + 1 if bits[t] else 0
        F[t] = 1 + (2 / 3 if bits[t] else 2) * F[t + 1]
        D[t] = max(3 * d, D[t + 1] - 2)
    windows = []
    for left, right in ((256, 512), (512, 1024), (1024, 2048)):
        windows.append(
            {
                'first_block': left,
                'last_block': right - 1,
                'min_partial_F': min(F[starts[left - 1] : starts[right - 1]]),
                'min_partial_D': min(D[starts[left - 1] : starts[right - 1]]),
                'min_debt_ratio_1_1': min(
                    F[starts[j - 1]] / 2 ** (blocks[j - 1][0] / 1.1)
                    for j in range(left, right)
                ),
            }
        )
    finite_sources = []
    for H in (128, 256, 512):
        word = ''.join(map(str, bits[:H]))
        n = carry.ordinary_source(word)
        x = n
        for bit in bits[:H]:
            if not x & 1 == bit:
                raise ArithmeticError('x & 1 == bit')
            x = carry.T(x)
        finite_sources.append({'H': H, 'source': str(n), 'bits': n.bit_length()})
    witnesses = Path(__file__).resolve().parents[1] / 'assets' / 'finite_sources.json'
    if not finite_sources == json.loads(witnesses.read_text()):
        raise ArithmeticError('finite_sources == json.loads(witnesses.read_text())')
    a, c = (1, 0)
    paired = []
    lag_min = lag_max = 1
    for t, e in enumerate(bits[:8192], 1):
        a, c, _f = carry.step(a, c, e)
        lag_min, lag_max = (min(lag_min, a), max(lag_max, a))
        if t in (128, 512, 1024, 4096, 8192):
            paired.append(
                {
                    't': t,
                    'a': a,
                    'c_sign': (c > 0) - (c < 0),
                    'carry_bits': abs(c).bit_length(),
                    'lag_min': lag_min,
                    'lag_max': lag_max,
                }
            )
    return {
        'blocks': N,
        'clocks': len(bits),
        'windows': windows,
        'finite_ordinary_sources': finite_sources,
        'forced_half_source_prefix': paired,
    }


def controller_run_checks() -> dict[str, int]:
    """Replay every controller row at five lifts and nonlocking segments."""
    path = (
        ROOT
        / 'wiki/theory/g2_divergence/L4887_bounded_lag_formal_carry_controls/evidence/assets/controller.json'
    )
    data = json.loads(path.read_text())
    checked = 0
    runs = 0
    for a, residue, weight, output, expected_input, end_a, beta in data:
        for lift in (-2, -1, 0, 1, 7):
            c0 = residue + 512 * lift
            (aa, cc), word, states = carry.replay((a, c0), output)
            if not (word == expected_input and aa == end_a):
                raise ArithmeticError('word == expected_input and aa == end_a')
            if not sum(map(int, word)) == weight:
                raise ArithmeticError('sum(map(int, word)) == weight')
            if not all((-5 <= a1 <= -3 for a1, _ in states)):
                raise ArithmeticError('all((-5 <= a1 <= -3 for a1, _ in states))')
            if not Fraction(cc, 3 ** (-aa)) == Fraction(3**weight, 512) * Fraction(
                c0, 3 ** (-a)
            ) + Fraction(beta):
                raise ArithmeticError(
                    'Fraction(cc, 3 ** (-aa)) == Fraction(3 ** weight, 512) * Fraction(c0, 3 ** (-a)) + Fraction(beta)'
                )
            for start in range(9):
                if output[start] != '1' or (start and output[start - 1] == '1'):
                    continue
                end = start
                while end < 9 and output[end] == '1':
                    end += 1
                if any((not c1 for a1, c1 in states[start : end + 1])):
                    continue
                ell = end - start
                val = states[start][1]
                K = 5
                A = (Fraction(8, 5) ** (2 * K + 1) - 1) / Fraction(3, 5)
                bound = 2 * K + A * (
                    (abs(val) + 3**K).bit_length() + Fraction(6, 5) * K
                )
                if not ell <= bound:
                    raise ArithmeticError('ell <= bound')
                runs += 1
            checked += 1
    for r in (8, 16, 32, 64, 128):
        aa, cc = (0, 2**r)
        for _ in range(r):
            aa, cc, f = carry.step(aa, cc, 1)
            if not (aa == 0 and f == 1 and cc):
                raise ArithmeticError('aa == 0 and f == 1 and cc')
        if not cc == 3**r:
            raise ArithmeticError('cc == 3 ** r')
    return {
        'rows': len(data),
        'lifted_replays': checked,
        'nonlocking_segments': runs,
        'coefficient_lower_bound': 1,
    }


def sign_controls() -> dict[str, object]:
    """Check the native signed cycle multiplier and quinary coordinate."""
    minus = lambda n: (3 * n - 1) // 2 if n & 1 else n // 2
    if not [minus(x) for x in (5, 7, 10)] == [7, 10, 5]:
        raise ArithmeticError('[minus(x) for x in (5, 7, 10)] == [7, 10, 5]')
    if not Fraction(3, 2) * Fraction(3, 2) * Fraction(1, 2) == Fraction(9, 8):
        raise ArithmeticError(
            'Fraction(3, 2) * Fraction(3, 2) * Fraction(1, 2) == Fraction(9, 8)'
        )
    for x in range(1, 100):
        z = 3 * x + 1
        y = (5 * x + 1) // 2 if x & 1 else x // 2
        if not 3 * y + 1 == (5 * z // 2 if x & 1 else (z + 1) // 2):
            raise ArithmeticError(
                '3 * y + 1 == (5 * z // 2 if x & 1 else (z + 1) // 2)'
            )
    return {
        'minus_cycle': [5, 7, 10],
        'multiplier': '9/8',
        'quinary_native_integer_coordinate': '3*x+1',
    }
