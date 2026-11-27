"""Exact window-scope checks and guarded counterexamples to stronger readings."""

from fractions import Fraction as F
import json


def check(ok, message):
    if not ok:
        raise AssertionError(message)


def path(n, h, a=3, b=1):
    x, A, E = n, F(1), F(0)
    xs, word = [x], ''
    shift = F(b, a - 2)
    for t in range(h):
        bit = x % 2
        word += str(bit)
        if bit:
            x = (a * x + b) // 2
            A *= F(a, 2)
        else:
            E += 1 / A
            x //= 2
            A /= 2
        xs.append(x)
        check((x + shift) / A == n + shift + shift * E, 'general shifted identity')
    return xs, word, A, E


def carry(w, a=3, b=1):
    c, o, d = 0, 0, 1
    for bit in w:
        if bit == '1':
            c = a * c + b * d
            o += 1
        d *= 2
    return o, c, d


def main():
    for a, b in ((3, 1), (3, -1), (5, 1)):
        for n in range(1, 256):
            path(n, 80, a, b)
    for n in range(11, 10000, 4):
        for d in (1, 2, 3):
            xs, *_ = path(n + d, 2)
            check(min(xs[1:]) < n, 'three-neighbor exclusion')

    xs, w, A, E = path(1567, 7)
    ys, vv, *_ = path(703, 200)
    M = ys.index(xs[-1])
    v = vv[:M]
    P, C, den = carry(v)
    gamma = F(3**P, den) / A
    check((xs[-1], M, P) == (8930, 74, 49), 'deep example')
    check(E == F(32, 243) < 3, 'small finite E window')
    check(min(xs) == 1567 and gamma > 1, 'survival and gain')
    check(den * xs[-1] - C == 3**P * 703, 'full 49-digit head guard')
    small_window = {
        'n': 1567,
        't': 7,
        'endpoint': xs[-1],
        'E_t': str(E),
        'L_t': str(F(xs[-1]) / A),
        'donor': 703,
        'M': M,
        'P': P,
        'word': v,
        'gain': str(gamma),
    }

    xs, w, A, E = path(27, 59)
    check(xs[-1] == 23 and 3 * 15 + 1 == 2 * 23, '27 endpoint and two donors')
    first27 = {
        'endpoint': 23,
        'empty_unit_donor': 23,
        'one_step_donor': 15,
        'empty_gain': str(1 / A),
        'one_step_gain': str(F(3, 2) / A),
    }
    # Unit heads at a multiple of three are absent: every predecessor is
    # another multiple of three and an odd predecessor is impossible.
    for j in range(100):
        z = 3 * 2**j
        check((2 * z - 1) % 3 != 0 and (2 * z) % 3 == 0, 'no unit ancestry at 3')
    # The two stopping-time conventions are distinct predicates.
    xx, ww, aa, ee = path(71, 50)
    xx1, ww1, aa1, ee1 = path(71, 51)
    check(aa >= 1 and aa1 < 1 and ee <= 3 < ee1, 'calibration timing witness')

    # A legal, nonrepeating unit inverse ray defeats a claim that the two
    # decreasing budgets force every continuation to gain. It is not a
    # counterexample to existential source supply on a divergent backbone.
    z, gamma, word, steps = 31, F(1), '', []
    B, H = F(z), F(z + 1)
    for j in range(128):
        e = next(
            e
            for e in range(3, 7)
            if (2**e * z - 1) % 3 == 0 and ((2**e * z - 1) // 3) % 3
        )
        y = (2**e * z - 1) // 3
        gg = gamma * F(3, 2**e)
        b2, h2 = gg * y, gg * (y + 1)
        check(y > 2 * z and gg <= gamma * F(3, 8), 'expanding unit inverse ray')
        check(b2 == B - gamma / 2**e, 'B debit')
        check(h2 == H - gamma * (1 - F(1, 2 ** (e - 1))), 'H debit')
        word = '1' + '0' * (e - 1) + word
        z, gamma, B, H = y, gg, b2, h2
        if j < 6:
            steps.append({'source': z, 'gamma': str(gamma), 'macro_length': e})
    P, C, den = carry(word)
    check(den * 31 - C == 3**P * z and P == 128, 'full ray conductor')
    check(
        B > F(154, 5) and gamma <= F(3, 8) ** 128 and H < 32,
        'bounded positive budgets with vanishing clock',
    )
    _, _, _, e5 = path(7, 400, 5, 1)
    out = {
        'identities': '3 maps, starts 1..255, 80 steps; exact',
        'neighbors': 'n=3 mod 4, 11<=n<10000; exact',
        'small_window_gain': small_window,
        '27_donors': first27,
        'unit_clause': 'At 3 all predecessors are multiples of 3; unit envelope is empty.',
        'calibration_timing': {
            'n': 71,
            'sigma': 51,
            'E_before': str(ee),
            'E_through': str(ee1),
        },
        'inverse_ray': {
            'initial': 31,
            'blocks': 128,
            'initial_blocks': steps,
            'last_source_bits': z.bit_length(),
            'whole_length': len(word),
            'odd_count': P,
            'B_gt': '154/5',
            'gamma_le': '(3/8)^128',
        },
        'five_E400': str(e5),
        'scope': 'No finite completion, divergence, or all-time five-map bound is inferred.',
    }
    print(json.dumps({k: v for k, v in out.items() if k != 'five_E400'}, indent=2))


if __name__ == '__main__':
    main()
