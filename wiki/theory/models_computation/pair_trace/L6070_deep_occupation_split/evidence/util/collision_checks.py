"""Exact tests of the proposed self-offset collision; no asymptotic census."""
from fractions import Fraction
from functools import lru_cache

def step(n, p=3, sign=1):
    return (p * n + sign) // 2 if n % 2 else n // 2

def orbit(n, length, p=3, sign=1):
    xs, counts = ([n], [0])
    for _ in range(length):
        counts.append(counts[-1] + xs[-1] % 2)
        xs.append(step(xs[-1], p, sign))
    return (xs, counts)

def carry(bits, p=3):
    c, count = (0, 0)
    for t, b in enumerate(bits):
        if b:
            c = p * c + (1 << t)
            count += 1
    return (count, c)

def check_word(n, bits, target, p=3, sign=1):
    x = n
    for b in bits:
        need(x % 2 == b, 'x % 2 == b')
        x = step(x, p, sign)
    need(x == target, 'x == target')

@lru_cache(maxsize=6)
def extrema(length, p):
    states = [(0, 0, 0)]
    for t in range(length):
        states = [(q, c, bits) for q, c, bits in states] + [(q + 1, p * c + (1 << t), bits | 1 << t) for q, c, bits in states]
    by_residue = {}
    for count, c, bits in states:
        key = (count, c % p ** count)
        if key not in by_residue:
            by_residue[key] = [c, bits, c, bits, 1]
        else:
            row = by_residue[key]
            if c < row[0]:
                row[0:2] = (c, bits)
            if c > row[2]:
                row[2:4] = (c, bits)
            row[4] += 1
    return by_residue

def word(mask, length):
    return [mask >> i & 1 for i in range(length)]

def window_tests(n, p, sign, horizon, widths):
    xs, counts = orbit(n, horizon, p, sign)
    summary, first, lift_examples = ([], None, [])
    for length in widths:
        tables = extrema(length, p)
        hits, max_hits, total, full_lifts = (0, 0, 0, 0)
        for t in range(length, horizon + 1):
            h = t - length
            bits = [x % 2 for x in xs[h:t]]
            count, c = carry(bits, p)
            need(count == counts[t] - counts[h], 'count == counts[t] - counts[h]')
            need((1 << length) * xs[t] == p ** count * xs[h] + sign * c, '(1 << length) * xs[t] == p ** count * xs[h] + sign * c')
            lo, lo_bits, hi, hi_bits, multiplicity = tables[count, c % p ** count]
            max_hits += c == hi
            total += 1
            candidate_c, candidate_bits = (hi, hi_bits) if sign == 1 else (lo, lo_bits)
            numerator = (1 << length) * xs[t] - sign * candidate_c
            need(numerator % p ** count == 0, 'numerator % p ** count == 0')
            candidate = numerator // p ** count
            check_word(candidate, word(candidate_bits, length), xs[t], p, sign)
            if 0 < candidate < xs[h]:
                hits += 1
                d = xs[h] - candidate
                prefix_count, prefix_c = carry([x % 2 for x in xs[:h]], p)
                full_numerator = (1 << h) * candidate - sign * prefix_c
                lifts = full_numerator > 0 and full_numerator % p ** prefix_count == 0
                full_lifts += lifts
                relative_clock = Fraction(1 << h, p ** prefix_count)
                example = dict(t=t, h=h, M=length, P=count, original=n, window_source=xs[h], x=xs[t], C=c, replacement_C=candidate_c, replacement=''.join(map(str, word(candidate_bits, length))), candidate=candidate, decrement=d, prefix_P=prefix_count, full_guard_remainder=d % p ** prefix_count, full_lift=lifts, relative_clock=str(relative_clock), candidate_below_original=candidate < n)
                if first is None or (t, length) < (first['t'], first['M']):
                    first = example
                if len(lift_examples) < 5:
                    lift_examples.append(example)
        summary.append(dict(width=length, windows=total, maximal_C=max_hits, improving_windows=hits, full_prefix_lifts=full_lifts))
    return dict(start=n, multiplier=p, sign=sign, horizon=horizon, summary=summary, first_improving_window=first, examples=lift_examples)

def finite_full_orbit(n, p=3, sign=1):
    xs, seen = ([], set())
    while n not in seen:
        need(len(xs) < 10000, 'len(xs) < 10000')
        xs.append(n)
        seen.add(n)
        n = step(n, p, sign)
    return (xs, n)

def original_27():
    smaller = {}
    for n in range(1, 27):
        xs, repeat = finite_full_orbit(n)
        need(repeat in (1, 2), 'repeat in (1, 2)')
        for s, x in enumerate(xs):
            smaller.setdefault(x, []).append((n, s))
    xs, counts = orbit(27, 110)
    first = next((t for t, x in enumerate(xs) if x in smaller))
    need(first == 59 and xs[59] == 23 and ((15, 1) in smaller[23]), 'first == 59 and xs[59] == 23 and ((15, 1) in smaller[23])')
    need((xs[3], xs[4], xs[27]) == (31, 47, 251), '(xs[3], xs[4], xs[27]) == (31, 47, 251)')
    need(min(xs[:59]) == 27, 'min(xs[:59]) == 27')
    for n in range(1, 27):
        ys, yc = orbit(n, 110)
        need(not any((x == y and c == d for x, y, c, d in zip(xs, ys, counts, yc))), 'not any((x == y and c == d for x, y, c, d in zip(xs, ys, counts, yc)))')
        need(set(ys[100:]) <= {1, 2} and set(xs[100:]) <= {1, 2}, 'set(ys[100:]) <= {1, 2} and set(xs[100:]) <= {1, 2}')
        need(xs[100] != ys[100] or counts[100] != yc[100], 'xs[100] != ys[100] or counts[100] != yc[100]')
    return dict(first_join=59, endpoint=23, donor=15, donor_time=1, equal_time_equal_count_joins='none, with complete 1/2-cycle tail proof', full_original_prefix_maximal_through=59, visits=[dict(t=t, x=xs[t]) for t in (3, 4, 27, 59)])

def shift_checks():
    for p in (3, 5):
        for length in range(1, 9):
            for mask in range(1 << length + 1):
                bits = word(mask, length + 1)
                count, c = carry(bits[:length], p)
                e, d = (bits[-1], bits[0])
                dropped = p ** (count - 1) if d else 0
                predicted = p ** e * ((c - dropped) // 2) + e * (1 << length - 1)
                need((c - dropped) % 2 == 0, '(c - dropped) % 2 == 0')
                need(predicted == carry(bits[1:], p)[1], 'predicted == carry(bits[1:], p)[1]')
    return 'all binary shifts of lengths 1..8, p=3 and 5'

def long_witness():
    u = list(map(int, '110110110110110110110110101010110110101'))
    v = list(map(int, '1111111111111111111101011000100100'))
    n, y, x = (1065252552699, 33289142271, 1641776823974)
    q, c = carry(u)
    p, d = carry(v)
    need(len(u) == 39 and len(v) == 34 and (q == p == 25), 'len(u) == 39 and len(v) == 34 and (q == p == 25)')
    need(c - 32 * d == -27 * 3 ** 25 and d == 850533952163, 'c - 32 * d == -27 * 3 ** 25 and d == 850533952163')
    check_word(n, u, x)
    check_word(y, v, x)
    need((n - 27) // 32 == y and (n - 27) % 32 == 0, '(n - 27) // 32 == y and (n - 27) % 32 == 0')
    return dict(n=n, donor=y, x=x, relative_clock=32)

def main():
    result = dict(original27=original_27(), shift=shift_checks(), witness39=long_witness())
    result['plus3'] = [window_tests(n, 3, 1, 59 if n == 27 else 56, (4, 8, 12, 16)) for n in (27, 31)]
    result['minus3'] = [window_tests(n, 3, -1, 100, (3, 4, 6, 8, 12, 16)) for n in (5, 7, 10)]
    result['plus5'] = [window_tests(n, 5, 1, 600, (4, 8, 12, 16)) for n in (7, 9)]
    return result


def need(ok, message):
    if not ok:
        raise AssertionError(message)
