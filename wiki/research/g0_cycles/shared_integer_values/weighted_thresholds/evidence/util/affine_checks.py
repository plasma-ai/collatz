"""Exact certificates, integral cut roots, and closed affine antichains.

Called by the owning main.py. Reconstructs every cycle and selected cut;
never reads a search log or cached success. All decisions use integers or
Fraction. The finite selector is specified in the evidence page.
"""

from __future__ import annotations

import itertools as it
import json
import math
from collections import Counter, defaultdict
from fractions import Fraction as F

from tools import Checker

from .closure_checks import EVIDENCE, ROOT, affine, cycle, need, primitive, vp


def cut_form(word, pos, neg, anchor=None, multiplier=3, offset=1):
    """Clear a simple cut at the support following its longest cyclic gap."""
    size = len(word)
    support = sorted(pos + neg)
    need(len(set(support)) == len(support) and len(pos) == len(neg), 'simple cut')
    if anchor is None:
        gaps = [
            (support[(j + 1) % len(support)] - support[j]) % size
            for j in range(len(support))
        ]
        index = max(range(len(gaps)), key=gaps.__getitem__)
        anchor = support[(index + 1) % len(support)]
    span = max((i - anchor) % size for i in support)
    coefficients = dict.fromkeys(pos, 1) | dict.fromkeys(neg, -1)
    terms, a, b, total = [], 1, 0, 0
    for j in range(span + 1):
        i = (anchor + j) % size
        terms.append((coefficients.get(i, 0), a, b, total))
        if j < span:
            a, b, total = (
                multiplier * a,
                multiplier * b + offset * (1 << total),
                total + word[i],
            )
    u = sum(c * a * (1 << (total - s)) for c, a, _, s in terms)
    v = sum(c * b * (1 << (total - s)) for c, _, b, s in terms)
    need(u != 0, 'simple cut slope is nonzero')
    return anchor, span, u, v, total


def residue(word, anchor, bits, past):
    """Read both literal incidences modulo 2**bits * 3**past."""
    size, total, carry, future = len(word), 0, 0, 0
    while total < bits - 1:
        carry = 3 * carry + (1 << total)
        total += word[(anchor + future) % size]
        future += 1
    m2, m3 = 1 << bits, 3**past
    r2 = ((1 << total) - carry) * pow(3**future, -1, m2) % m2
    r3, total = 0, 0
    for j in range(1, past + 1):
        total += word[(anchor - j) % size]
        r3 += 3 ** (j - 1) * pow(1 << total, -1, m3)
    r3 %= m3
    value = r2 + m2 * ((r3 - r2) * pow(m2, -1, m3) % m3)
    return value, m2 * m3, future


def sign_anchors(word, values, pos, neg):
    """Test the sufficient positive cone at every relevant support boundary."""
    size = len(word)
    prefix = [0]
    for exponent in 2 * word:
        prefix.append(prefix[-1] + exponent)
    coefficients = [(i, 1) for i in pos] + [(i, -1) for i in neg]
    value = sum(c * values[i] for i, c in coefficients)
    if not value:
        return []
    sign = 1 if value > 0 else -1
    result = []
    for anchor in sorted({(i + 1) % size for i, _ in coefficients}):
        terms = [
            (
                c,
                (i - anchor) % size,
                prefix[anchor + (i - anchor) % size] - prefix[anchor],
            )
            for i, c in coefficients
        ]
        total = max(s for _, _, s in terms)
        u = sum(c * 3**j * (1 << (total - s)) for c, j, s in terms)
        if 0 < sign * u * values[anchor] <= abs(value) << total:
            result.append(anchor)
    return result


def continue_root(word, anchor, root, multiplier=3, offset=1):
    """Test one forced rational root against every literal row and closure."""
    if root.denominator != 1:
        return 'noninteger', 0, root
    if root <= 0:
        return 'nonpositive', 0, root
    value = int(root)
    if value % 2 == 0:
        return 'even', 0, value
    for j in range(len(word)):
        image = multiplier * value + offset
        if image <= 0:
            return 'nonpositive_image', j, value
        exponent = vp(image, 2)
        if exponent != word[(anchor + j) % len(word)]:
            return 'exponent_mismatch', j, value
        value = image >> exponent
    return ('closed' if value == root else 'closure_mismatch'), len(word), value


def select_cuts(word, values, q):
    """Adjacent triple sums in one-edge past/future histogram classes.

    The lowest min(K,100) actual vertices are used. Sorting uses exact
    24-bit floors and index tuples. A guard allowing the full three-unit
    rounding error precedes an exact rational test. Only duplicate signed
    forms, up to overall sign, are removed.
    """
    size, unit = len(word), 1 << 24
    order = sorted(range(size), key=values.__getitem__)[:100]
    fixed = {i: (values[i] << 24) // q for i in order}
    buckets = defaultdict(list)
    for triple in it.combinations(order, 3):
        key = (
            tuple(sorted(word[(i - 1) % size] for i in triple)),
            tuple(sorted(word[i] for i in triple)),
        )
        buckets[key].append((sum(fixed[i] for i in triple), triple))
    seen, records = set(), []
    for key, group in buckets.items():
        modulus = (1 << (min(key[1]) + 1)) * 3
        group.sort()
        for left, right in it.pairwise(group):
            if right[0] - left[0] >= modulus * unit + 3:
                continue
            pos = sorted(set(right[1]) - set(left[1]))
            neg = sorted(set(left[1]) - set(right[1]))
            value = sum(values[i] for i in pos) - sum(values[i] for i in neg)
            need(value % modulus == 0, 'two-incidence divisibility')
            if abs(value) >= q * modulus:
                continue
            key_form = min((tuple(pos), tuple(neg)), (tuple(neg), tuple(pos)))
            if key_form in seen:
                continue
            seen.add(key_form)
            records.append((pos, neg, modulus))
    return records


def check_continuation(check, name, word, values, q, expected):
    """Recompute selected cuts, their roots, and their protected corridors."""
    counts = Counter()
    corridors = 0
    records = select_cuts(word, values, q)
    for pos, neg, modulus in records:
        a, span, u, v, total = cut_form(word, pos, neg)
        value = sum(values[i] for i in pos) - sum(values[i] for i in neg)
        need(u * values[a] + v * q == value << total, 'literal affine cut')
        root = F(-v, u)
        status, depth, _ = continue_root(word, a, root)
        counts[status] += 1
        if root.denominator != 1 or root <= 0:
            continue
        need(math.gcd(u, 6) == 1, 'first-support slope prime to six')
        amplified = modulus << total
        need((values[a] - int(root) * q) % amplified == 0, 'root amplification')
        need(depth >= span, 'integral root realizes support prefix')
        x = int(root)
        for j in range(1, vp(modulus, 3) + 1):
            e = word[(a - j) % len(word)]
            x, remainder = divmod((x << e) - 1, 3)
            need(remainder == 0 and x > 0 and x % 2 == 1, 'incoming corridor')
        x, used, j = int(root), 0, 0
        bits = vp(amplified, 2)
        while used + word[(a + j) % len(word)] < bits:
            e = word[(a + j) % len(word)]
            need(vp(3 * x + 1, 2) == e, 'outgoing corridor')
            x = (3 * x + 1) >> e
            used += e
            j += 1
        corridors += 1
    columns = ('noninteger', 'nonpositive', 'exponent_mismatch', 'closure_mismatch')
    need([counts[c] for c in columns] == expected, name + ' exact continuation table')
    need(sum(expected) == len(records), name + ' complete selected coverage')
    check.check(name + ' selected cuts and integral-root corridors', True)
    return corridors, records


def check_certificates(check, data):
    """Check the three explicit six-value cuts and one mixed-sign rectangle."""
    for name in ('excursion_left', 'excursion_right', 'large_original'):
        case = data[name]
        word = case.get('word')
        if word is None:
            word = json.loads((ROOT / case['word_path']).read_text())
        values, q = cycle(word)
        need((len(word), sum(word)) == (15601, 24727), 'large dimensions')
        need(math.gcd(len(word), sum(word)) == 1 and min(values) > q, 'coprime source')
        c = case['certificate']
        pos, neg = c['pos'], c['neg']
        a, span, u, v, total = cut_form(word, pos, neg)
        need(
            (a, span, u, v, total) == (c['anchor'], c['span'], c['U'], c['V'], c['S']),
            'explicit affine coefficients',
        )
        modulus = (1 << c['g2']) * 3 ** c['g3']
        value = sum(values[i] for i in pos) - sum(values[i] for i in neg)
        lo, hi = c['cut_interval']
        need(lo * q < value < hi * q <= modulus * q, 'strict cut interval')
        need(value % modulus == 0 and u > 0 and v > 0, 'positive certified cut')
        need(u * values[a] + v * q == value << total, 'exact cut value')
        rp = [residue(word, i, c['g2'], c['g3'])[0] for i in pos]
        rn = [residue(word, i, c['g2'], c['g3'])[0] for i in neg]
        need(rp == c['pos_residues'] and rn == c['neg_residues'], 'collective residues')
        need((sum(rp) - sum(rn)) % modulus == 0, 'collective carry cancellation')
        r, large_modulus, depth = residue(word, a, total + c['g2'], c['g3'])
        need(
            (r, large_modulus, depth) == (c['R'], c['L'], c['future_depth']),
            'amplified literal residue',
        )
        need((u * r + v) % large_modulus == 0 and r * q > values[a], 'residue overflow')
        if name == 'excursion_left':
            pos, neg = case['rectangle']['pos'], case['rectangle']['neg']
            value = sum(values[i] for i in pos) - sum(values[i] for i in neg)
            need(value % 12 == 0 and 9 * q < value < 10 * q, 'mixed-sign rectangle')
            a, _, u, v, total = cut_form(word, pos, neg)
            need(
                (a, u, v, total) == (15591, -6139997, 68661858381917, 41),
                'rectangle affine form',
            )
            need(not sign_anchors(word, values, pos, neg), 'all-anchor cone failure')
        check.check(name + ' retained cuts and amplified residues', True)


def check_rigidity(check):
    """Exhaust all balanced simple forms on the stated finite prefix domain."""
    for multiplier, offset in ((3, 1), (3, -1), (5, 1), (3, 5), (3, 59)):
        count = 0
        for length in range(1, 7):
            forms = [
                (1,) + middle + (last,)
                for middle in it.product((-1, 0, 1), repeat=length - 1)
                for last in (-1, 1)
                if 1 + sum(middle) + last == 0
            ]
            for word in it.product((1, 2, 3), repeat=length):
                rows = affine(list(word) + [1], multiplier, offset)
                total = sum(word)
                for coefficients in forms:
                    u = sum(
                        c * a * (1 << (total - s))
                        for c, (a, _, s) in zip(coefficients, rows)
                    )
                    v = sum(
                        c * b * (1 << (total - s))
                        for c, (_, b, s) in zip(coefficients, rows)
                    )
                    need(u % 2 == v % 2 == 1, 'odd slope and carry')
                    count += 1
                    if (-v) % u:
                        continue
                    x = (-v) // u
                    for exponent in word:
                        image = multiplier * x + offset
                        need(
                            image % (1 << (exponent + 1)) == 1 << exponent,
                            'every integral root has exact odd successors',
                        )
                        x = image >> exponent
        need(count == 67026, 'complete balanced-simple prefix coverage')
    rows = affine([1, 2, 1])
    values = [F(a + b, 1 << s) for a, b, s in rows]
    need(values == [F(1), F(2), F(7, 4)], 'multiplicity counterexample values')
    need(sum(c * x for c, x in zip((-1, -3, 4), values)) == 0, 'multiplicity zero')
    rows = affine([1, 1, 1])
    values = [F(3 * a + b, 1 << s) for a, b, s in rows]
    need(
        values == [F(3), F(5), F(8)] and values[0] + values[1] == values[2],
        'unbalanced odd-support counterexample',
    )
    check.check(
        '335130 prefix rigidity cases and both hypothesis counterexamples', True
    )


def check_local_zeros(check, data):
    """Distinguish a nonintegral exact root from a genuine ordinary local zero."""
    fixtures = json.loads((EVIDENCE / 'assets/closure_words.json').read_text())
    word = fixtures['zero12']['word']
    values, q = cycle(word)
    pos, neg = [1, 7], [4, 10]
    a, _, u, v, total = cut_form(word, pos, neg)
    need(
        sum(values[i] for i in pos) == sum(values[i] for i in neg),
        'exact rational zero',
    )
    need((a, u, v, total) == (4, -8765, 52415, 15), 'nonintegral zero form')
    need(F(-v, u) == F(10483, 1753) == F(values[a], q), 'rank-one nonintegral root')
    ordinary = data['shadow63']['ordinary_values']
    word = data['shadow63']['ordinary_prefix']
    pos, neg = [6, 7], [3, 5]
    need(
        sum(ordinary[i] for i in pos) == sum(ordinary[i] for i in neg) == 228,
        'literal ordinary local zero',
    )
    need(
        sorted(word[i - 1] for i in pos) == sorted(word[i - 1] for i in neg)
        and sorted(word[i] for i in pos) == sorted(word[i] for i in neg),
        'ordinary zero keeps both incidence histograms',
    )
    a, _, u, v, total = cut_form(word, pos, neg)
    need((a, u, v, total) == (3, -1, 107, 6), 'ordinary integer-root affine form')
    check.check(
        'exact rational rank-one zero and ordinary positive integral local zero', True
    )


def check_antichains(check, data):
    """Recompute the large exact subset fibre and its extremal affine slopes."""
    word = [1] + [2] * 24
    values, q = cycle(word)
    excess = sum((F(values[i], q) - 1 for i in range(2, 25)), F(0))
    need(excess == F(1686590423972088, 562102664811869) < 4, 'constant-block width')
    need(math.comb(23, 11) == 1352078, 'constant-block layer size')
    need(
        all((values[i] - q) % 24 == 0 for i in range(2, 25)),
        'both exponent-two residues',
    )
    need(0 < values[2] - values[3] < 24 * q, 'root-one domain repair')

    case = data['shadow63']
    prefix, ordinary = case['ordinary_prefix'], case['ordinary_values']
    need(
        len(prefix) == 37 and ordinary[0] == 31 and ordinary[-1] == 53,
        'prefix endpoints',
    )
    for i, e in enumerate(prefix):
        need(
            (ordinary[i + 1] << e) == 3 * ordinary[i] + 1 and ordinary[i + 1] % 2 == 1,
            'ordinary prefix row',
        )
    rows = affine(prefix)
    total = rows[-1][2]
    slopes = [a << (total - s) for a, _, s in rows]
    counts = [defaultdict(int) for _ in range(19)]
    lower, upper = [dict() for _ in range(19)], [dict() for _ in range(19)]
    counts[0][0], lower[0][0], upper[0][0] = 1, 0, 0
    for index in range(1, 37):
        for card in range(min(index, 18), 0, -1):
            for subtotal, ways in counts[card - 1].items():
                target = subtotal + ordinary[index]
                counts[card][target] += ways
                lo = lower[card - 1][subtotal] + slopes[index]
                hi = upper[card - 1][subtotal] + slopes[index]
                lower[card][target] = min(lower[card].get(target, lo), lo)
                upper[card][target] = max(upper[card].get(target, hi), hi)
    need(
        sum(counts[18].values()) == math.comb(36, 18) == 9075135300,
        'complete subset layer',
    )
    need(counts[18][10014] == 3242308, 'exact ordinary-sum fibre count')
    width = F(upper[18][10014] - lower[18][10014], 1 << total)
    need(width == F(189760036552223337, 144115188075855872), 'extremal slope width')
    word = case['word']
    need(word == prefix + [1] * 25 + [17], 'literal shadow construction')
    values, q = cycle(word)
    need(
        (len(word), sum(word), math.gcd(len(word), sum(word))) == (63, 100, 1),
        'coprime shadow',
    )
    need(
        primitive(word) and len(set(values)) == 63 and min(values) > 5 * q,
        'primitive source above five',
    )
    need(q == 123089326797391906610753508949, 'shadow common denominator')
    need(
        values[0] == 4081300147459224879293812683851
        and min(values) == 3015419914832527329951768439211,
        'anchor and minimum',
    )
    actual_width = width * abs(F(values[0], q) - 31)
    need(
        actual_width == F(349631264511997314804563868972, q) < 3,
        'whole fibre real width',
    )
    for i in range(1, 37):
        a, b, s = rows[i]
        need(a * 31 + b == ordinary[i] << s, 'ordinary affine point')
        need((values[i] - ordinary[i] * q) % 12 == 0, 'collective residue class')
    left, right = case['sample_subsets']
    need(
        all(
            len(t) == len(set(t)) == 18 and sum(ordinary[i] for i in t) == 10014
            for t in (left, right)
        ),
        'two retained fibre subsets',
    )
    pos, neg = sorted(set(left) - set(right)), sorted(set(right) - set(left))
    need((pos, neg) == ([14, 29, 31, 32], [15, 23, 26, 34]), 'sample simple support')
    a, _, u, v, total = cut_form(word, pos, neg)
    need(
        (a, u, v, total) == (14, -88122961, 52256915873, 35),
        'sample first-support form',
    )
    need(F(-v, u) == 593, 'positive integral support root')
    value = sum(values[i] for i in pos) - sum(values[i] for i in neg)
    need(value == -12425450273664319596950518464 and -q < value < 0, 'sample value')
    need(
        value // 12 == -1035454189472026633079209872 and value % 12 == 0,
        'offset-q clearing loses smallness',
    )
    need(not sign_anchors(word, values, pos, neg), 'sample fails all positive cones')
    need(
        continue_root(word, 0, F(31)) == ('exponent_mismatch', 37, 53),
        'root continuation repair',
    )
    need(
        word[36] == word[37] == word[0] == word[1] == 1,
        'cross-boundary pair incidences',
    )
    need(
        (values[37] - values[1]) % 12 == 0 and 6 * q < values[37] - values[1] < 7 * q,
        'cross-class pair repair',
    )
    _, _, u, v, _ = cut_form(word, [37], [1], anchor=37)
    need(F(-v, u) == F(12023442669499, 1170495537221), 'cross-class nonintegral root')
    check.check(
        'closed antichains: exact 3242308-point fibre and continuation repairs', True
    )
    return word, values, q, pos, neg


def check_reanchoring(check, word, pos, neg):
    """Check both coefficients of the reanchoring identity at three phases."""
    for anchor in (0, 14, 15):
        a, _, u, v, s = cut_form(word, pos, neg, anchor)
        _, _, u2, v2, s2 = cut_form(word, pos, neg, (anchor + 1) % len(word))
        rows = affine(word[anchor:] + word[:anchor] + [1])
        aa, bb, ss = rows[-1]
        rho, phi = F(aa, 1 << ss), F(bb, 1 << ss)
        slope, carry = F(3, 1 << word[a]), F(1, 1 << word[a])
        coefficient = int(anchor in pos) - int(anchor in neg)
        need(
            F(u2, 1 << s2) * slope - F(u, 1 << s) == coefficient * (rho - 1),
            'reanchoring slope equals closing defect',
        )
        need(
            F(u2, 1 << s2) * carry + F(v2, 1 << s2) - F(v, 1 << s) == coefficient * phi,
            'reanchoring carry equals closing defect',
        )
    check.check('single-cut reanchoring gives precisely the closing defect', True)


def run(check: Checker) -> None:
    """Run all retained affine-root obligations from literal inputs."""
    data = json.loads((EVIDENCE / 'assets/affine_words.json').read_text())
    check_certificates(check, data)
    check_rigidity(check)
    check_local_zeros(check, data)
    word, values, q, pos, neg = check_antichains(check, data)
    check_reanchoring(check, word, pos, neg)
    fixtures = json.loads((EVIDENCE / 'assets/closure_words.json').read_text())
    expected = {
        'mismatch17': [219, 3, 1, 0],
        'zero12': [63, 1, 3, 0],
        'complement30': [2300, 0, 0, 0],
        'coarse37': [1367, 4, 581, 118],
        'patch306': [116, 0, 70, 0],
        'bridge1277': [6, 0, 0, 0],
        'excursion_left': [18, 0, 0, 0],
        'excursion_right': [36, 0, 0, 0],
        'shadow63': [4407, 34, 889, 0],
    }
    corridors = 0
    for name, table in expected.items():
        word = (fixtures[name] if name in fixtures else data[name])['word']
        values, q = cycle(word)
        count, records = check_continuation(check, name, word, values, q, table)
        corridors += count
        if name == 'shadow63':
            need(
                sum(bool(sign_anchors(word, values, p, n)) for p, n, _ in records)
                == 612,
                'whole-source positive-cone repair count',
            )
        if name == 'coarse37':
            a, _, u, v, _ = cut_form(word, [1, 21], [8, 12])
            need(a == 1 and F(-v, u) == 41, 'closing-only witness root')
            need(
                continue_root(word, a, F(41)) == ('closure_mismatch', 37, 35),
                'all exponents pass but the shared closing value fails',
            )
    need(corridors == 1662, 'positive integral corridor coverage')
    controls = json.loads((EVIDENCE / 'assets/cases.json').read_text())['controls']
    for case in controls:
        m, d, values = case['m'], case['c'], case['values']
        word = [vp(m * x + d, 2) for x in values]
        for a, x in enumerate(values):
            need(
                continue_root(word, a, F(x), m, d)[0] == 'closed',
                'literal integer control',
            )
    check.check('every anchor of all eight literal integer controls survives', True)
