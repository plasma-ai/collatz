"""Complete synchronizing-memory-three classification in the stated odd slope class.

Run from the repository root with uv run --no-sync python -O and this path.
Default and quick are identical. Allow about twenty seconds and 256 MiB.
Also replay the fixed-H recovery witness, the constant-block seed controls,
and the exact M2 escape. No multiplier, carry or height search box is used.
"""

# evidence: entry

from __future__ import annotations

from fractions import Fraction as F
from itertools import product

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)
BITS = {'P': (1, 1, 0), 'Q': (1, 1, 0, 1, 0), 'O': (1,)}
State = tuple[int, int]
Word = tuple[int, ...]


def require(ok: object, label: str) -> None:
    """Fail under both ordinary and optimized Python."""
    if not CHECK.check(label, bool(ok)):
        raise RuntimeError(label)


def bits(names: str) -> Word:
    """Expand the specified physical blocks."""
    return tuple(e for name in names for e in BITS[name])


def numerator(word: Word) -> int:
    """Compute the chronological numerator."""
    n = 0
    for i, e in enumerate(word):
        n = 3**e * n + e * 2**i
    return n


def step(mu: int, state: State, word: Word) -> State:
    """Propagate the exact normalized state, without coordinate bounds."""
    d, m = state
    for e in word:
        f = (e + m) & 1
        dn = d + e - f
        if d >= 0:
            raw = 3**e * m + 3**dn * f - mu * e if dn >= 0 else 3 * m + 1 - 3 * mu * e
        else:
            raw = 3**f * m + f - mu * 3 ** (-dn) * e
        if raw % 2:
            raise ArithmeticError('nonintegral normalized carry')
        d, m = dn, raw // 2
    return d, m


def normalize(slope: F, n_p: int) -> tuple[int, State] | None:
    """Keep exactly the positive odd prime-to-three slope class."""
    if slope <= 0 or slope.numerator % 2 == 0:
        return None
    mu, den, d = slope.numerator, slope.denominator, 0
    while den % 3 == 0:
        den //= 3
        d += 1
    if den != 1:
        return None
    while mu % 3 == 0:
        mu //= 3
        d -= 1
    m = 5 * mu - 3**d * n_p if d >= 0 else 5 * mu * 3 ** (-d) - n_p
    return mu, (d, m)


def seeds(memory: int) -> set[tuple[int, State]]:
    """Enumerate every choice in the proved fixed-point slope equation."""
    n_qs = {numerator(w) for w in product((0, 1), repeat=5) if sum(w) == 3}
    result = set()
    for word in product((0, 1), repeat=5 * memory):
        h, n = sum(word), numerator(word)
        for n_p in (5, 7, 10):
            for n_q in n_qs:
                slope = F(2 ** (5 * memory) * n_q - 5 * n + 5 * n_p * 3**h, 48 * 3**h)
                candidate = normalize(slope, n_p)
                if candidate is not None:
                    result.add(candidate)
    return result


def fold(
    mu: int, seed: State, words: tuple[Word, ...], memory: int
) -> frozenset[State] | None:
    """Test the complete recurrent core forced by a synchronizing memory bound."""
    seen, frontier = {seed}, {seed}
    for _ in range(memory):
        frontier = {step(mu, s, w) for s in frontier for w in words}
        seen.update(frontier)
    if any(step(mu, s, w) not in seen for s in seen for w in words):
        return None
    for block_word in product(words, repeat=memory):
        word = tuple(e for block in block_word for e in block)
        if len({step(mu, s, word) for s in seen}) != 1:
            return None
    return frozenset(seen)


def small_orbit(start: int, forcing: int) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Compute a complete small accelerated control, failing if unresolved."""
    path, indices = [], {}
    x = start
    while x not in indices:
        require(len(path) < 100, 'finite small-control termination')
        indices[x] = len(path)
        path.append(x)
        x = 3 * x + forcing
        while x % 2 == 0:
            x //= 2
    return tuple(path), tuple(path[indices[x] :])


def controls() -> None:
    """Verify the recovered H word and the exact proposed-repair failures."""
    for m in (1, 3, 5):
        _, cycle = small_orbit(m, -1)
        require(set(cycle) in ({1}, {5, 7}), 'negative fixed-P minimum census')
    cycles = set()
    for m in range(1, 29, 2):
        path, cycle = small_orbit(m, 5)
        cycles.add(frozenset(cycle))
        print('3x+5 odd start', m, 'path', path, 'cycle', cycle)
    require(
        cycles == {frozenset(c) for c in ((1,), (5,), (19, 31, 49), (23, 37, 29))},
        'complete Q denominator-five census',
    )
    require(32 * 29**3 > 92**3, 'certified Q minimum threshold')
    for r in range(1, 25):
        d, m = step(1, (1, 2), bits('P' * r))
        c = F(m) if d >= 0 else F(m, 3 ** (-d))
        require(d == 1 - r and c == 5 - F(3) ** d, 'unbounded P-escape formula')
    require(step(1, (1, 2), bits('Q')) == (0, 3), 'M2 Q successor')
    require(step(1, (0, 3), bits('Q')) == (0, 3), 'M2 Q successor fixed')
    prefix = 'QQPPQPPQQPPPQPQPQPQQQQPQ'
    tail = prefix + 'Q' * 36 + 'PQQQP'
    require(
        len(tail) == 65 and step(1, (2, -1), bits(tail)) == (-1, -4),
        'complete H recovery tail',
    )
    require(
        step(1, (2, -1), bits(prefix + 'Q' * 37 + 'PQQQP')) == (-2, -16),
        'extra-Q transcription control',
    )
    word = bits('QOPQ' + tail)
    k, a = sum(word), len(word)
    require((k, a) == (191, 313), 'H window whole totals')
    delta = 2**a - 3**k
    require(delta > 0, 'H source positive conductor')
    x = F(numerator(word), delta)
    initial = (9 * x - 11) / 8
    y, target = initial, []
    for _ in word:
        e = y.numerator % 2
        target.append(e)
        y = (3**e * y + e) / 2
    require(y == initial and sum(target) == k, 'independent complete rational H replay')
    exits = lambda w: sum(w[i] == 1 and w[(i + 1) % len(w)] == 0 for i in range(len(w)))
    require(exits(word) - exits(target) == 47, 'H recovery saves 47 exits')


def main() -> int:
    """Run the complete stated finite classification and exact controls."""
    evidence_parser(__doc__).parse_args()
    for memory, count, bound in ((2, 960, 35557), (3, 30623, 8059679)):
        candidates = seeds(memory)
        require(
            len(candidates) == count and max(mu for mu, _ in candidates) == bound,
            'complete memory-derived seed enumeration',
        )
        print('memory', memory, 'candidate seeds', len(candidates), 'maximum mu', bound)
    alphabets = [
        ('P', 'Q'),
        ('P', 'Q', 'QOPPQ'),
        ('P', 'Q', 'QOPPPQ'),
        ('P', 'Q', 'QOPQ', 'POQ'),
        ('P', 'Q', 'POQ', 'POPQ'),
        ('P', 'Q', 'QOPQ', 'POPQ'),
        ('P', 'Q', 'QOQ', 'POPQ'),
    ]
    for names in alphabets:
        words = tuple(map(bits, names))
        found = set()
        for mu, seed in candidates:
            states = fold(mu, seed, words, 3)
            if states is not None:
                found.add((mu, states))
        if names == ('P', 'Q'):
            require(len(found) == 21, 'complete base fold count')
        else:
            require(
                found == {(1, frozenset({(0, 0)}))},
                'only identity in specified memory class',
            )
        print('alphabet', names, 'folds', sorted((mu, sorted(s)) for mu, s in found))
    controls()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
