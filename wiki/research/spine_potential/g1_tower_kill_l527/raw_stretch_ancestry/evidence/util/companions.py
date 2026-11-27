"""Exact finite checks for complete-word ancestry and its scoped repairs."""

from .checks import require
from fractions import Fraction
from itertools import product
import json
from .words import carry, v2, vp, build_row, normalize


def minus_word(u, c=1, limit=100000):
    z = 3**u * c + 1
    seen = set()
    word = []
    odds = []
    while z != 1 and z not in seen and (len(word) < limit):
        seen.add(z)
        letter = z & 1
        word.append(letter)
        if letter:
            odds.append(z)
        z = (3 * z - 1) // 2 if letter else z // 2
    return (z == 1, word, odds)


def realize(depths, stretches):
    """One positive integer realizes the entire prescribed finite prefix."""
    d0 = depths[0]
    word = []
    anchors = [0]
    for d, st in zip(depths, stretches):
        word.extend([1] * d)
        word.extend(st)
        anchors.append(len(word))
    D = sum(depths[:-1]) + sum(map(sum, stretches))
    K = len(word) - d0 + depths[-1]
    S = carry(word[d0:])
    modulus = 1 << K + 1
    M = ((1 << K) - S) * pow(3**D, -1, modulus) % modulus
    require(M % 2 == 1, 'M % 2 == 1')
    while M % 3 == 0:
        M += modulus
    x = (1 << d0) * M - 1
    xs = [x]
    for letter in word:
        require(xs[-1] & 1 == letter, 'xs[-1] & 1 == letter')
        n = xs[-1]
        xs.append((3 * n + 1) // 2 if letter else n // 2)
    require(v2(xs[-1] + 1) == depths[-1], 'v2(xs[-1] + 1) == depths[-1]')
    ds, ms, es, letters = build_row(xs, anchors)
    require(ds == depths, 'ds == depths')
    return (xs, anchors, ds, ms, es, letters)


def dual_tests():
    count = 0
    max_ratio = Fraction(0)
    worst = None
    for G in range(1, 19):
        middle = G - 2
        words = (
            [[0]] if G == 1 else ([0, *w, 0] for w in product((0, 1), repeat=middle))
        )
        for w in words:
            o = sum(w)
            S = carry(w)
            e = vp(S, 3)
            if e < o:
                continue
            count += 1
            C = S // 3**e
            z = 3 ** (e - o) * C + 1
            odd_states = []
            seen = set()
            for letter in w:
                require(
                    z != 1 and z not in seen and (z & 1 == letter),
                    'z != 1 and z not in seen and (z & 1 == letter)',
                )
                seen.add(z)
                if letter:
                    odd_states.append(z)
                z = (3 * z - 1) // 2 if letter else z // 2
            require(z == 1, 'z == 1')
            require(
                all((z >= 2 * i + 3 for i, z in enumerate(sorted(odd_states)))),
                'all((z >= 2 * i + 3 for i, z in enumerate(sorted(odd_states))))',
            )
            require(
                S**6 < (3 * o + 1) * 2 ** (6 * G), 'S ** 6 < (3 * o + 1) * 2 ** (6 * G)'
            )
            ratio = Fraction(S, 2**G)
            if ratio > max_ratio:
                max_ratio = ratio
                worst = dict(G=G, o=o, S=S, e=e, word=''.join(map(str, w)))
    long = []
    for u in range(0, 101):
        ok, w, odd_states = minus_word(u)
        if not ok:
            continue
        G, o = (len(w), sum(w))
        S = carry(w)
        require(S == 3 ** (u + o), 'S == 3 ** (u + o)')
        require(
            S**6 < (3 * o + 1) * 2 ** (6 * G), 'S ** 6 < (3 * o + 1) * 2 ** (6 * G)'
        )
        d = max(u + 1, G + 2)
        xs, an, ds, ms, edges, letters = realize([d, d], [w])
        nf = normalize(ds, ms, edges, 1, letters)
        require(
            len(nf['blocks']) == 1 and nf['blocks'][0]['C'] == 1,
            "len(nf['blocks']) == 1 and nf['blocks'][0]['C'] == 1",
        )
        b = nf['blocks'][0]
        require(
            b['wr'] == u + o and b['Dp'] == d - u,
            "b['wr'] == u + o and b['Dp'] == d - u",
        )
        require(2 * G < 3 * d, '2 * G < 3 * d')
        for p in range(1, G):
            if w[p] and (not w[p - 1]):
                r = 0
                while p + r < G and w[p + r]:
                    r += 1
                require(3 * r < 3 * d - 2 * (G - p), '3 * r < 3 * d - 2 * (G - p)')
        if u in (0, 1, 6, 7, 38, 39, 78, 99):
            long.append(
                dict(
                    u=u,
                    G=G,
                    o=o,
                    depth=d,
                    source_bits=ms[0].bit_length(),
                    normalized_D=b['Dp'],
                    normalized_K=b['Kp'],
                    debt=b['wr'],
                )
            )
    w = [0] + [1] * 20 + [0]
    S, G, o = (carry(w), len(w), sum(w))
    require(
        vp(S, 3) == 0 and S**6 >= (3 * o + 1) * 2 ** (6 * G),
        'vp(S, 3) == 0 and S ** 6 >= (3 * o + 1) * 2 ** (6 * G)',
    )
    return dict(
        exhaustive=count,
        worst=worst,
        long_controls=long,
        nondual_failure=dict(G=G, o=o, S=S, v3=vp(S, 3)),
    )


def pole_tests():
    constant, ramp = ([], [])
    for d in (4, 8, 16, 32, 64, 128):
        xs, an, ds, ms, es, letters = realize([d, d], [[0]])
        a, b = (3**d, 2 ** (d + 1))
        delta = a - b
        m, n = ms
        require(n > m and delta > 0, 'n > m and delta > 0')
        require(
            b * (delta * n + 1) == a * (delta * m + 1),
            'b * (delta * n + 1) == a * (delta * m + 1)',
        )
        require(
            vp(delta * m + 1, 2) - vp(delta * n + 1, 2) == d + 1,
            'vp(delta * m + 1, 2) - vp(delta * n + 1, 2) == d + 1',
        )
        constant.append(
            dict(
                d=d,
                M=m,
                next=n,
                source_pole_v=vp(delta * m + 1, 2),
                end_pole_v=vp(delta * n + 1, 2),
            )
        )
        xs, an, ds, ms, es, letters = realize([d, d + 1, d + 2], [[0], [0]])
        deltas = [3 ** ds[i] - 2 ** es[i]['K'] for i in range(2)]
        require(vp(deltas[1] - deltas[0], 2) == 1, 'vp(deltas[1] - deltas[0], 2) == 1')
        old = vp(deltas[0] * ms[1] + 1, 2)
        new = vp(deltas[1] * ms[1] + 1, 2)
        require(old == 1 and new >= d + 4, 'old == 1 and new >= d + 4')
        jump = new - old
        totalK = sum((e['K'] for e in es))
        s0 = vp(deltas[0] * ms[0] + 1, 2)
        sf = vp(deltas[-1] * ms[-1] + 1, 2)
        require(totalK == s0 + jump - sf, 'totalK == s0 + jump - sf')
        ramp.append(
            dict(
                d=d,
                depths=ds,
                source_bank=ms[0],
                banks=ms,
                old_pole_v=old,
                new_pole_v=new,
                switch_jump=jump,
                initial_pole_v=s0,
                terminal_pole_v=sf,
                totalK=totalK,
            )
        )
    for d in (4, 8, 16):
        depths = list(range(d, d + 13))
        xs, an, ds, ms, es, letters = realize(depths, [[0]] * 12)
        delta = [3 ** ds[i] - 2 ** es[i]['K'] for i in range(12)]
        jumps = [
            vp(delta[i] * ms[i] + 1, 2) - vp(delta[i - 1] * ms[i] + 1, 2)
            for i in range(1, 12)
        ]
        for k in range(1, 13):
            require(
                sum((e['K'] for e in es[:k]))
                == vp(delta[0] * ms[0] + 1, 2)
                + sum(jumps[: k - 1])
                - vp(delta[k - 1] * ms[k] + 1, 2),
                "sum((e['K'] for e in es[:k])) == vp(delta[0] * ms[0] + 1, 2) + sum(jumps[:k - 1]) - vp(delta[k - 1] * ms[k] + 1, 2)",
            )
        ramp.append(
            dict(
                d=d,
                length=12,
                source_bits=ms[0].bit_length(),
                jumps=jumps,
                totalK=sum((e['K'] for e in es)),
            )
        )
    return dict(constant=constant, ramps=ramp)


def local_reset_tests():
    result = []
    for dnext, H in ((2, 2), (8, 16), (32, 128)):
        m = 2 ** (dnext + 2) * 3 ** (H - 1) - 1
        x = 2 * m - 1
        exit_x = 3 * m - 1
        require(
            v2(x + 1) == 1 and v2(exit_x) == 2, 'v2(x + 1) == 1 and v2(exit_x) == 2'
        )
        xnext = exit_x // 4
        require(xnext + 1 == 2**dnext * 3**H, 'xnext + 1 == 2 ** dnext * 3 ** H')
        require(vp(m, 3) == 0, 'vp(m, 3) == 0')
        result.append(
            dict(
                source_depth=1,
                source_bank=m,
                gap=2,
                terminal_depth=dnext,
                terminal_debt=H,
                source_bits=x.bit_length(),
            )
        )
    return result


def integerized_cut(w, q=3):
    G, o = (len(w), sum(w))
    S = carry(w, q=q)
    e = vp(S, q)
    C = S // q**e
    if e >= o:
        j, B = (0, 0)
        z = q ** (e - o) * C + 1
        require(
            S ** (2 * q) < (q * o + 1) ** (q - 2) * 2 ** (2 * q * G),
            'S ** (2 * q) < (q * o + 1) ** (q - 2) * 2 ** (2 * q * G)',
        )
    else:
        r = o - e
        count = 0
        for j, letter in enumerate(w, 1):
            count += letter
            if count == r:
                break
        B = carry(w[:j], q=q)
        require(C > B and (C - B) % 2**j == 0, 'C > B and (C - B) % 2 ** j == 0')
        z = 1 + (C - B) // 2**j
        H = C + 2**j - B
        require(H >= 2 ** (j + 1), 'H >= 2 ** (j + 1)')
        require(
            (q**e * H) ** (2 * q) <= (q * e + 1) ** (q - 2) * 2 ** (2 * q * G),
            '(q ** e * H) ** (2 * q) <= (q * e + 1) ** (q - 2) * 2 ** (2 * q * G)',
        )
    seen = set()
    for letter in w[j:]:
        require(
            z > 1 and z not in seen and (z & 1 == letter),
            'z > 1 and z not in seen and (z & 1 == letter)',
        )
        seen.add(z)
        z = (q * z - (q - 2)) // 2 if letter else z // 2
    require(z == 1, 'z == 1')
    return dict(G=G, o=o, e=e, C=C, j=j, B=B)


def cut_tests():
    import random
    from .words import orbit, anchors_of, pd_flags

    random.seed(10441)
    counts = {q: dict(words=0, integer_start=0, rational_start=0) for q in (3, 5)}
    for q in (3, 5):
        for G in range(1, 16):
            words = (
                [[0]] if G == 1 else ([0, *w, 0] for w in product((0, 1), repeat=G - 2))
            )
            for w in words:
                c = integerized_cut(w, q)
                counts[q]['words'] += 1
                counts[q][
                    'integer_start' if c['e'] >= c['o'] else 'rational_start'
                ] += 1
    seeds = [7, 27, 703, 871, 77031, 837799, 8400511, 63728127]
    seeds += [random.getrandbits(128) | 1 for _ in range(60)]
    actual = dict(rows=0, blocks=0, integer_start=0, rational_start=0)
    seven = []
    for seed in seeds:
        xs = orbit(seed)
        require(1 in xs, '1 in xs')
        an = anchors_of(xs)
        pdf = pd_flags(xs)
        for s in (2, 4):
            for pd in (False, True):
                sel = [c for c in an if v2(xs[c] + 1) >= s and (not pd or pdf[c])]
                if len(sel) < 2:
                    continue
                ds, ms, es, letters = build_row(xs, sel)
                for h in (1, 2):
                    nf = normalize(ds, ms, es, h, letters)
                    actual['rows'] += 1
                    for b in nf['blocks']:
                        lo = es[b['l']]['word'][0]
                        hi = es[b['r']]['word'][1]
                        c = integerized_cut(letters[lo:hi])
                        require(
                            c['C'] == b['C'] and c['e'] == b['wr'],
                            "c['C'] == b['C'] and c['e'] == b['wr']",
                        )
                        actual['blocks'] += 1
                        actual[
                            'integer_start' if c['e'] >= c['o'] else 'rational_start'
                        ] += 1
        if seed == 7:
            sel = an
            ds, ms, es, letters = build_row(xs, sel)
            nf = normalize(ds, ms, es, 1, letters)
            for b in nf['blocks']:
                c = integerized_cut(
                    letters[es[b['l']]['word'][0] : es[b['r']]['word'][1]]
                )
                seven.append(c)
    return dict(words=counts, actual=actual, seed_seven=seven)
