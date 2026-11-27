"""Complete ordinary-word fixtures, with original cumulative clocks."""

from fractions import Fraction as F
from .arithmetic import toll
from .checking import require

# name, reset depths, complete shallow words, multiplier, initial bank
PRIMARY_SPECS = (
    ("unit", (6, 7, 8, 9), ("E",) * 3, 3, None),
    ("shallow", (18, 33, 48, 63),
     tuple("EOO" * z + "E" for z in (7, 14, 21)), 3, None),
    ("core_one", (24, 25, 26, 27),
     ("EEOEEOOEEOEEOEEEEEE",) * 3, 3, None),
    ("seed_seven", (3, 1, 1, 1), ("E", "EE", "EEE"), 3, 1),
    ("minus_cycle", (2, 2, 2, 2), ("E",) * 3, 3, -1),
    ("five_cycle", (2, 2, 2, 2), ("EEE",) * 3, 5, 1),
)
EXTENDED_SPEC = ("unit_six", tuple(range(6, 13)), ("E",) * 6, 3, None)

def build(name, depths, words, multiplier=3, bank=None):
    ns, ss, bs = [0], [0], [0]
    aa, kk, dd = [], [], []
    for i, word in enumerate(words):
        a, o = toll(word, multiplier)
        k, d = len(word) + depths[i + 1], depths[i] + o
        aa.append(a)
        kk.append(k)
        dd.append(d)
        bs.append(multiplier**d * bs[-1] + 2**ns[-1] * a)
        ns.append(ns[-1] + k)
        ss.append(ss[-1] + d)
    if bank is None:
        modulus = 2 ** (ns[-1] + 1)
        bank = ((2**ns[-1] - bs[-1]) * pow(multiplier**ss[-1], -1, modulus)) % modulus
        if bank == 0:
            bank += modulus
        while bank % multiplier == 0:
            bank += modulus
    banks = []
    for n, s, b in zip(ns, ss, bs):
        numerator = multiplier**s * bank + b
        require(numerator % 2 ** n == 0, 'fixtures.build: numerator % 2 ** n == 0')
        m = numerator // (2**n)
        require(m % 2, 'fixtures.build: m % 2')
        banks.append(m)
    # Follow the full ordinary itinerary, not merely the affine rows.
    y0 = 2**depths[0] * bank
    require((y0 - 1) % (multiplier - 2) == 0, 'fixtures.build: (y0 - 1) % (multiplier - 2) == 0')
    x = (y0 - 1) // (multiplier - 2)
    prefix = ""
    poles = [F(b, multiplier**s) for b, s in zip(bs, ss)]
    for i, word in enumerate(words):
        segment = "O" * depths[i] + word
        for ch in segment:
            require((x % 2 == 1) == (ch == 'O'), "fixtures.build: (x % 2 == 1) == (ch == 'O')")
            x = (multiplier * x + 1) // 2 if ch == "O" else x // 2
        require((multiplier - 2) * x + 1 == 2 ** depths[i + 1] * banks[i + 1], 'fixtures.build: (multiplier - 2) * x + 1 == 2 ** depths[i + 1] * banks[i + 1]')
        prefix += segment
        # For multiplier three, check the compatible negative first hit in Z[1/3].
        if multiplier == 3:
            y = -2**depths[0] * poles[i + 1]
            for j, ch in enumerate(prefix):
                require(y < 0, 'fixtures.build: y < 0')
                parity = y.numerator % 2
                require((parity == 0) == (ch == 'O'), "fixtures.build: (parity == 0) == (ch == 'O')")
                y = 3 * y / 2 if ch == "O" else (y + 1) / 2
                if j + 1 < len(prefix):
                    require(y < 0, 'fixtures.build: y < 0')
            require(y == 0, 'fixtures.build: y == 0')
    return dict(name=name, multiplier=multiplier, M=bank, banks=banks,
                N=ns, S=ss, B=bs, Q=poles, A=aa, K=kk, D=dd)


def base_fixtures():
    return [build(name, depths, words, multiplier, bank)
            for name, depths, words, multiplier, bank in PRIMARY_SPECS]


def lower_fixtures(base):
    return base[:4] + [build(*EXTENDED_SPEC)]
