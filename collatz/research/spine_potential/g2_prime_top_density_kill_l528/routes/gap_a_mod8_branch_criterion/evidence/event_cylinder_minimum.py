#!/usr/bin/env python3
"""Exact checks for the event-clock cylinder-minimum carrier.

The reference side uses literal event arithmetic and direct residue census.
The carrier side uses only the closed lift formulas.  The two implementations
meet only in assertions.  Stdlib only; all arithmetic is exact.
"""

from __future__ import annotations

import argparse
import itertools
import json
import platform
import subprocess
import sys
from dataclasses import asdict, dataclass
from fractions import Fraction
from pathlib import Path
from typing import Iterable, Sequence


MUTATIONS = (
    "tau_sign",
    "target_one",
    "transport_exponent",
    "drop_deposit",
)


class CheckFailure(AssertionError):
    pass


def check(condition: bool, message: str) -> None:
    if not condition:
        raise CheckFailure(message)


def v2(n: int) -> int:
    check(n != 0, "v2(0) is not used")
    n = abs(n)
    return (n & -n).bit_length() - 1


def inv_odd(a: int, exponent: int) -> int:
    modulus = 1 << exponent
    check(a & 1 == 1, f"inverse requested for even {a}")
    return pow(a, -1, modulus)


def literal_b1_step(x: int, h: int) -> int:
    """One B=1 event transition, rejecting every unmet exact demand."""
    if x % 128 != 107:
        raise ValueError("source is not an r=1 event")
    w_num = x + 5
    if w_num % 16:
        raise ValueError("not a depth-2 event coordinate")
    w = w_num // 16
    if v2(3 * w - 1) != 2:
        raise ValueError("source reset is not one")
    u = (3 * w - 1) // 4
    t = 1 + 3 * u
    if v2(t) != 3 * h:
        raise ValueError("wrong event run length")
    a = t >> (3 * h)
    if a % 8 != 5:
        raise ValueError("target reset is not one")
    w_next = pow(3, 2 * h - 1) * a
    if v2(3 * w_next - 1) != 2:
        raise ValueError("target event check failed")
    return 16 * w_next - 5


def literal_accepts(x: int, word: Sequence[int]) -> bool:
    if x <= 0 or x % 128 != 107:
        return False
    try:
        for h in word:
            x = literal_b1_step(x, h)
    except ValueError:
        return False
    return True


def b1_parameters(h: int, mutation: str | None = None) -> tuple[int, int, int, int]:
    check(h >= 1, "event run length must be positive")
    q = 3 * h + 2
    target = 5
    sign_term = -8
    if mutation == "tau_sign":
        sign_term = 8
    if mutation == "target_one":
        target = 1
    tau = (
        inv_odd(9, q) * (target * (1 << (3 * h - 1)) + sign_term)
    ) % (1 << q)
    p = pow(3, 2 * h + 1)
    d = pow(3, 2 * h - 1)
    if mutation == "transport_exponent":
        p = pow(3, 2 * h)
    if mutation == "drop_deposit":
        d = 0
    return q, tau, p, d


@dataclass
class CarrierRow:
    index: int
    h: int
    old_m: int
    old_K: int
    old_P: int
    old_kappa: int
    q: int
    tau: int
    coefficient: int
    jumped: bool
    new_m: int
    new_K: int
    new_P: int
    new_kappa: int


def carrier_trace(word: Sequence[int], mutation: str | None = None) -> list[CarrierRow]:
    m, K, P, kappa = 107, 7, 1, 0
    rows: list[CarrierRow] = []
    for index, h in enumerate(word):
        q, tau, p, d = b1_parameters(h, mutation)
        coefficient = (inv_odd(P, q) * (tau - kappa)) % (1 << q)
        new_m = m + (coefficient << K)
        lifted_endpoint_w = 7 + 8 * (kappa + P * coefficient)
        numerator = p * lifted_endpoint_w + d
        divisor = 1 << q
        check(
            numerator % divisor == 0,
            f"carrier division failed at {index}: h={h}",
        )
        next_w = numerator // divisor
        check((next_w - 7) % 8 == 0, f"target is not an event at {index}")
        new_kappa = (next_w - 7) // 8
        row = CarrierRow(
            index=index,
            h=h,
            old_m=m,
            old_K=K,
            old_P=P,
            old_kappa=kappa,
            q=q,
            tau=tau,
            coefficient=coefficient,
            jumped=coefficient != 0,
            new_m=new_m,
            new_K=K + q,
            new_P=P * p,
            new_kappa=new_kappa,
        )
        rows.append(row)
        m, K, P, kappa = row.new_m, row.new_K, row.new_P, row.new_kappa
    return rows


def carrier_terminal(word: Sequence[int], mutation: str | None = None) -> tuple[int, int, int, int]:
    rows = carrier_trace(word, mutation)
    if not rows:
        return 107, 7, 1, 0
    row = rows[-1]
    return row.new_m, row.new_K, row.new_P, row.new_kappa


def direct_affine_pin(word: Sequence[int]) -> tuple[int, int, int, int, int]:
    """Independent composed-affine computation of the cylinder residue."""
    Q, P, C = 0, 1, 0
    for h in word:
        q = 3 * h + 2
        p = pow(3, 2 * h + 1)
        d = pow(3, 2 * h - 1)
        C = p * C + d * (1 << Q)
        P *= p
        Q += q
    M = Q + 3
    mu = (inv_odd(P, M) * (7 * (1 << Q) - C)) % (1 << M)
    check(mu != 0, f"zero w representative for {word}")
    m = 16 * mu - 5
    endpoint_numerator = P * mu + C
    check(endpoint_numerator % (1 << Q) == 0, f"nonintegral endpoint for {word}")
    endpoint_w = endpoint_numerator >> Q
    check(endpoint_w % 8 == 7, f"terminal event pin failed for {word}")
    return m, Q + 7, P, C, (endpoint_w - 7) // 8


def words_under_pin(max_k: int) -> list[tuple[int, ...]]:
    words: list[tuple[int, ...]] = [()]

    def extend(prefix: tuple[int, ...], K: int) -> None:
        h = 1
        while K + 3 * h + 2 <= max_k:
            child = prefix + (h,)
            words.append(child)
            extend(child, K + 3 * h + 2)
            h += 1

    extend((), 7)
    return sorted(words, key=lambda w: (len(w), w))


def direct_residue_census(word: Sequence[int], K: int) -> tuple[int, list[int]]:
    """Exhaust every odd residue modulo the exact cylinder modulus."""
    hits: list[int] = []
    examined = 0
    for x in range(1, 1 << K, 2):
        examined += 1
        if literal_accepts(x, word):
            hits.append(x)
    return examined, hits


def check_jump_rows(word: tuple[int, ...], rows: Sequence[CarrierRow]) -> None:
    prefix: tuple[int, ...] = ()
    for row in rows:
        extended = prefix + (row.h,)
        check(literal_accepts(row.new_m, extended), f"new minimum rejects {extended}")
        old_satisfies = literal_accepts(row.old_m, extended)
        check(
            old_satisfies == (row.coefficient == 0),
            f"jump criterion mismatch at {extended}",
        )
        check(
            (row.new_m == row.old_m) == (row.coefficient == 0),
            f"minimum/coefficient mismatch at {extended}",
        )
        prefix = extended


def check_series(word: Sequence[int], m: int) -> None:
    """Check the finite SER-B1 telescope on the literal minimum orbit."""
    x = m
    Q, P, D = 0, 1, 0
    w0 = (x + 5) // 16
    t0 = (9 * w0 + 1) // 4
    t = t0
    for h in word:
        q = 3 * h + 2
        p = pow(3, 2 * h + 1)
        w = (x + 5) // 16
        t = (9 * w + 1) // 4
        check(v2(t) == 3 * h, f"series source has wrong h on {word}")
        a = t >> (3 * h)
        t_next = (p * a + 1) // 4
        x = literal_b1_step(x, h)
        next_w = (x + 5) // 16
        check(t_next == (9 * next_w + 1) // 4, f"E-B1 mismatch on {word}")
        Q += q
        P *= p
        D = p * D + (1 << (Q - 2))
        t = t_next
    check(
        Fraction((1 << Q) * t, P) == Fraction(t0, 1) + Fraction(D, P),
        f"finite event series failed on {word}",
    )


def sigma(r: int) -> int:
    b = 2 * r + 1
    return (inv_odd(3, b) * (1 + (1 << (2 * r)))) % (1 << b)


def general_target(r: int, h: int, rho: int) -> tuple[int, int, int, int]:
    b = 2 * r + 1
    q = 3 * h + 2 * rho
    a_exp = 2 * rho + 1
    A = (
        inv_odd(pow(9, h), a_exp) * (1 + (1 << (2 * rho)))
    ) % (1 << a_exp)
    exponent = b + q
    theta = (
        inv_odd(pow(3, r + 1), exponent)
        * ((1 << (2 * r + 3 * h)) * A - (1 << (2 * r)) + pow(3, r))
    ) % (1 << exponent)
    source = sigma(r)
    check(theta % (1 << b) == source, "general class does not reduce to source")
    tau = ((theta - source) >> b) % (1 << q)
    return b, q, theta, tau


def literal_general_class(r: int, h: int, rho: int, k: int) -> tuple[bool, int | None]:
    b = 2 * r + 1
    w = sigma(r) + (k << b)
    source = 3 * w - 1
    if v2(source) != 2 * r:
        return False, None
    u = source >> (2 * r)
    t = 1 + pow(3, r) * u
    if v2(t) != 3 * h:
        return False, None
    a = t >> (3 * h)
    if v2(pow(9, h) * a - 1) != 2 * rho:
        return False, None
    w_next = pow(3, 2 * h - 1) * a
    if v2(3 * w_next - 1) != 2 * rho:
        return False, None
    ell = 2 * r + 3 * h
    p = pow(3, r + 2 * h)
    d = pow(3, 2 * h - 1) * (pow(4, r) - pow(3, r))
    check(p * w + d == (1 << ell) * w_next, "general affine law failed")
    return True, w_next


def general_extension_census() -> dict[str, int]:
    triples = 0
    residues = 0
    for r in range(1, 4):
        for h in range(1, 4):
            for rho in range(1, 4):
                _, q, _, tau = general_target(r, h, rho)
                if r == 1 and rho == 1:
                    b1_q, b1_tau, _, _ = b1_parameters(h)
                    check((q, tau) == (b1_q, b1_tau), "B=1 specialization mismatch")
                good: list[int] = []
                for k in range(1 << q):
                    residues += 1
                    valid, _ = literal_general_class(r, h, rho, k)
                    if valid:
                        good.append(k)
                check(good == [tau], f"general target mismatch {(r, h, rho)}: {good}")
                triples += 1
    return {"parameter_triples": triples, "normalized_residues_examined": residues}


def champernowne_creature() -> tuple[int, ...]:
    bits: list[int] = []
    for width in range(1, 6):
        for value in range(1 << width):
            bits.extend((value >> shift) & 1 for shift in range(width - 1, -1, -1))
    return tuple(2 + bit for bit in bits)


def creature_check() -> dict[str, int]:
    word = champernowne_creature()
    for block in itertools.product((2, 3), repeat=5):
        check(
            any(tuple(word[i : i + 5]) == block for i in range(len(word) - 4)),
            f"creature omits block {block}",
        )
    rows = carrier_trace(word)
    m, K, P, kappa = carrier_terminal(word)
    dm, dK, dP, _, dkappa = direct_affine_pin(word)
    check((m, K, P, kappa) == (dm, dK, dP, dkappa), "creature pin mismatch")
    return {
        "events": len(word),
        "contains_all_binary_blocks_through": 5,
        "jumps": sum(row.jumped for row in rows),
        "zero_jumps": sum(not row.jumped for row in rows),
        "pin_exponent": K,
        "minimum_bits": m.bit_length(),
    }


def tminus(n: int) -> int:
    return (3 * n - 1) // 2 if n & 1 else n // 2


def parity_prefix(n: int, length: int) -> tuple[int, ...]:
    result: list[int] = []
    for _ in range(length):
        result.append(n & 1)
        n = tminus(n)
    return tuple(result)


def twin_check() -> dict[str, object]:
    cycle = [5]
    for _ in range(3):
        cycle.append(tminus(cycle[-1]))
    check(cycle == [5, 7, 10, 5], f"wrong twin cycle {cycle}")
    for length in range(3, 61):
        target = parity_prefix(5, length)
        check(target == tuple((1, 1, 0)[i % 3] for i in range(length)), "cycle word mismatch")
        check(all(parity_prefix(x, length) != target for x in range(1, 5)), "twin minimum below 5")
    return {
        "cycle": cycle,
        "parity_period": [1, 1, 0],
        "minimum": 5,
        "checked_horizons": [3, 60],
    }


def run_checks(max_k: int, mutation: str | None = None) -> dict[str, object]:
    words = words_under_pin(max_k)
    records: list[dict[str, object]] = []
    odd_residues_examined = 0
    jump_rows = 0
    for word in words:
        rows = carrier_trace(word, mutation)
        m, K, P, kappa = carrier_terminal(word, mutation)
        dm, dK, dP, _, dkappa = direct_affine_pin(word)
        check((m, K, P, kappa) == (dm, dK, dP, dkappa), f"affine pin mismatch {word}")
        check_jump_rows(word, rows)
        examined, hits = direct_residue_census(word, K)
        odd_residues_examined += examined
        check(hits == [m], f"residue census mismatch {word}: {hits[:4]}")
        check(literal_accepts(m + (1 << K), word), f"class periodicity failed {word}")
        check_series(word, m)
        jump_rows += len(rows)
        records.append(
            {
                "word": list(word),
                "K": K,
                "minimum": m,
                "coefficients": [row.coefficient for row in rows],
                "jumps": [row.jumped for row in rows],
                "odd_residues_examined": examined,
            }
        )

    zero_word = (1, 2, 2, 1)
    zero_rows = carrier_trace(zero_word, mutation)
    zm, zK, zP, zkappa = carrier_terminal(zero_word, mutation)
    zdm, zdK, zdP, _, zdkappa = direct_affine_pin(zero_word)
    check((zm, zK, zP, zkappa) == (zdm, zdK, zdP, zdkappa), "zero-jump pin mismatch")
    check_jump_rows(zero_word, zero_rows)
    check(
        [row.coefficient for row in zero_rows] == [12, 74, 166, 0],
        "zero-jump witness changed",
    )
    check(zero_rows[-1].old_m == 174368363, "zero-jump minimum changed")

    general = general_extension_census()
    creature = creature_check()
    twin = twin_check()
    return {
        "label": "Computational evidence",
        "python": platform.python_version(),
        "finite_scope": {
            "maximum_pin_exponent": max_k,
            "event_words": len(words),
            "all_positive_h_words_with_K_at_most_maximum": True,
            "odd_residues_examined": odd_residues_examined,
            "jump_rows_checked": jump_rows,
        },
        "words": records,
        "zero_jump_witness": {
            "word": list(zero_word),
            "coefficients": [row.coefficient for row in zero_rows],
            "minimum_before_and_after_last_extension": zero_rows[-1].old_m,
            "final_pin_exponent": zero_rows[-1].new_K,
        },
        "general_extension": general,
        "creature_stress": creature,
        "twin_control": twin,
    }


def run_mutation_teeth(output_dir: Path, max_k: int) -> list[dict[str, object]]:
    mutation_dir = output_dir / "event_clock_minimum.mutations"
    mutation_dir.mkdir(parents=True, exist_ok=True)
    results: list[dict[str, object]] = []
    for mutation in MUTATIONS:
        child_out = mutation_dir / mutation
        command = [
            sys.executable,
            str(Path(__file__).resolve()),
            "--output-dir",
            str(child_out),
            "--max-k",
            str(min(max_k, 17)),
            "--mutation",
            mutation,
            "--skip-mutation-teeth",
        ]
        completed = subprocess.run(command, text=True, capture_output=True, check=False)
        log = mutation_dir / f"{mutation}.log"
        log.write_text(
            "$ " + " ".join(command) + "\n"
            + completed.stdout
            + completed.stderr,
            encoding="utf-8",
        )
        check(completed.returncode != 0, f"mutation survived: {mutation}")
        results.append(
            {"mutation": mutation, "exit_code": completed.returncode, "log": log.name}
        )
    return results


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parent,
        help="artifact destination (default: beside this script)",
    )
    parser.add_argument("--max-k", type=int, default=22)
    parser.add_argument("--mutation", choices=MUTATIONS)
    parser.add_argument("--skip-mutation-teeth", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    try:
        report = run_checks(args.max_k, args.mutation)
    except (CheckFailure, ValueError) as exc:
        if args.mutation:
            print(f"MUTATION RED [{args.mutation}]: {exc}")
            return 1
        raise

    if args.mutation:
        print(f"MUTATION SURVIVED [{args.mutation}]")
        return 0

    if not args.skip_mutation_teeth:
        report["mutation_teeth"] = run_mutation_teeth(args.output_dir, args.max_k)
    output = args.output_dir / "event_clock_minimum.json"
    output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    scope = report["finite_scope"]
    general = report["general_extension"]
    creature = report["creature_stress"]
    print(
        "EVENT CLOCK MINIMUM PASS: "
        f"{scope['event_words']} complete B=1 event words through K<={args.max_k}, "
        f"{scope['odd_residues_examined']} odd residues exhaustively censused, "
        f"{scope['jump_rows_checked']} jump rows; "
        f"general extension {general['parameter_triples']} parameter triples / "
        f"{general['normalized_residues_examined']} normalized residues; "
        f"creature {creature['events']} events; twin minimum 5; "
        f"{len(report.get('mutation_teeth', []))}/{len(MUTATIONS)} mutations red."
    )
    print(f"report: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
