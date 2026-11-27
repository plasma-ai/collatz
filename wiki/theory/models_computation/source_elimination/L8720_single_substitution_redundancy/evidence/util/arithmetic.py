"""Exact local arithmetic; every obligation survives optimized Python."""

from __future__ import annotations


class EvidenceFailure(RuntimeError):
    """A mathematical obligation failed."""


def require(ok: bool, label: str) -> None:
    if not ok:
        raise EvidenceFailure(label)


def valuation(n: int, prime: int) -> int:
    require(n > 0 and prime in (2, 3), 'positive valuation domain')
    exponent = 0
    while n % prime == 0:
        n //= prime
        exponent += 1
    return exponent


def canonical(m: int) -> int:
    exponent = valuation(m, 3)
    return (m // 3**exponent) << exponent


def original(rank: int) -> tuple[int, int, int]:
    require(rank > 0 and rank % 4 == 0 and rank % 3 != 0,
            'original rank has i >= 2 and is 3-free')
    exponent = valuation(rank, 2)
    unit = rank >> exponent
    return exponent, unit, 3**exponent * unit


def trace(n: int, length: int) -> tuple[list[int], str]:
    require(n > 0 and length >= 0, 'positive trace domain')
    states = [n]
    letters = []
    for _ in range(length):
        if n % 2 == 0:
            n //= 2
            letters.append('E')
        else:
            n = (3*n + 1) // 2
            letters.append('O')
        states.append(n)
    return states, ''.join(letters)


def replay(n: int, word: str) -> int:
    for letter in word:
        require(letter in ('E', 'O'), 'word alphabet')
        require((n % 2 == 0) == (letter == 'E'),
                f'native parity at {letter} from {n}')
        n = n // 2 if letter == 'E' else (3*n + 1) // 2
    return n


def affine(word: str) -> tuple[int, int, int]:
    """Return P,D,M such that word(U-1)=(P*U+D)/M."""
    power, offset, denominator = 1, -1, 1
    for letter in word:
        require(letter in ('E', 'O'), 'affine word alphabet')
        if letter == 'O':
            power *= 3
            offset = 3*offset + denominator
        denominator *= 2
    return power, offset, denominator


def control_replay(n: int, word: str, multiplier: int,
                   constant: int) -> dict:
    for position, letter in enumerate(word):
        if (n % 2 == 0) != (letter == 'E'):
            return {'native': False, 'position': position, 'state': n}
        n = n // 2 if letter == 'E' else (multiplier*n + constant) // 2
    return {'native': True, 'endpoint': n}


def check_donor(rank: int, state: int) -> int:
    donor = canonical(state + 1)
    require(0 < donor < rank and donor % 2 == 0 and donor % 3 != 0,
            'odd-only donor canonical and below original rank')
    require(replay(donor - 1, 'O'*valuation(state + 1, 3)) == state,
            'literal odd-only donor meeting')
    return donor


def failure_controls() -> dict:
    caught = []
    for label, action in (
        ('false obligation', lambda: require(False, 'deliberate rejection')),
        ('nonnative word', lambda: replay(2, 'O')),
        ('nonpositive valuation', lambda: valuation(0, 3)),
    ):
        try:
            action()
        except EvidenceFailure:
            caught.append(label)
        else:
            raise EvidenceFailure('failure control was accepted: ' + label)
    return {'rejected': caught}
