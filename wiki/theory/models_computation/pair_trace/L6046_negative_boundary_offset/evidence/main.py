"""Certify a signed boundary, unrestricted tightness and its paid subfamily.

From the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6046_negative_boundary_offset/evidence/main.py
Default and quick modes close every source through 51330, with exact
integer and rational arithmetic. Normally under ten seconds and 1 GiB.
The finite source bound proves completeness over all incoming counts
and lengths; the symbolic carry identity proves the stated whole family.
"""
from __future__ import annotations

from fractions import Fraction as F
from functools import lru_cache

from tools import Checker, evidence_parser

ORIGINAL = '111111101001100'
BOUNDARY = '11011011000101101'


def require(test: bool, message: str) -> None:
    """Fail an obligation even when Python assertions are disabled."""
    if not test:
        raise ValueError(message)


def affine(word: str, multiplier: int = 3) -> tuple[int, int, int]:
    """Return length, count and carry from their integer recurrence."""
    carry = 0
    for time, bit in enumerate(word):
        if bit == '1':
            carry = multiplier*carry+2**time
    return len(word), word.count('1'), carry


def replay(source: int, word: str) -> int:
    """Check each physical parity and the entire final conductor."""
    x = source
    for bit in word:
        require(x % 2 == int(bit), 'wrong actual parity')
        x = (3*x+1)//2 if bit == '1' else x//2
    length, count, carry = affine(word)
    require(2**length*x-carry == 3**count*source, 'whole incoming conductor')
    return x


def orbit(source: int) -> dict[int, tuple[int, int]]:
    """Close every literal source to an explicitly attenuating cycle."""
    x, length, count = source, 0, 0
    rows = {}
    while x not in rows:
        require(length < 2000, f'unresolved source {source}')
        rows[x] = length, count
        bit = x & 1
        x = (3*x+1)//2 if bit else x//2
        count += bit
        length += 1
    old_length, old_count = rows[x]
    require(x in (1, 2), 'unresolved repeated endpoint')
    require(F(3**(count-old_count), 2**(length-old_length)) == F(3, 4),
            'nonattenuating source cycle')
    return rows


def complete_gain_pool() -> bool:
    """Check all possible gaining sources through the stated first descent."""
    n = 51327
    trajectory = orbit(n)
    descent = min(t for x, (t, _) in trajectory.items() if x < n)
    require(descent == 32, 'first descent')
    original = {x: row for x, row in trajectory.items() if row[0] <= descent}
    require(not {1, 2}.intersection(original), 'endpoint cycle exclusion')
    last = max((t, x, p) for x, (t, p) in original.items())
    t, x, odd = last
    radius = F((x+1)*2**t, 3**odd)
    require(radius == F(178979877158912, 3486784401), 'physical source radius')
    require(radius < 51331, 'source pool completeness')
    first = None
    hits = set()
    for m in range(1, 51331):
        for endpoint, (length, count) in orbit(m).items():
            if endpoint not in original:
                continue
            time, original_count = original[endpoint]
            gamma = F(3**count*2**time, 2**length*3**original_count)
            require(gamma*(m+1) <= radius, 'source price bound')
            if gamma <= 1 or (first is not None and time > first):
                continue
            if first is None or time < first:
                first, hits = time, set()
            hits.add((m, endpoint, length, count, gamma))
    require(first == 21, 'strict gain before the claimed first time')
    expected = {
        (30831, 117065, 6, 5, F(32768, 19683)),
        (46247, 117065, 5, 4, F(65536, 59049)),
    }
    require(hits == expected, 'complete first-gain source list')
    return True


def signed_identity() -> bool:
    """Check the exact signed boundary and the full unequal-count lift."""
    t, odd, carry = affine(ORIGINAL)
    length, count, other_carry = affine(BOUNDARY)
    require((t, odd, carry) == (15, 10, 68137), 'original affine data')
    require((length, count, other_carry) == (17, 10, 331597), 'boundary data')
    require(other_carry == 4*carry+3**odd, 'negative offset identity')
    binary = -carry*pow(3**odd, -1, 2**t) % 2**t
    require(binary == 18559, 'original binary cylinder')
    require(replay(51327, ORIGINAL) == replay(205307, BOUNDARY) == 92495,
            'actual negative-offset witness')
    n, m = 1820799, 1438655
    require(n % 81 == 0 and n % 32768 == binary, 'joint family guard')
    require(m == 64*n//81-1 and 0 < m < n, 'smaller paid source')
    require(replay(n, ORIGINAL) == replay(m, '1111'+BOUNDARY), 'paid join')
    require(F(3**4, 2**6) == F(81, 64) > 1, 'strict weighted improvement')
    require(51327 % 27 == 0 and 51327 % 81 != 0, 'unpaid subfamily boundary')
    require((4*affine(ORIGINAL, 5)[2]-affine(BOUNDARY, 5)[2]) % 5 == 3,
            'five-map first guard must fail')
    return True


def boundaries(word: str, limit: int) -> dict[int, set[int]]:
    """Enumerate every same-count boundary within a finite length excess."""
    length, count, carry = affine(word)
    modulus = 3**count
    target = carry*pow(2**length, -1, modulus) % modulus

    @lru_cache(None)
    def visit(remaining: int, residue: int, budget: int) -> tuple[int, ...]:
        if remaining == 0:
            return (0,) if budget == 0 else ()
        if budget < remaining or residue % 3 == 0:
            return ()
        result = []
        for gap in range(budget-remaining+1):
            numerator = (2**(gap+1)*residue-1) % 3**remaining
            if numerator % 3:
                continue
            for old_carry in visit(remaining-1, numerator//3, budget-gap-1):
                result.append(3*old_carry+2**(budget-gap-1))
        return tuple(result)

    result = {}
    for delta in range(limit+1):
        offsets = set()
        for other_carry in visit(count, target, length+delta):
            offset, remainder = divmod(2**delta*carry-other_carry, modulus)
            require(remainder == 0, 'complete boundary conductor')
            offsets.add(offset)
        result[delta] = offsets
    return result


def transported_profiles() -> bool:
    """Check the complete signed profiles on both sides of the later exit."""
    expected = {
        0: {0}, 1: {1}, 2: {-1, 1}, 3: {-1, 3, 5},
        4: {-3, 5, 7}, 5: {-3, 13, 17, 21, 25},
        6: {-11, -7, -5, 1, 21, 29, 35, 41, 49, 51},
    }
    require(boundaries(ORIGINAL, 6) == expected, 'complete time-15 profile')
    require(boundaries(ORIGINAL+'11110', 6) == expected, 'complete time-20 profile')
    later = boundaries(ORIGINAL+'111100', 6)
    require(all(expected[d] <= later[d] for d in expected), 'suffix nesting')
    require(later[3]-expected[3] == {1}, 'first new price-eight boundary')
    require(replay(51327, ORIGINAL+'111100') == replay(30831, '111101'),
            'new lower-count entry at time 21')
    return True


def main() -> int:
    """Run the complete finite certificate and symbolic family identities."""
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    checker.check('negative boundary and whole-conductor paid family', signed_identity())
    checker.check('all-source tightness, first gain and first descent', complete_gain_pool())
    checker.check('complete signed profiles and lower-count exit', transported_profiles())
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
