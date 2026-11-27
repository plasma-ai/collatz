"""Bounded ordinary boundary-pair tests; no unbounded coverage claim."""

from fractions import Fraction

from .model import valuation2


def path(start, length, multiplier, forcing):
    values, word = [start], []
    for _ in range(length):
        value = multiplier * values[-1] + forcing
        exponent = valuation2(value)
        word.append(exponent)
        values.append(value // 2**exponent)
    return values, word


def search(bound, max_t, max_h, multiplier, forcing, need):
    active = [(x, x, 0) for x in range(3, bound + 1, 2)]
    matches = reversals = noncontracting = 0
    for t in range(1, max_t + 1):
        following = []
        for x, value, total in active:
            top = multiplier * value + forcing
            exponent = valuation2(top)
            image = top // 2**exponent
            if image > 1:
                following.append((x, image, total + exponent))
        active = following
        for h in range(max_h + 1):
            power, table = 2**h, {}
            for y, yt, total in active:
                table.setdefault((total + 2 * h, yt - power * y), []).append((y, yt))
            for x, xt, total in active:
                a = total - h
                if a < 0 or (2**a - multiplier**t) * forcing <= 0:
                    continue
                if forcing > 0 and 2**a >= (multiplier + forcing)**t:
                    continue
                for y, yt in table.get((total, x - power * xt), ()):
                    if h == 0 and x >= y:
                        continue
                    u, v = x - power * y, power * xt - yt
                    if u == 0 or v == 0:
                        continue
                    X, e = path(x, t, multiplier, forcing)
                    Y, f = path(y, t, multiplier, forcing)
                    need(min(X + Y) > 1, 'boundary paths stay above one')
                    need(sum(e) - sum(f) == 2 * h, 'boundary height twist')
                    need(x + power * y == power * X[-1] + Y[-1], 'boundary normalized sum closure')
                    matches += 1
                    reversals += u * v < 0
                    noncontracting += u * v < 0 and abs(v) >= abs(u)
    return matches, reversals, noncontracting


def check_boundaries(need):
    # This algebraic grid is a check on the displayed equivalence, not a
    # purported exhaustive cylinder exclusion.
    for A, p in ((8, 3), (16, 9), (32, 27)):
        for G in range(-30, 31):
            for n in range(-12, 13):
                end = Fraction(p * n - G, A)
                need((n * end < 0 and abs(end) >= abs(n)) ==
                     (n * G > 0 and (A + p) * abs(n) <= abs(G)),
                     'exact noncontracting reversal criterion')
    results = {}
    for multiplier, forcing in ((3, 1), (3, -1), (5, 1)):
        result = search(10001, 30, 10, multiplier, forcing, need)
        need(result[0] > 0 and result[1:] == (0, 0), 'bounded boundary test has matches but no reversal')
        results[(multiplier, forcing)] = result
    print('Boundary tests (starts <=10001, t<=30, h<=10):', results)
