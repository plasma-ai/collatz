#!/usr/bin/env python3
"""Independent exact attacks on the pinned L600 whole surface.

The mathematical reproduction is structurally disjoint from the author's
forward residue/q scans: it lifts a parity cylinder one bit at a time by local
branch tests, and solves 9**q = 1 + 8R in the finite 2-power unit group with a
baby-step/giant-step discrete logarithm.  It never scans q and never uses the
card's carry recurrence to construct R.

The evidence-contract attack extracts committed bytes from the supplied pin,
mutates two claimed checks to be maximally false, and verifies that the pinned
driver nevertheless returns zero and prints its all-pass line.  A gated-copy
negative control must reject the same mutation.
"""

from __future__ import annotations

import argparse
import io
from math import isqrt
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile


EVIDENCE_PATH = "math/g1_tower/L600_post_tape_universality/evidence"


def shortcut_t(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def iterate(x: int, steps: int) -> int:
    for _ in range(steps):
        x = shortcut_t(x)
    return x


def parity_word(x: int, length: int) -> tuple[int, ...]:
    out: list[int] = []
    for _ in range(length):
        out.append(x & 1)
        x = shortcut_t(x)
    return tuple(out)


def lift_residue_locally(word: tuple[int, ...]) -> int:
    """Lift the unique cylinder residue by testing the two local branches."""
    residue = 0
    for index, wanted in enumerate(word):
        candidates = (residue, residue + (1 << index))
        matches = [x for x in candidates if (iterate(x, index) & 1) == wanted]
        assert len(matches) == 1, (word, index, candidates, matches)
        residue = matches[0]
    assert parity_word(residue, len(word)) == word
    return residue


def discrete_log_9(target: int, bits: int) -> int:
    """Solve 9**q = target mod 2**(bits+3) by meet in the middle."""
    order = 1 << bits
    modulus = 1 << (bits + 3)
    target %= modulus
    width = isqrt(order - 1) + 1
    babies: dict[int, int] = {}
    value = 1
    for j in range(width):
        babies.setdefault(value, j)
        value = value * 9 % modulus
    giant_factor = pow(pow(9, width, modulus), -1, modulus)
    gamma = target
    for i in range((order + width - 1) // width + 1):
        if gamma in babies:
            q = i * width + babies[gamma]
            if q < order and pow(9, q, modulus) == target:
                return q
        gamma = gamma * giant_factor % modulus
    raise AssertionError((target, bits, order))


def q_for_residue(residue: int, bits: int) -> int:
    q = discrete_log_9((1 + 8 * residue) % (1 << (bits + 3)), bits)
    assert f_mod(q, bits) == residue
    return q


def f_mod(q: int, bits: int) -> int:
    modulus = 1 << (bits + 3)
    numerator = (pow(9, q, modulus) - 1) % modulus
    assert numerator % 8 == 0
    return numerator // 8


def reproduce_theorem_one(max_h: int) -> int:
    total = 0
    for h in range(1, max_h + 1):
        for code in range(1, 1 << h, 2):
            word = tuple((code >> k) & 1 for k in range(h))
            residue = lift_residue_locally(word)
            q = q_for_residue(residue, h)
            assert 1 <= q < (1 << h) and q & 1
            y = (pow(9, q) - 1) // 8
            n = (1 << (2 * q)) - 1
            assert iterate(n, 2 * q + 3) == y
            assert parity_word(y, h) == word
            assert n.bit_length() == 2 * q
            assert sum((n >> k) & 1 for k in range(2 * q + 3, 2 * q + 3 + h)) == 0
            # The locally minimal realization pays at least its bottom bit.
            assert residue.bit_count() >= 1
            total += 1
        print(f"DISJOINT THEOREM1 h={h}: {1 << (h - 1)} words")

    # Named failing input: q+1 cannot realize the fixed odd-start word w=(1,0).
    word = (1, 0)
    residue = lift_residue_locally(word)
    q = q_for_residue(residue, 2)
    wrong_y = (pow(9, q + 1) - 1) // 8
    assert parity_word(wrong_y, 2) != word
    print("NEGATIVE CONTROL: q+1 rejected for word 10")
    return total


def boundary_and_endpoint(exponents: tuple[int, ...]) -> int:
    checked = 0
    dropped_term_rejected = False
    for exponent in exponents:
        for delta in (1, 3, 5):
            seed = (1 << exponent) - delta
            horizon = exponent + 8
            word = parity_word(seed, horizon)
            x = seed
            odd_count = 0
            direct_carry = 0  # N=0 base case: x_0=n, hence C_0=0.
            assert direct_carry == (1 << 0) * x - pow(3, odd_count) * seed
            previous_residue = 0
            for k, bit in enumerate(word):
                next_x = shortcut_t(x)
                next_odd_count = odd_count + bit
                next_direct = (1 << (k + 1)) * next_x - pow(3, next_odd_count) * seed
                expected = (3 if bit else 1) * direct_carry + bit * (1 << k)
                assert next_direct == expected, (exponent, delta, k)
                residue = lift_residue_locally(word[: k + 1])
                assert residue == seed % (1 << (k + 1))
                eta = (residue - previous_residue) >> k
                assert eta in (0, 1) and eta == ((seed >> k) & 1)
                if bit and next_direct != 3 * direct_carry:
                    dropped_term_rejected = True
                previous_residue = residue
                x, odd_count, direct_carry = next_x, next_odd_count, next_direct
            checked += 1
            print(
                f"BOUNDARY N={exponent} seed=2^N-{delta}: "
                f"C0/base, {horizon} direct carries, residues, eta bits"
            )
    assert dropped_term_rejected
    print("NEGATIVE CONTROL: dropping omega_N*2^N rejected at the endpoint base lift")
    return checked


def clearance_fence(max_depth: int) -> int:
    depths = [d for d in (4, 8, 16, 24, 32) if d <= max_depth]
    assert depths
    last_bound = None
    for depth in depths:
        word = (1, 0, 0) + (1,) * depth + (0,)
        bits = len(word)
        y_residue = lift_residue_locally(word)
        q = q_for_residue(y_residue, bits)
        assert q % 4 == 1
        assert f_mod(q, bits) == y_residue
        assert parity_word(y_residue, bits) == word
        q_next = q + (1 << bits)
        assert f_mod(q_next, bits) == y_residue
        anchor = iterate(y_residue, 3)
        run_depth = 0
        while ((anchor + 1) >> run_depth) % 2 == 0:
            run_depth += 1
        assert run_depth == depth
        bound = 3 * depth - 4
        assert last_bound is None or last_bound < bound
        last_bound = bound
        wrong_q = q ^ (1 << (bits - 1))
        assert f_mod(wrong_q, bits) != y_residue
        print(
            f"CLEARANCE depth={depth} K={bits}: q={q} mod 2^K, "
            f"q+s*2^K arbitrarily late, Q0>={bound}"
        )
    print("NEGATIVE CONTROL: flipped top q bit rejected for every clearance prefix")
    return int(last_bound)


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


def replace_once(path: Path, old: str, new: str) -> None:
    text = path.read_text()
    assert text.count(old) == 1, (path, old, text.count(old))
    path.write_text(text.replace(old, new))


def apply_false_mutations(evidence: Path) -> None:
    path = evidence / "extended_post_tape2.py"
    replace_once(
        path,
        "        w0, w1 = parity_word_mod(y0, H), parity_word_mod(y1, H)\n",
        "        w0 = parity_word_mod(y0, H)\n"
        "        w1 = (1 - w0[0],) + w0[1:]  # verification mutation\n",
    )
    replace_once(
        path,
        "        pred_le = 2 ** (dn + g) > 3 ** d           # word-determined prediction\n",
        "        pred_le = not (2 ** (dn + g) > 3 ** d)   # verification mutation\n",
    )


def run_driver(evidence: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(evidence / "main.py")],
        cwd=evidence,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )


def evidence_mutation_audit(repo_root: Path, pin: str) -> None:
    with tempfile.TemporaryDirectory(prefix="l600_mutation_") as tmp:
        base = extract_evidence(repo_root, pin, Path(tmp) / "base")
        mutated = Path(tmp) / "mutated"
        shutil.copytree(base, mutated)
        apply_false_mutations(mutated)
        result = run_driver(mutated)
        assert result.returncode == 0, result.stdout[-4000:]
        assert "mismatches = 36" in result.stdout
        assert "prediction wrong at 1781129 (100.000000%)" in result.stdout
        assert "POST-TAPE UNIVERSALITY EVIDENCE: ALL CHECKS PASS" in result.stdout
        print(
            "MUTATION CERTIFICATE: 36 class mismatches and 1,781,129/1,781,129 "
            "wrong bank predictions still return 0 and print ALL CHECKS PASS"
        )

        gated = Path(tmp) / "gated"
        shutil.copytree(base, gated)
        apply_false_mutations(gated)
        gate_path = gated / "extended_post_tape2.py"
        replace_once(
            gate_path,
            'print(f"   H in 8..64, 6 residues each: mismatches = {bad}")\n',
            'assert bad == 0, f"class-invariance mismatches: {bad}"\n'
            'print(f"   H in 8..64, 6 residues each: mismatches = {bad}")\n',
        )
        rejected = run_driver(gated)
        assert rejected.returncode != 0
        assert "class-invariance mismatches: 36" in rejected.stdout
        print("NEGATIVE CONTROL: an exit-determining gate rejects the same mutation")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, required=True)
    parser.add_argument("--pin", required=True)
    parser.add_argument("--max-h", type=int, required=True)
    parser.add_argument("--boundary-n", type=int, required=True)
    parser.add_argument("--clearance-depth", type=int, required=True)
    args = parser.parse_args()
    repo_root = args.repo_root.resolve()
    assert (repo_root / ".git").exists() or (repo_root / ".git").is_file()
    assert 1 <= args.max_h <= 10
    assert args.boundary_n in (32, 64, 128)
    assert 4 <= args.clearance_depth <= 32

    theorem_words = reproduce_theorem_one(args.max_h)
    exponents = tuple(n for n in (32, 64, 128) if n <= args.boundary_n)
    boundary_seeds = boundary_and_endpoint(exponents)
    clearance_bound = clearance_fence(args.clearance_depth)
    evidence_mutation_audit(repo_root, args.pin)
    print(
        "L600 ATTACK COMPLETE: "
        f"theorem_words={theorem_words}, boundary_seeds={boundary_seeds}, "
        f"largest_clearance_bound={clearance_bound}, evidence_defect=reproduced"
    )


if __name__ == "__main__":
    main()
