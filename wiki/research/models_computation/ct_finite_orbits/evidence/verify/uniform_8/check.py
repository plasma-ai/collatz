#!/usr/bin/env python3
"""Independent finite attacks on the frozen eight-transposition construction.

Subject: assets/eight_generators.txt, frozen 2026-11-05 15:25:22 UTC.
Run from any directory: python3 <path-to-this-file>/check.py
Also run with python3 -O. Standard library only; expected runtime: seconds.

This parses the subject's row table, then compares counter execution with a
separate arithmetic mask specification. Further finite checks attack guard
overlap, invariant preservation, oversized masks, borrow synchronization and
the arithmetic-progression compiler, including signed residual labels.
These finite checks do not prove the infinite claims; report.md supplies the
mathematical examination. --fault deliberately corrupts a specific obligation
and must exit nonzero. No author implementation or cached output is used.
"""

from __future__ import annotations

import argparse
import ast
import itertools
import math
import re
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path


COORDS = tuple("D Y Z W Q U V B K E T".split())
SUBJECT = Path(__file__).with_name("assets") / "eight_generators.txt"


def need(condition: bool, detail: object) -> None:
    if not condition:
        raise ValueError(str(detail))


def expression(text: str, env: dict[str, int]) -> int:
    def walk(node: ast.AST) -> int:
        if isinstance(node, ast.Constant) and type(node.value) is int:
            return node.value
        if isinstance(node, ast.Name) and node.id in env:
            return env[node.id]
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            return -walk(node.operand)
        if isinstance(node, ast.BinOp):
            left, right = walk(node.left), walk(node.right)
            if isinstance(node.op, ast.Add):
                return left + right
            if isinstance(node.op, ast.Sub):
                return left - right
            if isinstance(node.op, ast.Mult):
                return left * right
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "max"
            and not node.keywords
        ):
            return max(walk(arg) for arg in node.args)
        raise ValueError(f"Unsupported arithmetic: {text}")

    return walk(ast.parse(text, mode="eval").body)


def split_commas(text: str) -> list[str]:
    depth = 0
    start = 0
    result = []
    for index, char in enumerate(text):
        if char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
        elif char == "," and depth == 0:
            result.append(text[start:index].strip())
            start = index + 1
        need(depth >= 0, "Unbalanced row expression")
    need(depth == 0, "Unbalanced row expression")
    return [*result, text[start:].strip()]


@dataclass(frozen=True)
class Row:
    name: str
    guards: tuple[tuple[str, str, int], ...]
    delta: tuple[int, ...]

    def enabled(self, state: tuple[int, ...]) -> bool:
        for coord, relation, bound in self.guards:
            value = state[COORDS.index(coord)]
            if (relation == "=" and value != bound) or (
                relation == ">=" and value < bound
            ):
                return False
        return True

    def step(self, state: tuple[int, ...]) -> tuple[int, ...]:
        target = tuple(x + dx for x, dx in zip(state, self.delta, strict=True))
        need(min(target) >= 0, (self.name, state, target))
        return target


def rows(text: str, mask: int, denominator: int, fault: str) -> tuple[Row, ...]:
    height = mask.bit_length() - 1
    reserve = 4 * (height + 2) * (mask + 2)
    env = {"M": mask, "d": denominator, "L": reserve * (denominator + 1)}
    result = []
    for line in text.splitlines():
        if not line.startswith("| "):
            continue
        columns = [col.strip() for col in line.strip("|").split("|")]
        if len(columns) != 3 or columns[0] in {"row", "---"}:
            continue
        name, guard_text, update_text = columns
        guards = []
        for term in split_commas(guard_text):
            match = re.fullmatch(r"([A-Z])(>=|=)(.+)", term)
            need(match is not None, term)
            if match is None:
                raise ValueError(term)
            coord, relation, bound = match.groups()
            guards.append((coord, relation, expression(bound, env)))
        delta = dict.fromkeys(COORDS, 0)
        delta["T"] = 1
        for term in split_commas(update_text):
            match = re.fullmatch(r"([A-Z])([+-])(.+)", term)
            need(match is not None, term)
            if match is None:
                raise ValueError(term)
            coord, sign, amount = match.groups()
            delta[coord] = (1 if sign == "+" else -1) * expression(amount, env)
        if fault == "clock":
            delta["T"] = 0
        result.append(Row(name, tuple(guards), tuple(delta[c] for c in COORDS)))
    need(
        tuple(row.name for row in result)
        == ("halve", "scan", "wrap", "mask", "restore", "grow", "restart"),
        "The frozen subject does not have the expected seven named rows",
    )
    return tuple(result)


def invariants(state: tuple[int, ...]) -> tuple[int, int, int]:
    values = dict(zip(COORDS, state, strict=True))
    return (
        values["B"] + values["Y"],
        values["K"] - values["Y"] - values["W"] - values["V"],
        values["U"] + values["V"],
    )


def canonical(mask: int, denominator: int, value: int, data: int) -> tuple[int, ...]:
    reserve = 4 * (mask.bit_length() + 1) * (mask + 2)
    return (
        data,
        mask + 1,
        (value - mask) // 2,
        0,
        0,
        denominator - 1,
        0,
        0,
        2 * mask + 1,
        reserve * data,
        7,
    )


def macro(rows_: tuple[Row, ...], state: tuple[int, ...], cap: int):
    for elapsed in range(cap):
        enabled = [row for row in rows_ if row.enabled(state)]
        need(len(enabled) <= 1, ("overlapping intended guards", state, enabled))
        if not enabled:
            return None, state, elapsed
        row = enabled[0]
        state = row.step(state)
        if row.name == "restart":
            return "restart", state, elapsed + 1
    raise ValueError(f"Macro step cap {cap} exhausted; no termination certified")


def check_rows_and_macros(text: str, fault: str) -> str:
    macros = 0
    corners = 0
    for mask in range(2, 32, 2):
        for denominator in range(1, 10):
            table = rows(text, mask, denominator, fault)
            reserve = 4 * (mask.bit_length() + 1) * (mask + 2)
            for row in table:
                need(invariants(row.delta) == (0, 0, 0), ("invariant", row))
                expected_sum = (
                    reserve * (denominator + 1) + 1 if row.name == "grow" else 0
                )
                need(sum(row.delta) == expected_sum, ("sum", row))
                need(row.delta[-1] == 1, ("clock", row))
                minimum = dict.fromkeys(COORDS, 0)
                for coord, _, bound in row.guards:
                    minimum[coord] = max(minimum[coord], bound)
                state = tuple(minimum[c] for c in COORDS)
                need(row.enabled(state), ("empty box", row.name))
                row.step(state)
                if row.name in {"grow", "restart"}:
                    need(invariants(state) == (mask + 1, mask, denominator - 1), row)
            for value in range(mask, 2 * mask + 1, 2):
                for data in range(1, 11):
                    accepted = next(
                        (
                            shift
                            for shift in range(value.bit_length())
                            if (value >> shift) & 1
                            and (denominator + shift) * data % denominator == 0
                        ),
                        None,
                    )
                    status, target, _ = macro(
                        table,
                        canonical(mask, denominator, value, data),
                        20 * (mask + 2) * (data + 1),
                    )
                    if accepted is None:
                        need(status is None, (mask, denominator, value, data, target))
                    else:
                        new_data = (denominator + accepted) * data // denominator
                        new_value = mask + (value >> accepted) - 1
                        expected = canonical(mask, denominator, new_value, new_data)
                        need(
                            status == "restart",
                            (mask, denominator, value, data, target),
                        )
                        need(target[:9] == expected[:9], (target, expected))
                        need(target[9] >= reserve * new_data, ("reserve", target))
                    macros += 1
            for extra in (2, 4, 10):
                state = canonical(mask, denominator, 2 * mask + extra, 3)
                status, target, _ = macro(table, state, 1000 * (mask + 1))
                need(
                    status is None,
                    ("oversized mask restarted", mask, denominator, target),
                )
                need(target[7] == 0 and target[2] > 0, ("oversized endpoint", target))
    for mask, denominator in itertools.product((2, 4, 6), (1, 2, 3, 5, 8)):
        table = rows(text, mask, denominator, fault)
        for y, w, v, d, z, q, e in itertools.product(
            range(mask + 2),
            range(3),
            range(denominator),
            (0, 1),
            (0, 1),
            (0, 1),
            sorted({0, 1, 3, 4, 5, mask, mask + 1}),
        ):
            state = (
                d,
                y,
                z,
                w,
                q,
                denominator - 1 - v,
                v,
                mask + 1 - y,
                mask + y + w + v,
                e,
                0,
            )
            need(sum(row.enabled(state) for row in table) <= 1, state)
            corners += 1
    need(
        macros == 12150 and corners == 50160, ("incomplete case grids", macros, corners)
    )
    return f"{macros} macro cases; {corners} intended-sector guard corners"


def no_decomposition(genuine: tuple[int, ...], allowed: tuple[int, ...]) -> bool:
    height = max(genuine)
    reachable = {(0, 0)}
    for total in range(height + 1):
        for used in range(height + 1):
            if (total, used) not in reachable:
                continue
            for step in allowed:
                if total + step <= height:
                    reachable.add((total + step, used + 1))
    return all(
        (bit, used) not in reachable for bit in genuine for used in range(2, height + 1)
    )


def check_shadow(fault: str) -> str:
    configurations = (
        ((6, 7), (4, 6, 7)),
        ((7, 10), (4, 7, 10)),
        ((11, 16), (6, 11, 16)),
        ((13, 22), (8, 13, 22)),
    )
    steps = 0
    accepted = 0
    for genuine, allowed in configurations:
        need(
            no_decomposition(genuine, allowed),
            "bad independently chosen shadow fixture",
        )
        mask = sum(1 << bit for bit in genuine)
        initials = (mask, mask + 2, 2 * mask - 2, 2 * mask, 4 * mask + 6)
        for word in itertools.product(allowed, repeat=6):
            for initial in initials:
                value = initial
                copies: list[set[int]] = []
                stable = False
                for shift in word:
                    positions = [bit for copy in copies for bit in copy]
                    need(
                        len(positions) == len(set(positions)),
                        ("shadow collision", word),
                    )
                    shadow = sum(1 << bit for bit in positions)
                    for candidate in allowed:
                        need(
                            (shadow >> candidate) & 1 == (mask >> candidate) & 1
                            or not copies,
                            ("old allowed bit", genuine, allowed, word),
                        )
                    error = shadow - value
                    is_accepted = bool((value >> shift) & 1)
                    new_value = mask + (value >> shift) - (0 if fault == "reset" else 1)
                    if is_accepted:
                        need(
                            new_value % 2 == 0,
                            ("restart parity", mask, value, shift, new_value),
                        )
                        accepted += 1
                        if error in (1, 2):
                            no_borrow = shadow % (1 << shift) >= error
                            need(
                                no_borrow == (shift in genuine),
                                ("borrow classification", word),
                            )
                            if stable:
                                need(
                                    shift in genuine, ("genuine acceptance lost", word)
                                )
                            stable = no_borrow
                    else:
                        stable = False
                    new_copies = [
                        {bit - shift for bit in copy if bit >= shift} for copy in copies
                    ]
                    new_copies.append(set(genuine))
                    new_shadow = sum(1 << bit for copy in new_copies for bit in copy)
                    need(new_shadow == mask + (shadow >> shift), ("shadow floor", word))
                    if fault != "reset":
                        new_error = new_shadow - new_value
                        need(
                            abs(new_error)
                            <= 1 + (abs(error) + (1 << shift) - 1) // (1 << shift),
                            ("error contraction", word),
                        )
                    copies, value = new_copies, new_value
                    steps += 1
    need(steps == 4 * 3**6 * 5 * 6, ("incomplete shadow words", steps))
    return f"{steps} shadow steps; {accepted} accepted-bit probes"


def crt(tests: list[tuple[int, int]]) -> tuple[int, int]:
    modulus = math.prod(mod for _, mod in tests)
    residue = (
        sum(
            rem * (modulus // mod) * pow(modulus // mod, -1, mod)
            for rem, mod in tests
            if mod > 1
        )
        % modulus
    )
    return residue, modulus


def decode(value: int, bases: tuple[int, ...]) -> tuple[int, tuple[int, ...]]:
    need(value != 0, "zero has no whole-base decomposition")
    exponents = []
    for base in bases:
        exponent = 0
        while value % base == 0:
            value //= base
            exponent += 1
        exponents.append(exponent)
    return value, tuple(exponents)


def check_compiler(fault: str) -> str:
    primes = (2, 3, 5)
    exponent = math.lcm(*(prime - 1 for prime in primes))
    bases = tuple(prime**exponent for prime in primes)
    guards = (("=", 0), ("=", 1), ("=", 2), (">=", 1), (">=", 2))
    labels = (-77, -25, -7, -1, 1, 2, 3, 5, 6, 7, 10, 11, 15, 25, 30, 77)
    probes = 0
    selected = 0
    for box in itertools.product(guards, repeat=3):
        tests = []
        for (relation, bound), prime, base in zip(box, primes, bases, strict=True):
            if relation == "=":
                tests.append(
                    (base**bound, base**bound * (1 if fault == "exact" else prime))
                )
            else:
                tests.append((0, base**bound))
        residue, modulus = crt(tests)
        delta = tuple(
            -bound if index < 2 else 1 for index, (_, bound) in enumerate(box)
        )
        multiplier = math.prod(
            Fraction(base) ** change for base, change in zip(bases, delta, strict=True)
        )
        target_residue, target_modulus = multiplier * residue, multiplier * modulus
        need(
            target_residue.denominator == target_modulus.denominator == 1,
            "nonintegral target class",
        )
        need(0 <= target_residue < target_modulus, "noncanonical target class")
        for counters in itertools.product(range(4), repeat=3):
            truth = all(
                c == bound if relation == "=" else c >= bound
                for c, (relation, bound) in zip(counters, box, strict=True)
            )
            for label in labels:
                value = label * math.prod(
                    base**c for base, c in zip(bases, counters, strict=True)
                )
                need(decode(value, bases) == (label, counters), "bad residual fixture")
                chosen = value % modulus == residue
                need(
                    not chosen or truth,
                    ("unsound exact/lower test", box, counters, label),
                )
                if label == 1:
                    need(
                        chosen == truth, ("incomplete residual-one test", box, counters)
                    )
                if chosen:
                    target = multiplier * value
                    need(target.denominator == 1, "nonintegral branch image")
                    need(
                        decode(target.numerator, bases)
                        == (
                            label,
                            tuple(
                                c + change
                                for c, change in zip(counters, delta, strict=True)
                            ),
                        ),
                        "wrong decoded translation",
                    )
                    parameter = (value - residue) // modulus
                    need(
                        2 * target + 1
                        == 2 * target_residue + 1 + 2 * target_modulus * parameter,
                        "canonical transposition changed its pairing parameter",
                    )
                    selected += 1
                probes += 1
    need(probes == 5**3 * 4**3 * len(labels), ("incomplete compiler grid", probes))
    for count in range(1, 11):
        for payload in range(-40, 41):
            matches = [
                j
                for j in range(count - (1 if fault == "bridge" else 0))
                if payload % count == j
            ]
            need(len(matches) == 1, ("bridge partition", count, payload, matches))
    return f"{probes} signed/residual compiler probes; {selected} selected edges; bridge counts 1..10"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--fault", choices=("clock", "reset", "exact", "bridge"), default=""
    )
    arguments = parser.parse_args()
    text = SUBJECT.read_text()
    groups = (
        (
            "row table, macro semantics, reserve and guards",
            lambda: check_rows_and_macros(text, arguments.fault),
        ),
        ("independent shifted-bit shadow", lambda: check_shadow(arguments.fault)),
        (
            "canonical compiler and signed residuals",
            lambda: check_compiler(arguments.fault),
        ),
    )
    failed = False
    for name, operation in groups:
        try:
            result = operation()
        except (ValueError, ArithmeticError) as error:
            print(f"[FAIL] {name}: {error}")
            failed = True
        else:
            print(f"[ok] {name}: {result}")
    if not failed:
        print(
            "All finite attacks passed; infinite claims require the report's mathematical argument."
        )
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
