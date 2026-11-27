"""Exact paired-exponent transport and normalizer-repair evidence."""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import combinations, product
from math import gcd
from pathlib import Path

from tools import Checker

Word = tuple[int, ...]


def data(word: Word, a: int = 3, c: int = 1) -> tuple[int, int, int]:
    """Compose one literal affine word with its native multiplier and forcing."""
    rho = total = 0
    for exponent in word:
        rho = a * rho + c * 2**total
        total += exponent
    return rho, 2**total - a ** len(word), total


def v2(n: int) -> int:
    """Return the valuation of a nonzero signed numerator."""
    if n == 0:
        raise ValueError('zero valuation')
    return (n & -n).bit_length() - 1


def phases(check: Checker, word: Word, a: int = 3, c: int = 1) -> list[Fraction]:
    """Reconstruct a full rational cycle and check every literal valuation."""
    rho, delta, _ = data(word, a, c)
    x = Fraction(rho, delta)
    values = []
    for exponent in word:
        values.append(x)
        numerator = a * x + c
        check.check('exact branch', v2(numerator.numerator) == exponent)
        x = numerator / 2**exponent
    check.check('closed literal cycle', x == values[0])
    return values


def macro(k: int, s: int, r: int) -> tuple[Word, Word]:
    """Return the source macro and its claimed literal target."""
    b = 2 * k - 1
    return (1,) * s + (k,) + (b,) * r + (k,), (1,) * (s + 1) + (b,) * (r + 1)


def primitive(word: Word) -> bool:
    """Test the presented cyclic word for a proper repetition."""
    return not any(
        len(word) % p == 0 and word == word[:p] * (len(word) // p)
        for p in range(1, len(word))
    )


def shortcut(x: Fraction) -> Fraction:
    """Use ordinary parity on a rational whose reduced denominator is odd."""
    if x.denominator % 2 == 0:
        raise ValueError('even denominator')
    return (3 * x + 1) / 2 if x.numerator % 2 else x / 2


def one_block_words(word: Word) -> list[tuple[Word, int]]:
    """Enumerate every one-block word with the given exact K,A."""
    k, excess = len(word), sum(word) - len(word) + 1
    return [
        (w, data(w)[0])
        for i in range(k)
        for w in [(1,) * i + (excess,) + (1,) * (k - i - 1)]
    ]


def common_maps(words: list[Word]) -> set[tuple[Fraction, Fraction]]:
    """Enumerate positive-slope common maps without a contraction assumption."""
    rd = [data(w)[:2] for w in words]
    choices = [one_block_words(w) for w in words]
    det = rd[0][0] * rd[1][1] - rd[1][0] * rd[0][1]
    if not det:
        raise ValueError('singular dictionary')
    out = set()
    for (_, u), (_, v) in product(*choices[:2]):
        lam = Fraction(u * rd[1][1] - v * rd[0][1], det)
        mu = Fraction(rd[0][0] * v - rd[1][0] * u, det)
        if lam > 0 and all(
            any(r == lam * rd[i][0] + mu * rd[i][1] for _, r in choices[i])
            for i in range(2, len(words))
        ):
            out.add((lam, mu))
    return out


def decode(rho: int, k: int, total: int) -> Word | None:
    """Decode the unique possible positive-exponent word from exact totals."""
    word = []
    while k > 1:
        difference = rho - 3 ** (k - 1)
        if difference <= 0:
            return None
        e = v2(difference)
        if e < 1 or total - e < k - 1:
            return None
        word.append(e)
        rho = difference // 2**e
        total -= e
        k -= 1
    return (*word, total) if rho == 1 and total >= 1 else None


def dictionary_tests(check: Checker) -> None:
    """Retain the repaired slope search and its actual cyclic failure guard."""
    b, c, e = (1, 2, 2), (1, 1, 2, 2), (2,)
    expected = {
        (Fraction(6, 7), Fraction(-1, 7)),
        (Fraction(9, 7), Fraction(2, 7)),
        (Fraction(16, 7), Fraction(-5, 7)),
        (Fraction(32, 21), Fraction(-17, 21)),
    }
    check.check('all positive common maps', common_maps([b, c, e * 2]) == expected)
    check.check('singleton E remains incompatible', not common_maps([b, c, e]))
    for r, s in product(range(1, 9), repeat=2):
        maps = common_maps([b * r, c * s, e * 2])
        check.check(
            'complete grouped positive-slope search',
            maps == (expected if r == s == 1 else set()),
        )
    labels = (0, 0, 1, 2, 1, 0, 1, 0, 1)
    macros = (b, c, e)
    source = sum((macros[t] for t in labels), ())
    check.check('cyclic guard totals', (len(source), sum(source)) == (29, 46))
    check.check('cyclic guard primitive', primitive(source))
    check.check('cyclic guard minimum', min(phases(check, source)).__floor__() == 247)
    for j in range(len(labels)):
        order = labels[j:] + labels[:j]
        w = sum((macros[t] for t in order), ())
        rho, delta, total = data(w)
        image = Fraction(7 * rho + 2 * delta, 9)
        v = decode(image.numerator, len(w), total) if image.denominator == 1 else None
        check.check(
            'all macro cuts fail literal smaller-block target',
            v is None or sum(e > 1 for e in v) >= sum(e > 1 for e in w),
        )
    for t, s in product(range(2, 9), range(13)):
        w = (1,) * s + (2,) * t
        v = (1,) * (s + t - 1) + (t + 1,)
        lam = Fraction(4**t - 2**t, 2 * (4**t - 3**t))
        rho, delta, _ = data(w)
        check.check('fixed two-run fold', data(v)[0] == lam * rho + (lam - 1) * delta)


def closed_tests(check: Checker) -> int:
    """Check complete bounded macro lists and the reverse forcing-seven clock."""
    count = 0
    choices = tuple(product(range(3), range(2)))
    for k in range(2, 6):
        q = 2**k + 3
        for length in range(1, 4):
            for entries in product(choices, repeat=length):
                pairs = [macro(k, s, r) for s, r in entries]
                w = sum((pair[0] for pair in pairs), ())
                v = sum((pair[1] for pair in pairs), ())
                rho, delta, total = data(w)
                if delta <= 0:
                    continue
                rt, dt, at = data(v)
                check.check('full numerator identity', q * rt == (q - 1) * rho - delta)
                check.check('full totals', (len(v), dt, at) == (len(w), delta, total))
                xs, ys = phases(check, w), phases(check, v)
                check.check('positive full target', min(ys) > 0)
                check.check(
                    'denominator bound',
                    (q * xs[0].denominator) % ys[0].denominator == 0,
                )
                if gcd(q, delta) == 1:
                    check.check(
                        'coprime normalizer', xs[0].denominator % ys[0].denominator == 0
                    )
                check.check(
                    'strict block loss',
                    sum(e > 1 for e in w) - sum(e > 1 for e in v) == length,
                )
                cursor = 0
                for source, _ in pairs:
                    check.check(
                        'boundary transport', q * ys[cursor] == (q - 1) * xs[cursor] - 1
                    )
                    cursor += len(source)
                if k == 2:
                    lifts = [(7 * y + 1) / 6 for y in ys]
                    for i, exponent in enumerate(v):
                        x = lifts[i]
                        check.check(
                            'reverse ordinary parity domain', x.denominator % 2 == 1
                        )
                        for _ in range(exponent):
                            x = shortcut(x)
                        check.check(
                            'reverse shortcut clock', x == lifts[(i + 1) % len(v)]
                        )
                    if delta % 7 == 0:
                        check.check('even-even residual', len(w) % 2 == total % 2 == 0)
                count += 1
    return count


def carry_tests(check: Checker) -> None:
    """Check the finite-offset barrier and the actual adaptive ordinary paths."""
    for c in range(-399, 400, 2):
        if c % 7:
            continue
        for forcing in (-7, 7, 35):
            numerator = 9 * c + forcing
            if numerator % 16:
                continue
            nxt = numerator // 16
            if nxt % 2 == 0:
                continue
            check.check('carry residue', nxt % 7 == 0)
            check.check('carry sign', c * nxt > 0)
            check.check(
                'carry positive bound', c < 0 or c >= 5 + Fraction(16, 9) * (nxt - 5)
            )
            check.check(
                'carry negative bound', c > 0 or c <= -1 + Fraction(16, 9) * (nxt + 1)
            )
    for length in range(1, 21):
        u = next(u for u in range(1, 8) if (1 + 2 * 16**length * u) % 7 == 0)
        t = next(t for t in range(2, 15, 2) if (16**length * t - 1) % 7 == 0)
        x = Fraction(1 + 2 * 16**length * u)
        c = 16**length * t - 1
        start_x, start_c = x, c
        for i in range(length):
            y = (6 * x + c) / 7
            check.check(
                'adaptive integral input', y.denominator == 1 and y.numerator % 2 == 1
            )
            z = y
            for e in (1, 3):
                check.check('adaptive target valuation', v2((3 * z + 1).numerator) == e)
                z = (3 * z + 1) / 2**e
            for e in (2, 2):
                check.check('adaptive source valuation', v2((3 * x + 1).numerator) == e)
                x = (3 * x + 1) / 2**e
            c = 16 ** (length - i - 1) * 9 ** (i + 1) * t - 1
            check.check('adaptive next boundary', z == (6 * x + c) / 7)
            check.check('adaptive odd offset', c % 14 == 7)
        check.check(
            'adaptive height bound', start_c >= 5 + 2 * Fraction(16, 9) ** length
        )
        if length == 3:
            check.check(
                'local minimum counterexample',
                (start_x, start_c, (6 * start_x + start_c) / 7)
                == (24577, 32767, 25747),
            )
    check.check(
        'coprime total-run shortcut fails',
        gcd(5, 7) == 1 and gcd(4**5 - 3**5, 3**7 - 2**7) == 71,
    )
    for p in (2, 3, 5, 19):
        check.check('square at 71', pow(p, 35, 71) == 1)
    check.check('minus one nonsquare at 71', pow(70, 35, 71) == 70)


def rotation_tests(check: Checker) -> dict[str, int]:
    """Replay complete one/two changes and the retained coupled repairs."""
    payload = json.loads(
        (Path(__file__).parent / 'assets/rotation_guards.json').read_text()
    )
    sources = ((1, 2, 2), (1, 1, 2, 2), (2, 2))
    targets = ((1, 1, 3), (1, 1, 1, 3), (1, 3))
    alternatives = (
        ((1, 3, 1), (3, 1, 1)),
        ((1, 1, 3, 1), (1, 3, 1, 1), (3, 1, 1, 1)),
        ((3, 1),),
    )
    result = {}
    for name, item in payload.items():
        labels = item['labels']
        w = sum((sources[t] for t in labels), ())
        v = sum((targets[t] for t in labels), ())
        rho, delta, total = data(w)
        rt, _, _ = data(v)
        xs = phases(check, w)
        check.check('guard primitive', primitive(w))
        check.check('guard totals', (len(w), total) == (item['K'], item['A']))
        check.check('guard full gcd', gcd(rho, delta) == item['gcd'])
        check.check('guard real floor', min(xs).__floor__() == item['min_floor'])
        q = xs[0].denominator
        check.check('source ordinary at seven', q % 7 != 0)
        check.check(
            'source residue seven',
            xs[0].numerator * pow(q, -1, 7) % 7 == item['residue7'],
        )
        check.check('base introduces seven', delta // gcd(rt, delta) == 7 * q)
        changes = []
        prefix_a = prefix_k = 0
        for i, t in enumerate(labels):
            for alt in alternatives[t]:
                change = (
                    (data(alt)[0] - data(targets[t])[0])
                    * 2**prefix_a
                    * 3 ** (len(w) - prefix_k - len(targets[t]))
                )
                changes.append((i, alt, change))
            prefix_a += sum(targets[t])
            prefix_k += len(targets[t])
        lookup = {(i, alt): change for i, alt, change in changes}
        for field in ('single', 'pair', 'pair_extra', 'triple'):
            if field not in item:
                continue
            replacements = {i: tuple(alt) for i, alt in item[field]}
            vv = sum(
                (replacements.get(i, targets[t]) for i, t in enumerate(labels)), ()
            )
            rp, dp, ap = data(vv)
            check.check(
                'changed word exact totals', (dp, ap, len(vv)) == (delta, total, len(w))
            )
            check.check(
                'cut-weight identity',
                rp == rt + sum(lookup[(i, alt)] for i, alt in replacements.items()),
            )
            phases(check, vv)
            if field == 'single':
                check.check('single restores seven', rp % 7 == 0)
                check.check('single loses thirteen', rp % 13 != 0)
                check.check('single exact gcd', gcd(rp, delta) == 259)
            else:
                check.check(
                    'coupled preserves full source denominator',
                    q % (delta // gcd(rp, delta)) == 0,
                )
                if field == 'pair_extra':
                    check.check('coupled extra cancellation', gcd(rp, delta) == 20293)
                if field == 'triple':
                    check.check(
                        'triple exact full source cancellation', gcd(rp, delta) == 497
                    )
        pairs = [(aa, bb) for aa, bb in combinations(changes, 2) if aa[0] != bb[0]]
        if name == 'seven_thirteen':
            check.check(
                'every single loses thirteen', all(dd % 13 != 0 for _, _, dd in changes)
            )
            hits = sum((rt + aa[2] + bb[2]) % 91 == 0 for aa, bb in pairs)
            check.check('complete paired repair count', hits == item['pair_hits'])
            result['paired_repairs_at_91'] = hits
        else:
            check.check(
                'complete single dictionary', len(changes) == item['single_changes']
            )
            check.check(
                'every change a nonzero square',
                all(pow(dd % 71, 35, 71) == 1 for _, _, dd in changes),
            )
            check.check(
                'all pairs lose seventy-one',
                all((aa[2] + bb[2]) % 71 != 0 for aa, bb in pairs),
            )
            result['single_changes_at_497'] = len(changes)
            result['two_changes_at_497'] = len(pairs)
    return result


def subset_tests(check: Checker) -> dict[str, int]:
    """Count the complete two-choice target family modulo the full source gcd."""
    payload = json.loads(
        (Path(__file__).parent / 'assets/rotation_guards.json').read_text()
    )
    sources = ((1, 2, 2), (1, 1, 2, 2), (2, 2))
    base = ((1, 1, 3), (1, 1, 1, 3), (1, 3))
    middle = ((1, 3, 1), (1, 1, 3, 1), (3, 1))
    expected = {
        'seven_thirteen': (24745052897270, (4, 19), 91),
        'seven_seventy_one': (2160271, (1, 2, 10, 11), 2485),
    }
    result = {}
    for name, item in payload.items():
        labels = item['labels']
        source = sum((sources[t] for t in labels), ())
        target = sum((base[t] for t in labels), ())
        rho, delta, _ = data(source)
        rt, _, _ = data(target)
        modulus = gcd(rho, delta)
        weights = []
        prefix_a = prefix_k = 0
        for t in labels:
            original = data(sources[t])[0] - data(base[t])[0]
            change = data(middle[t])[0] - data(base[t])[0]
            check.check('binary local multiplier', change == 3 * original)
            weights.append(
                original * 2**prefix_a * 3 ** (len(source) - prefix_k - len(base[t]))
            )
            prefix_a += sum(base[t])
            prefix_k += len(base[t])
        check.check(
            'complete source sum', sum(weights) == rho - rt == (rho + delta) // 7
        )
        counts = [0] * modulus
        counts[0] = 1
        best = {0: ()}
        for i, weight in enumerate(weights):
            shift = 3 * weight % modulus
            new_counts = counts.copy()
            new_best = best.copy()
            for residue, count in enumerate(counts):
                if not count:
                    continue
                dest = (residue + shift) % modulus
                new_counts[dest] += count
                candidate = best[residue] + (i,)
                if dest not in new_best or len(candidate) < len(new_best[dest]):
                    new_best[dest] = candidate
            counts, best = new_counts, new_best
            check.check('complete binary count', sum(counts) == 2 ** (i + 1))
        residue = (-rt) % modulus
        wanted, chosen, expected_gcd = expected[name]
        check.check('exact closing count', counts[residue] == wanted)
        check.check('minimum number of binary edits', len(best[residue]) == len(chosen))
        vv = sum(
            (middle[t] if i in chosen else base[t] for i, t in enumerate(labels)), ()
        )
        rr, _, _ = data(vv)
        check.check('binary witness full gcd', gcd(rr, delta) == expected_gcd)
        check.check(
            'binary witness subset equation',
            (3 * sum(weights[i] for i in chosen) - sum(weights)) % modulus == 0,
        )
        phases(check, vv)
        result[name] = wanted
    return result


def controls(check: Checker) -> None:
    """Keep the known signed and multiplier controls, including a genuine fold."""
    for a, c, start, word in (
        (3, -1, 1, (1,)),
        (3, -1, 5, (1, 2)),
        (3, -1, 17, (1, 1, 1, 2, 1, 1, 4)),
        (3, 1, -1, (1,)),
        (3, 1, -5, (1, 2)),
        (3, 1, -17, (1, 1, 1, 2, 1, 1, 4)),
        (5, 1, 13, (1, 1, 5)),
        (5, 1, 17, (1, 3, 3)),
        (3, 7, 5, (1, 3)),
    ):
        xs = phases(check, word, a, c)
        check.check(
            'native ordinary control',
            xs[0] == start and all(x.denominator == 1 for x in xs),
        )
    source = phases(check, (1, 3, 3), 5)
    target = phases(check, (1, 1, 5), 5)
    check.check('native five fold', (10 * source[0] - 1) / 13 == target[0] == 13)


def main() -> int:
    """Run all exact evidence and return the checker's failure status."""
    check = Checker()
    identities = 0
    for a, c, k, s, r in product((3, 5), (-1, 1), range(2, 13), range(9), range(13)):
        w, v = macro(k, s, r)
        rho, delta, total = data(w, a, c)
        rt, dt, at = data(v, a, c)
        q = 2**k + a
        check.check('native literal identity', q * rt == (2**k + 2) * rho - c * delta)
        check.check('native totals', (len(v), dt, at) == (len(w), delta, total))
        identities += 1
    lists = closed_tests(check)
    check.check('complete identity domain', identities == 5148)
    check.check('complete positive-list domain', lists == 1024)
    dictionary_tests(check)
    carry_tests(check)
    repairs = rotation_tests(check)
    counts = subset_tests(check)
    controls(check)
    print(
        json.dumps(
            {
                'identities': identities,
                'positive_macro_lists': lists,
                'repairs': repairs,
                'binary_counts': counts,
            },
            indent=2,
        )
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
