"""Fixed-source bank, deferred-reference and branch-gain checks."""

from fractions import Fraction as Q
import json

from .checkpoints import need, step, trace, row, full_head


def vp(n, p):
    out = 0
    while n % p == 0:
        n //= p
        out += 1
    return out


def all_smaller_orbits(n):
    # These particular finite source intervals are completely traced to a
    # known cycle. No H1 existence or all-n termination is inferred.
    reaches = {}
    largest = 0
    for u in range(1, n):
        x, seen, word = u, set(), ''
        while x not in seen:
            reaches.setdefault(x, (u, word))
            seen.add(x)
            largest = max(largest, x)
            word += str(x % 2)
            x = step(x)
        need(x in (1, 2), 'entire declared smaller-source orbit reaches known cycle')
    return reaches, largest


def bank_tests():
    outputs = []
    for n, w in ((159, '111110'), (871, '1110')):
        reaches, largest = all_smaller_orbits(n)
        y = trace(n, w)[-1]
        s, c = row(w)
        bank30 = 64 * (y + 1) - 30
        bank3 = 4 * (y + 1) - 3
        endpoint2 = trace(y, '11')[-1]
        endpoint1 = step(y)
        need(trace(bank30, '01010000')[-1] == endpoint2, 'M30 fixed bank')
        need(trace(bank3, '100')[-1] == endpoint1, 'M3 fixed bank')
        need(bank30 not in reaches, 'M30 has no smaller source at any clock in control')
        a = max(0, len(w) - 6)
        h = 6 + a - len(w)
        p = 2**h * c - 30 * 2**a
        need(2**a * bank30 == 2**h * 3**s * (n + 1) + p, 'full compiler initialization')
        need(p == 2, 'two controls have the same positive integer reference')
        # Enumerate ALL minimal-period viable reference branches, 2 per odd.
        states = [(2**a * bank30, p, h, '0' * a)]
        for old in range(s, 0, -1):
            new = []
            for x, ref, L, rev in states:
                js = [
                    j
                    for j in range(6)
                    if (2 ** (j + 1) * ref - 1) % 3 == 0
                    and (2 ** (j + 1) * ref - 1) % 9 != 0
                ]
                need(len(js) == 2, 'two viable reference digits per period')
                for j in js:
                    xx, pp = (2 ** (j + 1) * x - 1) // 3, (2 ** (j + 1) * ref - 1) // 3
                    need(
                        xx == 2 ** (L + j + 1) * 3 ** (old - 1) * (n + 1) + pp,
                        'every old conductor and offset retained',
                    )
                    need(pp > 0 and pp % 3, 'positive unit reference')
                    new.append((xx, pp, L + j + 1, rev + '0' * j + '1'))
            states = new
        need(len(states) == 2**s, 'complete minimal-period branch count')
        for x, ref, L, rev in states:
            need(x == 2**L * (n + 1) + ref, 'zero old reserve')
            need(
                trace(x, rev[::-1])[-1] == bank30,
                'compiler branch literally reaches its fixed bank',
            )
        result = dict(
            n=n,
            original_prefix=w,
            y=y,
            s=s,
            carry=c,
            bank30=bank30,
            bank30_smaller_source=None,
            bank3=bank3,
            bank3_donor=reaches.get(bank3),
            all_smaller_orbit_max=largest,
            full_reference_branches=len(states),
            final_L_range=[min(x[2] for x in states), max(x[2] for x in states)],
            final_reference_range=[
                min(x[1] for x in states),
                max(x[1] for x in states),
            ],
        )
        if n == 159:
            need(reaches[bank3][0] == 27, 'M3 carries the real 27 donor')
            need(
                2 * bank3 not in reaches,
                'one forced binary padding loses every smaller donor',
            )
            result['one_padding_lost_bank'] = 2 * bank3
            u, v = reaches[bank3]
            result['M3_merger'] = full_head(n, w + '1', u, v + '100')
            # Denominator-clearing padding would be four evens; even one is fatal.
            result['minimal_binary_clearance'] = max(0, len(w) - 2)
        else:
            need(bank3 not in reaches, 'early 871 M3 bank also has no smaller donor')
            need(8383 not in reaches, '871 fixed endpoint control')
            result['later_797_donor'] = reaches[797]
        outputs.append(result)
    for output in outputs:
        print('FIXED_BANK', json.dumps(output))


def exact_reference(n, w, u, v, a=3, c=1):
    result = full_head(n, w, u, v, a, c)
    s, C = row(w, a, c)
    t = len(w)
    Y = (a - 2) * n + c
    actual = trace(n, w, a, c)[-1]
    Z = (a - 2) * actual + c
    reference = Q(C, 2**t)
    odds = 0
    events = []
    for ell, bit in enumerate(v[::-1], 1):
        if bit == '1':
            need((2 * actual - c) % a == 0, 'literal actual inverse guard')
            actual = (2 * actual - c) // a
            reference *= Q(2, a)
            odds += 1
        else:
            actual *= 2
            reference = 2 * reference - c
        Z = (a - 2) * actual + c
        coefficient = Q(2) ** (ell - t) * Q(a) ** (s - odds)
        need(
            Z == coefficient * Y + reference,
            'deferred binary and odd conductor identity',
        )
        # Y>0 in these finite native controls; both primes are odd primes here.
        expected = 2 ** max(t - ell - vp(Y, 2), 0) * a ** max(odds - s - vp(Y, a), 0)
        need(
            reference.denominator == expected,
            'exact reference denominator, not an upper bound',
        )
        if odds in (s, s + 1) and bit == '1' or ell == len(v):
            events.append(
                dict(
                    reverse_length=ell,
                    reverse_odds=odds,
                    actual=actual,
                    reference=str(reference),
                    coefficient=str(coefficient),
                    denominator=expected,
                )
            )
    need(actual == u, 'deferred full source')
    result['reference_events'] = events
    result['v_a_Y'] = vp(Y, a)
    return result


def deferred_tests():
    w159 = '111110111110'
    v159 = '1101111101011011101111010011101101111110011110'
    print('DEFERRED_REFERENCE', json.dumps(exact_reference(159, w159, 27, v159)))
    xs, w = [871], ''
    for _ in range(35):
        w += str(xs[-1] % 2)
        xs.append(step(xs[-1]))
    print('DEFERRED_REFERENCE', json.dumps(exact_reference(871, w, 531, '1')))
    for a, c, n, word in ((3, -1, 5, '110'), (5, 1, 13, '1110000')):
        # Empty original prefix, one whole native cycle incoming.
        print('NATIVE_REFERENCE', json.dumps(exact_reference(n, '', n, word, a, c)))
    need(Q(9 * (7 - 7), 4096) == 0, 'seed-seven admissible zero')


def branch_pressure():
    rows = {}
    for r in (1, 2, 4, 5, 7, 8):
        js = [
            j
            for j in range(6)
            if (2 ** (j + 1) * r - 1) % 3 == 0 and (2 ** (j + 1) * r - 1) % 9 != 0
        ]
        mass = sum((Q(3, 2 ** (j + 1)) for j in js), Q(0)) / (1 - Q(1, 64))
        rows[r] = dict(j=js, mass=str(mass))
    need(
        sum(Q(v['mass']) for v in rows.values()) / 6 == 1,
        'critical average is exactly one',
    )
    need(Q(rows[7]['mass']) == Q(5, 21), 'bad unit class stays subcritical')
    # Retain the full affine -1. This exact finite sum gives an upper bound
    # for all longer padding exponents, not an unaccounted truncation.
    p, J = 7, 30
    subtotal = Q(0)
    for k in range(1, J + 1):
        num = 2**k * p - 1
        if num % 3 == 0 and num % 9:
            subtotal += Q(3 * p, num)
    # 2**k*p-1 > 2**(k-1)*p, so each omitted p/p' < 6/2**k.
    tail = Q(6, 2**J)
    need(
        subtotal + tail < Q(1, 4),
        'even the exact affine reciprocal row stays below 1/4',
    )
    print(
        'BRANCH_PRESSURE',
        json.dumps(
            dict(
                rows=rows,
                exact_mean='1',
                p7_affine_partial=str(subtotal),
                p7_tail_bound=str(tail),
                certified_upper='1/4',
            )
        ),
    )


def source_margin():
    # The exact original-source margin, with the inhomogeneous term retained.
    checks = 0
    for a, c in ((3, 1), (3, -1), (5, 1)):
        for n in (5, 13, 159, 871):
            for x in (7, 319, 8383):
                lam = Q(7, 11)
                before = Q(n - x) / lam
                for k in range(1, 13):
                    num = 2**k * x - c
                    if num % a:
                        continue
                    u = num // a
                    after = Q(n - u) / (lam * Q(2**k, a))
                    gain = (Q(a * n + c, 2**k) - n) / lam
                    need(
                        after - before == gain, 'native compressed exact source margin'
                    )
                    checks += 1
    # At every x=1 mod3, all admissible k are even and at least two.
    # Therefore every first compressed branch loses margin for fixed n>1.
    for n, x in ((159, 319), (871, 8383)):
        need(x % 3 == 1, 'literal fixed-source bad branch class')
        for k in range(1, 31):
            if (2**k * x - 1) % 3 == 0:
                need(
                    k % 2 == 0 and Q(3 * n + 1, 2**k) - n < 0,
                    'every such branch loses the full source margin',
                )
    # Deferred reference keeps the actual 159/27 path beyond the bad first
    # branch. At the matched cut it has source 319 and relative price 2.
    v = '1101111101011011101111010011101101111110011110'
    prefix = v[:-13]
    need(trace(27, prefix)[-1] == 319, 'unrestricted mixed prefix to matched cut')
    n, x, lam = 159, 319, Q(2)
    margin = Q(n - x) / lam
    events, reverse_word, cursor = [], prefix[::-1], 0
    while cursor < len(reverse_word):
        start = cursor
        while cursor < len(reverse_word) and reverse_word[cursor] == '0':
            cursor += 1
        need(cursor < len(reverse_word), 'word ends on an odd inverse at source 27')
        cursor += 1
        k = cursor - start
        old_margin = margin
        need((2**k * x - 1) % 3 == 0, 'actual source-conditioned mixed branch')
        x = (2**k * x - 1) // 3
        lam *= Q(2**k, 3)
        margin = Q(n - x) / lam
        events.append(
            dict(
                k=k,
                x=x,
                price=str(lam),
                margin=str(margin),
                improved=margin > old_margin,
                paid=x < n,
            )
        )
    need(x == 27 and margin > 0, 'full price/carry source crossing restored')
    need(
        events[0]['x'] == 425 and not events[0]['improved'],
        'negative local drift does not forbid a later mixed crossing',
    )
    print(
        'SOURCE_MARGIN',
        json.dumps(
            dict(
                exact_checks=checks,
                control_bad_states=[[159, 319], [871, 8383]],
                first=events[0],
                first_paid=next(e for e in events if e['paid']),
                last=events[-1],
                compressed_steps=len(events),
            )
        ),
    )
    result = full_head(159, '111110111110', 155, v[15:])
    need(result['price'] == '524288/531441', 'literal first paid block price')
    print('BLOCK_REPAIR', json.dumps(result))
