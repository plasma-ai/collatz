#!/usr/bin/env python3
"""Independent checker for the base-3/2 five-state halving realizer.

Exit 0 means that every named baseline predicate P0--P7 and every mutation
control passed.  The implementation deliberately rebuilds the transition
tables from the arithmetic law; it does not import the route probe utility.
All arithmetic is exact (integers and fractions.Fraction).
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import subprocess
import sys
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path


FILED_REL = Path(
    "collatz/research/spine_potential/g1_tower_kill_l527/routes/afs_tape_dichotomy/evidence/util/transition_table.tsv"
)
CARRIES = (0, 1, 2)
DIGITS = (0, 1, 2)


class CheckFailure(AssertionError):
    def __init__(self, predicate: str, detail: str):
        self.predicate = predicate
        self.detail = detail
        super().__init__(f"{predicate}: {detail}")


def require(predicate: str, condition: bool, detail: str) -> None:
    if not condition:
        raise CheckFailure(predicate, detail)


def digits(n: int) -> tuple[int, ...]:
    """Canonical base-3/2 digits, least significant first."""
    require("INPUT", n >= 0, f"negative integer {n}")
    out: list[int] = []
    while n:
        a = (2 * n) % 3
        out.append(a)
        n = (2 * n - a) // 3
    return tuple(out)


def value(word: tuple[int, ...] | list[int]) -> Fraction:
    r = Fraction(3, 2)
    return sum((Fraction(a, 2) * r**k for k, a in enumerate(word)), Fraction())


def canonical_word(word: tuple[int, ...]) -> bool:
    return (not word) or (word[-1] != 0)


def double_step(c: int, a: int) -> tuple[int, int]:
    b = (2 * (a + c)) % 3
    numerator = 2 * c + 2 * a - b
    require("BUILD", numerator % 3 == 0, f"nonintegral double step {(c, a)}")
    return b, numerator // 3


def half_step(c: int, b: int) -> tuple[int, int]:
    a = (2 * b - c) % 3
    numerator = 2 * c + 2 * a - b
    require("BUILD", numerator % 3 == 0, f"nonintegral half step {(c, b)}")
    return a, numerator // 3


def build_tables() -> tuple[dict[tuple[int, int], tuple[int, int]], dict[tuple[int, int], tuple[int, int]]]:
    double = {(c, a): double_step(c, a) for c in CARRIES for a in DIGITS}
    half = {(c, b): half_step(c, b) for c in CARRIES for b in DIGITS}
    return double, half


DEFAULT_TERMINAL = {c: digits(c) for c in CARRIES}


def transition_tsv_bytes(
    double: dict[tuple[int, int], tuple[int, int]],
    half: dict[tuple[int, int], tuple[int, int]],
    terminal: dict[int, tuple[int, ...]] = DEFAULT_TERMINAL,
) -> bytes:
    """Serialize the rebuilt five-state presentation byte-for-byte."""
    buf = io.StringIO(newline="")
    writer = csv.writer(buf, delimiter="\t", lineterminator="\r\n")
    writer.writerow(["machine", "carry", "input_digit", "output_digit", "next_carry"])
    for name, table in (("double", double), ("half", half)):
        for c in CARRIES:
            for x in DIGITS:
                y, d = table[c, x]
                writer.writerow([name, c, x, y, d])
    writer.writerow(["double_terminal", 0, "eps", "eps", "accept"])
    writer.writerow(["double_terminal", 1, "eps", 2, "accept"])
    writer.writerow(["double_terminal", 2, "eps", 1, "terminal_aux"])
    writer.writerow(["double_terminal", "terminal_aux", "eps", 2, "accept"])
    writer.writerow(["half_terminal_inverse", 0, "eps", "eps", "accept"])
    # These rows intentionally use terminal, so the terminal mutation changes bytes.
    t1, t2 = terminal[1], terminal[2]
    if t1 == (2,):
        writer.writerow(["half_terminal_inverse", 1, 2, "eps", "accept"])
    else:
        writer.writerow(["half_terminal_inverse", 1, "".join(map(str, t1)), "eps", "accept"])
    if t2 == (1, 2):
        writer.writerow(["half_terminal_inverse", 2, 1, "eps", "terminal_aux"])
        writer.writerow(["half_terminal_inverse", "terminal_aux", 2, "eps", "accept"])
    else:
        writer.writerow(["half_terminal_inverse", 2, "".join(map(str, t2)), "eps", "accept"])
    return buf.getvalue().encode("ascii")


def locate_filed_table(explicit: Path | None) -> Path:
    if explicit is not None:
        return explicit
    starts = [Path.cwd().resolve(), Path(__file__).resolve().parent]
    for start in starts:
        for root in (start, *start.parents):
            candidate = root / FILED_REL
            if candidate.is_file():
                return candidate
    raise CheckFailure("P0_TABLE_FIDELITY", f"cannot locate {FILED_REL}")


def closure(table: dict[tuple[int, int], tuple[int, int]]) -> set[int]:
    reached, frontier = {0}, [0]
    while frontier:
        c = frontier.pop()
        for x in DIGITS:
            _, d = table[c, x]
            if d not in reached:
                reached.add(d)
                frontier.append(d)
    return reached


def p0_table_fidelity(double, half, filed: Path) -> dict:
    expected = transition_tsv_bytes(double, half)
    actual = filed.read_bytes()
    require(
        "P0_TABLE_FIDELITY",
        actual == expected,
        f"rebuilt bytes differ from {filed} (actual={len(actual)}, rebuilt={len(expected)})",
    )
    return {"bytes": len(actual), "rows": actual.count(b"\n") - 1}


def p1_invariant(double) -> dict:
    for (c, a), (b, d) in sorted(double.items()):
        require("P1_INVARIANT", b in DIGITS, f"output outside digit set at {(c, a)}: {b}")
        require("P1_INVARIANT", d in CARRIES, f"carry outside closure at {(c, a)}: {d}")
        require(
            "P1_INVARIANT",
            3 * d + b == 2 * (a + c),
            f"3c'+b != 2(a+c) at c={c}, a={a}: b={b}, c'={d}",
        )
    reached = closure(double)
    require("P1_INVARIANT", reached == set(CARRIES), f"reachable carries are {sorted(reached)}")
    return {"transitions": len(double), "reachable": sorted(reached)}


def p2_inversion(double, half) -> dict:
    for (c, a), (b, d) in sorted(double.items()):
        got = half[c, b]
        require(
            "P2_INVERSION",
            got == (a, d),
            f"half(c={c}, b={b})={got}, expected {(a, d)}",
        )
    return {"cases": len(double)}


def p3_canonical_congruence(double) -> dict:
    cases = 0
    for n_mod_3 in DIGITS:
        a = (2 * n_mod_3) % 3
        for c in CARRIES:
            b, _ = double[c, a]
            nprime = 2 * n_mod_3 + c
            require(
                "P3_CANONICAL_STEP",
                b == (2 * nprime) % 3,
                f"residue {n_mod_3}, carry {c}: b={b}, expected {(2*nprime)%3}",
            )
            cases += 1
    return {"residue_carry_cases": cases}


def trace_half(word: tuple[int, ...], initial: int, half) -> tuple[tuple[int, ...], int]:
    c = initial
    out: list[int] = []
    for b in word:
        a, c = half[c, b]
        out.append(a)
    return tuple(out), c


def p4_terminal(half, terminal=DEFAULT_TERMINAL) -> dict:
    require("P4_TERMINAL", terminal[0] == (), f"digits(0) mutated to {terminal[0]}")
    require("P4_TERMINAL", terminal[1] == (2,), f"digits(1) mutated to {terminal[1]}")
    require("P4_TERMINAL", terminal[2] == (1, 2), f"digits(2) mutated to {terminal[2]}")
    traces = {}
    for c in CARRIES:
        out, final = trace_half(terminal[c], c, half)
        require("P4_TERMINAL", final == 0, f"carry {c} terminal trace ends in {final}")
        require("P4_TERMINAL", out == (0,) * len(terminal[c]), f"carry {c} emits {out}")
        traces[str(c)] = {"input": terminal[c], "output": out, "final": final}
    return {"terminal_traces": traces, "realization_states": 5}


def inverse_accepts(
    word: tuple[int, ...],
    half,
    terminal=DEFAULT_TERMINAL,
    allow_trailing_zero: bool = False,
) -> list[tuple[int, tuple[int, ...]]]:
    c = 0
    out: list[int] = []
    accepted: list[tuple[int, tuple[int, ...]]] = []
    for k in range(len(word) + 1):
        suffix_ok = tuple(word[k:]) == terminal[c]
        output_ok = allow_trailing_zero or canonical_word(tuple(out))
        if suffix_ok and output_ok:
            accepted.append((k, tuple(out)))
        if k < len(word):
            a, c = half[c, word[k]]
            out.append(a)
    return accepted


def replay_word(word: tuple[int, ...], table, initial: int = 0) -> tuple[tuple[int, ...], int]:
    c = initial
    out: list[int] = []
    for x in word:
        y, c = table[c, x]
        out.append(y)
    return tuple(out), c


def p5_singleton(
    half,
    max_n: int,
    samples_per_band: int,
    orbit_steps: int,
    terminal=DEFAULT_TERMINAL,
    allow_trailing_zero: bool = False,
) -> dict:
    for n in range(max_n + 1):
        inp = digits(2 * n)
        accepted = inverse_accepts(inp, half, terminal, allow_trailing_zero)
        require(
            "P5_SINGLETON",
            len(accepted) == 1,
            f"n={n}: accepting splits={accepted}",
        )
        k, out = accepted[0]
        require("P5_SINGLETON", out == digits(n), f"n={n}: split {k}, output={out}")
        require(
            "P5_SINGLETON",
            value(inp) == 2 * value(out),
            f"n={n}: value identity fails at split {k}",
        )

    bands = (8, 16, 24, 32, 48, 64, 96, 128)
    size_count = 0
    for bits in bands:
        lo = 1 << (bits - 1)
        span = (1 << (bits - 1)) - 1
        for i in range(samples_per_band):
            n = lo + span * (2 * i + 1) // (2 * samples_per_band)
            n |= 1
            accepted = inverse_accepts(digits(2 * n), half, terminal)
            require("P5_SINGLETON", accepted == [(len(digits(n)), digits(n))], f"band n={n}: {accepted}")
            size_count += 1

    def T(x: int) -> int:
        return x // 2 if x % 2 == 0 else (3 * x + 1) // 2

    orbit_count = 0
    for seed in (27, 703, 26623):
        x = seed
        for _ in range(orbit_steps):
            if x % 2 == 0:
                accepted = inverse_accepts(digits(x), half, terminal)
                require(
                    "P5_SINGLETON",
                    accepted == [(len(digits(x // 2)), digits(x // 2))],
                    f"orbit seed={seed}, x={x}: {accepted}",
                )
                orbit_count += 1
            x = T(x)
    if samples_per_band == 25 and orbit_steps == 250:
        require("P5_SINGLETON", size_count == 200, f"probe size count {size_count}")
        require("P5_SINGLETON", orbit_count == 345, f"probe orbit count {orbit_count}")
    return {
        "exhaustive_n": [0, max_n],
        "banded_samples": size_count,
        "orbit_even_positions": orbit_count,
    }


def p6_odd_exclusion(half, max_odd: int) -> dict:
    accepted_count = 0
    for nprime in range(1, max_odd + 1, 2):
        inp = digits(nprime)
        # Audit the raw five-state relation, before either tape is externally
        # intersected with L_{3/2}; this is stronger than checking only
        # trailing-zero-free outputs.
        for k, out in inverse_accepts(inp, half, allow_trailing_zero=True):
            accepted_count += 1
            q = value(out)
            require("P6_ODD_EXCLUSION", value(inp) == 2 * q, f"N'={nprime}, split={k}")
            require("P6_ODD_EXCLUSION", q == Fraction(nprime, 2), f"N'={nprime}, q={q}")
            require("P6_ODD_EXCLUSION", q.denominator == 2, f"N'={nprime}, integral output value {q}")
    return {"odd_inputs": (max_odd + 1) // 2, "raw_five_state_acceptances": accepted_count}


def trailing_zeros(word: tuple[int, ...]) -> int:
    count = 0
    for a in reversed(word):
        if a != 0:
            break
        count += 1
    return count


def buffered_subsequential(word: tuple[int, ...], half) -> tuple[tuple[int, ...], int, int]:
    """The explicit delay-2 total extension from C2."""
    c = 0
    buffer: list[int] = []
    emitted: list[int] = []
    max_buffer = 0
    for b in word:
        a, c = half[c, b]
        buffer.append(a)
        if len(buffer) == 3:
            emitted.append(buffer.pop(0))
        max_buffer = max(max_buffer, len(buffer))
    while buffer and buffer[-1] == 0:
        buffer.pop()
    emitted.extend(buffer)
    return tuple(emitted), c, max_buffer


def check_length_instance(n: int, half) -> None:
    m = len(digits(n))
    M = len(digits(2 * n))
    r = Fraction(3, 2)
    require("P7_LENGTH_DELAY", r ** (m - 1) <= n, f"lower length bound n={n}, m={m}")
    require("P7_LENGTH_DELAY", n <= 2 * r**m - 2, f"upper length bound n={n}, m={m}")
    require("P7_LENGTH_DELAY", M - m in (1, 2), f"length gap n={n}: {M-m}")
    raw, final = replay_word(digits(2 * n), half)
    require("P7_LENGTH_DELAY", final == 0, f"full half run n={n} ends carry {final}")
    require("P7_LENGTH_DELAY", raw[:m] == digits(n), f"raw prefix n={n}: {raw[:m]}")
    require("P7_LENGTH_DELAY", raw[m:] == (0,) * (M - m), f"raw suffix n={n}: {raw[m:]}")
    require("P7_LENGTH_DELAY", trailing_zeros(raw) == M - m <= 2, f"withholding n={n}")
    sequential, seq_carry, max_buffer = buffered_subsequential(digits(2 * n), half)
    require("P7_LENGTH_DELAY", sequential == digits(n), f"buffered output n={n}: {sequential}")
    require("P7_LENGTH_DELAY", seq_carry == 0, f"buffered carry n={n}: {seq_carry}")
    require("P7_LENGTH_DELAY", max_buffer <= 2, f"buffer overflow n={n}: {max_buffer}")


def p7_length_delay(half, max_n: int, samples_per_band: int) -> dict:
    gaps = {1: 0, 2: 0}
    for n in range(1, max_n + 1):
        check_length_instance(n, half)
        gaps[len(digits(2 * n)) - len(digits(n))] += 1
    bands = (8, 16, 24, 32, 48, 64, 96, 128)
    band_count = 0
    for bits in bands:
        lo = 1 << (bits - 1)
        span = (1 << (bits - 1)) - 1
        for i in range(samples_per_band):
            n = lo + span * (2 * i + 1) // (2 * samples_per_band)
            n |= 1
            check_length_instance(n, half)
            band_count += 1
    require("P7_LENGTH_DELAY", all(gaps[g] > 0 for g in (1, 2)), f"gap witnesses absent: {gaps}")
    return {
        "exhaustive_positive_n": max_n,
        "gap_counts": gaps,
        "banded_samples": band_count,
        "delay": 2,
        "buffered_extension_checked": True,
        "subsequential_state_upper_bound": 3 * (1 + 3 + 9),
    }


@dataclass
class MutationReceipt:
    name: str
    expected_predicate: str
    observed_predicate: str
    detail: str
    exit_code: int


MUTATION_EXPECTED = {
    "M1_transition_output": "P1_INVARIANT",
    "M2_carry_update_drop_term": "P1_INVARIANT",
    "M3_terminal_row": "P4_TERMINAL",
    "M4_relax_trailing_zero_accept": "P5_SINGLETON",
}


def run_armed_mutation(name: str, double, half) -> None:
    """Apply one in-memory mutation; success means a broken control."""
    require("MUTATION_CONTROL", name in MUTATION_EXPECTED, f"unknown mutation {name}")
    if name == "M1_transition_output":
        table_entry = dict(double)
        old_b, old_c = table_entry[0, 1]
        table_entry[0, 1] = ((old_b + 2) % 3, old_c)
        p1_invariant(table_entry)
    elif name == "M2_carry_update_drop_term":
        carry_update = dict(double)
        old_b, old_c = carry_update[0, 2]
        carry_update[0, 2] = (old_b, old_c - 1)
        p1_invariant(carry_update)
    elif name == "M3_terminal_row":
        bad_terminal = dict(DEFAULT_TERMINAL)
        bad_terminal[1] = (1,)
        p4_terminal(half, bad_terminal)
    elif name == "M4_relax_trailing_zero_accept":
        p5_singleton(half, 10, 1, 1, allow_trailing_zero=True)
    raise CheckFailure("MUTATION_CONTROL", f"{name} did not flip {MUTATION_EXPECTED[name]}")


def mutation_controls(out_dir: Path) -> list[MutationReceipt]:
    """Run each in-memory mutation in a child process and demand exit != 0."""
    receipts: list[MutationReceipt] = []
    mutation_root = out_dir / "mutation_runs"
    mutation_root.mkdir(parents=True, exist_ok=True)
    for name, expected in MUTATION_EXPECTED.items():
        mutation_out = mutation_root / name
        proc = subprocess.run(
            [
                sys.executable,
                str(Path(__file__).resolve()),
                "--armed-mutation",
                name,
                "--out-dir",
                str(mutation_out),
            ],
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        report_path = mutation_out / "report.json"
        require("MUTATION_CONTROL", report_path.is_file(), f"{name}: no report artifact")
        report = json.loads(report_path.read_text())
        error = str(report.get("error", ""))
        observed = error.split(":", 1)[0]
        require("MUTATION_CONTROL", proc.returncode != 0, f"{name}: mutated checker exited 0")
        require("MUTATION_CONTROL", report.get("status") == "FAIL", f"{name}: status {report.get('status')}")
        require(
            "MUTATION_CONTROL",
            observed == expected,
            f"{name}: observed {observed!r}, expected {expected!r}; error={error}",
        )
        receipts.append(MutationReceipt(name, expected, observed, error.split(":", 1)[-1].strip(), proc.returncode))
    return receipts


def run(args: argparse.Namespace) -> dict:
    double, half = build_tables()
    if args.armed_mutation is not None:
        run_armed_mutation(args.armed_mutation, double, half)
        raise CheckFailure("MUTATION_CONTROL", f"{args.armed_mutation} unexpectedly returned")
    filed = locate_filed_table(args.filed_table)
    rebuilt_bytes = transition_tsv_bytes(double, half)
    (args.out_dir / "rebuilt_transition_table.tsv").write_bytes(rebuilt_bytes)
    if args.quick:
        max_n, max_odd, samples, orbit_steps = 1000, 1001, 3, 50
    else:
        max_n, max_odd, samples, orbit_steps = 50000, 50000, 25, 250

    predicates = {
        "P0_TABLE_FIDELITY": p0_table_fidelity(double, half, filed),
        "P1_INVARIANT": p1_invariant(double),
        "P2_INVERSION": p2_inversion(double, half),
        "P3_CANONICAL_STEP": p3_canonical_congruence(double),
        "P4_TERMINAL": p4_terminal(half),
        "P5_SINGLETON": p5_singleton(half, max_n, samples, orbit_steps),
        "P6_ODD_EXCLUSION": p6_odd_exclusion(half, max_odd),
        "P7_LENGTH_DELAY": p7_length_delay(half, max_n, samples),
    }
    mutations = [receipt.__dict__ for receipt in mutation_controls(args.out_dir)]
    return {
        "status": "PASS",
        "mode": "quick" if args.quick else "full",
        "arithmetic": "exact integers and fractions.Fraction",
        "filed_table": str(filed),
        "rebuilt_table_artifact": str(args.out_dir / "rebuilt_transition_table.tsv"),
        "predicates": predicates,
        "mutation_controls": mutations,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true", help="smoke-scale bounds; full mode is default")
    parser.add_argument("--out-dir", type=Path, default=Path(__file__).resolve().parent / "output")
    parser.add_argument("--filed-table", type=Path, default=None)
    parser.add_argument("--armed-mutation", choices=tuple(MUTATION_EXPECTED), default=None, help=argparse.SUPPRESS)
    args = parser.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)
    try:
        report = run(args)
        exit_code = 0
    except Exception as exc:  # the artifact must record failures, not merely the exit status
        report = {
            "status": "FAIL",
            "exception_type": type(exc).__name__,
            "error": str(exc),
        }
        exit_code = 1
    report["python"] = sys.version
    (args.out_dir / "report.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    lines = [f"STATUS={report['status']}"]
    if report["status"] == "PASS":
        lines.extend(f"{name}=PASS {detail}" for name, detail in report["predicates"].items())
        lines.extend(
            f"{m['name']}=PASS exit={m['exit_code']} expected={m['expected_predicate']} "
            f"observed={m['observed_predicate']} detail={m['detail']}"
            for m in report["mutation_controls"]
        )
    else:
        lines.append(f"ERROR={report['error']}")
    text = "\n".join(lines) + "\n"
    (args.out_dir / "output.txt").write_text(text)
    print(text, end="")
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
