"""Exact two-scale reset-height argument, finite remainder and guarded switch."""

from __future__ import annotations

import importlib.util
import json
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path

from tools import Checker

SOURCE = Path(__file__).resolve().parents[2] / 'evidence/main.py'
spec = importlib.util.spec_from_file_location('reset_evidence', SOURCE)
if spec is None or spec.loader is None:
    raise RuntimeError('missing retained evidence')
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
P = (1, 2)
U = P * 3 + (2,)
V = P * 2 + (2,)


def primitive(word: tuple[int, ...]) -> bool:
    """Check the least period using the prefix function."""
    pi = [0] * len(word)
    for i in range(1, len(word)):
        j = pi[i - 1]
        while j and word[i] != word[j]:
            j = pi[j - 1]
        if word[i] == word[j]:
            j += 1
        pi[i] = j
    p = len(word) - pi[-1]
    return p == len(word) or len(word) % p != 0


def full_clock_check(
    check: Checker, word: tuple[int, ...], phases: list[int], D: int, A: int
) -> None:
    """Check all reset rows and the telescoping exponents without huge products."""
    total_s = total_qs = 0
    starts = set()
    for i, e in enumerate(word):
        if e != 2:
            continue
        q = base.valuation(3 * phases[i] + D) - 1
        next_n = phases[(i + 1) % len(word)]
        s = base.valuation(next_n + D)
        check.check('bounded exact clocks', q == 1 and s in (1, 2))
        check.check('terminal quotient above one', next_n + D >= 2**s * D)
        j = (i + s) % len(word)
        check.check('next reset has exponent two', word[j] == 2)
        check.check(
            'exact raw reset row',
            3 * (phases[j] + D) * 2 ** (q + s)
            == 3**s * (3 * (phases[i] + D) + (2**q - 1) * 2 * D),
        )
        starts.add(j)
        total_s += s
        total_qs += q + s
    check.check('all resets telescope once', len(starts) == word.count(2))
    check.check('whole reset product powers', total_s == len(word) and total_qs == A)


def remainder(check: Checker) -> dict[str, object]:
    """Verify every small representative and the tail's exact constants."""
    X = Y = C = E = 1
    t = 0
    least = None
    at = None
    for r in range(1, 2048):
        X *= 2048
        Y *= 2187
        while X <= Y:
            t += 1
            X *= 256
            Y *= 243
            C *= 256
            E *= 243
        check.check('least positive second count', X > Y)
        check.check('previous count nonpositive', 243 * X <= 256 * Y)
        check.check('complete strict core bound', X - Y > C - E)
        ratio = Fraction(X - Y, C - E)
        if least is None or ratio < least:
            least, at = ratio, (r, t)
    check.check('finite minimum', least == Fraction(5077565, 6487) and at == (1, 2))
    check.check('tail base', 11 * 2048 > 18434 + 5 * 14 and 7 * 2048 < 2**14)
    check.check('tail induction', 2**11 > 2**5)
    margin = 2048 * 256**2 - 2187 * 243**2
    check.check('nonsector positive margin', margin == 5077565)
    check.check('nonsector strict unit bound', margin * 2048 > 2048 * 256**2)
    for r in range(1, 8):
        for t in range(1, 10):
            rho, D, A = base.word_data(U * r + V * t)
            yn = (rho + 5 * D) // 6
            check.check('ordinary-cut numerator', rho + 5 * D == 6 * yn)
            check.check(
                'two-scale fixed-point identity',
                13 * (139 * yn + 512 * D) == 15552 * 2 ** (11 * r) * (256**t - 243**t),
            )
            check.check('fixed-point unit multiplier', gcd(D, 15552) == 1)
            check.check(
                'sector coordinates',
                11 * r + 8 * t == A and 0 < r + t < Fraction(3 * r + 2 * t, 2),
            )
    return {
        'representatives': 2047,
        'least_ratio': [least.numerator, least.denominator],
        'at': at,
    }


def height(check: Checker) -> list[dict[str, int]]:
    """Replay three complete large rational cycles with bounded run lengths."""
    out = []
    for r, t in ((323, 407), (673, 848), (1496, 1885)):
        word = U * r + V * t
        rho, D, A = base.word_data(word)
        check.check('primitive source', primitive(word))
        check.check('positive defect', D > 0)
        phases = base.literal_phases(check, word, rho, D)
        low, high = min(phases), max(phases)
        check.check('source starts at global minimum', rho == low)
        check.check('fixed minimum window', 60000 * D < low < 120000 * D)
        check.check('nonordinary source', D // gcd(rho, D) > 1)
        check.check('reset log lower comparison', 2500 * 3 ** len(word) < 2499 * 2**A)
        check.check('reset log upper comparison', 1251 * 3 ** len(word) > 1250 * 2**A)
        check.check(
            'strict boundary height gain', high * 2 ** (11 * r) > low * 3 ** (7 * r)
        )
        check.check('exponential period conversion', len(word) < 17 * r)
        cursor = 0
        zfloor = None
        for run in (3,) * r + (2,) * t:
            yn = phases[cursor] + 5 * D
            den = 6 * 8**run * D
            check.check('all real run quotients above one', yn >= den)
            zfloor = yn // den if zfloor is None else min(zfloor, yn // den)
            cursor += 2 * run + 1
        check.check('all run cuts visited', cursor == len(word))
        full_clock_check(check, word, phases, D, A)
        out.append(
            {
                'r': r,
                't': t,
                'K': len(word),
                'A': A,
                'minimum_floor': low // D,
                'minimum_quotient_floor': zfloor,
                'height_ratio_bit_floor': (high // low).bit_length() - 1,
            }
        )
    return out


def guarded_switch(check: Checker) -> dict[str, object]:
    """Reconstruct the fixed four swaps, with every original real guard."""
    payload = json.loads((SOURCE.parent / 'assets/run_quotients.json').read_text())
    runs = payload['runs'][:]
    for i in (3, 5, 10, 66):
        runs[i], runs[i + 1] = runs[i + 1], runs[i]
    check.check(
        'bounded macro alphabet', set(runs) == {2, 3} and payload['E_length'] == 1
    )
    check.check('fixed macro counts', runs.count(3) == 60 and runs.count(2) == 76)
    word = tuple(e for r in runs for e in P * r + (2,))
    rho, D, A = base.word_data(word)
    check.check('primitive guarded word', primitive(word))
    check.check('unchanged full totals', len(word) == 800 and A == 1268)
    phases = base.literal_phases(check, word, rho, D)
    check.check('large ordinary-sized minimum', 9235 * D < min(phases) < 9236 * D)
    cursor = 0
    for r in runs:
        check.check(
            'strong real quotient guard', phases[cursor] + 5 * D >= 3 * 6 * 8**r * D
        )
        cursor += 2 * r + 1
    check.check('all cuts checked', cursor == len(word))
    full_clock_check(check, word, phases, D, A)
    C = 256**76 - 243**76
    g = gcd(rho, D)
    check.check('exact new cancellation', g == 12965)
    check.check('grouped-core comparison', gcd(D, C) == 65 and C % g != 0)
    check.check(
        'unsupported prime is prime', all(2593 % d for d in range(2, isqrt(2593) + 1))
    )
    check.check('unsupported prime in source gcd', g % 2593 == 0 and C % 2593 == 726)
    check.check('strictly nonordinary', D // g > 1)
    return {
        'swap_indices': [3, 5, 10, 66],
        'gcd': g,
        'gcd_D_grouped_core': gcd(D, C),
        'unsupported_prime': 2593,
        'core_mod_prime': C % 2593,
        'minimum_floor': min(phases) // D,
    }


def main(mode: str = 'all') -> int:
    """Run every obligation, including the signed and multiplier controls."""
    check = Checker(quiet=True)
    results = {}
    if mode in ('all', 'exclusion'):
        results['remainder'] = remainder(check)
    if mode in ('all', 'height'):
        results['height'] = height(check)
    if mode in ('all', 'switch'):
        results['switch'] = guarded_switch(check)
    if mode not in ('all', 'exclusion', 'height', 'switch'):
        raise ValueError(f'unknown evidence mode: {mode}')
    base.check_controls(check)
    print(json.dumps(results, indent=2))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
