#!/usr/bin/env python3
"""Exact convention bridge between the TM driver and confinement ledger."""

from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
import time
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
REPO = next(p for p in HERE.parents if (p / ".git").exists())
SOURCE = REPO / "collatz/research/spine_potential/g2_prime_top_density_kill_l528/routes/tm_code_seed_transcendence/evidence"
WORK = HERE / "work"
LOGS = HERE / "logs"
M_BITS = 700
BLOCK_COUNT = 220
TIMEOUT_SECONDS = 600


def reset_dir(path: Path) -> None:
    if path.exists():
        shutil.rmtree(path)
    path.mkdir(parents=True)


def run_driver(filename: str) -> dict:
    started = time.monotonic()
    try:
        cp = subprocess.run(
            ["nice", "-n", "15", sys.executable, filename],
            cwd=WORK,
            text=True,
            capture_output=True,
            timeout=TIMEOUT_SECONDS,
            check=False,
        )
        rc, stdout, stderr, timed_out = cp.returncode, cp.stdout, cp.stderr, False
    except subprocess.TimeoutExpired as exc:
        rc, stdout, stderr, timed_out = 124, exc.stdout or "", exc.stderr or "", True
    elapsed = time.monotonic() - started
    stem = Path(filename).stem
    (LOGS / f"{stem}.stdout.txt").write_text(stdout)
    (LOGS / f"{stem}.stderr.txt").write_text(stderr)
    return {
        "filename": filename,
        "sha256": hashlib.sha256((WORK / filename).read_bytes()).hexdigest(),
        "returncode": rc,
        "timed_out": timed_out,
        "wall_seconds": elapsed,
        "pass_lines": sum(line.startswith("PASS ") for line in stdout.splitlines()),
        "fail_lines": sum(line.startswith("FAIL ") for line in stdout.splitlines()),
    }


def thue_morse(count: int) -> list[int]:
    return [j.bit_count() & 1 for j in range(count)]


def two_adic_fraction(fr: Fraction, bits: int) -> int:
    modulus = 1 << bits
    assert fr.denominator & 1
    return (fr.numerator % modulus) * pow(fr.denominator, -1, modulus) % modulus


def f_value_mod(z: Fraction, bits: int, tm: list[int]) -> int:
    # Here v_2(z)=7. Terms of index >= ceil(bits/7) vanish mod 2^bits.
    terms = (bits + 6) // 7 + 2
    assert terms <= len(tm)
    total = Fraction(0)
    power = Fraction(1)
    for j in range(terms):
        if tm[j]:
            total += power
        power *= z
    return two_adic_fraction(total, bits)


def direct_parity_residue(word: list[int]) -> int:
    carry = 0
    odd_count = 0
    for t, bit in enumerate(word):
        carry = (3 ** bit) * carry + bit * (1 << t)
        odd_count += bit
    modulus = 1 << len(word)
    return (-carry * pow(3, -odd_count, modulus)) % modulus


def main() -> int:
    for path in (WORK, LOGS):
        reset_dir(path)
    for filename in ("main.py", "padic_mahler_instance.py"):
        shutil.copy2(SOURCE / filename, WORK / filename)

    # One orchestration session, two separately bounded filed drivers.
    drivers = {
        filename: run_driver(filename)
        for filename in ("main.py", "padic_mahler_instance.py")
    }

    tm = thue_morse(4096)
    modulus = 1 << M_BITS
    c = N = D = 0
    blocks = []
    word = []
    for j in range(BLOCK_COUNT):
        d = 2 + tm[j]
        blocks.append({"j": j, "d": d, "N": N, "D": D, "p": N + d, "D_next": D + d})
        word.extend([1] * d)
        word.append(0)
        c = 3 ** d * c + (1 << N) * (3 ** d - 2 ** d)
        N += d + 1
        D += d
    assert N >= M_BITS

    # Filed main.py's original-x block cylinder, reduced to the probe precision.
    n_star_x = ((-c * pow(3, -D, 1 << N)) % (1 << N)) % modulus

    # Confinement I.1. All omitted deposits have p >= M_BITS and vanish modulo 2^M.
    deposits = sum(
        (1 << b["p"]) * pow(3, -b["D_next"], modulus)
        for b in blocks
        if b["p"] < M_BITS
    )
    nu = (-1 - deposits) % modulus

    # Shared-nothing parity-step cylinder for exactly the first M_BITS letters.
    parity_residue = direct_parity_residue(word[:M_BITS])

    lam = Fraction(128, 243)
    f_mod = f_value_mod(lam, M_BITS, tm)
    mahler_rhs = (
        two_adic_fraction(Fraction(-287, 115), M_BITS)
        + two_adic_fraction(Fraction(4, 27), M_BITS) * f_mod
    ) % modulus

    z_star = (n_star_x + 1) % modulus
    typed_checks = {
        "filed_drivers_exit_zero": all(
            d["returncode"] == 0 and not d["timed_out"] and d["fail_lines"] == 0
            for d in drivers.values()
        ),
        "n_star_x_equals_nu": n_star_x == nu,
        "nu_equals_parity_cylinder": nu == parity_residue,
        "nu_equals_mahler_expression": nu == mahler_rhs,
        "z_star_equals_n_star_x_plus_one": z_star == (n_star_x + 1) % modulus,
        "nu_equals_z_star_minus_one": nu == (z_star - 1) % modulus,
    }
    literal_shift = nu == (n_star_x - 1) % modulus
    literal_gap = (nu - (n_star_x - 1)) % modulus
    conventions_agree = all(typed_checks.values())
    route_shift_clause_falsified = conventions_agree and not literal_shift and literal_gap == 1

    verdict = {
        "probe_kind": "tm_seed_convention_bridge",
        "arithmetic": "exact integer/Fraction arithmetic",
        "modulus_bits": M_BITS,
        "block_count": BLOCK_COUNT,
        "block_horizon_N": N,
        "drivers": drivers,
        "typed_checks": typed_checks,
        "conventions_agree": conventions_agree,
        "pinned_identity": "nu_x = n_star_x = -287/115 + (4/27) F_2(128/243); z_star = n_star_x + 1; nu_x = z_star - 1 (in Z_2)",
        "literal_route_phrase_tested": "nu_x = n_star_x - 1, with n_star_x the filed main.py original-x cylinder seed",
        "literal_route_phrase_holds_mod_2^700": literal_shift,
        "literal_gap_mod_2^700": literal_gap,
        "route_shift_clause_falsified_as_written": route_shift_clause_falsified,
        "residue_sha256": {
            "n_star_x": hashlib.sha256(str(n_star_x).encode()).hexdigest(),
            "nu": hashlib.sha256(str(nu).encode()).hexdigest(),
            "parity_residue": hashlib.sha256(str(parity_residue).encode()).hexdigest(),
            "mahler_rhs": hashlib.sha256(str(mahler_rhs).encode()).hexdigest(),
        },
        "scope": "The off-by-one sentence is tested and typed; the TM irrationality mechanism is not falsified because its Mahler expression equals nu itself.",
    }
    (HERE / "verdict.json").write_text(json.dumps(verdict, indent=2, sort_keys=True) + "\n")
    print(json.dumps(verdict, indent=2, sort_keys=True))
    assert conventions_agree
    assert route_shift_clause_falsified
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
