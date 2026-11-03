"""Independent finite diagnostics for the frozen 960-generator reduction.

Run with Python 3. The U32 instruction table is transcribed from Korec (1996),
Figure 1, printed page 269. Its universality is assumed, not checked here.
The assertions supplement the report's universal arguments; they do not decide
mortality and do not prove the external universality theorem.
"""

import argparse
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
import json
from pathlib import Path

if not __debug__:
    raise RuntimeError("Assertion-disabled execution is not supported")


# Registers R0,...,R7,F,N,C,H, respectively.
PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 2, 31, 29, 37)
F, N, C, H = 8, 9, 10, 11
M = 128
STOP = 32
RESET = tuple(range(33, 43))
RESET_REGISTERS = tuple(range(8)) + (F, C)
LOAD, COPY1, COPY2, ADV = 43, 44, 45, 46


# q1,...,q32. I and D have one successor. T has (zero, positive).
# State numbers in this transcription are one-based; 33 denotes Stop.
U32 = (
    ("T", 1, 6, 2), ("D", 1, 3), ("I", 7, 1),
    ("T", 5, 7, 5), ("D", 5, 6), ("I", 6, 4),
    ("T", 6, 4, 8), ("D", 6, 9), ("I", 5, 10),
    ("T", 7, 13, 11), ("D", 7, 12), ("I", 1, 7),
    ("T", 6, 1, 14), ("T", 4, 16, 15), ("D", 4, 1),
    ("T", 5, 23, 17), ("D", 5, 18), ("T", 5, 27, 19),
    ("D", 5, 20), ("T", 5, 30, 21), ("D", 5, 22),
    ("I", 4, 16), ("T", 2, 25, 24), ("D", 2, 32),
    ("T", 0, 32, 26), ("D", 0, 1), ("T", 3, 29, 28),
    ("D", 3, 32), ("I", 0, 1), ("I", 2, 31),
    ("I", 3, 32), ("T", 4, 33, 15),
)


@dataclass(frozen=True)
class Letter:
    a: int
    m: int
    b: int
    d: int

    def apply(self, z):
        if (z - self.a) % self.m == 0:
            return self.b + self.d * ((z - self.a) // self.m)
        if (z - self.b) % self.d == 0:
            return self.a + self.m * ((z - self.b) // self.d)
        return z


def build_letters(n):
    by_state = {i: [] for i in range(47)}

    def add(i, j, r, modulus, multiplier):
        multiplier = Fraction(multiplier)
        image_r, image_m = multiplier * r, multiplier * modulus
        assert image_r.denominator == image_m.denominator == 1
        letter = Letter(2 * i + M * r, M * modulus,
                        2 * j + 1 + M * int(image_r), M * int(image_m))
        assert 0 <= letter.a < letter.m
        assert 0 <= letter.b < letter.d
        assert letter.a % 2 == 0 and letter.b % 2 == 1
        assert letter.m % 2 == letter.d % 2 == 0
        assert multiplier != 1
        by_state[i].append(letter)

    for state, (kind, register, *successors) in enumerate(U32):
        p = PRIMES[register]
        add(state, ADV, 1, 2, 37)
        if kind == "I":
            add(state, successors[0] - 1, 0, 2, Fraction(37 * p, 2))
        else:
            for j in range(p):
                if kind == "T":
                    target = successors[1 if j == 0 else 0] - 1
                    multiplier = Fraction(37, 2)
                else:
                    target = successors[0] - 1
                    multiplier = Fraction(37, 2 * (p if j == 0 else 1))
                add(state, target, 2 * j, 2 * p, multiplier)

    for index, (state, register) in enumerate(zip(RESET, RESET_REGISTERS)):
        p = PRIMES[register]
        target = RESET[index + 1] if index + 1 < len(RESET) else LOAD
        add(state, state, 0, p, Fraction(37, p))
        for r in range(1, p):
            add(state, target, r, p, 37)

    add(LOAD, COPY1, 0, 1, 37 * 5 ** n)
    add(COPY1, COPY1, 0, 31, Fraction(37 * 2 * 29, 31))
    for r in range(1, 31):
        add(COPY1, COPY2, r, 31, 37)
    add(COPY2, COPY2, 0, 29, Fraction(37 * 31, 29))
    for r in range(1, 29):
        add(COPY2, 0, r, 29, 37)
    add(ADV, RESET[0], 0, 1, 37 * 31)

    transitions = [letter for letters in by_state.values() for letter in letters]
    t = 960 - len(transitions)
    assert t >= 1
    bridges = [Letter(2 * j, 2 * t, 2 * j + 1, 2 * t) for j in range(t)]
    assert len(transitions) == 561
    assert t == 399
    assert len(set(transitions + bridges)) == 960
    return by_state, transitions, bridges


def decode(payload):
    assert payload != 0
    residual = payload
    registers = []
    for p in PRIMES:
        exponent = 0
        while residual % p == 0:
            residual //= p
            exponent += 1
        registers.append(exponent)
    return tuple(registers), residual


def encode(registers, label):
    payload = label
    for p, exponent in zip(PRIMES, registers):
        payload *= p ** exponent
    return payload


def semantic_step(state, registers, n):
    if state == STOP:
        return None
    values = list(registers)
    values[H] += 1
    if state < 32:
        if values[F] == 0:
            return ADV, tuple(values)
        values[F] -= 1
        kind, register, *successors = U32[state]
        if kind == "T":
            target = successors[1 if values[register] > 0 else 0] - 1
        else:
            target = successors[0] - 1
            if kind == "I":
                values[register] += 1
            else:
                values[register] = max(0, values[register] - 1)
    elif state in RESET:
        index = RESET.index(state)
        register = RESET_REGISTERS[index]
        if values[register] > 0:
            values[register] -= 1
            target = state
        else:
            target = RESET[index + 1] if index + 1 < len(RESET) else LOAD
    elif state == LOAD:
        values[1] += n
        target = COPY1
    elif state == COPY1:
        if values[N] > 0:
            values[N] -= 1
            values[F] += 1
            values[C] += 1
            target = COPY1
        else:
            target = COPY2
    elif state == COPY2:
        if values[C] > 0:
            values[C] -= 1
            values[N] += 1
            target = COPY2
        else:
            target = 0
    else:
        assert state == ADV
        values[N] += 1
        target = RESET[0]
    return target, tuple(values)


def run_checks(output_directory):
    checked_sources = checked_class_pairs = checked_exceptional = 0
    for n in (0, 1, 7):
        by_state, transitions, bridges = build_letters(n)
        all_letters = transitions + bridges
        payloads = set(range(-512, 513)) - {0}
        for k in range(len(PRIMES)):
            for exponent in (1, 2, 3):
                registers = [0] * len(PRIMES)
                registers[k] = exponent
                for fuel in (0, 1, 2):
                    registers[F] = fuel
                    for label in (-41, -1, 1, 41):
                        payloads.add(encode(registers, label))
        for payload in payloads:
            registers, label = decode(payload)
            assert encode(registers, label) == payload
            for state in range(47):
                z = 2 * state + M * payload
                images = [letter.apply(z) for letter in by_state[state]
                          if letter.apply(z) != z]
                step = semantic_step(state, registers, n)
                if step is None:
                    assert not images
                else:
                    target, target_registers = step
                    target_payload = encode(target_registers, label)
                    assert images == [2 * target + 1 + M * target_payload]
                checked_sources += 1
        for letter in transitions:
            for parameter in (-19, -2, -1, 0, 1, 2, 19):
                left = letter.a + letter.m * parameter
                right = letter.b + letter.d * parameter
                assert letter.apply(left) == right
                assert letter.apply(right) == left
                state = (left % M) // 2
                target = (right % M) // 2
                payload = (left - 2 * state) // M
                target_payload = (right - 2 * target - 1) // M
                if payload:
                    registers, label = decode(payload)
                    target_registers, target_label = decode(target_payload)
                    assert target_label == label
                    assert semantic_step(state, registers, n) == (target, target_registers)
                else:
                    assert target_payload == 0
                checked_class_pairs += 1
        for z in range(94):
            assert all(0 <= letter.apply(z) < 94 for letter in all_letters)
            checked_exceptional += 1
        for payload in (-1000, -2, -1, 0, 1, 2, 1000):
            for residue in range(94, M):
                z = residue + M * payload
                assert all(letter.apply(z) == z for letter in transitions)
                changed = [letter.apply(z) for letter in bridges if letter.apply(z) != z]
                assert changed == [z + (1 if z % 2 == 0 else -1)]
                checked_exceptional += 1
        for z in range(-4000, 4001):
            changed = [letter.apply(z) for letter in bridges if letter.apply(z) != z]
            assert changed == [z + (1 if z % 2 == 0 else -1)]

    result = {
        "parameters_checked": [0, 1, 7],
        "instruction_types": dict(Counter(instruction[0] for instruction in U32)),
        "U32_letters": sum(2 if kind == "I" else 1 + PRIMES[reg]
                            for kind, reg, *_ in U32),
        "transition_letters": 561,
        "bridge_restrictions": 399,
        "total_distinct_letters": 960,
        "semantic_source_checks": checked_sources,
        "class_pair_checks": checked_class_pairs,
        "exceptional_vertex_checks": checked_exceptional,
        "padding_integer_checks": 3 * 8001,
        "result": "all assertions passed",
        "scope": "finite diagnostics, not universality or mortality proof",
    }
    output_directory.mkdir(parents=True, exist_ok=True)
    output = output_directory / "check_output.json"
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir", type=Path,
        default=Path(__file__).resolve().parent / "output",
        help="Directory for generated check_output.json (default: sibling output/).",
    )
    run_checks(parser.parse_args().output_dir)
