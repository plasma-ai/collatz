"""Complete context dictionaries for L2453 and L2454, without search inputs."""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product
from pathlib import Path
from runpy import run_path

BASE = run_path(str(Path(__file__).with_name('finite_folds.py')))
CHECK = BASE['CHECK']
require = BASE['require']
bits = BASE['bits']
emit = BASE['emit']
row_check = BASE['row_check']
certificate = BASE['saving_certificate']
affine = BASE['affine']
compose = BASE['compose']
state_map = BASE['state_map']
numerator = BASE['numerator']
literal = BASE['literal']
State = tuple[int, int]


def cycle(mu: int, state: State, word: str) -> tuple[F, F, int]:
    """Independently replay both complete rational cycles and their minima."""
    source = bits(word)
    target, end = emit(mu, state, source)
    require(end == state and sum(target) == sum(source), 'one-turn closure and totals')
    delta = 2 ** len(source) - 3 ** sum(source)
    require(delta > 0, 'positive control conductor')
    x, y = F(numerator(source), delta), F(numerator(target), delta)
    a, b = state_map(mu, state)
    require(y == a * x + b, 'complete conductor identity')
    require(
        literal(x, source) == x and literal(y, target) == y, 'literal rational closure'
    )
    xs, ys = [], []
    for e, f in zip(source, target, strict=True):
        xs.append(x)
        ys.append(y)
        x, y = (3**e * x + e) / 2, (3**f * y + f) / 2
    exits = lambda w: sum(w[i] == 1 and w[(i + 1) % len(w)] == 0 for i in range(len(w)))
    return min(xs), min(ys), exits(source) - exits(target)


def pooq() -> None:
    """Check every row, boundary, reset and the strict minimum formula."""
    a, b, c = (2, 32), (3, 14), (3, 20)
    rows = []
    for s, pp, qq, ww in (
        (a, '100', '10010', '1001111101'),
        (b, '101', '10110', '1011111101'),
        (c, '110', '11010', '1101111101'),
    ):
        rows.extend(((s, 'P', pp, c, 0), (s, 'Q', qq, b, 0), (s, 'POOQ', ww, a, 0)))
    certificate(31, rows, lambda w: int(w == 'POOQ'))
    require(
        state_map(31, c)[0] * (-5) + state_map(31, c)[1] == -5,
        'negative P cycle is preserved by the double-O fold',
    )
    require(
        compose(state_map(31, c), affine(bits('P'), 5))
        != compose(affine((1, 0, 0), 5), state_map(31, a)),
        'mu31 normal row depends on multiplier three',
    )
    for _s, w, out, t, _ in rows:
        require(t == {'P': c, 'Q': b, 'POOQ': a}[w], 'every macro resets')
        require(out[0] == '1', 'no target boundary exit')
        gain = sum({'P': 1, 'Q': 2, 'O': 0}[x] for x in w) - out.count('10')
        require(gain == int(w == 'POOQ'), 'exact saving per window')
    require(
        compose(affine((1, 0)), state_map(31, b)) == (F(31, 36), F(23, 36)),
        'minimum target prefix formula',
    )
    for j in range(1, 7):
        word = 'POOQ' + 'Q' * (j + 6) + 'P' * j
        m, n, saving = cycle(31, c, word)
        require(n <= (31 * m + 23) / 36 < m and saving == 1, 'minimum and exact saving')
    # The other held dictionaries admit these exact additional minimum phases.
    require(
        compose(affine(tuple(map(int, '11000'))), state_map(23, (2, -50)))
        == (F(23, 32), F(-45, 32)),
        'mu23 following-P minimum phase',
    )
    require(
        compose(affine(tuple(map(int, '1110000'))), state_map(23, (2, -50)))
        == (F(69, 128), F(-131, 128)),
        'mu23 following-OPQ minimum phase',
    )
    require(state_map(71, (4, 46)) == (F(71, 81), F(46, 81)), 'mu71 internal-Q minimum')
    require(
        (4 * F(37, 24) / 9, (4 * F(65, 24) - 5) / 9) == (F(37, 54), F(35, 54)),
        'mu37 preceding target minimum phase',
    )


A, B, C, D = (4, 299), (5, 137), (5, 458), (5, 485)
E, F_STATE, G, Z = (6, -28), (6, 218), (6, 242), (6, -511)
STATES = (A, B, C, D, E, F_STATE, G, Z)
GOOD = (A, B, F_STATE, Z)
NORMAL = (
    (A, '000', E, '00011', B, 0, 0),
    (B, '010', E, '01011', B, -1, 0),
    (C, '100', G, '10010', F_STATE, 0, 0),
    (D, '011', D, '01100', F_STATE, 0, 0),
    (E, '101', G, '10110', F_STATE, -1, -1),
    (F_STATE, '111', C, '11111', A, 0, 0),
    (G, '111', D, '11100', F_STATE, 0, 0),
    (Z, '011', E, '01111', B, -1, 0),
)
Q_OUTPUT = {s: qq for s, _, _, qq, _, _, _ in NORMAL}


def long_output(s: State, j: int) -> str:
    """The elementary loop supplies every j>=3, without a cutoff."""
    if s not in GOOD or j < 3:
        raise ValueError((s, j))
    out = Q_OUTPUT[s] + '0' + ('011' if s == F_STATE else '111') + '110101'
    if j == 3:
        return out + '11000'
    if j == 4:
        return out + '11001010'
    return out + '110010' + '110' * (j - 5) + '11010'


def qrun() -> None:
    """Verify the infinite rows, complete context grammar, rank and controls."""
    rows = []
    for s, pp, pt, qq, qt, vp, vq in NORMAL:
        rows.extend(((s, 'P', pp, pt, vp), (s, 'Q', qq, qt, vq)))
    for s in GOOD:
        for j in (3, 4, 5):
            potential = -int(s in (B, Z)) - int(j >= 4)
            rows.append((s, 'QO' + 'P' * j + 'Q', long_output(s, j), Z, potential))
    certificate(583, rows, lambda w: 2 if 'O' in w else 0)
    require(
        compose(state_map(583, D), affine(bits('P'), 5))
        != compose(affine((0, 1, 1), 5), state_map(583, D)),
        'mu583 normal row depends on multiplier three',
    )
    interior = ((6, -86), (5, 157), (5, 116), (5, -82), (5, -244), (5, -487), (6, -730))
    u, v, h1, h2, h3, h4, h5 = interior
    for s in GOOD:
        row_check(583, s, 'QO', Q_OUTPUT[s] + '0', v if s == F_STATE else u)
    for s, out, t in (
        (u, '111', h1),
        (v, '011', h1),
        (h1, '110', h2),
        (h2, '101', h3),
        (h3, '110', h4),
        (h4, '010', h5),
        (h5, '110', h5),
    ):
        row_check(583, s, 'P', out, t)
    for s, out in ((h3, '11000'), (h4, '01010'), (h5, '11010')):
        row_check(583, s, 'Q', out, Z)
    for s in GOOD:
        for j in (6, 17, 100):
            row_check(583, s, 'QO' + 'P' * j + 'Q', long_output(s, j), Z)
    require(
        long_output(A, 6).count('10') == long_output(A, 5).count('10') + 1,
        'the fixed interior loop adds one target exit',
    )
    law = {}
    for context in product('PQR', repeat=3):
        if 'PR' in ''.join(context):
            continue
        current = set(GOOD if context[0] == 'R' else STATES)
        for letter in context:
            word = {'P': 'P', 'Q': 'Q', 'R': 'QOPPPQ'}[letter]
            require(letter != 'R' or current <= set(GOOD), 'complete guard')
            current = {emit(583, s, bits(word))[1] for s in current}
        require(len(current) == 1, 'three-context synchronization')
        law[''.join(context)] = current.pop()
    require(len(law) == 21, 'every permitted length-three context')
    for context in product('PQR', repeat=4):
        word = ''.join(context)
        if 'PR' in word:
            continue
        s = law[word[:3]]
        tail = {'P': 'P', 'Q': 'Q', 'R': 'QOPPPQ'}[word[-1]]
        require(emit(583, s, bits(tail))[1] == law[word[1:]], 'cyclic lookback law')
    for j in (3, 4, 5, 12, 100):
        word = 'QO' + 'P' * j + 'Q' + 'Q' * (2 * j + 4)
        _, _, saving = cycle(583, B, word)
        require(saving >= 2, 'positive complete control saves two exits')
    word = 'QOPPPQ' + 'QOPPPPPQ' + 'Q' * 15
    require(cycle(583, B, word)[2] >= 4, 'adjacent unequal-length windows')
    m, n, saving = cycle(583, B, 'QO' + 'P' * 6 + 'Q' * 6)
    require(
        (m, n)
        == (
            F(18273443567764205, 267443361963083),
            F(19285914527218117, 267443361963083),
        )
        and n > m
        and saving >= 2,
        'positive rational control forbids assuming minimum descent',
    )
    require(
        state_map(583, D)[0] * (-5) + state_map(583, D)[1] == -10,
        'negative P cycle is merely rotated',
    )
    # The two failed extensions have exact P escapes, not bounded-search verdicts.
    _, bad = emit(583, F_STATE, bits('O'))
    require(bad == (6, 400), 'one preceding Q gives the bad O entry')
    _, bad = emit(583, bad, bits('P' * 6))
    require(bad == (11, 180062), 'bad entry reaches positive one at source minus five')
    require(
        state_map(583, bad)[0] * (-5) + state_map(583, bad)[1] == 1,
        'positive P basin obstruction',
    )
    later = emit(583, bad, bits('PP'))[1]
    require(later == (12, 534356), 'two P blocks increase its d by one')
    _, bad2 = emit(583, B, bits('QOPPQ'))
    require(bad2 == (5, -268), 'j2 endpoint retained')
    _, bad2 = emit(583, bad2, bits('P' * 5))
    require(bad2 == (7, 728), 'j2 entry reaches minus-one basin')
    require(
        state_map(583, bad2)[0] * (-5) + state_map(583, bad2)[1] == -1,
        'negative fixed-one basin obstruction',
    )


def verify(which: str) -> int:
    """Run one complete claim certificate and the ordinary comparison cycles."""
    if which == 'pooq':
        pooq()
    elif which == 'qrun':
        qrun()
    else:
        raise ValueError(which)
    BASE['controls']()
    return CHECK.finish()
