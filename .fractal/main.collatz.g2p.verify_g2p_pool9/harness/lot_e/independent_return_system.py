#!/usr/bin/env python3
"""Independent exact-arithmetic audit of frozen lot (e).

The author driver scans positive seeds forward through the shortcut orbit.
This leg instead generates return coordinates (r,u) algebraically and checks
the residue/valuation laws directly.  It also audits two frozen-text defects.
No floating-point value participates in a verdict-bearing check.
"""

from __future__ import annotations

import argparse
import itertools
import json
import subprocess
import sys
from fractions import Fraction
from pathlib import Path


PIN = "d89c1ec9aba791c8e7fdc355204e46a030fc7fde"
PAGE = (
    "math/spine_potential/L528_g2_prime_top_density_kill/routes/"
    "gap_a_mod8_branch_criterion/_index.md"
)
OUTPUT = (
    "math/spine_potential/L528_g2_prime_top_density_kill/routes/"
    "gap_a_mod8_branch_criterion/evidence/out/return_system.json"
)
ROOT = Path(__file__).resolve().parents[4]


def frozen(path: str) -> str:
    return subprocess.check_output(
        ["git", "show", f"{PIN}:{path}"], cwd=ROOT, text=True
    )


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0)")
    n = abs(n)
    return (n & -n).bit_length() - 1


def coordinate_checks() -> tuple[int, int]:
    """Generate coordinates rather than forward-orbit seeds."""
    states = edges = 0
    for r in range(7):
        for u in range(5, 2000, 6):  # exactly the odd u == 2 (mod 3)
            X_num = 1 + (1 << (2 * r + 4)) * u
            assert X_num % 3 == 0
            X = X_num // 3
            assert X > 0 and X % 16 == 11
            assert v2(3 * X - 1) == 2 * r + 4
            Y = 1 + 2 * 3 ** (r + 1) * u
            assert v2(Y - 1) == 1
            L = 1 + 3 ** (r + 2) * u
            assert 3 * Y - 1 == 2 * L
            z = (3 * X - 1) // 2
            assert z == (1 << (2 * r + 3)) * u
            states += 1
            t = v2(L)
            if t >= 3 and t % 2 == 1:
                r_next = (t - 3) // 2
                u_next = L >> t
                assert u_next > 0 and u_next & 1
                z_next = (1 << t) * u_next
                lam = Fraction(3 ** (r + 2), 1 << (2 * r + 3))
                assert Fraction(z_next) == lam * z + 1
                assert L == (1 << (2 * r_next + 3)) * u_next
                edges += 1
    assert states == 7 * 333 and edges > 0
    return states, edges


def c3_residue_check() -> int:
    """Classify every valuation-one residue modulo 2^12."""
    modulus = 1 << 12
    checked = 0
    for y in range(3, modulus, 4):
        assert v2(y - 1) == 1
        q = v2(3 * y - 1)
        if q == 2:
            assert y % 8 == 7
        elif q == 3:
            assert y % 16 == 3
        else:
            assert q >= 4 and y % 16 == 11
            assert v2((3 * (9 * (y + 1) // 4 - 1) // 2) - 1) >= 0
            # The exact post-hop shift formula is the relevant check.
            next_anchor = (9 * y + 5) // 8
            assert v2(next_anchor - 1) == q - 3
        checked += 1
    assert checked == 1024
    return checked


def raw_corner_hop(x: int) -> tuple[int, int, int]:
    d = v2(x + 1)
    m = (x + 1) >> d
    even_value = 3**d * m - 1
    g = v2(even_value)
    return d, g, even_value >> g


def block_prefix(x: int, length: int) -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    for _ in range(length):
        d, g, x = raw_corner_hop(x)
        out.append((d, g))
    return out


def c4_cylinder_audit() -> tuple[int, int, int]:
    """Check the smallest reset word against the filed exponent account."""
    coarse = [(2, 1), (2, 1)]
    augmented = coarse + [(1, 1)]
    coarse_7 = [x for x in range(1, 1 << 7, 2) if block_prefix(x, 2) == coarse]
    coarse_8 = [x for x in range(1, 1 << 8, 2) if block_prefix(x, 2) == coarse]
    augmented_8 = [x for x in range(1, 1 << 8, 2) if block_prefix(x, 3) == augmented]
    augmented_9 = [x for x in range(1, 1 << 9, 2) if block_prefix(x, 3) == augmented]
    assert coarse_7 == [123]
    assert coarse_8 == [123, 251]
    assert augmented_8 == []
    assert augmented_9 == [379]
    assert block_prefix(123, 3) == [(2, 1), (2, 1), (1, 2)]
    return len(coarse_7), len(coarse_8), len(augmented_9)


def f_table_check(tamper: bool) -> dict[tuple[int, int], str]:
    expected = {
        (0, 1): "depth",
        (0, 3): "gap",
        (0, 5): "depth",
        (0, 7): "admitted",
        (1, 1): "gap",
        (1, 3): "depth",
        (1, 5): "admitted",
        (1, 7): "depth",
    }
    if tamper:
        # A real checked quantity: flip the even-r,u=7 continuation cell.
        expected[(0, 7)] = "depth"
    got: dict[tuple[int, int], str] = {}
    for parity, u8 in itertools.product(range(2), (1, 3, 5, 7)):
        L = 1 + 3 ** (parity + 2) * u8
        t = v2(L)
        got[(parity, u8)] = "depth" if t == 1 else "gap" if t == 2 else "admitted"
    assert got == expected, f"F2 table mismatch at checked cell (even r,u=7): got {got[(0, 7)]}, expected {expected[(0, 7)]}"
    assert [u for u in (1, 3, 5, 7) if got[(0, u)] == "admitted"] == [7]
    assert [u for u in (1, 3, 5, 7) if got[(1, u)] == "admitted"] == [5]
    return got


def f1prime_stronger_law() -> tuple[tuple[int, int], tuple[int, int]]:
    """Exhibit the mod-27 restriction omitted by the 'no larger modulus' prose."""
    # Previous (r,u)=(0,47): 1+9*47 = 2^3*53.
    # Previous (r,u)=(1,5):  1+27*5 = 2^3*17.
    examples = ((0, 47, 0, 53), (1, 5, 0, 17))
    residues: list[tuple[int, int]] = []
    for r_prev, u_prev, r_next, u_next in examples:
        lhs = 1 + 3 ** (r_prev + 2) * u_prev
        rhs = (1 << (2 * r_next + 3)) * u_next
        assert lhs == rhs
        assert u_prev % 3 == 2 and u_next % 9 == 8
        expected_rhs_mod27 = 19 if r_prev == 0 else 1
        assert (pow(2, 2 * r_next + 3, 27) * u_next) % 27 == expected_rhs_mod27
        residues.append((r_prev, u_next % 27))
    assert residues == [(0, 26), (1, 17)]
    return residues[0], residues[1]


def f4_domain_audit() -> int:
    """The filed power-of-two pair is outside L=1+3^(r+2)u's domain."""
    # Every allowed L is 1 mod 9.  Consecutive powers of two cannot both be.
    for m in range(1, 40):
        assert not ((1 << m) % 9 == 1 and (1 << (m + 1)) % 9 == 1)

    # The intended non-congruence statement is salvageable: construct valid
    # r=0 examples of each exact valuation t by direct coordinate search.
    witnesses = 0
    for t in range(3, 15):
        u = next(
            u for u in range(5, 100_000, 6)
            if v2(1 + 9 * u) == t
        )
        L = 1 + 9 * u
        assert L % 9 == 1 and v2(L) == t
        witnesses += 1
    assert witnesses == 12
    return witnesses


def affine_checks() -> int:
    """Exact symbolic telescopes over reset words, not realized orbits."""
    words = 0
    for length in range(1, 6):
        for word in itertools.product(range(4), repeat=length):
            z0 = Fraction(40)
            z = z0
            product_lam = Fraction(1)
            product_eps = Fraction(1)
            for r in word:
                lam = Fraction(3 ** (r + 2), 1 << (2 * r + 3))
                z_next = lam * z + 1
                assert z_next > 1
                product_lam *= lam
                product_eps *= z_next / (z_next - 1)
                z = z_next
            assert z / z0 == product_lam * product_eps
            words += 1
    assert Fraction(27, 32) < 1
    assert Fraction(27, 32) * 160 + 1 < 160
    assert 3**12 > 2**19
    assert words == sum(4**n for n in range(1, 6))
    return words


def frozen_text_findings() -> tuple[int, int]:
    page = frozen(PAGE)
    assert page.count("R3") == 1
    assert "**R3" not in page and "### R3" not in page

    committed = json.loads(frozen(OUTPUT))
    absolute: list[str] = []

    def walk(value: object) -> None:
        if isinstance(value, dict):
            for child in value.values():
                walk(child)
        elif isinstance(value, list):
            for child in value:
                walk(child)
        elif isinstance(value, str) and value.startswith("/"):
            absolute.append(value)

    walk(committed)
    assert len(absolute) == 6
    assert all("main.collatz.g2p.gap_a" in item for item in absolute)
    return page.count("R3"), len(absolute)


def run(tamper: bool) -> None:
    states, edges = coordinate_checks()
    residues = c3_residue_check()
    c4_counts = c4_cylinder_audit()
    f_table_check(tamper)
    mod27_a, mod27_b = f1prime_stronger_law()
    f4_witnesses = f4_domain_audit()
    words = affine_checks()
    r3_count, absolute_count = frozen_text_findings()
    print(
        "LOT E INDEPENDENT PASS WITH FINDINGS: "
        f"{states} algebraic states, {edges} sustaining edges, "
        f"{residues} backward residue classes, {words} symbolic reset words; "
        f"C4 coarse/lift/full counts={c4_counts}; "
        f"mod-27 lifts {mod27_a}/{mod27_b}; {f4_witnesses} valid F4 salvage witnesses; "
        f"undefined R3 occurrences={r3_count}; stale absolute JSON paths={absolute_count}."
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--tamper-f2", action="store_true")
    args = parser.parse_args()
    try:
        run(args.tamper_f2)
    except (AssertionError, StopIteration, subprocess.CalledProcessError) as exc:
        print(f"LOT E INDEPENDENT FAIL: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
