"""Exact rational shadows, actual integer paths, and finite controls.

All requirements remain active under optimization.
"""

from fractions import Fraction as F


def need(condition, message):
    if not condition:
        raise RuntimeError(message)


def orbit(n, length, a=3, c=1):
    xs, os = [n], [0]
    for _ in range(length):
        bit = xs[-1] % 2
        xs.append((a * xs[-1] + c) // 2 if bit else xs[-1] // 2)
        os.append(os[-1] + bit)
    return xs, os


def coeff(word, a=3, c=1):
    carry, count = 0, 0
    for i, symbol in enumerate(word):
        if symbol == "1":
            carry = a * carry + c * 2**i
            count += 1
    return len(word), count, carry


def rational_step(z, a=3, c=1):
    need(z.denominator % 2 == 1, "even rational denominator")
    return (a * z + c) / 2 if z.numerator % 2 else z / 2


def clear_anchor(z):
    initial = z
    p, q = z.numerator, z.denominator
    d = 0
    while q % 3 == 0:
        q //= 3
        d += 1
    need(q == 1, "anchor denominator is not a power of three")
    word = ""
    while z.denominator != 1:
        word += str(z.numerator % 2)
        z = rational_step(z)
        need(len(word) < (d + 1) * (2 * d + 2), "finite clearing test exceeded its cap")
    need(word.count("1") == d, "one ternary denominator per odd step")
    if 0 < initial <= F(1, 2):
        need(z <= F(3, 2) ** (d + 1) - 1, "cleared integer height bound")
    return dict(anchor=str(initial), d=d, clear_time=len(word),
                clear_word=word, integer=int(z))


def high_clock(k):
    need(k >= 4 and k % 2 == 0, "family domain")
    n, y = 2**k - 1, 2 ** (k - 1) - 1
    xs, os = orbit(n, k + 2)
    ys, ps = orbit(y, k + 1)
    need("".join(str(x % 2) for x in xs[:-1]) == "1" * k + "00", "original word")
    need("".join(str(x % 2) for x in ys[:-1]) == "1" * (k - 1) + "01", "side word")
    need(xs[-1] == ys[-1] == (3**k - 1) // 4, "terminal join")
    need(set(xs) & set(ys) == {xs[-1]}, "these paths have an earlier meeting")
    need(all(3**o >= 2**i for i, o in enumerate(os)), "original NC")
    need(all(3**p >= 2**i for i, p in enumerate(ps)), "side NC")
    original_clock, side_clock = F(3**k, 2 ** (k + 2)), F(3**k, 2 ** (k + 1))
    need(side_clock == 2 * original_clock, "relative gain")
    m, p, cv = coeff("1" * (k - 1) + "01")
    need(2**m * xs[-1] - cv == 3**p * y, "full conductor")
    return dict(k=k, n=n, source=y, endpoint=xs[-1], clock=str(original_clock),
                clock_floor_bits=original_clock.numerator.bit_length()
                - original_clock.denominator.bit_length())


def first_cross(n, delta, cap):
    xs, os = orbit(n, cap)
    ys, ps = orbit(n + delta, cap)
    previous = F(-delta - 1)
    for t, (x, y, o, p) in enumerate(zip(xs, ys, os, ps)):
        a, b = F(3**o, 2**t), F(3**p, 2**t)
        diff = F(x, 1) / a - F(y + 1, 1) / b
        if diff > 0:
            need(previous <= 0, "not the first positive crossing")
            rho = a * diff
            need(0 < rho <= F(1, 2), "first-cross anchor range")
            need(p > o, "positive ternary denominator needed")
            need(xs[t - 1] % 2 == 1, "crossing needs an original odd step")
            need(x - rho == F(y + 1, 3 ** (p - o)), "coupled identity")
            h, q = 0, y + 1
            while q % 2 == 0:
                h += 1
                q //= 2
            z = rho
            for j in range(h + 1):
                difference = F(xs[t + j]) - z
                need(difference.numerator % 2 ** (h - j) == 0,
                     "lost full binary shadow precision")
                need(difference == F(3 ** (os[t + j] - o), 2**j) * (x - rho),
                     "rational/integer affine shadow identity")
                if j < h:
                    need(xs[t + j] % 2 == z.numerator % 2,
                         "rational shadow parity mismatch")
                    z = rational_step(z)
            return dict(n=n, delta=delta, time=t, original_count=o,
                        side_count=p, rho=str(rho), side_odd_run=h,
                        original_clock=str(a), original_nc=all(3**os[i] >= 2**i
                        for i in range(t + 1)), **clear_anchor(rho))
        previous = diff
    return None


def anchor_repair():
    n0, t, c, h = 16199998659579, 44, 7, 7
    xx, oo = orbit(n0, t)
    yy, pp = orbit(n0 + 4, t)
    # Fix a whole source, never resample its ternary digits during its orbit.
    j = (-(yy[-1] + c) * pow(3**pp[-1], -1, 2**h)) % 2**h
    n = n0 + 2**t * j
    xs, os = orbit(n, t + h)
    ys, ps = orbit(n + 4, t + h)
    rho = F(xs[t]) - F(ys[t] + c, 3 ** (ps[t] - os[t]))
    need(rho == F(7, 9), "c=7 anchor")
    z = rho
    original_word, side_word = "", ""
    negative = -c
    for k in range(h):
        need(xs[t + k] % 2 == z.numerator % 2, "positive rational shadow")
        need(ys[t + k] % 2 == negative % 2, "actual negative anchor shadow")
        original_word += str(xs[t + k] % 2)
        side_word += str(ys[t + k] % 2)
        z = rational_step(z)
        negative = (3 * negative + 1) // 2 if negative % 2 else negative // 2
    need(original_word == "1111000" and side_word == "1011011", "joint words")
    need(all(3**o >= 2**k for k, o in enumerate(os[:-1])), "no earlier coefficient dip")
    need(3**os[-1] < 2 ** (t + h), "forced original coefficient dip")
    need(xs[-1] < n, "actual source descent, not just a coefficient dip")
    # A larger binary lift keeps these whole words. The negative coefficient
    # of the lift in x_51-N and the base check prove descent on the cylinder.
    endpoint_slope = 3**os[-1]
    source_slope = 2 ** (t + h)
    need(endpoint_slope < source_slope, "all-lift descent slope")
    for lift in (1, 2, 7):
        n1 = n + source_slope * lift
        path, _ = orbit(n1, t + h)
        need(path[-1] == xs[-1] + endpoint_slope * lift < n1,
             "fixed source cylinder check")
    return dict(base=n0, j_mod_128=j, first_source=n, rho=str(rho),
                original_suffix=original_word, side_suffix=side_word,
                first_descent=t+h, endpoint=xs[-1],
                original_clock=str(F(3**os[-1], 2 ** (t + h))))


def height_and_controls():
    # HC(a)'s weak dyadic boundary fails: n=2 is not a positive canonical
    # residue at depth one, despite L_1(2)=2.
    x2, o2 = orbit(2, 1)
    need(F(x2[-1] * 2, 3**o2[-1]) == 2, "HC boundary witness")
    # A nonempty uniform HI instance can hold strictly before N0(L).
    exits = []
    for n in (1, 2):
        xs, os = orbit(n, 10)
        exits.append(next(t for t in range(11) if F(xs[t] * 2**t, 3**os[t]) > 2))
    need(max(exits) == 5, "N0(2)")
    selected = []
    for r in range(1, 4):
        xs, os = orbit(r, 2)
        if F(xs[-1] * 4, 3**os[-1]) <= 2:
            selected.append(r)
            need(xs[-1] == 1 and F(3**os[-1], 4) < 1,
                 "empty guarded head strictly improves every selected word")
    need(selected == [1], "HI_2(2) domain")
    # The high-clock shortcut is specific to the multiplier-three guard.
    for k in (4, 18):
        _, _, cw = coeff("1" * k + "00", a=5)
        _, _, cv = coeff("1" * (k - 1) + "01", a=5)
        need((2 * cv - cw) % 5**k != 0, "5x+1 must reject this word replacement")
    z = rational_step(F(1, 15), a=5)
    need(z == F(2, 3), "5x+1 leaves a ternary denominator")
    for _ in range(30):
        need(z.denominator == 3, "residual denominator remains")
        z = rational_step(z, a=5)
    xm, om = orbit(5, 3, c=-1)
    need(xm == [5, 7, 10, 5] and F(3**om[-1], 8) == F(9, 8), "minus-map cycle")
    return dict(HC_boundary=dict(L=2, N=1, omitted_source=2),
                HI_before_exit_depth=dict(L=2, N=2, N0=5, starts=selected),
                plus_five_word_guard_rejects=True,
                plus_five_anchor="1/15 -> 2/3; denominator 3 persists",
                minus_cycle=xm)
