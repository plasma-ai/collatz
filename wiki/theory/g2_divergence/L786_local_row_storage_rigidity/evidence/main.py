"""Exact finite controls for L786, using Python integers and the shared Checker.

Run from the repository root with
uv run --no-sync python wiki/theory/g2_divergence/L786_local_row_storage_rigidity/evidence/main.py

Checks all 16 possible base carry states at four parity pairs, literal row
alignment for inputs 1..4096, the exact reciprocal families at k=5,7,9 with
one and two periods, and long odd families at m=1..16. Expected runtime is
under two seconds. No files or outside packages beyond tools are required.
These finite controls do not prove the averaging limits or classify energies.
The arbitrary-radius and affine conclusions rely on the written proof.
"""

from itertools import product

from tools import Checker, evidence_parser


def shortcut(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def advance(state, bit, e, f):
    carry, previous, second_carry, second_previous = state
    total = bit + previous + carry if e else bit
    emitted = total % 2
    next_carry = total // 2 if e else 0
    second_total = emitted + second_previous + second_carry
    return (next_carry, bit, second_total // 2 if f else 0, emitted)


def reached(seeds, e, f):
    seen = set(seeds)
    pending = list(seeds)
    while pending:
        state = pending.pop()
        for bit in (0, 1):
            target = advance(state, bit, e, f)
            if target not in seen:
                seen.add(target)
                pending.append(target)
    return seen


def literal_alignment(x, *, mutate=False):
    y = shortcut(x)
    z = shortcut(y)
    e, f = x % 2, y % 2
    state = (0 if mutate else e, e, f, 0)
    for j in range(1, x.bit_length() + 6):
        bit = (x >> j) & 1
        carry, previous, second_carry, second_previous = state
        total = bit + previous + carry if e else bit
        emitted = total % 2
        second_output = (emitted + second_previous + second_carry) % 2 if f else emitted
        if emitted != ((y >> (j - 1)) & 1):
            return False
        if j >= 2 and second_output != ((z >> (j - 2)) & 1):
            return False
        state = advance(state, bit, e, f)
    return True


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    zero = (0, 0, 0, 0)
    sizes = {(0, 0): 2, (0, 1): 4, (1, 0): 6, (1, 1): 12}
    words = {(0, 0): (), (0, 1): (1, 1), (1, 0): (1, 1, 0), (1, 1): (1, 1, 1, 1)}
    for e, f in product((0, 1), repeat=2):
        initial = (e, e, f, 0)
        first = [advance(initial, bit, e, f) for bit in (0, 1)]
        first = [state for state in first if state[3] == f]
        component = reached([zero], e, f)
        checker.check(f'parity {e}{f}: unique bottom', len(first) == 1)
        checker.check(f'parity {e}{f}: component size', len(component) == sizes[e, f])
        checker.check(
            f'parity {e}{f}: actual and zero components agree',
            reached(first, e, f) == component,
        )
        state = zero
        for bit in words[e, f]:
            state = advance(state, bit, e, f)
        checker.check(f'parity {e}{f}: displayed return path', first == [state])
        reset_ok = True
        for candidate in product((0, 1), repeat=4):
            state = candidate
            for _ in range(6):
                state = advance(state, 0, e, f)
            reset_ok &= state == zero
        checker.check(f'parity {e}{f}: all-state six-zero reset', reset_ok)

    checker.check(
        'literal alignment on 1..4096',
        all(literal_alignment(x) for x in range(1, 4097)),
    )
    checker.check(
        'omitted initial carry mutation fires', not literal_alignment(3, mutate=True)
    )

    for k in (5, 7, 9):
        modulus = 3**k
        period = 2 * 3 ** (k - 1)
        checker.check(
            f'k={k}: exact order of 2',
            pow(2, period, modulus) == 1
            and pow(2, period // 2, modulus) != 1
            and pow(2, period // 3, modulus) != 1,
        )
        block = ((1 << period) - 1) // modulus
        for repetitions in (1, 2):
            length = repetitions * period
            a = ((1 << length) - 1) // modulus
            rebuilt = sum(block << (j * period) for j in range(repetitions))
            checker.check(
                f'k={k}, copies={repetitions}: exact repeated block', rebuilt == a
            )
            x = (1 << k) * (a - 1) - 1
            current = x
            valid = True
            for _ in range(k):
                valid &= bool(current & 1) and current >= x
                current = shortcut(current)
            endpoint = (1 << length) - modulus - 2
            checker.check(
                f'k={k}, copies={repetitions}: odd segment and endpoint',
                valid and current == endpoint and (endpoint + 1) % 8 == 4,
            )
            checker.check(
                f'k={k}, copies={repetitions}: endpoint constant mutation fires',
                current != endpoint + 1,
            )

    for m in range(1, 17):
        length = m**3
        valid = True
        for offset in (0, 1, 5):
            z = (1 << length) + offset
            x = (1 << (m + 2)) * z - 1
            current = x
            for _ in range(m):
                valid &= bool(current & 1) and current >= x
                current = shortcut(current)
            valid &= current == 4 * 3**m * z - 1
        checker.check(f'm={m}: long odd family', valid)

    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
