"""Exact author checks for a four-CT coupled-header instruction.

Run from the repository root in its Python environment:
    uv run --no-sync python wiki/research/models_computation/ct_finite_orbits/evidence/coupled_headers.py
    uv run --no-sync python -O wiki/research/models_computation/ct_finite_orbits/evidence/coupled_headers.py

The checks take seconds. They compare the coupled digit instruction with
literal CT paths for runs 1..12, tails -20..20, and every admissible header
in each displayed parameter case. Terminal headers, signed reflection,
partial factors of composite bases, coincident images, the displayed
two-step example, and zero are included. Arithmetic is exact; the shared
evidence harness is the only dependency beyond the standard library.
No universal computation or global halting result is asserted. All failure
checks remain active under optimization.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import gcd

from tools import Checker, evidence_parser


def require(condition: bool, message: str) -> None:
    """Fail explicitly, including when Python optimization is enabled."""
    if not condition:
        raise AssertionError(message)


@dataclass(frozen=True)
class CT:
    """One canonical transposition between two disjoint progressions."""

    a: int
    d: int
    b: int
    e: int

    def __post_init__(self) -> None:
        """Check canonical residues and disjoint support."""
        require(
            0 <= self.a < self.d and 0 <= self.b < self.e, 'Noncanonical progression'
        )
        require((self.a - self.b) % gcd(self.d, self.e) != 0, 'The two classes overlap')

    def apply(self, value: int) -> int:
        """Apply this individual generator to an integer."""
        if (value - self.a) % self.d == 0:
            return self.b + self.e * ((value - self.a) // self.d)
        if (value - self.b) % self.e == 0:
            return self.a + self.d * ((value - self.b) // self.e)
        return value


@dataclass(frozen=True)
class Machine:
    """Two coupled-header rules with coprime grouped-run bases."""

    run_base: int
    q: int
    rules: tuple[tuple[int, int], tuple[int, int]]

    def __post_init__(self) -> None:
        """Enforce all parameter and signed-growth assumptions."""
        require(len(self.rules) == 2, 'Exactly two header rules are required')
        require(
            self.run_base >= 2 and self.k % self.run_base == 0,
            'Run base must divide the delimiter radix',
        )
        require(2 * self.run_base <= self.q, 'Empty strict-growth digit interval')
        require(self.rules[0][0] != self.rules[1][0], 'Duplicate source header')
        for source, target in self.rules:
            require(
                0 < source < self.k and source % self.run_base != 0, 'Invalid header'
            )
            require(
                self.run_base <= target <= self.q - self.run_base,
                'Output digit outside growth range',
            )

    @property
    def k(self) -> int:
        """Return the delimiter radix."""
        return self.q - 1

    def generators(self) -> tuple[CT, ...]:
        """Compile the helper and two rules into four distinct CTs."""
        modulus = 2 * self.k * self.q
        result = (
            CT(0, 2, 1, 2),
            CT(0, 2 * self.run_base, 1, 2 * self.q),
            *(
                CT(2 * self.q * c, modulus, 2 * self.k * d + 1, modulus)
                for c, d in self.rules
            ),
        )
        require(len(set(result)) == 4, 'There must be four distinct letters')
        return result

    def decode(self, value: int) -> tuple[int, int, int]:
        """Return the whole-run exponent, header, and signed tail."""
        require(
            value != 0 and value % self.run_base == 0 and value % self.q != 0,
            'Not a left endpoint',
        )
        run = 0
        payload = value
        while payload % self.run_base == 0:
            payload //= self.run_base
            run += 1
        tail, header = divmod(payload, self.k)
        require(header % self.run_base != 0, 'Header cannot contain a whole run factor')
        return run, header, tail

    def word_step(self, value: int) -> int | None:
        """Perform the digit instruction, or halt at an unlisted header."""
        run, header, tail = self.decode(value)
        targets = [d for c, d in self.rules if c == header]
        if not targets:
            return None
        # Directly perform the independently stated q-ary word operation.
        for _ in range(run - 1):
            tail = self.q * tail + header
        return self.k * (self.q * tail + targets[0])

    def endpoint_step(self, value: int) -> int | None:
        """Compute the return by transfer and affine progression guards."""
        run, _, _ = self.decode(value)
        right = self.q**run * (value // self.run_base**run)
        modulus = self.k * self.q
        possible = [
            right + self.k * d - self.q * c
            for c, d in self.rules
            if (right - self.q * c) % modulus == 0
        ]
        require(len(possible) <= 1, 'Ambiguous source class')
        return possible[0] if possible else None

    def reflected(self) -> Machine:
        """Return the parameters induced by negating every payload."""
        return Machine(
            self.run_base,
            self.q,
            tuple((self.k - c, self.q - d) for c, d in self.rules),
        )


def check_machine(machine: Machine) -> dict[str, object]:
    """Check the full finite grid and every literal helper path."""
    bridge, helper, *gates = machine.generators()
    reflected = machine.reflected()
    checked = halted = helper_edges = 0
    for run in range(1, 13):
        for tail in range(-20, 21):
            for header in range(1, machine.k):
                if header % machine.run_base == 0:
                    continue
                payload = machine.k * tail + header
                value = machine.run_base**run * payload
                if value % machine.q == 0:
                    continue
                direct = machine.endpoint_step(value)
                written = machine.word_step(value)
                require(direct == written, 'Word and endpoint instructions differ')
                require(
                    reflected.word_step(-value)
                    == (None if written is None else -written),
                    'Signed reflection differs',
                )
                physical = 2 * value
                for index in range(run):
                    physical = bridge.apply(helper.apply(physical))
                    expected = (
                        2
                        * machine.run_base ** (run - index - 1)
                        * machine.q ** (index + 1)
                        * payload
                    )
                    require(physical == expected, 'Literal helper step differs')
                    helper_edges += 1
                matching = [gate for gate in gates if gate.apply(physical) != physical]
                if direct is None:
                    require(not matching, 'Terminal word has an endpoint edge')
                    halted += 1
                else:
                    require(len(matching) == 1, 'Wrong number of endpoint edges')
                    require(
                        bridge.apply(matching[0].apply(physical)) == 2 * direct,
                        'Literal connector step differs',
                    )
                    require(
                        direct % machine.k == 0 and direct % machine.q != 0,
                        'Output is not a new valid code',
                    )
                    require(abs(direct) > abs(value), 'Strict signed growth failed')
                    machine.decode(direct)
                checked += 1
    for zero_copy in (0, 1):
        require(
            bridge.apply(zero_copy) == helper.apply(zero_copy) == 1 - zero_copy,
            'Exceptional zero pair changed',
        )
        require(
            all(gate.apply(zero_copy) == zero_copy for gate in gates),
            'A header gate touched zero',
        )

    # Since k=-1 modulo q, q divides kz+c precisely when z=c modulo q.
    # This arithmetic count checks coverage independently of the run loops.
    source_headers = {c for c, _ in machine.rules}
    eligible = terminal = 0
    for header in range(1, machine.k):
        if header % machine.run_base == 0:
            continue
        excluded = (20 - header) // machine.q - (-21 - header) // machine.q
        eligible += 41 - excluded
        if header not in source_headers:
            terminal += 41 - excluded
    require(checked == 12 * eligible, 'Incomplete signed-word grid')
    require(helper_edges == 78 * eligible, 'Incomplete helper paths')
    require(halted == 12 * terminal, 'Incomplete terminal-header grid')
    return {
        'q': machine.q,
        'p': machine.run_base,
        'rules': machine.rules,
        'signed_words': checked,
        'terminal_words': halted,
        'literal_helper_edges': helper_edges,
    }


def main() -> int:
    """Run all retained parameter families and the displayed witness."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    cases = (
        Machine(2, 5, ((1, 2), (3, 3))),
        Machine(2, 9, ((1, 2), (7, 7))),
        Machine(2, 9, ((1, 3), (3, 3))),
        Machine(2, 17, ((3, 6), (13, 11))),
        Machine(2, 33, ((5, 8), (21, 19))),
        Machine(2, 65, ((19, 30), (45, 35))),
        Machine(4, 9, ((1, 4), (2, 5))),
        Machine(4, 9, ((3, 5), (5, 4))),
        Machine(8, 17, ((6, 8), (10, 9))),
        Machine(3, 10, ((1, 3), (8, 7))),
        Machine(6, 13, ((3, 6), (9, 7))),
        Machine(5, 16, ((2, 7), (13, 9))),
    )
    for machine in cases:
        report = check_machine(machine)
        checker.check(
            f'p={machine.run_base}, q={machine.q}, rules={machine.rules}',
            True,
            str(report),
        )
    witness = Machine(4, 9, ((2, 5), (5, 4)))
    require(
        witness.word_step(416) == witness.endpoint_step(416) == 2128,
        'First displayed instruction differs',
    )
    require(
        witness.word_step(2128) == witness.endpoint_step(2128) == 10760,
        'Second displayed instruction differs',
    )
    checker.check('displayed coupled-header trace', True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
