#!/usr/bin/env python3
"""Independent exact audit of the pinned SURPLUS lead and its evidence.

The reproduction is structurally disjoint from the author's random-word and
sequential-seed sweeps.  It enumerates block shapes exhaustively, constructs
their cylinder residues by affine composition of the shortcut map, and
constructs realized anchors from ``x + 1 = 2**d*m``.  All mathematical branch
decisions use integers or ``Fraction``.  A separate source audit and mutation
test attack the filed evidence contract.
"""

from __future__ import annotations

import argparse
import ast
from fractions import Fraction
import io
from itertools import product
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile


EVIDENCE_PATH = (
    "math/spine_potential/L527_g1_tower_kill/leads/"
    "surplus_demand_law/evidence"
)


def shortcut_t(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(x: int) -> int:
    assert x > 0
    return (x & -x).bit_length() - 1


def blocks_of(seed: int, count: int) -> tuple[list[int], list[int]]:
    """Read complete odd/even blocks from an odd positive seed."""
    assert seed > 0 and seed & 1
    ds: list[int] = []
    gs: list[int] = []
    x = seed
    for _ in range(count):
        d = 0
        while x & 1:
            x = shortcut_t(x)
            d += 1
        g = 0
        while not (x & 1):
            if x <= 1:
                return ds, gs
            x = shortcut_t(x)
            g += 1
        ds.append(d)
        gs.append(g)
    return ds, gs


def rows(ds: list[int], gs: list[int]) -> list[dict[str, int]]:
    assert len(ds) == len(gs)
    answer: list[dict[str, int]] = []
    a = r = 0
    for d, g in zip(ds, gs):
        answer.append({"A": a, "r": r, "e": r + d, "d": d, "g": g})
        a += d
        r += d + g
    return answer


def block_word(ds: tuple[int, ...], gs: tuple[int, ...]) -> tuple[int, ...]:
    """Word through the final odd run; ``gs`` has one fewer entry."""
    assert len(ds) == len(gs) + 1
    out: list[int] = []
    for index, d in enumerate(ds):
        out.extend([1] * d)
        if index < len(gs):
            out.extend([0] * gs[index])
    return tuple(out)


def affine_cylinder(word: tuple[int, ...]) -> int:
    """Cylinder residue from 2^N*T^N(x)=3^O*x+C, not a seed series."""
    carry = 0
    odd = 0
    for k, bit in enumerate(word):
        if bit:
            carry = 3 * carry + (1 << k)
            odd += 1
    modulus = 1 << len(word)
    return (-carry * pow(pow(3, odd), -1, modulus)) % modulus


def fraction_mod(value: Fraction, bits: int) -> int:
    modulus = 1 << bits
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def truncation(ds: list[int], gs: list[int], j: int) -> Fraction:
    """The filed P_J, with 1 <= J < len(ds)."""
    rr = rows(ds, gs)
    out = Fraction(-1)
    for h in range(1, j + 1):
        out -= Fraction(
            ((1 << gs[h - 1]) - 1) * (1 << rr[h - 1]["e"]),
            pow(3, rr[h]["A"]),
        )
    return out


def exhaustive_telescope(max_depth: int, max_gap: int) -> int:
    cases = 0
    named_wrong_sign = None
    for ds0 in product(range(1, max_depth + 1), repeat=4):
        for gs0 in product(range(1, max_gap + 1), repeat=3):
            word = block_word(ds0, gs0)
            residue = affine_cylinder(word)
            ds = list(ds0)
            # A dummy terminal gap is immaterial to coordinates through e_J.
            gs = list(gs0) + [1]
            p = truncation(ds, gs, 3)
            assert fraction_mod(p, len(word)) == residue
            cases += 1
            if named_wrong_sign is None and ds0 == (1, 1, 1, 1) and gs0 == (1, 1, 1):
                rr = rows(ds, gs)
                wrong = Fraction(-1)
                for h in range(1, 4):
                    wrong += Fraction(
                        ((1 << gs[h - 1]) - 1) * (1 << rr[h - 1]["e"]),
                        pow(3, rr[h]["A"]),
                    )
                assert fraction_mod(wrong, len(word)) != residue
                named_wrong_sign = (ds0, gs0, residue)
    assert named_wrong_sign is not None
    print(
        f"AFFINE/TELESCOPE: {cases} exhaustive four-run shapes; "
        f"wrong-sign failing input={named_wrong_sign}"
    )
    return cases


def s_prefix(seed: int, n: int) -> Fraction:
    x = seed
    odd = 0
    total = Fraction(0)
    for k in range(n):
        if x & 1:
            odd += 1
            total += Fraction(1 << k, pow(3, odd))
        x = shortcut_t(x)
    return total


def audit_realized_seed(seed: int, block_count: int) -> int:
    ds, gs = blocks_of(seed, block_count)
    if len(ds) < 2:
        return 0
    rr = rows(ds, gs)
    checked = 0
    hsum = Fraction(1)
    for j in range(1, len(ds)):
        hsum += Fraction(1 << rr[j]["r"], pow(3, rr[j]["A"]))
        p = truncation(ds, gs, j)
        x = seed
        for _ in range(rr[j]["r"]):
            x = shortcut_t(x)
        depth = v2(x + 1)
        mantissa = (x + 1) >> depth
        assert depth == rr[j]["d"] and mantissa & 1
        z = pow(3, rr[j]["A"]) * (Fraction(seed) - p)
        assert z == (1 << rr[j]["e"]) * mantissa

        # Exact form of Phi_J <= 3(M+1), simultaneously the finite-H
        # surplus inequality.  No logarithm, float conversion, or tolerance.
        assert (
            3 * (seed + 1) * hsum * pow(3, rr[j]["A"])
            >= (1 << rr[j]["e"])
        )

        multiplier = Fraction(pow(3, rr[j]["A"]), 1 << rr[j]["r"])
        assert multiplier * (seed + s_prefix(seed, rr[j]["r"])) == x
        checked += 1
    return checked


def realized_and_boundary(boundary_n: int) -> tuple[int, int]:
    pairs = 0
    generated = 0
    # Construct anchors by their odd mantissa rather than sweep consecutive
    # odd seeds, so the sampling primitive is disjoint from the author's.
    for depth in range(1, 9):
        for mantissa in range(1, 32, 2):
            seed = (1 << depth) * mantissa - 1
            pairs += audit_realized_seed(seed, 10)
            generated += 1

    boundary = 0
    for exponent in (32, 64, 128):
        if exponent > boundary_n:
            continue
        for delta in (1, 3, 5):
            seed = (1 << exponent) - delta
            got = audit_realized_seed(seed, 12)
            assert got > 0
            boundary += 1
            print(
                f"BOUNDARY N={exponent} seed=2^N-{delta}: "
                f"{got} exact mantissa/demand/LOCK pairs"
            )

    # Named failing input: the LOCK must divide x+1, not x.
    bad_seed = (1 << 32) - 1
    assert bad_seed % (1 << 32) != 0
    assert (bad_seed + 1) % (1 << 32) == 0
    print(
        "REALIZED: "
        f"{pairs} pairs from {generated} mantissa-generated anchors; "
        "negative control x in place of x+1 fails at seed=2^32-1"
    )
    return pairs, boundary


def floor_log2(value: Fraction) -> int:
    assert value > 0
    k = value.numerator.bit_length() - value.denominator.bit_length()
    while value < (1 << k if k >= 0 else Fraction(1, 1 << (-k))):
        k -= 1
    while value >= (1 << (k + 1) if k + 1 >= 0 else Fraction(1, 1 << (-(k + 1)))):
        k += 1
    return k


def ray_rows(ds: list[int]) -> list[dict[str, int]]:
    return rows(ds, [1] * len(ds))


def phi_sequence(ds: list[int]) -> list[Fraction]:
    rr = ray_rows(ds)
    hsum = Fraction(1)
    out: list[Fraction] = []
    for j in range(1, len(ds)):
        hsum += Fraction(1 << rr[j]["r"], pow(3, rr[j]["A"]))
        out.append(Fraction(1 << rr[j]["e"], pow(3, rr[j]["A"])) / hsum)
    return out


def exact_wall_witnesses() -> None:
    linear = list(range(4, 49))
    deep = [18]
    for _ in range(11):
        deep.append((3 * deep[-1] + 1) // 2)
    linear_phi = phi_sequence(linear)
    deep_phi = phi_sequence(deep)
    assert all(linear_phi[i + 1] < linear_phi[i] for i in range(len(linear_phi) - 1))
    assert all(deep_phi[i + 1] < deep_phi[i] for i in range(len(deep_phi) - 1))

    # Infinite exact certificates for the raw height factor Y_J.  Since
    # Phi_J <= Y_J, these establish exponential/superexponential silence.
    assert pow(2, 4 + 2) < pow(3, 4)  # linear ratio at d=4; later ratio *=2/3
    assert pow(8, 19) < pow(9, 18)    # deep ratio^2 <= 8*(8/9)^d at d>=18
    assert all(pow(3, d) > pow(2, d + 1) for d in linear)
    assert all(pow(3, d) > pow(2, deep[i + 1] + 1) for i, d in enumerate(deep[:-1]))
    print(
        "WALL WITNESSES: exact Phi floors "
        f"linear(last3)={[floor_log2(x) for x in linear_phi[-3:]]}, "
        f"ceil3d2(last3)={[floor_log2(x) for x in deep_phi[-3:]]}; "
        "certificates 2^6<3^4 and 8^19<9^18"
    )
    # Named failing input: reversing either silence inequality must fail.
    assert not (pow(2, 6) >= pow(3, 4))
    print("NEGATIVE CONTROL: reversed linear-silence inequality fails at d=4")


def finite_prefix_quantifier_attack() -> None:
    """Exhibit why a level-22 run cannot itself certify ``sup = infinity``."""
    # Keep any tested finite prefix, then append d=g=1 forever.  In that tail
    # E_{j+1}/E_j=4/3 and Phi_j=2 E_j/H_j<2.  Thus the entire infinite
    # extension has a finite supremum (finite prefix max together with <2),
    # despite agreeing byte-for-byte with every finite-prefix observation.
    assert Fraction(4, 3) > 1
    tail_phi_upper = Fraction(2)
    assert tail_phi_upper < 3
    print(
        "QUANTIFIER COUNTERMODEL: preserve the complete level-22 prefix, then "
        "append d_j=g_j=1 forever; E_(j+1)/E_j=4/3 and Phi_j<2 on the "
        "tail, so the global supremum is finite. This is the named failing "
        "input for the finite-prefix => unbounded evidence predicate."
    )


def extract_evidence(repo_root: Path, pin: str, destination: Path) -> Path:
    archive = subprocess.run(
        ["git", "archive", "--format=tar", pin, EVIDENCE_PATH],
        cwd=repo_root,
        check=True,
        stdout=subprocess.PIPE,
    ).stdout
    with tarfile.open(fileobj=io.BytesIO(archive), mode="r:") as tf:
        tf.extractall(destination, filter="data")
    evidence = destination / EVIDENCE_PATH
    assert (evidence / "main.py").is_file()
    return evidence


def exact_scope_audit(evidence: Path) -> None:
    decisive: list[str] = []
    for name in ("strata_and_rays.py", "surplus_demand.py"):
        path = evidence / name
        tree = ast.parse(path.read_text(), filename=name)
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom) and node.module == "math":
                decisive.append(
                    f"{name}:{node.lineno}:from math import "
                    + ",".join(alias.name for alias in node.names)
                )
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                if node.func.id in {"float", "log", "log2"}:
                    decisive.append(f"{name}:{node.lineno}:call {node.func.id}")
            if isinstance(node, ast.Constant) and isinstance(node.value, float):
                decisive.append(f"{name}:{node.lineno}:float literal {node.value!r}")
    assert any("from math import log" in item for item in decisive)
    assert any("call float" in item for item in decisive)
    print("ARITHMETIC-SCOPE DEFECT: " + "; ".join(decisive))

    # Named failing input for this refutation leg: an exact-only source tree.
    exact_tree = ast.parse("from fractions import Fraction\nx=Fraction(2, 3)\n")
    assert not any(
        isinstance(node, ast.Constant) and isinstance(node.value, float)
        for node in ast.walk(exact_tree)
    )
    print("NEGATIVE CONTROL: exact-only Fraction AST makes the scope-defect predicate false")


def replace_once(path: Path, old: str, new: str) -> None:
    source = path.read_text()
    assert source.count(old) == 1, (path, old, source.count(old))
    path.write_text(source.replace(old, new))


def mutation_gate_attack(repo_root: Path, pin: str) -> None:
    with tempfile.TemporaryDirectory(prefix="surplus-mutation-") as tmp:
        evidence = extract_evidence(repo_root, pin, Path(tmp))
        target = evidence / "virtual_lock.py"
        replace_once(
            target,
            "a[1] and e[1] and not b[1] and not c[1],",
            "False,",
        )
        proc = subprocess.run(
            [sys.executable, "main.py"],
            cwd=evidence,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            timeout=120,
        )
        lines = proc.stdout.splitlines()
        fail_lines = [line for line in lines if line.startswith("FAIL ")]
        assert proc.returncode == 0
        assert fail_lines
        assert any("FAILURES=1" in line for line in lines)
        assert "all legs green" in lines

        # A repaired aggregator rejects any printed FAIL line, rather than
        # accepting the stale, earlier FAILURES=0 marker from run().
        repaired_accepts = proc.returncode == 0 and not fail_lines
        assert not repaired_accepts
        print(
            "MUTATION DEFECT: forced the final virtual-LOCK ray assertion "
            f"false; child printed {fail_lines[-1]!r} and FAILURES=1, yet "
            "pinned main returned 0 and printed 'all legs green'."
        )
        print("NEGATIVE CONTROL: reject-on-any-'FAIL ' repaired gate rejects the mutation")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, required=True)
    parser.add_argument("--pin", required=True)
    parser.add_argument("--max-depth", type=int, default=3)
    parser.add_argument("--max-gap", type=int, default=2)
    parser.add_argument("--boundary-n", type=int, default=64)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    repo_root = args.repo_root.resolve()
    with tempfile.TemporaryDirectory(prefix="surplus-source-") as tmp:
        evidence = extract_evidence(repo_root, args.pin, Path(tmp))
        exact_scope_audit(evidence)
    exhaustive_telescope(args.max_depth, args.max_gap)
    realized_and_boundary(args.boundary_n)
    exact_wall_witnesses()
    finite_prefix_quantifier_attack()
    mutation_gate_attack(repo_root, args.pin)
    print("SURPLUS INDEPENDENT AUDIT: DEFECTS REPRODUCED; EXACT FORMULAS SURVIVED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
