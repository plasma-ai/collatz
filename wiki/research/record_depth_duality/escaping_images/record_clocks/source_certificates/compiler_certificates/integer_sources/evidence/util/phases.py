"""Complete finite source censuses and constructive past/future phase checks."""

from __future__ import annotations

from itertools import product

from .carries import native


def need(ok, why):
    if not ok:
        raise ArithmeticError(why)


def offset(word):
    value = 0
    for i, digit in enumerate(word):
        value = 9 * value + int(digit) * 8**i
    return value


def cylinder(word):
    modulus = 8 ** len(word)
    value = (-offset(word) * pow(9 ** len(word), -1, modulus)) % modulus
    return value, modulus


def tape(g, cap):
    return native(g, cap)[1]


def replay(g, word):
    values = [g]
    for ch in word:
        z = 9 * values[-1] + int(ch)
        need(z % 8 == 0, 'native guard')
        values.append(z // 8)
    return values


def census(bits, minimum_depth=None, excess=None):
    """All qualifying positive g<2^bits, including leading-zero cylinders.

    When 8^t>g, the cylinder minimum is g itself. Every qualifying g has
    reached that stage, so this enumeration omits no positive multiple.
    A zero minimum is retained as a prefix, never reported as a source.
    """
    limit = 1 << bits
    level = [('', 0, 0)]
    t, p8, p9 = 0, 1, 1
    sources = set()
    counts = []
    while level:
        nxt = []
        for w, c, h in level:
            for e in (0, 1):
                if e == 0 and w.endswith('00'):
                    continue
                lift = (-e - h) % 8
                cc = c + p8 * lift
                if cc >= limit:
                    continue
                hh = 9 * (h + p9 * lift) + e
                need(hh % 8 == 0, 'lift guard')
                nxt.append((w + str(e), cc, hh // 8))
        t += 1
        p8 *= 8
        p9 *= 9
        level = nxt
        counts.append([t, len(nxt)])
        for w, c, _ in nxt:
            if c <= 0:
                continue
            if minimum_depth is not None and t >= minimum_depth:
                need(p8 > c, 'unique source at reporting depth')
                sources.add(c)
            if excess is not None and t >= excess and 8 ** (t - excess) >= c:
                sources.add(c)
        need(len(level) < 2_000_000, 'explicit size ceiling')
        need(t < 200, 'finite test cap')
    rows = []
    rejected_zero = 0
    for g in sorted(sources):
        w = tape(g, 200)
        need(len(w) < 200, 'finite tape cap')
        if '000' in w:
            rejected_zero += 1
            continue
        vals = replay(g, w)
        need(vals[-1] % 8 not in (0, 7), 'maximal finite tape')
        if excess is not None:
            need(8 ** (len(w) - excess) >= g, 'exact log8 excess')
        best, best_arg = 0, None
        for v in range(1, len(w)):
            for u in range(v):
                t0 = 0
                while v + t0 < len(w) and w[u + t0] == w[v + t0]:
                    t0 += 1
                if not t0:
                    continue
                need((vals[v] - vals[u]) % 8**t0 == 0, 'repeat congruence')
                need(vals[v] - vals[u] >= 8**t0, 'positive repeat gap')
                if 8**t0 * 8**v > best * 9**v:
                    best = (8**t0 * 8**v) // 9**v
                    best_arg = [u, v, t0]
        rows.append(
            dict(
                g=g,
                word=w,
                length=len(w),
                values=vals,
                repeat_floor_integer=best,
                repeat_arg=best_arg,
            )
        )
    return dict(
        bits=bits,
        minimum_depth=minimum_depth,
        excess=excess,
        rows=rows,
        counts=counts,
        rejected_after_000=rejected_zero,
    )


def local_crt(jmax=4):
    """All joint past/future residue states, with a positive original source."""
    results = []
    for j in range(1, jmax + 1):
        m8, m9 = 8**j, 9**j
        states, avoiding = set(), set()
        witnesses = []
        for bits in product('01', repeat=2 * j):
            word = ''.join(bits)
            p, f = word[:j], word[j:]
            c, modulus = cylinder(word)
            g = c if c else modulus
            vals = replay(g, word)
            h = vals[j]
            a = offset(p) * pow(m8, -1, m9) % m9
            b = cylinder(f)[0]
            need((h % m9, h % m8) == (a, b), 'past/future CRT pair')
            key = (a, b)
            need(key not in states, 'injective past/future phase encoding')
            states.add(key)
            if '000' not in word:
                avoiding.add(key)
            witnesses.append(
                dict(
                    word=word,
                    g=g,
                    midpoint=h,
                    ternary=a,
                    dyadic=b,
                    no000='000' not in word,
                )
            )
        need(len(states) == 4**j, 'full product of local alphabets')
        results.append(
            dict(j=j, full=len(states), no000=len(avoiding), witnesses=witnesses)
        )
    return results


def summarize_phase(cens, jmax=3):
    result = []
    for j in range(1, jmax + 1):
        visited, expected = set(), set()
        for b in product('01', repeat=2 * j):
            w = ''.join(b)
            if '000' not in w:
                expected.add(
                    (offset(w[:j]) * pow(8**j, -1, 9**j) % 9**j, cylinder(w[j:])[0])
                )
        for row in cens['rows']:
            for k in range(j, len(row['word']) - j + 1):
                g = row['values'][k]
                visited.add((g % 9**j, g % 8**j))
        need(visited <= expected, 'finite lifts retain local language')
        result.append(
            dict(
                j=j,
                visited=len(visited),
                expected=len(expected),
                missing=sorted(expected - visited),
            )
        )
    return result


def late_phases(cens, jmax=4):
    out = {}
    for row in local_crt(jmax):
        j = row['j']
        expected = {(r['ternary'], r['dyadic']) for r in row['witnesses'] if r['no000']}
        late, late5 = set(), set()
        for r in cens['rows']:
            m = 0
            while 8**m < r['g']:
                m += 1
            for k in range(max(j, m), len(r['word']) - j + 1):
                v = r['values'][k]
                pair = (v % 9**j, v % 8**j)
                late.add(pair)
                if 8 ** (r['length'] - 5) >= r['g']:
                    late5.add(pair)
        need(late <= expected, 'late phase language')
        out[j] = dict(
            all=len(expected),
            after_source_digits=len(late),
            after_source_digits_excess5=len(late5),
            missing=sorted(expected - late),
        )
    return out
