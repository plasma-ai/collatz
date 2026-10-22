"""Binary-cell construction of signed anchors and bilateral cover digits.

The constructor uses no modular inverse, order, target digit or determinant.
Integers encode input lengths and decode outputs only. Arithmetic registers
use bit addition/borrow, shifts, and the three-state remainder of division
by three. Register widths and circuit lengths grow with the coordinates.
"""

from __future__ import annotations

from .arithmetic import require


def bits(value: int, width: int) -> list[int]:
    require(0 <= value < 1 << width, 'unsigned register input')
    return [(value >> i) & 1 for i in range(width)]


def number(register: list[int]) -> int:
    return sum(bit << i for i, bit in enumerate(register))


def add(left: list[int], right: list[int]) -> list[int]:
    require(len(left) == len(right), 'matching add registers')
    out, carry = [], 0
    for x, y in zip(left, right):
        total = x + y + carry
        out.append(total % 2)
        carry = total // 2
        require(carry in (0, 1), 'binary addition carry')
    require(carry == 0, 'no unallocated high carry')
    return out


def subtract(left: list[int], right: list[int]) -> tuple[list[int], int]:
    require(len(left) == len(right), 'matching subtract registers')
    out, borrow = [], 0
    for x, y in zip(left, right):
        value = x - y - borrow
        out.append(value % 2)
        borrow = int(value < 0)
    return out, borrow


def twice(register: list[int]) -> list[int]:
    require(register[-1] == 0, 'no unallocated shift bit')
    return [0] + register[:-1]


def third(register: list[int]) -> tuple[list[int], int]:
    out, remainder = [], 0
    for bit in reversed(register):
        value = 2 * remainder + bit
        out.append(value // 3)
        remainder = value % 3
        require(out[-1] in (0, 1), 'division output bit')
    return list(reversed(out)), remainder


def reduce(register: list[int], modulus: list[int]) -> list[int]:
    """Horner reduction; the trial subtraction is at most one modulus."""
    residue = [0] * len(modulus)
    for bit in reversed(register):
        residue = twice(residue)
        residue[0] = bit
        trial, borrow = subtract(residue, modulus)
        if not borrow:
            residue = trial
    return residue


class SourceCells:
    """Fixed primitive rules on a growing bit-register graph."""

    def __init__(self, left: tuple[int, ...], right: tuple[int, ...]):
        self.au, self.ku = len(left), sum(left)
        self.av, self.kv = len(right), sum(right)
        self.a, self.k = self.au + self.av, self.ku + self.kv
        require(self.au * self.kv - self.av * self.ku == -1, 'source orientation')
        self.width = self.a + 2 * self.k + 3
        one = bits(1, self.width)
        power3 = one
        for _ in range(self.k):
            power3 = add(twice(power3), power3)
        power2 = [0] * self.width
        power2[self.a] = 1
        positive, borrow = subtract(power2, power3)
        if borrow:
            self.modulus, final_borrow = subtract(power3, power2)
            require(final_borrow == 0, 'absolute conductor')
        else:
            self.modulus = positive
        require(number(self.modulus) > 1, 'nontrivial conductor')
        self.carry = [0] * self.width
        power2 = one
        for bit in left + right:
            require(bit in (0, 1), 'binary source word')
            if bit:
                self.carry = add(add(twice(self.carry), self.carry), power2)
            power2 = twice(power2)
        self.reduced_carry = reduce(self.carry, self.modulus)

    def negate(self, residue: list[int]) -> list[int]:
        if not any(residue):
            return residue[:]
        result, borrow = subtract(self.modulus, residue)
        require(borrow == 0, 'canonical negation')
        return result

    def half(self, residue: list[int]) -> list[int]:
        result = add(residue, self.modulus) if residue[0] else residue[:]
        require(result[0] == 0, 'exact canonical halving')
        return result[1:] + [0]

    def double(self, residue: list[int]) -> list[int]:
        result = twice(residue)
        trial, borrow = subtract(result, self.modulus)
        return result if borrow else trial

    def triple(self, residue: list[int]) -> list[int]:
        return reduce(add(twice(residue), residue), self.modulus)

    def untriple(self, residue: list[int]) -> list[int]:
        _, source_rem = third(residue)
        _, modulus_rem = third(self.modulus)
        require(modulus_rem in (1, 2), 'modulus is a three-adic unit')
        # The inverse of either nonzero residue modulo 3 is itself.
        correction = (-source_rem * modulus_rem) % 3
        result = residue[:]
        for _ in range(correction):
            result = add(result, self.modulus)
        result, remainder = third(result)
        require(remainder == 0, 'exact canonical division by three')
        return result

    def anchor(self, parent: str, sign: int, beta: int) -> list[int]:
        require(parent in ('left', 'right') and sign in (-1, 1), 'signed parent')
        if parent == 'left':
            residue = (
                self.negate(self.reduced_carry) if sign > 0 else self.reduced_carry[:]
            )
            halves, shifts = self.a - 1, beta - (self.ku - 1)
        else:
            residue = (
                self.reduced_carry[:] if sign > 0 else self.negate(self.reduced_carry)
            )
            halves, shifts = self.av - 1, beta - (self.k - 1)
        for _ in range(halves):
            residue = self.half(residue)
        operation = self.triple if shifts >= 0 else self.untriple
        for _ in range(abs(shifts)):
            residue = operation(residue)
        return residue

    def at(self, base: list[int], address: int) -> list[int]:
        result = base[:]
        operation = self.half if address >= 0 else self.double
        for _ in range(abs(address)):
            result = operation(result)
        return result

    def cover(self, base: list[int], low: int, high: int, length: int) -> list[int]:
        require(low <= high and length >= 1, 'cover domain')
        residue = self.at(base, low - length)
        register: list[int] = []
        witnesses = set()
        for address in range(low - length, high):
            register.append(residue[0])
            register = register[-length:]
            residue = self.half(residue)
            target = address + 1
            if low <= target <= high:
                require(len(register) == length and any(register), 'nonzero cover')
                witnesses.add(target - length + register.index(1))
        return sorted(witnesses)
