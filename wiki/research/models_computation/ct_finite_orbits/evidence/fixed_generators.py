"""Run finite exact checks of the fixed-generator construction (Python 3.10+).

Run this standalone file without ``-O``; it uses only the standard library and
normally finishes in a few seconds. The toy mortality check covers the stated
finite boxes, and the compiler checks use exact integers and rational numbers.
The eight-register test checks the 960-generator upper-bound construction with
a deliberately maximal-cost toy instruction table. It is not Korec's universal
table and does not establish universality or prove termination outside the boxes.
"""

from dataclasses import dataclass
from fractions import Fraction
from itertools import product
from math import gcd, prod


PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)


@dataclass(frozen=True)
class Branch:
    source: str
    residue: int
    modulus: int
    target: str
    ratio: Fraction


@dataclass(frozen=True)
class CT:
    a: int
    m: int
    b: int
    n: int

    def __post_init__(self):
        assert 0 <= self.a < self.m and 0 <= self.b < self.n
        assert (self.a - self.b) % gcd(self.m, self.n)

    def __call__(self, z):
        if (z - self.a) % self.m == 0:
            return self.b + (z - self.a) // self.m * self.n
        if (z - self.b) % self.n == 0:
            return self.a + (z - self.b) // self.n * self.m
        return z


class Wrapper:
    def __init__(
        self,
        registers,
        program,
        parameter,
        start='u0',
        input_reg=0,
        prime_assignment=None,
    ):
        self.r = registers
        self.program = program
        self.e = parameter
        self.start = start
        self.input_reg = input_reg
        self.p = tuple(prime_assignment or PRIMES[: registers + 4])
        assert len(self.p) == registers + 4
        assert len(set(self.p)) == len(self.p)
        assert all(p >= 2 and all(p % d for d in range(2, p)) for p in self.p)
        self.F, self.N, self.C, self.H = range(registers, registers + 4)
        self.cleared = list(range(registers)) + [self.F, self.C]
        self.clear_states = [f'clear{i}' for i in self.cleared]
        self.states = (
            list(program) + self.clear_states + ['load', 'copy1', 'copy2', 'advance']
        )
        self.index = {name: i for i, name in enumerate(self.states)}
        self.M = 1 << (2 * len(self.states) - 1).bit_length()
        self.branches = self.compile_branches()
        self.cts = [self.compile_ct(b) for b in self.branches]
        self.B = CT(0, 2, 1, 2)

    def step(self, state, counters):
        c = list(counters)
        if state in self.program:
            instr = self.program[state]
            if instr[0] == 'halt':
                return None
            if c[self.F] == 0:
                target = 'advance'
            else:
                c[self.F] -= 1
                op, reg, *targets = instr
                if op == 'inc':
                    c[reg] += 1
                    target = targets[0]
                elif op == 'dec':
                    c[reg] = max(c[reg] - 1, 0)
                    target = targets[0]
                elif op == 'test':
                    target = targets[0] if c[reg] == 0 else targets[1]
                elif op == 'dectest':
                    target = targets[0] if c[reg] == 0 else targets[1]
                    c[reg] = max(c[reg] - 1, 0)
                else:
                    raise AssertionError(op)
        elif state in self.clear_states:
            j = self.clear_states.index(state)
            reg = self.cleared[j]
            if c[reg] > 0:
                c[reg] -= 1
                target = state
            else:
                target = (
                    self.clear_states[j + 1] if j + 1 < len(self.cleared) else 'load'
                )
        elif state == 'load':
            c[self.input_reg] += self.e
            target = 'copy1'
        elif state == 'copy1':
            if c[self.N] > 0:
                c[self.N] -= 1
                c[self.F] += 1
                c[self.C] += 1
                target = state
            else:
                target = 'copy2'
        elif state == 'copy2':
            if c[self.C] > 0:
                c[self.C] -= 1
                c[self.N] += 1
                target = state
            else:
                target = self.start
        elif state == 'advance':
            c[self.N] += 1
            target = self.clear_states[0]
        else:
            raise AssertionError(state)
        c[self.H] += 1
        return target, tuple(c)

    def compile_branches(self):
        out = []
        clock = self.p[self.H]

        def emit(state, residue, modulus, target, ratio):
            out.append(Branch(state, residue, modulus, target, Fraction(ratio) * clock))

        def zero_positive(state, reg, zero_target, pos_target, pos_ratio):
            p = self.p[reg]
            for residue in range(1, p):
                emit(state, residue, p, zero_target, 1)
            emit(state, 0, p, pos_target, pos_ratio)

        for state, instr in self.program.items():
            if instr[0] == 'halt':
                continue
            fuel = self.p[self.F]
            for residue in range(1, fuel):
                emit(state, residue, fuel, 'advance', 1)
            op, reg, *targets = instr
            p = self.p[reg]
            if op == 'inc':
                emit(state, 0, fuel, targets[0], Fraction(p, fuel))
                continue
            for j in range(p):
                positive = j == 0
                target = targets[0] if op == 'dec' or not positive else targets[1]
                decrement = positive and op in ('dec', 'dectest')
                emit(
                    state,
                    fuel * j,
                    fuel * p,
                    target,
                    Fraction(1, fuel * (p if decrement else 1)),
                )
        for j, state in enumerate(self.clear_states):
            reg = self.cleared[j]
            target = self.clear_states[j + 1] if j + 1 < len(self.cleared) else 'load'
            zero_positive(state, reg, target, state, Fraction(1, self.p[reg]))
        emit('load', 0, 1, 'copy1', self.p[self.input_reg] ** self.e)
        zero_positive(
            'copy1',
            self.N,
            'copy2',
            'copy1',
            Fraction(self.p[self.F] * self.p[self.C], self.p[self.N]),
        )
        zero_positive(
            'copy2',
            self.C,
            self.start,
            'copy2',
            Fraction(self.p[self.N], self.p[self.C]),
        )
        emit('advance', 0, 1, self.clear_states[0], self.p[self.N])
        return out

    def compile_ct(self, branch):
        r2 = branch.ratio * branch.residue
        d2 = branch.ratio * branch.modulus
        assert r2.denominator == d2.denominator == 1
        assert 0 <= r2 < d2
        return CT(
            2 * self.index[branch.source] + self.M * branch.residue,
            self.M * branch.modulus,
            2 * self.index[branch.target] + 1 + self.M * int(r2),
            self.M * int(d2),
        )

    def payload(self, counters, label=1):
        assert gcd(abs(label), prod(self.p)) == 1 and label
        return label * prod(p**c for p, c in zip(self.p, counters, strict=True))

    def code(self, state, payload, side=0):
        return 2 * self.index[state] + side + self.M * payload


def check_compiler(machine, core_samples=None):
    checks = 0
    if core_samples is None:
        core_samples = tuple(product(range(2), repeat=machine.r + 3))
    else:
        core_samples = tuple(core_samples)
    for branch, transposition in zip(machine.branches, machine.cts, strict=True):
        for t in range(-3, 4):
            x = branch.residue + branch.modulus * t
            y = branch.ratio * x
            assert y.denominator == 1
            source = machine.code(branch.source, x)
            target = machine.code(branch.target, int(y), 1)
            assert transposition(source) == target
            assert transposition(target) == source
            checks += 2
    for state in machine.states:
        for core in core_samples:
            for h in (0, 2):
                counters = core + (h,)
                step = machine.step(state, counters)
                for label in (1, -1, 41, -41):
                    x = machine.payload(counters, label)
                    source = machine.code(state, x)
                    hits = [t(source) for t in machine.cts if t(source) != source]
                    if step is None:
                        assert not hits
                    else:
                        target_state, target_counters = step
                        target = machine.code(
                            target_state, machine.payload(target_counters, label)
                        )
                        assert len(hits) == 1
                        assert machine.B(hits[0]) == target
                        assert target_counters[machine.H] == h + 1
                    checks += 1
        zero_codes = {
            machine.code(s, 0, side) for s in machine.states for side in (0, 1)
        }
        for side in (0, 1):
            z = machine.code(state, 0, side)
            assert all(t(z) in zero_codes for t in machine.cts + [machine.B])
            checks += 1
    for residue in range(2 * len(machine.states), machine.M):
        assert all(t(residue) == residue for t in machine.cts)
        assert machine.B(residue) >= 2 * len(machine.states)
        checks += 1
    return checks


def main():
    if not __debug__:
        raise RuntimeError(
            'Run this evidence file without -O: its checks use assertions.'
        )
    halting = {
        'u0': ('dectest', 0, 'halt', 'u0'),
        'u1': ('inc', 1, 'u0'),
        'halt': ('halt',),
    }
    configs = 0
    longest = 0
    for parameter in range(6):
        machine = Wrapper(2, halting, parameter)
        for state in machine.states:
            for core in product(range(3), repeat=5):
                current = state, core + (0,)
                for steps in range(10000):
                    successor = machine.step(*current)
                    if successor is None:
                        break
                    current = successor
                else:
                    raise AssertionError((parameter, state, core))
                configs += 1
                longest = max(longest, steps)
    compiler_checks = sum(
        check_compiler(Wrapper(2, halting, e)) for e in (0, 1, 3, 17, 1000)
    )
    compiler_checks += check_compiler(
        Wrapper(2, halting, 17, prime_assignment=(3, 5, 2, 11, 7, 13))
    )
    forever = Wrapper(2, {'u0': ('inc', 0, 'u0'), 'halt': ('halt',)}, 7)
    current = forever.clear_states[0], (0,) * 6
    for _ in range(10000):
        current = forever.step(*current)
        assert current is not None
    assert current[1][forever.H] == 10000
    maximum_program = {f'u{i}': ('test', 7, f'u{i}', f'u{i}') for i in range(32)}
    maximum_program['halt'] = ('halt',)
    cap = Wrapper(
        8,
        maximum_program,
        17,
        input_reg=1,
        prime_assignment=(3, 5, 7, 11, 13, 17, 19, 23, 2, 31, 29, 37),
    )
    assert len(cap.states) == 47
    assert cap.M == 128
    assert len(cap.cts) + 1 == 960
    core_samples = [(0,) * 11, (1,) * 11]
    core_samples.extend(tuple(int(i == j) for i in range(11)) for j in range(11))
    cap_checks = check_compiler(cap, core_samples)
    print(
        f'PASS: {configs} arbitrary toy configurations halted; maximum {longest} steps.'
    )
    print(
        f'PASS: {compiler_checks} signed-payload, zero-payload, guard, and CT checks.'
    )
    print('PASS: nonhalting toy prefix has 10000 distinct clock values.')
    print(
        f'PASS: eight-register maximum-cost shape gives exactly 960 CTs; {cap_checks} exact checks.'
    )
    print(
        'These finite checks do not establish universality or replace the all-configuration proof.'
    )


if __name__ == '__main__':
    main()
