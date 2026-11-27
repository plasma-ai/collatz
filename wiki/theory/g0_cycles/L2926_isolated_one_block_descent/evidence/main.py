"""Exact literal substitutions and scoped extension tests for L2926."""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path

from tools import Checker

Word = tuple[int, ...]


def data(word: Word, multiplier: int = 3, forcing: int = 1) -> tuple[int, int, int]:
    """Compose the literal affine word with exact integer coefficients."""
    rho = total = 0
    for exponent in word:
        rho = multiplier * rho + forcing * 2**total
        total += exponent
    return rho, 2**total - multiplier ** len(word), total


def valuation(n: int) -> int:
    """Return the two-adic valuation of a nonzero integer."""
    if not n:
        raise ValueError('zero valuation')
    return (n & -n).bit_length() - 1


def phases(check: Checker, word: Word) -> list[Fraction]:
    """Reconstruct every rational phase and check its exact odd exponent."""
    rho, delta, _ = data(word)
    if delta == 0:
        raise ValueError('zero conductor')
    x = Fraction(rho, delta)
    out = []
    for e in word:
        out.append(x)
        z = 3 * x + 1
        check.check('literal valuation', valuation(z.numerator) == e)
        x = z / 2**e
    check.check('literal closure', x == out[0])
    return out


def primitive_period(word: Word) -> int:
    """Find the least cyclic presentation period without assuming primitivity."""
    for p in range(1, len(word) + 1):
        if len(word) % p == 0 and word == word[:p] * (len(word) // p):
            return p
    raise ValueError('no period')


def coefficients(h: int) -> tuple[Fraction, Fraction]:
    """Return the proposed common affine substitution coefficients."""
    lam = Fraction(2, 3) + Fraction(16, 9) * Fraction(4, 9) ** h - Fraction(5, 3 * 2**h)
    mu = Fraction(7, 3) + Fraction(56, 9) * Fraction(4, 9) ** h - Fraction(25, 3 * 2**h)
    return lam, mu


def target(r: int, h: int) -> Word:
    """Construct the positive literal target for one complete source run."""
    if r == h:
        return (1,) * (2 * h) + (h + 2,)
    if r < h:
        raise ValueError('run below the chosen minimum')
    return (1,) * (2 * h + 2) + (2, 1) * (r - h - 1) + (h + 3,)


def check_run_list(check: Checker, runs: tuple[int, ...], h: int) -> dict[str, int]:
    """Check full source and target cycles, denominator transport and both ranks."""
    source = tuple(e for r in runs for e in (1, 2) * r + (2,))
    dest = tuple(e for r in runs for e in target(r, h))
    rho, delta, a = data(source)
    rt, dt, at = data(dest)
    if delta <= 0 or not any(runs):
        raise ValueError('nontrivial positive source required')
    lam, mu = coefficients(h)
    check.check('same complete totals', (dt, at, len(dest)) == (delta, a, len(source)))
    check.check('complete numerator transport', rt == lam * rho + mu * delta)
    xs, zs = phases(check, source), phases(check, dest)
    cursor = 0
    for r in runs:
        check.check('actual boundary conjugacy', zs[cursor] == lam * xs[cursor] + mu)
        cursor += 2 * r + 1
    q, qt = xs[0].denominator, zs[0].denominator
    check.check('no new denominator', q % qt == 0)
    source_blocks = sum(e > 1 for e in source)
    target_blocks = sum(e > 1 for e in dest)
    check.check('strict presented block decrease', target_blocks < source_blocks)
    check.check('nontrivial literal target', 1 in dest)
    check.check('positive target', min(zs) > 0)
    if min(xs) > 7:
        check.check('strict minimum decrease', min(zs) < min(xs))
    if primitive_period(source) == len(source):
        pt = primitive_period(dest)
        check.check(
            'primitive block decrease', sum(e > 1 for e in dest[:pt]) < source_blocks
        )
    return {
        'K': len(source),
        'A': a,
        'source_blocks': source_blocks,
        'target_blocks': target_blocks,
        'source_min_floor': min(xs).__floor__(),
        'target_min_floor': min(zs).__floor__(),
    }


def one_block_targets(word: Word) -> list[tuple[Word, int]]:
    """List every one-block target at the source's exact length and total."""
    k, excess = len(word), sum(word) - len(word)
    return [
        (w, data(w)[0])
        for i in range(k)
        for w in [(1,) * i + (excess + 1,) + (1,) * (k - i - 1)]
    ]


def common_contractions(words: list[Word]) -> list[tuple[Fraction, Fraction]]:
    """Exhaust the finite target dictionary for one common affine contraction."""
    choices = [one_block_targets(w) for w in words]
    rd = [data(w)[:2] for w in words]
    det = rd[0][0] * rd[1][1] - rd[1][0] * rd[0][1]
    if not det:
        raise ValueError('singular source pair')
    out = []
    for (_, r), (_, s) in product(*choices[:2]):
        lam = Fraction(r * rd[1][1] - s * rd[0][1], det)
        mu = Fraction(rd[0][0] * s - rd[1][0] * r, det)
        if 0 < lam < 1 and all(
            any(rr == lam * rd[j][0] + mu * rd[j][1] for _, rr in choices[j])
            for j in range(2, len(words))
        ):
            out.append((lam, mu))
    return out


def extension_checks(check: Checker) -> dict[str, object]:
    """Test the mixed dictionary, boundary repairs, odd normalizer and carries."""
    b, c, e = (1, 2, 2), (1, 1, 2, 2), (2,)
    check.check(
        'two dictionary normalizer',
        common_contractions([b, c]) == [(Fraction(6, 7), Fraction(-1, 7))],
    )
    check.check('three dictionary failure', common_contractions([b, c, e]) == [])
    residues = []
    for w in (e + c, c + e, e + b, b + e):
        rho, delta, _ = data(w)
        residue = (6 * rho - delta) % 7
        residues.append(residue)
        check.check('context regrouping has noninteger forcing', residue != 0)
        check.check('context one-block failure', common_contractions([b, c, w]) == [])
    check.check('regrouping residue pins', residues == [6, 5, 2, 6])
    for w, v in ((b, (1, 1, 3)), (c, (1, 1, 1, 3)), (e + e, (1, 3))):
        rho, delta, a = data(w)
        rt, dt, at = data(v)
        check.check(
            'paired-E literal repair',
            (dt, at) == (delta, a) and 7 * rt == 6 * rho - delta,
        )
    grouped = []
    for r in range(1, 7):
        for s in range(1, 7):
            hits = common_contractions([b * r, c * s, e + e])
            if hits:
                grouped.append((r, s, hits))
    check.check(
        'complete grouped one-block test',
        grouped == [(1, 1, [(Fraction(6, 7), Fraction(-1, 7))])],
    )

    w = b * 4 + c * 4 + e
    v = (1, 1, 3) * 4 + (1, 1, 1, 3) * 4 + e
    rho, delta, a = data(w)
    xs, zs = phases(check, w), phases(check, v)
    check.check(
        'mixed guard totals and primitivity',
        (len(w), a) == (29, 46) and primitive_period(w) == len(w),
    )
    check.check('mixed guard full gcd', gcd(rho, delta) == 1)
    check.check('mixed guard minimum', min(xs).__floor__() == 200)
    cuts = [0]
    for block in [b] * 4 + [c] * 4 + [e]:
        cuts.append(cuts[-1] + len(block))
    js = [zs[i] - (7 * xs[i] + 2) / 9 for i in cuts[:-1]]
    check.check(
        'periodic carry is not integral',
        js[0] == Fraction(58331800535040, 1738366812781),
    )
    for i, block in enumerate([b] * 4 + [c] * 4 + [e]):
        forcing = 12 if block == c else 0
        check.check(
            'full periodic carry row',
            2 ** sum(block) * js[(i + 1) % len(js)]
            == 3 ** len(block) * js[i] + forcing,
        )

    w = b * 84 + c * 63 + e * 2
    v = (1, 1, 3) * 84 + (1, 1, 1, 3) * 63 + (1, 3)
    rho, delta, a = data(w)
    xs, zs = phases(check, w), phases(check, v)
    q = xs[0].denominator
    residue = xs[0].numerator * pow(q, -1, 7) % 7
    check.check('seven guard totals', (len(w), a) == (506, 802))
    check.check('seven guard primitivity', primitive_period(w) == len(w))
    check.check('seven guard cancellation', gcd(rho, delta) == 7 and delta % 49 != 0)
    check.check('seven guard ordinary at seven', q % 7 == 1 and residue == 1)
    check.check('seven guard minimum', min(xs).__floor__() == 1429)
    check.check(
        'new denominator factor seven',
        zs[0] == (6 * xs[0] - 1) / 7 and zs[0].denominator == 7 * q,
    )

    x = Fraction(283, 13)
    y = (7 * x + 2) / 9
    z = y
    actual = []
    for _ in range(5):
        zz = 3 * z + 1
        ex = valuation(zz.numerator)
        actual.append(ex)
        z = zz / 2**ex
    check.check(
        'first mixed-word failure',
        y == Fraction(223, 13) and actual == [1, 2, 1, 1, 1] and z == Fraction(905, 13),
    )
    return {
        'mixed_guard': [29, 46, 200],
        'seven_guard': [506, 802, 1429],
        'grouped_pairs': 36,
        'context_residues': residues,
    }


def controls(check: Checker) -> None:
    """Reconstruct comparison-map cycles and check the transported algebra."""
    for a, c, start, word in (
        (3, -1, 1, (1,)),
        (3, -1, 5, (1, 2)),
        (3, -1, 17, (1, 1, 1, 2, 1, 1, 4)),
        (5, 1, 13, (1, 1, 5)),
        (5, 1, 17, (1, 3, 3)),
        (3, 1, -1, (1,)),
        (3, 1, -5, (1, 2)),
        (3, 1, -17, (1, 1, 1, 2, 1, 1, 4)),
    ):
        x = start
        for ex in word:
            z = a * x + c
            check.check('control exact valuation', valuation(z) == ex)
            x = z // 2**ex
        check.check('control ordinary closure', x == start)
    for a, c in ((3, 1), (3, -1), (5, 1)):
        lam, mu = Fraction(a * a + 2 * a - 8, a * a), Fraction(2 * c, a * a)
        for r in range(12):
            w, v = (1, 2) * r + (2,), target(r, 0)
            rho, delta, total = data(w, a, c)
            rt, dt, tt = data(v, a, c)
            check.check(
                'transported signed identity',
                (dt, tt) == (delta, total) and rt == lam * rho + mu * delta,
            )
        if a == 5:
            check.check(
                'five multiplier does not contract', lam == Fraction(27, 25) and lam > 1
            )
    check.check('minus five has no E', data((1, 2), 3, -1)[1] == -1)


def main() -> int:
    """Run the complete finite replay without using a discovery search or cache."""
    check = Checker(quiet=True)
    identities = 0
    for h in range(13):
        lam, mu = coefficients(h)
        check.check(
            'positive strict coefficient guards', 0 < lam < 1 and 0 < mu < 7 * (1 - lam)
        )
        for r in range(h, h + 31):
            rho, delta, total = data((1, 2) * r + (2,))
            rt, dt, tt = data(target(r, h))
            check.check(
                'literal local identity',
                (dt, tt) == (delta, total) and rt == lam * rho + mu * delta,
            )
            identities += 1
    check.check('identity domain complete', identities == 403)
    lists = 0
    for n in range(1, 5):
        for runs in product(range(5), repeat=n):
            w = tuple(e for r in runs for e in (1, 2) * r + (2,))
            if any(runs) and data(w)[1] > 0:
                for h in range(min(runs) + 1):
                    check_run_list(check, runs, h)
                lists += 1
    check.check('positive run-list domain complete', lists == 539)
    wiki = Path(__file__).resolve().parents[4]
    asset = (
        wiki
        / 'research/g0_cycles/dyadic_hole_lifting/reset_height/evidence/assets/run_quotients.json'
    )
    payload = json.loads(asset.read_text())
    runs = payload['runs'][:]
    for i in (3, 5, 10, 66):
        runs[i], runs[i + 1] = runs[i + 1], runs[i]
    check.check(
        'guarded switch literal counts',
        runs.count(3) == 60 and runs.count(2) == 76 and payload['E_length'] == 1,
    )
    switches = [check_run_list(check, tuple(runs), h) for h in (0, 2)]
    check.check(
        'guarded switch block counts',
        [(v['source_blocks'], v['target_blocks']) for v in switches]
        == [(468, 332), (468, 136)],
    )
    diagnostics = extension_checks(check)
    controls(check)
    print(
        json.dumps(
            {
                'identities': identities,
                'positive_run_lists': lists,
                'switches': switches,
                'extension_tests': diagnostics,
            },
            indent=2,
        )
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
