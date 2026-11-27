"""Finite instances of the all-parameter proof L3830."""

from arithmetic import check, valuation


def instance(D, s):
    check(D >= 6 and D % 3 == 0 and s >= 0, 'parameter domain')
    g = 2 * 3 ** (D + s - 1)
    d = (2 * g + D) // 3
    check(3 * d - 2 * g == D, 'positive late-pd clearance')
    # Last zero fixes the exact depth of the third run.
    word = [1] * D + [0] + [1] * D + [0] * g + [1] * d + [0]
    clock = len(word) - 1
    odd_count = 2 * D + d
    carry = odds = 0
    for t, bit in enumerate(word):
        if bit:
            carry = 3 * carry + (1 << t)
            odds += 1
    modulus = 1 << len(word)
    seed = (-carry * pow(3**odds, -1, modulus)) % modulus
    check(0 < seed < modulus, 'one fixed positive least realizer')
    anchors = [0, D + 1, 2 * D + 1 + g]
    wanted = set(anchors + [D, 2 * D + 1, clock])
    states = {}
    x = seed
    max_between = [None, None, None]
    segment = 0
    for t, bit in enumerate(word):
        if t in wanted:
            states[t] = x
        if t == anchors[min(segment + 1, 2)] and segment < 2:
            segment += 1
        depth = valuation(x + 1, 2)
        score = 3 * depth - 2 * t
        if t > anchors[segment]:
            max_between[segment] = (
                score
                if max_between[segment] is None
                else max(max_between[segment], score)
            )
        check(x & 1 == bit, 'all prescribed letters realized')
        x = (3 * x + 1) // 2 if bit else x // 2
    y_exit = states[clock] + 1
    check(y_exit < 4 * 3**odd_count, 'future seed-height envelope')
    check(2 * g > 143 * D + 90, 'uniform rational future-score fence')
    # For every future u>=0, y_(clock+u)<4*3^O*(3/2)^u.
    # Since alpha<8/5 and 3alpha-5<0, its score is strictly
    # below (98D-2g)/15+4 < -3D-2, the third anchor score.
    scores = [3 * valuation(states[t] + 1, 2) - 2 * t for t in anchors]
    check(scores == [3 * D, D - 2, -3 * D - 2], 'three anchor scores')
    check(
        all(m is None or m < sc for m, sc in zip(max_between, scores)),
        'all intervening positions below own anchor',
    )
    B0 = states[D] + 1
    B1 = states[2 * D + 1] + 1
    m1 = (states[anchors[1]] + 1) >> D
    m2 = (states[anchors[2]] + 1) >> d
    toll = (1 << g) - 1
    check((m1 << (D + 1)) == B0 + 1, 'first complete row')
    check((m2 << (g + d)) == B1 + toll, 'second complete row')
    check(B1 == 3**D * m1 and valuation(toll, 3) == D + s, 'exact toll 3-content')
    psi0 = D + d
    psi1 = d + valuation(toll, 3)
    check(psi1 - psi0 == s, 'normalized phase reversal')
    return dict(
        D=D,
        s=s,
        g=g,
        next_depth=d,
        full_word_length=len(word),
        seed_hex=hex(seed),
        source_bits=B0.bit_length(),
        anchor_scores=scores,
        first_clearance=3 * D - 2,
        second_clearance=D,
        min_pd_depth_before_third=(D + 4) // 5,
        formal_phase_drop=D,
        normalized_phase_drop=-s,
        toll_v3=valuation(toll, 3),
        normalized_phases=[psi0, psi1],
    )
