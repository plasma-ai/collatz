#!/usr/bin/env python3
"""Structurally disjoint exact audit of LIFTBIT laws (A)--(E) and evidence.

The law reproduction constructs each cylinder by local two-lift parity tests,
never by the author's carry formula and never by forward enumeration of the
whole residue table.  The evidence attack also mutates the sign-site in each
of the three author legs and confirms that every mutation is rejected.
"""

from __future__ import annotations

import argparse
import ast
import io
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile


EVIDENCE_PATH = (
    "math/spine_potential/L527_g1_tower_kill/leads/"
    "lift_bit_law_of_record/evidence"
)


def shortcut_t(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def iterate(x: int, count: int) -> int:
    for _ in range(count):
        x = shortcut_t(x)
    return x


def parity_word(x: int, count: int) -> tuple[int, ...]:
    out: list[int] = []
    for _ in range(count):
        out.append(x & 1)
        x = shortcut_t(x)
    return tuple(out)


def v2(x: int) -> int:
    assert x > 0
    return (x & -x).bit_length() - 1


def local_state(word: tuple[int, ...]) -> dict[str, list[int]]:
    """Build R/eta/alpha by local parity lifting, with no cylinder carry."""
    residues = [0]
    endpoints = [0]
    etas: list[int] = []
    conductors = [1]
    odd_count = 0
    for index, wanted in enumerate(word):
        old = residues[-1]
        candidates = (old, old + (1 << index))
        matches = [x for x in candidates if (iterate(x, index) & 1) == wanted]
        assert len(matches) == 1, (word, index, candidates, matches)
        new = matches[0]
        eta = (new - old) >> index
        alpha = endpoints[-1]
        conductor = conductors[-1]
        assert eta == ((alpha + wanted) & 1)
        beta = alpha & 1
        old_congruence_lift = old + beta * (1 << index)
        assert (iterate(old_congruence_lift, index) & 1) == 0
        assert eta == (beta ^ wanted)
        chosen = alpha + eta * conductor
        expected_next = (
            (3 * chosen + 1) // 2 if wanted else chosen // 2
        )
        residues.append(new)
        etas.append(eta)
        odd_count += wanted
        conductors.append(pow(3, odd_count))
        endpoints.append(iterate(new, index + 1))
        assert endpoints[-1] == expected_next
        assert 0 <= endpoints[-1] < conductors[-1]
    assert parity_word(residues[-1], len(word)) == word
    return {"R": residues, "alpha": endpoints, "eta": etas, "G": conductors}


def eta_integer(etas: list[int], start: int, length: int) -> int:
    return sum(etas[start + j] << j for j in range(length))


def anchors(word: tuple[int, ...]) -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    index = 0
    while index < len(word):
        if word[index] == 0:
            index += 1
            continue
        start = index
        while index < len(word) and word[index] == 1:
            index += 1
        if index < len(word):
            out.append((start, index - start))
    return out


def audit_grammar(max_h: int) -> dict[str, int]:
    counts = {
        "words": 0,
        "dictionary": 0,
        "runs": 0,
        "exits": 0,
        "gaps": 0,
        "hops": 0,
        "forced": 0,
        "zero_faces": 0,
    }
    q_by_depth: dict[int, set[int]] = {}
    forced_negative_control = None
    zero_face_certificate = None
    for h in range(1, max_h + 1):
        for code in range(1 << h):
            word = tuple((code >> k) & 1 for k in range(h))
            state = local_state(word)
            counts["words"] += 1
            counts["dictionary"] += h
            aps = anchors(word)
            for r, depth in aps:
                alpha = state["alpha"][r]
                conductor = state["G"][r]
                q_run = eta_integer(state["eta"], r, depth)
                modulus = 1 << depth
                expected = (-(alpha + 1) * pow(conductor, -1, modulus)) % modulus
                assert q_run == expected
                assert (q_run == 0) == ((alpha + 1) % modulus == 0)
                q_by_depth.setdefault(depth, set()).add(q_run)
                counts["runs"] += 1

                q_exit = eta_integer(state["eta"], r, depth + 1)
                modulus_exit = 1 << (depth + 1)
                expected_exit = (
                    ((1 << depth) - alpha - 1)
                    * pow(conductor, -1, modulus_exit)
                ) % modulus_exit
                assert q_exit == expected_exit
                assert (q_exit == 0) == (v2(alpha + 1) == depth)
                counts["exits"] += 1

                if conductor < (1 << depth):
                    assert sum(state["eta"][r : r + depth]) >= 1
                    counts["forced"] += 1
                    if forced_negative_control is None:
                        forced_negative_control = (word, r, depth, conductor)

            for (r, depth), (rp, next_depth) in zip(aps, aps[1:]):
                exit_index = r + depth
                gap = rp - exit_index
                assert gap >= 1
                alpha_exit = state["alpha"][exit_index]
                conductor_exit = state["G"][exit_index]
                q_gap = eta_integer(state["eta"], exit_index, gap + 1)
                gap_modulus = 1 << (gap + 1)
                expected_gap = (
                    ((1 << gap) - alpha_exit)
                    * pow(conductor_exit, -1, gap_modulus)
                ) % gap_modulus
                assert q_gap == expected_gap
                assert (q_gap == 0) == (v2(alpha_exit) == gap)
                counts["gaps"] += 1

                length = depth + gap
                modulus = 1 << length
                q_hop = eta_integer(state["eta"], r, length)
                inv3 = pow(pow(3, depth, 1 << gap), -1, 1 << gap)
                expected_hop = (
                    ((1 << depth) * inv3 - state["alpha"][r] - 1)
                    * pow(state["G"][r], -1, modulus)
                ) % modulus
                assert q_hop == expected_hop
                h_odd = (
                    state["alpha"][r] + state["G"][r] * q_hop + 1
                ) >> depth
                assert h_odd & 1
                assert state["alpha"][rp] == (pow(3, depth) * h_odd - 1) >> gap
                counts["hops"] += 1

                through_next_exit = rp + next_depth + 1
                if through_next_exit <= h and not any(
                    state["eta"][r:through_next_exit]
                ):
                    m = (state["alpha"][r] + 1) >> depth
                    mp = (state["alpha"][rp] + 1) >> next_depth
                    assert mp * (1 << (next_depth + gap)) == pow(3, depth) * m + (
                        (1 << gap) - 1
                    )
                    counts["zero_faces"] += 1
                    if zero_face_certificate is None:
                        zero_face_certificate = (word, r, depth, gap, next_depth)

    nonconstant = [(d, sorted(values)) for d, values in q_by_depth.items() if len(values) > 1]
    assert nonconstant
    assert forced_negative_control is not None
    assert zero_face_certificate is not None
    # Named failing input: dropping omega at N=0 falsifies the word (1,) dictionary.
    one = local_state((1,))
    assert one["eta"][0] == 1 and one["alpha"][0] == 0
    assert one["eta"][0] != (one["alpha"][0] + 0) % 2
    print(
        "GRAMMAR CERTIFICATE: "
        f"counts={counts}; depth alone is nonconstant at {nonconstant[0]}; "
        f"all-zero THEOREM-U face={zero_face_certificate}"
    )
    print(
        "NEGATIVE CONTROL: dropping omega from eta=(alpha+omega) mod 2 "
        "fails at N=0, word 1; zeroing a forced window fails at "
        f"{forced_negative_control}"
    )
    return counts


def boundary_family(max_n: int) -> int:
    checked = 0
    for exponent in (32, 64, 128):
        if exponent > max_n:
            continue
        for delta in (1, 3, 5):
            seed = (1 << exponent) - delta
            word = parity_word(seed, exponent + 16)
            state = local_state(word)
            for n, residue in enumerate(state["R"]):
                assert residue == seed % (1 << n) if n else residue == 0
            assert state["eta"] == [((seed >> n) & 1) for n in range(len(word))]

            # Exact late all-zero condition in (E), derived from the actual
            # cylinder rather than the carry recurrence.
            x = seed
            odd_count = 0
            late_conditions = 0
            depths: list[int] = []
            xs = [seed]
            for bit in word:
                odd_count += bit
                x = shortcut_t(x)
                xs.append(x)
            for r in range(exponent, len(word)):
                if word[r] != 1 or (r and word[r - 1] != 0):
                    continue
                depth = v2(xs[r] + 1)
                if r + depth > len(word):
                    continue
                conductor = pow(3, sum(word[:r]))
                carry_direct = (1 << r) * xs[r] - conductor * seed
                alpha_from_mod3 = (
                    carry_direct * pow(1 << r, -1, conductor)
                ) % conductor
                assert alpha_from_mod3 == xs[r]
                assert alpha_from_mod3 % (1 << depth) == (1 << depth) - 1
                late_conditions += 1
                depths.append(depth)
            assert late_conditions > 0, (exponent, delta)
            checked += 1
            print(
                f"BOUNDARY N={exponent} seed=2^N-{delta}: local eta tape and "
                f"{late_conditions} exact condition-(E) anchors, depths={depths[:6]}"
            )
    return checked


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
    source = path.read_text()
    assert source.count(old) == 1, (path, source.count(old), old)
    path.write_text(source.replace(old, new))


def run_main(evidence: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(evidence / "main.py")],
        cwd=evidence,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )


def sign_site_mutations(repo_root: Path, pin: str) -> None:
    mutations = [
        (
            "independent_converge_check.py",
            "        C = 3 * C + (1 << N) if om else C\n",
            "        C = 3 * C if om else C  # verification mutation\n",
        ),
        (
            "lift_bit_grammar_check.py",
            "        c_next = (3 if w else 1) * c + w * (1 << n)\n",
            "        c_next = (3 if w else 1) * c  # verification mutation\n",
        ),
        (
            "independent_forced_window_audit.py",
            "                c_next = (3 if w else 1) * c + w * (1 << k)\n",
            "                c_next = (3 if w else 1) * c  # verification mutation\n",
        ),
    ]
    with tempfile.TemporaryDirectory(prefix="liftbit_mutations_") as tmp:
        base = extract_evidence(repo_root, pin, Path(tmp) / "base")
        for index, (filename, old, new) in enumerate(mutations):
            mutated = Path(tmp) / f"mutation_{index}"
            shutil.copytree(base, mutated)
            replace_once(mutated / filename, old, new)
            result = run_main(mutated)
            assert result.returncode != 0, (filename, result.stdout[-4000:])
            print(f"SIGN-SITE MUTATION REJECTED: {filename}, aggregate exit={result.returncode}")


def float_scope_attack(repo_root: Path, pin: str) -> None:
    with tempfile.TemporaryDirectory(prefix="liftbit_float_scope_") as tmp:
        evidence = extract_evidence(repo_root, pin, Path(tmp))
        source = (evidence / "independent_converge_check.py").read_text()
        tree = ast.parse(source)
        log_calls = [
            node.lineno
            for node in ast.walk(tree)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "log"
        ]
        fractional_powers = [
            node.lineno
            for node in ast.walk(tree)
            if isinstance(node, ast.BinOp)
            and isinstance(node.op, ast.Pow)
            and isinstance(node.right, ast.Constant)
            and isinstance(node.right.value, float)
        ]
        assert log_calls and fractional_powers
        main_source = (evidence / "main.py").read_text()
        assert '"independent_converge_check.py"' in main_source
        exact_control = ast.parse("x = 2**8 > 3**5\nassert x\n")
        assert not any(
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "log"
            for node in ast.walk(exact_control)
        )
        print(
            "FLOAT-SCOPE CERTIFICATE: aggregated exit-bearing leg calls math.log "
            f"at lines {log_calls} and fractional powers at lines {fractional_powers}"
        )
        print("NEGATIVE CONTROL: exact-integer AST has no float carrier")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, required=True)
    parser.add_argument("--pin", required=True)
    parser.add_argument("--max-h", type=int, required=True)
    parser.add_argument("--boundary-n", type=int, required=True)
    args = parser.parse_args()
    assert 3 <= args.max_h <= 12
    assert args.boundary_n in (32, 64, 128)
    repo_root = args.repo_root.resolve()

    counts = audit_grammar(args.max_h)
    boundary = boundary_family(args.boundary_n)
    sign_site_mutations(repo_root, args.pin)
    float_scope_attack(repo_root, args.pin)
    print(
        "LIFTBIT ATTACK COMPLETE: "
        f"words={counts['words']}, boundary_seeds={boundary}, "
        "all_sign_mutations_rejected=true, exact-arithmetic_scope=false"
    )


if __name__ == "__main__":
    main()
