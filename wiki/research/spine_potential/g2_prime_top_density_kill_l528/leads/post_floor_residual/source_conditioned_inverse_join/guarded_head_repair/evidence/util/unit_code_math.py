"""Unit clearing and monotone guarded prefix-code grafts.

Author tests of constructive algebra, not a source-supply theorem.
Words in the code are read backward from the endpoint. Branching codes
may have more than two words. The mathematical certificate is only initial data;
all guard, partition and prefix properties used here are checked.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


def word_data(word):
    p = c = 0
    for j, b in enumerate(word):
        if b == '1':
            p += 1
            c = 3 * c + 2**j
    return len(word), p, c


def source(x, word):
    m, p, c = word_data(word)
    return F(2**m * x - c, 3**p)


def clock(word):
    return F(3 ** word.count('1'), 2 ** len(word))


def unit_tail(x, word):
    need(x > 0 and x % 3, 'unit endpoint required')
    q = source(x, word)
    den, e = q.denominator, 0
    while den % 3 == 0:
        e += 1
        den //= 3
    need(den == 1, 'pure ternary defect')
    h = 0
    while word[:h].count('1') < e:
        h += 1
    z = source(x, word[h:])
    need(z.denominator == 1 and z > 0, 'first integral cut')
    delta = int(z.numerator % 3 == 0)
    k = h
    if delta:
        while word[k] != '1':
            k += 1
        k += 1
    total = e + delta
    y = source(x, word[k:])
    need(y.denominator == 1 and y > 0 and y.numerator % 3, 'first unit cut')
    need(word[:k].count('1') == total, 'unit clearing count')
    score = clock(word) * F(2, 3) ** total
    gain = clock(word[k:])
    need(gain == score * 2 ** (k - total), 'exact unit clearing bonus')
    for j in range(len(word) + 1):
        z_j = source(x, word[j:])
        actual_unit = z_j.denominator == 1 and z_j.numerator % 3 != 0
        need(actual_unit == (j >= k), 'precise unit suffix cut set')
    return {
        'e': e,
        'delta': delta,
        'cut': k,
        'source': int(y),
        'score': score,
        'suffix_gain': gain,
        'defect': total,
    }


def inverse(x, word):
    z = x
    for b in word:
        if b == '1':
            need(z % 3 == 2, 'full integer guard')
            z = (2 * z - 1) // 3
        else:
            z *= 2
        need(z > 0 and z % 3, 'full unit guard')
    return z


def tables(base_path):
    return json.loads(Path(base_path).read_text())


def selected(x, rows):
    hit = [r for r in rows if x % 3 ** r['d'] == r['r']]
    need(len(hit) == 1, 'unique ternary leaf')
    return hit[0]


def accepts(x, word, rows):
    """Admit stopping inside a codeword, including the empty head."""
    if not word:
        return True
    pending = [(x, word)]
    while pending:
        z, rest = pending.pop()
        for block in selected(z, rows)['words']:
            if block.startswith(rest):
                return True
            if rest.startswith(block):
                pending.append((inverse(z, block), rest[len(block) :]))
    return False


def verify_code(rows):
    need(sum((F(1, 3 ** r['d']) for r in rows), F(0)) == F(2, 3), 'unit Haar partition')
    for i, row in enumerate(rows):
        r, d, ws = row['r'], row['d'], row['words']
        need(0 < r < 3**d and r % 3 and len(ws) >= 2, 'unit branch row')
        for earlier in rows[:i]:
            need((r - earlier['r']) % 3 ** min(d, earlier['d']) != 0, 'disjoint cells')
        for j, word in enumerate(ws):
            need(word and 3 * word.count('1') >= len(word), 'block count ratio')
            need(d > word.count('1'), 'one extra digit certifies the unit source')
            for other in ws[:j]:
                need(
                    not word.startswith(other) and not other.startswith(word),
                    'prefix-free row',
                )
            z = inverse(r, word)
            z1 = inverse(r + 3**d, word)
            need(
                z1 - z == 2 ** len(word) * 3 ** (d - word.count('1')),
                'whole-cell affine guard',
            )


def monotone_graft(rows, x, new_word, minimum_depth=0):
    """Expand old leaves along new_word, then add it at its first exit.

    Each removed old terminal b is replaced with all b*c, c selected by
    the OLD code at I_b(x). The finite unrolling preserves its complete
    continuation language. At first exit, new_word is incomparable with
    every terminal. Only one ternary path is refined.
    """
    inverse(x, new_word)
    need(clock(new_word) > 1, 'graft head has positive log-clock')
    if accepts(x, new_word, rows):
        return rows, {'already_accepted': True, 'expansions': []}
    old = selected(x, rows)
    frontier = list(old['words'])
    depth = max(old['d'], new_word.count('1') + 1, minimum_depth)
    expansions = []
    while True:
        need(
            not any(b.startswith(new_word) for b in frontier),
            'unexpected accepted head',
        )
        matches = [b for b in frontier if new_word.startswith(b)]
        need(len(matches) <= 1, 'prefix unique expansion')
        if not matches:
            break
        b = matches[0]
        z = inverse(x, b)
        children = selected(z, rows)
        expansions.append(
            {'prefix': b, 'state': z, 'd': children['d'], 'children': children['words']}
        )
        depth = max(depth, b.count('1') + children['d'])
        frontier.remove(b)
        frontier.extend(b + c for c in children['words'])
    frontier.append(new_word)
    refined = []
    r, d = old['r'], old['d']
    while d < depth:
        digit = (x // 3**d) % 3
        for b in range(3):
            if b != digit:
                refined.append({'r': r + b * 3**d, 'd': d + 1, 'words': old['words']})
        r += digit * 3**d
        d += 1
    refined.append({'r': r, 'd': depth, 'words': frontier})
    result = [row for row in rows if row != old] + refined
    verify_code(result)
    need(accepts(x, new_word, result), 'new word accepted')
    for expansion in expansions:
        need(
            all(
                expansion['prefix'] + c in frontier
                or any(b.startswith(expansion['prefix'] + c) for b in frontier)
                for c in expansion['children']
            ),
            'retained expansion terminals',
        )
    return result, {
        'already_accepted': False,
        'expansions': expansions,
        'depth': depth,
        'row_count': len(result),
        'target_word_count': len(frontier),
        'target': refined[-1],
        'old_row': old,
    }


def head_to(n, x):
    z, word, seen = n, '', set()
    while z != x:
        need(z not in seen and len(word) < 10000, 'witness did not join')
        seen.add(z)
        b = z % 2
        word += str(b)
        z = (3 * z + 1) // 2 if b else z // 2
    return word[::-1]


def complete_unit_maximum(x):
    """All lengths: sources with clock>1 lie below x; cycles attenuate."""
    best = (F(1), x, '')
    steps = 0
    hits = []
    for n in range(1, x):
        if n % 3 == 0:
            continue
        z, word, seen = n, '', set()
        while z not in seen:
            need(len(word) < 10000, 'source not completed; no all-length conclusion')
            seen.add(z)
            if z == x:
                k = clock(word)
                hits.append({'source': n, 'clock': str(k), 'word': word})
                if k > best[0]:
                    best = (k, n, word)
            bit = z % 2
            z = (3 * z + 1) // 2 if bit else z // 2
            word += str(bit)
            steps += 1
        need(z in (1, 2), 'unexpected cycle')
    return {
        'x': x,
        'maximum': str(best[0]),
        'source': best[1],
        'word': best[2],
        'hits_below_x': hits,
        'steps': steps,
    }


def finite_old_language(x, rows, blocks=3):
    frontier = [(x, '')]
    words = {''}
    for _ in range(blocks):
        nxt = []
        for z, old in frontier:
            for b in selected(z, rows)['words']:
                for j in range(1, len(b) + 1):
                    words.add(old + b[:j])
                nxt.append((inverse(z, b), old + b))
        frontier = nxt
    return words


def unit_price_checks():
    count = 0
    examples = []
    for x in range(1, 41):
        if x % 3 == 0:
            continue
        words = [''.join(bits) for m in range(9) for bits in product('01', repeat=m)]
        max_score = F(0)
        max_actual = F(0)
        for word in words:
            row = unit_tail(x, word)
            count += 1
            max_score = max(max_score, row['score'])
            q = source(x, word)
            if q.denominator == 1 and q.numerator % 3:
                max_actual = max(max_actual, clock(word))
            if row['defect']:
                for a in ('0', '1', '001', '101', '01100'):
                    other = unit_tail(x, a + word)
                    need(
                        other['defect'] == row['defect'] + a.count('1'),
                        'unit failure prepending defect',
                    )
                    need(
                        other['score']
                        == row['score'] * F(2) ** (a.count('1') - len(a)),
                        'unit failure prepending price',
                    )
        need(max_score == max_actual, 'finite-cap unit envelope equality')
        if x in (5, 31):
            examples.append({'x': x, 'cap': 8, 'unit_price_maximum': str(max_score)})
    for word in ('1', '11', '111', '1111'):
        row = unit_tail(5, word)
        need(
            row['delta'] == 1 and row['score'] == 1 and row['cut'] == len(word),
            'sharp unit price at five',
        )

    return {'count': count, 'examples': examples}


def graft_checks(base_path):
    original = tables(base_path)
    verify_code(original)
    v = head_to(703, 8930)
    w = head_to(1567, 8930)
    first, graft1 = monotone_graft(original, 8930, v, w.count('1') + 1)
    # Literal replacement is not language-monotone: its lost first old
    # continuation is found explicitly, not inferred from a prefix drawing.
    replacement = [dict(row) for row in first]
    old = selected(8930, replacement)
    old['words'] = ['1', v]
    verify_code(replacement)
    old_language = finite_old_language(8930, original, blocks=5)
    lost = sorted(
        (b for b in old_language if not accepts(8930, b, replacement)),
        key=lambda b: (len(b), b),
    )
    need(lost, 'concrete old continuation lost by replacement')
    need(
        all(accepts(8930, b, first) for b in old_language),
        'all finite old words retained in first graft test',
    )
    v2 = head_to(703, 2287)
    second, graft2 = monotone_graft(first, 2287, v2)
    need(accepts(8930, v, second), 'first donor remains after second graft')
    need(accepts(2287, v2, second), 'second donor accepted')
    repeated, unchanged = monotone_graft(second, 8930, v)
    need(repeated == second and unchanged['already_accepted'], 'graft idempotence')
    # Localizing the first missing branch gives a smaller code repair: the
    # original code already carries the 44-symbol incoming prefix to 2287.
    localized, local_graft = monotone_graft(original, 2287, v2)
    need(accepts(8930, v, localized), 'local graft supplies the full original donor')
    incoming = v[: -len(v2)]
    need(
        v == incoming + v2 and inverse(8930, incoming) == 2287,
        'complete incoming prefix to the internal graft',
    )
    need(
        accepts(8930, incoming, original), 'old code supplies the whole incoming prefix'
    )
    required = clock(w) / clock(incoming)
    need(clock(v2) > required > 1, 'weighted local threshold retains original source')
    need(clock(incoming) * clock(v2) == clock(v), 'exact local clock composition')
    intermediate = 8930
    k = F(1)
    B = F(8930) / clock(w)
    for bit in incoming:
        old_k = k
        intermediate = inverse(intermediate, bit)
        k *= F(3, 2) if bit == '1' else F(1, 2)
        new_B = k * intermediate / clock(w)
        need(
            new_B == B - (old_k / (2 * clock(w)) if bit == '1' else 0),
            'exact original-source residual cap',
        )
        B = new_B
    localization = {
        'incoming_inverse_word': incoming,
        'incoming_length': len(incoming),
        'incoming_odds': incoming.count('1'),
        'incoming_clock': str(clock(incoming)),
        'local_threshold': str(required),
        'local_clock': str(clock(v2)),
        'original_source_cap': str(F(8930) / clock(w)),
        'local_source_cap': str(B),
        'floor_of_local_strict_source_cap': B.__ceil__() - 1,
        'row_count': len(localized),
        'graft': local_graft,
    }
    # A residual source cap below n does not produce a local gain. This
    # counterexample is unit, exact and all-head, rather than a depth cutoff.
    maxima = [complete_unit_maximum(x) for x in (5, 31, 41)]
    need(all(row['maximum'] == '1' for row in maxima), 'unit maxima control')
    need(accepts(31, '01', original), 'old code accepts the cap-crossing prefix')
    need(
        inverse(31, '01') == 41 and clock('01') == F(3, 4), 'cap-crossing literal path'
    )
    need(
        F(3, 4) * 41 == F(123, 4) < 31 and F(3, 4) < 1,
        'strict cap crossing without any useful local source',
    )
    tested = 0
    for x in (
        1,
        2,
        5,
        31,
        511,
        2287,
        8930,
        8930 + 3 ** graft1['depth'],
        2287 + 3 ** graft2['depth'],
    ):
        for b in finite_old_language(x, original, blocks=4):
            need(accepts(x, b, second), 'global retained old language test')
            tested += 1
    # All lifted endpoints preserve the original and donor words and rank.
    D = graft1['depth']
    for u in (0, 1, 2, 10, 10**6):
        xx = 8930 + 3**D * u
        nn = 1567 + 2 ** len(w) * 3 ** (D - w.count('1')) * u
        mm = 703 + 2 ** len(v) * 3 ** (D - v.count('1')) * u
        need(inverse(xx, w) == nn and inverse(xx, v) == mm, 'full lifted source guards')
        need(mm < nn and nn % 3 and mm % 3, 'lifted unit source rank')
        need(
            accepts(xx, v, second),
            'new donor stays accepted on its entire checked lift',
        )
        need(
            accepts(xx, v, localized),
            'localized graft keeps the full incoming guard on lifts',
        )
    report = {
        'first_graft': graft1,
        'second_graft': graft2,
        'replacement_loses_word': lost[0],
        'replacement_lost_source': inverse(8930, lost[0]),
        'retained_finite_words_tested': tested,
        'final_row_count': len(second),
        'localized_repair': localization,
        'unit_maxima_all_lengths': maxima,
        'cap_crossing_counterexample': {
            'original': 31,
            'time': 0,
            'inverse_prefix': '01',
            'internal_endpoint': 41,
            'source_cap': '123/4',
            'needed_local_clock': '4/3',
            'available_local_clock': '1',
        },
        'scope': 'unit price and monotone donor encoding only; no donor existence premise supplied',
    }
    return report
