"""Exact finite-memory fold certificates used by L2451 and L2452.

No search output is consumed. The finite identities certify unbounded cyclic
composition by the proofs on the owning claims; rational samples alone do not.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product
from typing import Any

from tools import Checker

CHECK = Checker(quiet=True)
BITS = {'P': (1, 1, 0), 'Q': (1, 1, 0, 1, 0), 'O': (1,)}
State = tuple[int, int]
Bits = tuple[int, ...]


def require(ok: object, label: str) -> None:
    """Keep all checks active under optimized Python."""
    if not CHECK.check(label, bool(ok)):
        raise RuntimeError(label)


def bits(word: str) -> Bits:
    """Expand O/P/Q names into shortcut bits."""
    return tuple(e for ch in word for e in BITS[ch])


def numerator(word: Bits) -> int:
    """Compose the original shortcut numerator recurrence."""
    n = 0
    for i, e in enumerate(word):
        n = 3**e * n + e * 2**i
    return n


def affine(word: Bits, q: int = 3, sign: int = 1) -> tuple[F, F]:
    """Compose shortcut branches directly, without state transitions."""
    a, b = F(1), F(0)
    for e in word:
        a, b = q**e * a / 2, (q**e * b + sign * e) / 2
    return a, b


def compose(f: tuple[F, F], g: tuple[F, F]) -> tuple[F, F]:
    """Return f composed with g."""
    return f[0] * g[0], f[0] * g[1] + f[1]


def state_map(mu: int, state: State) -> tuple[F, F]:
    """Interpret the normalized integer state."""
    d, m = state
    c = F(m) if d >= 0 else F(m, 3 ** (-d))
    return F(mu) / F(3) ** d, c / F(3) ** d


def emit(mu: int, state: State, word: Bits) -> tuple[Bits, State]:
    """Apply the exact forced carry rule with normalized integer arithmetic."""
    d, m = state
    out = []
    for e in word:
        f = (e + m) & 1
        out.append(f)
        dn = d + e - f
        if d >= 0:
            raw = 3**e * m + 3**dn * f - mu * e if dn >= 0 else 3 * m + 1 - 3 * mu * e
        else:
            raw = 3**f * m + f - mu * 3 ** (-dn) * e
        require(raw % 2 == 0, 'carry numerator even')
        d, m = dn, raw // 2
    return tuple(out), (d, m)


def literal(x: F, word: Bits, q: int = 3, sign: int = 1) -> F:
    """Replay every prescribed parity and branch."""
    for e in word:
        require(x.denominator % 2 == 1 and x.numerator % 2 == e, 'literal parity')
        x = (q**e * x + sign * e) / 2
    return x


def row_check(mu: int, s: State, word: str, expected: str, t: State) -> None:
    """Verify the complete affine row and an ordinary integer realization."""
    source, target = bits(word), tuple(map(int, expected))
    require(emit(mu, s, source) == (target, t), 'specified state and output row')
    require(
        compose(state_map(mu, t), affine(source))
        == compose(affine(target), state_map(mu, s)),
        'both incident affine coefficients',
    )
    # The exact source cylinder and an independent 3-adic state guard give
    # an ordinary open realization. This is not asserted to close cyclically.
    length, k, n = len(source), sum(source), numerator(source)
    modulus = 2**length
    residue = -n * pow(3**k, -1, modulus) % modulus
    d, c = s
    require(d >= 0, 'ordinary row test has nonnegative state exponent')
    threes = 3**d
    wanted = -c * pow(mu, -1, threes) % threes
    x = residue + modulus * ((wanted - residue) * pow(modulus, -1, threes) % threes)
    x += modulus * threes * (abs(c) + 2)
    y = (mu * F(x) + c) / threes
    require(y.denominator == 1 and y > 0, 'ordinary inserted start')
    end = literal(F(x), source)
    target_end = literal(y, target)
    a, b = state_map(mu, t)
    require(end.denominator == target_end.denominator == 1, 'ordinary endpoints')
    require(target_end == a * end + b, 'literal incident endpoint equation')


def saving_certificate(
    mu: int, rows: list[tuple[State, str, str, State, int]], penalty: Any
) -> None:
    """Check every allowed line-graph edge, with the target boundary exit."""
    for s, word, out, t, _ in rows:
        row_check(mu, s, word, out, t)
    edges = 0
    for _, _, previous, t, pr in rows:
        for s, word, out, _, ps in rows:
            if s != t:
                continue
            edges += 1
            gain = sum({'P': 1, 'Q': 2, 'O': 0}[ch] for ch in word)
            gain -= out.count('10') + int(previous[-1] == '1' and out[0] == '0')
            require(
                gain - penalty(word) + pr - ps >= 0,
                'complete exit-potential inequality',
            )
    require(edges > 0, 'nonempty cyclic certificate')


def rational_cycle(mu: int, start: State, word: str, minimum: bool = False) -> None:
    """Check complete closure, numerator transfer and optional minimum descent."""
    source = bits(word)
    target, end = emit(mu, start, source)
    require(end == start, 'one source turn closes its state')
    k, a = sum(source), len(source)
    require(sum(target) == k, 'whole odd count preserved')
    delta = 2**a - 3**k
    x, y = F(numerator(source), delta), F(numerator(target), delta)
    alpha, beta = state_map(mu, start)
    require(y == alpha * x + beta, 'full numerator relation')
    require(
        literal(x, source) == x and literal(y, target) == y, 'literal rational cycles'
    )
    if not minimum or delta < 0:
        return
    sx, sy, states = [], [], []
    state = start
    for e, f in zip(source, target, strict=True):
        sx.append(x)
        sy.append(y)
        states.append(state)
        _, state = emit(mu, state, (e,))
        x, y = (3**e * x + e) / 2, (3**f * y + f) / 2
    m = min(sx)
    for value, st in zip(sx, states, strict=True):
        if value == m:
            require(st == (4, -28), 'every actual source minimum has the stated fold')
    require(
        min(sy) <= (73 * m - 28) / 81 < m, 'strict ordinary-scope minimum inequality'
    )
    exits = lambda w: sum(w[i] == 1 and w[(i + 1) % len(w)] == 0 for i in range(len(w)))
    require(exits(target) <= exits(source), 'complete cyclic exit comparison')


def verify_j1() -> None:
    """Check both L2451 dictionaries and their cyclic state laws."""
    a, b, e, g = (2, -50), (2, -65), (3, -74), (3, -68)
    rows = [
        (a, 'P', '110', b, 0),
        (a, 'Q', '11001', a, 0),
        (a, 'OPQ', '111000011', g, 0),
        (b, 'P', '001', e, 0),
        (b, 'Q', '00111', a, 0),
        (e, 'P', '101', e, 0),
        (e, 'Q', '10111', a, 0),
        (g, 'P', '110', e, 0),
        (g, 'Q', '11011', a, 0),
        (g, 'OPQ', '111010011', g, 0),
    ]
    saving_certificate(23, rows, lambda w: w.count('O'))

    def state_after(last: str, previous: str) -> State:
        if last == 'Q':
            return a
        if last == 'OPQ':
            return g
        return b if previous == 'Q' else e

    for previous, last, following in product(('P', 'Q', 'OPQ'), repeat=3):
        if (last == 'OPQ' and previous == 'P') or (following == 'OPQ' and last == 'P'):
            continue
        s = state_after(last, previous)
        require(
            emit(23, s, bits(following))[1] == state_after(following, last),
            'cyclic lookback law',
        )
    for tail in ('', 'P', 'Q', 'PQ', 'PPQQ', 'P' * 20, 'Q' * 20, 'OPQ' * 10):
        word = 'QOPQ' + tail
        macros = ['Q', 'OPQ'] + (['OPQ'] * 10 if tail == 'OPQ' * 10 else list(tail))
        rational_cycle(23, state_after(macros[-1], macros[-2]), word)
    aa, bb, cc, dd, ee = (3, 73), (3, 85), (3, 100), (4, 46), (4, 58)
    raw = [
        (aa, ('010', '01010', '01010111100111', '01010111101'), ee, (-1, -1, -2, 0)),
        (bb, ('011', '01100', '01100111100111', '01100111101'), bb, (-1, -1, -2, 0)),
        (cc, ('110', '11000', '11000111100111', '11000111101'), bb, (-2, -1, -2, 0)),
        (dd, ('110', '11010', '11010111100111', '11010111101'), ee, (-1, -1, -2, 0)),
        (ee, ('111', '11100', '11100111100111', '11100111101'), bb, (0, 0, -1, 0)),
    ]
    words = ('P', 'Q', 'QOPQ', 'QOQ')
    rows = [
        (s, w, out, t, p)
        for s, outputs, pt, potentials in raw
        for w, out, t, p in zip(
            words, outputs, (pt, dd, cc, aa), potentials, strict=True
        )
    ]
    saving_certificate(71, rows, lambda w: 3 if w == 'QOPQ' else 0)
    states = (aa, bb, cc, dd, ee)
    for word in product(words, repeat=3):
        require(
            len({emit(71, s, bits(''.join(word)))[1] for s in states}) == 1,
            'three-block synchronization',
        )
    for word in ('QOPQ', 'QOPQQOQ', 'QOPQQOQPPQ', 'QQOPQQOQ' * 7):
        fixed = [s for s in states if emit(71, s, bits(word))[1] == s]
        require(bool(fixed), 'cyclic state exists')
        rational_cycle(71, fixed[0], word)


def verify_minimum() -> None:
    """Check the unbounded L2452 family by its fixed interior loop."""
    a, b, c, h, i = (3, -13), (4, -40), (4, -28), (4, -56), (4, -58)
    raw = [(a, '010', b, '01010'), (b, '110', b, '11010'), (c, '111', a, '11100')]
    rows = []
    for s, pp, pt, qq in raw:
        potential = 0 if s == c else -1
        rows.extend([(s, 'P', pp, pt, potential), (s, 'Q', qq, c, potential)])
        z = '0' if s == c else '1'
        rows.extend(
            [
                (s, 'POPQ', pp + z + '11010110', c, -1),
                (s, 'POPPQ', pp + z + '11010111010', c, -1),
            ]
        )
    saving_certificate(73, rows, lambda w: 0)
    for s, word, out, t in (
        (a, 'O', '0', h),
        (b, 'O', '1', h),
        (h, 'P', '110', i),
        (i, 'P', '101', b),
        (i, 'Q', '10110', c),
        (b, 'P', '110', b),
    ):
        row_check(73, s, word, out, t)
    for j in (1, 2, 3, 17, 100):
        word = 'PO' + 'P' * j + 'Q'
        for s, pp, _, _ in raw:
            z = '0' if s == c else '1'
            expected = (
                pp
                + z
                + ('11010110' if j == 1 else '110101' + '110' * (j - 2) + '11010')
            )
            require(
                emit(73, s, bits(word)) == (tuple(map(int, expected)), c),
                'complete family formula spot check',
            )
    for previous, last, following in product(('P', 'Q', 'POPQ', 'POPPQ'), repeat=3):
        s = c if last != 'P' else b if previous == 'P' else a
        t = c if following != 'P' else b if last == 'P' else a
        require(
            emit(73, s, bits(following))[1] == t, 'two-block cyclic synchronization'
        )
    for j in (1, 2, 4, 20):
        word = 'PO' + 'P' * j + 'QP' + 'QP' * max(20, 4 * j)
        rational_cycle(73, a, word, minimum=True)
    word = 'POPQP' + 'QP' * 20
    source = bits(word)
    target, _ = emit(73, a, source)
    count = lambda w: sum(w[t] == 1 and w[(t + 1) % len(w)] == 0 for t in range(len(w)))
    require((sum(source), len(source)) == (110, 175), 'zero-saving control totals')
    require(
        2 ** len(source) > 3 ** sum(source) and count(source) == count(target),
        'positive-conductor zero-saving control',
    )
    require(
        state_map(73, b)[0] * (-5) + state_map(73, b)[1] == -5,
        'negative P cycle retained',
    )


def controls() -> None:
    """Retain actual comparison cycles and detect multiplier dependence."""
    for q, sign, start, exponents in (
        (3, -1, 5, (1, 2)),
        (3, -1, 17, (1, 1, 1, 2, 1, 1, 4)),
        (5, 1, 13, (1, 1, 5)),
        (5, 1, 17, (1, 3, 3)),
    ):
        word = tuple(e for exponent in exponents for e in (1,) + (0,) * (exponent - 1))
        require(literal(F(start), word, q, sign) == start, 'comparison cycle survives')
    s, t = (2, -50), (2, -65)
    require(
        compose(state_map(23, t), affine(bits('P'), 5))
        != compose(affine((1, 1, 0), 5), state_map(23, s)),
        'multiplier-specific identity',
    )


def verify(which: str) -> int:
    """Run only the owning claim's certificate, followed by shared controls."""
    if which == 'j1':
        verify_j1()
    elif which == 'minimum':
        verify_minimum()
    else:
        raise ValueError(which)
    controls()
    return CHECK.finish()
