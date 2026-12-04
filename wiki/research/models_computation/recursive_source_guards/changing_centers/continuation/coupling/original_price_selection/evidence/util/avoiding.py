"""Finite prefixes of the nonidentity-germ avoiding construction."""

from fractions import Fraction as F

from .common import need
from .native import initial, rel_step


def valuation(x):
    need("x", x)
    return (abs(x) & -abs(x)).bit_length() - 1


def modular_replay(word, stages):
    """Independently use native residue iteration, with an actual finite j lift."""
    H = len(word)
    mod = 2**H
    inv3 = pow(3, -1, mod)
    x = 0
    for bit in reversed(word):
        x = ((2 * x - 1) * inv3 if bit else 2 * x) % mod
    Y = (x + 10) % mod
    need("Y % 16 == 9", Y % 16 == 9)
    A0, DA = (121033243190, 125524238436)
    j = 0
    value = pow(3, A0, mod)
    jump = pow(3, DA, mod)
    for r in range(H - 4):
        if (value - Y) % 2 ** (r + 5):
            j += 2**r
            value = value * jump % mod
        jump = jump * jump % mod
    A = A0 + DA * j
    need(
        "value == Y and pow(3, A, mod) == Y and (A > stages)",
        value == Y and pow(3, A, mod) == Y and (A > stages),
    )
    xs = (Y - 10) % mod
    C = -10
    o = 0
    source = [(o, C)]
    for t, bit in enumerate(word):
        need("xs % 2 == bit", xs % 2 == bit)
        if bit:
            o += 1
            C = 3 * C + 2**t
        xs = ((3 * xs + 1) // 2 if bit else xs // 2) % 2 ** (H - t - 1)
        source.append((o, C))
    for d in range(-stages, H + 1):
        for c in (1, 5, 7, 10):
            if (d, c) == (0, 10):
                continue
            z = (pow(3, d, mod) * Y - c) % mod
            b = 0
            D = -c
            for t in range(H):
                odd = z % 2
                if odd:
                    b += 1
                    D = 3 * D + 2**t
                z = ((3 * z + 1) // 2 if odd else z // 2) % 2 ** (H - t - 1)
                o, C = source[t + 1]
                need("not (d + b == o and D == C)", not (d + b == o and D == C))
    binary_period = 2 ** (H - 4)
    lift = (25 - j) * pow(binary_period, -1, 27) % 27
    paid_j = j + binary_period * lift
    paid_A = A0 + DA * paid_j
    paid_N = 3 * (paid_A - 2) // 2
    need(
        "paid_j % 27 == 25 and pow(3, paid_A, mod) == Y",
        paid_j % 27 == 25 and pow(3, paid_A, mod) == Y,
    )
    precision = 30
    modulus3 = 3 ** (24 + precision)
    numerator = (pow(2, paid_N + 36, modulus3) + 17 * 2**30 - 5 * 3**23) % modulus3
    need("numerator % 3 ** 23 == 0", numerator % 3**23 == 0)
    n_residue = numerator // 3**23
    need("n_residue % 3 == 0", n_residue % 3 == 0)
    W = (8 * n_residue + 6) // 3
    r = 0
    while W % 3 == 0:
        r += 1
        W //= 3
    need("3 <= r < precision", 3 <= r < precision)
    return (
        j,
        A,
        dict(
            j=paid_j,
            A=paid_A,
            N=paid_N,
            normalization=r,
            source_clock=4,
            canonical_donor_clock=7 + r,
            original_price_bound="Q < 64R/81 < R",
            scope="Same blocked finite binary prefix, but paid through the identity-germ entrance of L10026",
        ),
    )


def construct(stages, choices):
    labels = [(d, c) for d in range(-stages, 0) for c in (5, 7, 10)]
    state = {k: initial(*k) for k in labels}
    word = []
    o = 0
    S = F(0)
    waits = []

    def append(bit):
        nonlocal o, S, state
        if not bit:
            S += F(2 ** len(word), 3**o)
        else:
            o += 1
        state = {k: rel_step(*value, bit) for k, value in state.items()}
        need("(0, 0) not in state.values()", (0, 0) not in state.values())
        word.append(bit)

    for _ in range(4):
        append(1)
    for m in range(stages):
        active = [state[k] for k in labels if k[0] >= -m - 1]
        need("all((e <= -1 for e, g in active))", all((e <= -1 for e, g in active)))
        L = max([valuation(g) + 1 for e, g in active if e == -1 and g != 0] + [0])
        while 2 ** (len(word) + L + m + 2) > 3 ** (o + L):
            L += 1
        bit = choices[m]
        for _ in range(L + bit):
            append(1)
        active = [state[k] for k in labels if k[0] >= -m - 1]
        need(
            "all((e <= -2 or (e, g) == (-1, 0) for e, g in active))",
            all((e <= -2 or (e, g) == (-1, 0) for e, g in active)),
        )
        need(
            "F(2 ** len(word), 3 ** o) <= F(1, 2 ** (m + 2))",
            F(2 ** len(word), 3**o) <= F(1, 2 ** (m + 2)),
        )
        append(0)
        need(
            "all((e <= -1 for e, g in state.values()))",
            all((e <= -1 for e, g in state.values())),
        )
        need("S < F(1, 2)", S < F(1, 2))
        waits.append(L + bit)
    checked = 0
    for d in range(-stages, len(word) + 1):
        for c in (1, 5, 7, 10):
            if (d, c) == (0, 10):
                continue
            e, g = initial(d, c)
            for bit in word:
                e, g = rel_step(e, g, bit)
                need("(e, g) != (0, 0)", (e, g) != (0, 0))
            checked += 1
    j, A, paid = modular_replay(word, stages)
    return dict(
        stages=stages,
        choices=choices,
        length=len(word),
        odd=o,
        E=stages,
        E_sum=str(S),
        waits=waits,
        word="".join(map(str, word)),
        least_finite_j_lift=j,
        A_of_finite_lift=A,
        early_paid_CRT_lift=paid,
        finite_germs_checked=checked,
        scope="Chosen 2-adic word; no infinite positive-original inference",
    )
