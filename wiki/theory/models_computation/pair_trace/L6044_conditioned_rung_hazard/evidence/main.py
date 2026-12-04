"""Check complete boundary closures, a source pool, conditional masses and joins.

From the repository root, run:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6044_conditioned_rung_hazard/evidence/main.py
Both modes perform the full finite proof certificate, normally under ten
seconds and below 1 GiB. All arithmetic is exact. The written countable-union
and tail argument supplies the infinite conclusion. No cached data are read.
"""
from __future__ import annotations

from fractions import Fraction as F
from functools import lru_cache

from tools import Checker, evidence_parser


def require(test: bool, message: str) -> None:
    """Reject a failed obligation even under optimized Python."""
    if not test:
        raise ValueError(message)


def closure(bound: int) -> set[tuple[int, int]]:
    """Compute all reachable states up to the monotone discrepancy bound."""
    reached = {(0, 0)}
    todo = [(0, 0)]
    while todo:
        delta, offset = todo.pop()
        for gap in range(bound-delta+1):
            new_delta = delta+gap
            numerator = 2**(gap+1)*offset+2**new_delta-1
            if numerator % 3:
                continue
            new_offset = numerator//3
            require(0 <= new_offset < 2**new_delta, 'all-odd offset bound')
            require(new_delta == 0 or new_offset % 2 == 1, 'offset parity')
            state = (new_delta, new_offset)
            if state not in reached:
                reached.add(state)
                todo.append(state)
    return reached


def source_pool() -> bool:
    """Close the entire positive donor pool for ternary coordinate sixty."""
    rows = []
    for source in range(1, 61):
        x, count, length = source, 0, 0
        seen = {}
        while x not in seen:
            require(length < 1000, 'unresolved source')
            seen[x] = (count, length)
            rows.append((source, x, count, length))
            bit = x & 1
            x = (3*x+1)//2 if bit else x//2
            count += bit
            length += 1
        old_count, old_length = seen[x]
        require(x in (1, 2), 'unexpected repeat')
        require(3**(count-old_count) < 2**(length-old_length), 'cycle attenuation')
    require(max(x for _, x, _, _ in rows) == 4616, 'source pool maximum')
    expected = {(0, 0), (2, 1), (4, 5), (5, 17), (6, 21), (6, 35)}
    require(closure(6) == expected, 'complete small discrepancy closure')
    for delta, offset in expected:
        target = 2**delta*60+offset
        for _, x, count, length in rows:
            require(x != target or 3**count <= 2**(length+delta),
                    'strict clock gain at a small boundary')
    require(2**7*60 > 4616, 'large-discrepancy source cutoff')
    return True


@lru_cache(None)
def mass(count: int, residue: int) -> F:
    """Sum all squared clocks up to the specified odd inverse count."""
    if count == 0:
        return F(1)
    modulus = 3**count
    residue %= modulus
    if residue % 3 == 0:
        return F(0)
    period = 2*3**(count-1)
    require(pow(2, period, modulus) == 1, 'residue period')
    total = F(0)
    for gap in range(period):
        numerator = (pow(2, gap+1, modulus)*residue-1) % modulus
        if numerator % 3 == 0:
            total += F(9, 4**(gap+1))*mass(count-1, numerator//3)
    return total/(1-F(1, 4**period))


def conditional_union() -> F:
    """Certify the conditional union including its infinite tail."""
    reached = closure(16)
    require(len(reached) == 331, 'complete closure size')
    for k in range(5):
        for residue in range(3**k):
            require(0 <= mass(k, residue) <= 3**k, 'squared-clock mass bound')
    total = sum((mass(4, (2**d*60+h) % 81)/4**d
                 for d, h in reached if d > 0), F(0))
    tail = F(81, 2**17)
    require(total+tail < F(3, 256), 'conditional union certificate')
    # This stronger-than-needed exact comparison is the finite certificate,
    # rather than the decimal display of a search output.
    return total+tail


def affine(word: str, multiplier: int = 3) -> tuple[int, int, int]:
    """Compute length, count and carry directly from the word."""
    carry = 0
    for index, bit in enumerate(word):
        if bit == '1':
            carry = multiplier*carry+2**index
    return len(word), word.count('1'), carry


def replay(source: int, word: str) -> int:
    """Check every actual parity and return the endpoint."""
    x = source
    for bit in word:
        require(x % 2 == int(bit), 'actual parity guard')
        x = (3*x+1)//2 if bit == '1' else x//2
    return x


def lifts() -> bool:
    """Replay complete CRT joining witnesses and the five-map control."""
    for d in (2, 4, 8, 16, 32):
        original = '1'*d+'01'
        tail = '1'*(d+1)+'00'
        incoming = '11110'+tail
        t, odd, carry = affine(original)
        length, count, other_carry = affine(incoming)
        binary = -carry*pow(3**odd, -1, 2**t) % 2**t
        n = binary+2**t*((60-binary)*pow(2**t, -1, 81) % 81)
        m, remainder = divmod(64*n-33, 81)
        require(remainder == 0 and 0 < m < n, 'positive smaller source')
        endpoint = replay(n, original)
        require(replay(m, incoming) == endpoint, 'actual unequal-count join')
        require(2**length*endpoint-other_carry == 3**count*m, 'whole conductor')
        require(F(3**count*2**t, 3**odd*2**length) == F(81, 64), 'relative clock')
        require((2*affine(original, 5)[2]-5**odd-affine(tail, 5)[2]) % 5 != 0,
                'five-map tail identity must fail')
        theta = 2*F(3, 2)**d
        require(F(81, 32)*F(3, 2)**d > theta, 'rung gain')
    require(replay(303, '111101') == replay(239, '111101111100') == 1154,
            'named actual witness')
    return True


def main() -> int:
    """Run all declared finite evidence obligations."""
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    checker.check('complete small source pool and all-odd coordinate 60', source_pool())
    checker.check('complete conditional union and rigorous infinite tail',
                  conditional_union() < F(3, 256))
    checker.check('actual unequal-count joins and multiplier-five control', lifts())
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
