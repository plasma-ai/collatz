"""Natural state-typed word interpretations and their exact sufficient checks."""

from __future__ import annotations

from dataclasses import dataclass

from .rewrites import BASE, DIGIT, LEFT, LETTERS, RIGHT, Word, rules


@dataclass(frozen=True)
class AffineMap:
    """Column-vector affine map; words compose opposite to digit evaluation."""

    matrix: tuple[tuple[int, ...], ...]
    vector: tuple[int, ...]

    def apply(self, point: tuple[int, ...]) -> tuple[int, ...]:
        """Apply the exact matrix and constant to one compatible vector."""
        return tuple(
            sum(a * x for a, x in zip(row, point, strict=True)) + c
            for row, c in zip(self.matrix, self.vector, strict=True)
        )


def compose(word: Word, maps: dict[tuple[int, str], AffineMap], d: int) -> AffineMap:
    """Return F_first composed with ... with F_last."""
    matrix = tuple(tuple(int(i == j) for j in range(d)) for i in range(d))
    vector = (0,) * d
    for symbol in reversed(word):
        current = maps[symbol]
        vector = current.apply(vector)
        matrix = tuple(
            tuple(
                sum(current.matrix[i][k] * matrix[k][j] for k in range(d))
                for j in range(d)
            )
            for i in range(d)
        )
    return AffineMap(matrix, vector)


def end_state(word: Word, incoming: int, modulus: int) -> int:
    """Track the residue at the right boundary, including an empty suffix."""
    q = incoming
    for label, c in word:
        if label != q:
            raise ValueError('incompatible incoming label')
        q = (BASE[c] * q + DIGIT[c]) % modulus
    return q


def check_interpretation(
    bound: int,
    maps: dict[tuple[int, str], AffineMap],
    right: dict[int, tuple[int, ...]],
    *,
    coercive: bool,
) -> list[str]:
    """Return failed exact obligations; strict left rules are used if not coercive."""
    modulus = 2 ** (bound + 1)
    if set(maps) != {(q, c) for q in range(modulus) for c in LETTERS}:
        return ['symbol domain']
    if set(right) != set(range(modulus)):
        return ['right-vector domain']
    d = len(right[0])
    if d < 1 or any(len(r) != d for r in right.values()):
        return ['right-vector shape']
    if any(
        len(f.vector) != d
        or len(f.matrix) != d
        or any(len(row) != d for row in f.matrix)
        for f in maps.values()
    ):
        return ['map shape']
    entries = [x for r in right.values() for x in r]
    entries += [x for f in maps.values() for x in f.vector]
    entries += [x for f in maps.values() for row in f.matrix for x in row]
    if any(type(x) is not int or x < 0 for x in entries):
        return ['natural coefficients']
    failures = []
    if coercive:
        for (q, c), f in maps.items():
            if c in ('f', 't') and (f.matrix[-1][-1] < 1 or f.vector[-1] < 1):
                failures.append(f'binary growth {q}:{c}')
    for i, rule in enumerate(rules(bound)):
        lhs = tuple(s for s in rule.lhs if s not in (LEFT, RIGHT))
        rhs = tuple(s for s in rule.rhs if s not in (LEFT, RIGHT))
        a, b = compose(lhs, maps, d), compose(rhs, maps, d)
        if rule.kind in ('even', 'odd'):
            q = lhs[0][0]
            av = a.apply(right[end_state(lhs, q, modulus)])
            bv = b.apply(right[end_state(rhs, q, modulus)])
            if any(x < y for x, y in zip(av, bv, strict=True)):
                failures.append(f'{rule.kind} {i}')
        else:
            q = 1 if rule.kind == 'left' else lhs[0][0]
            if end_state(lhs, q, modulus) != end_state(rhs, q, modulus):
                failures.append(f'outgoing type {i}')
            indices = (d - 1,) if rule.kind == 'left' else range(d)
            if any(a.matrix[j][k] < b.matrix[j][k] for j in indices for k in range(d)):
                failures.append(f'matrix {i}')
            strict = int(rule.kind == 'left' and not coercive)
            if any(a.vector[j] < b.vector[j] + strict for j in indices):
                failures.append(f'vector {i}')
    return failures


def scalar_bound(bound: int) -> tuple[dict, dict]:
    """At B=1, rank = binary count + twice trit count + value parity."""
    modulus = 2 ** (bound + 1)
    maps = {
        (q, c): AffineMap(((1,),), (1 if BASE[c] == 2 else 2,))
        for q in range(modulus)
        for c in LETTERS
    }
    right = {q: (q % 2,) for q in range(modulus)}
    return maps, right


def strict_calibration() -> tuple[dict, dict]:
    """B=1 two-coordinate typed certificate with strict left conversions."""
    modulus = 4
    minimum = lambda q: q or modulus
    maps = {}
    for q in range(modulus):
        for c in LETTERS:
            base, digit = BASE[c], DIGIT[c]
            out = (base * q + digit) % modulus
            carry = (base * minimum(q) + digit - minimum(out)) // modulus
            maps[q, c] = AffineMap(((base, 0), (carry, 1)), (0, int(base == 3)))
    right = {
        q: (modulus * (5 if q % 2 else 3), minimum(q) * (5 if q % 2 else 3))
        for q in range(modulus)
    }
    return maps, right


def rank(word: Word, maps: dict, right: dict, modulus: int) -> int:
    """Evaluate the last coordinate of the actual state-typed word."""
    out = end_state(word, 1, modulus)
    return compose(word, maps, len(right[0])).apply(right[out])[-1]
