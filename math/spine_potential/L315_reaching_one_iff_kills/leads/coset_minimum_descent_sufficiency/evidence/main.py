#!/usr/bin/env python3
"""Exact finite evidence for carry-shifted coset-minimum descent.

This driver checks finite instances of the elementary mechanisms used by the
candidate certificate.  It does *not* prove the universally quantified
condition K_cmd or the Collatz conjecture.  All mathematical decisions use
Python integers.  OUTPUT_DIR is positional and defaults beside this script.
A full run also invokes the second leg `normal_form.py` beside this script
(the Lemma M / Lemma NF / case-split / K_B battery) and requires its exit 0.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass, replace
from itertools import product
import json
from math import gcd
from pathlib import Path
import subprocess
import sys


HERE = Path(__file__).resolve().parent
CHECKS = (
    "affine",
    "cylinder",
    "decoder",
    "coset",
    "lift",
    "witness",
    "sign",
    "corner",
)
MUTATIONS = (
    "word_bit_flip",
    "word_truncate",
    "k_increment",
    "carry_increment",
    "conductor_shift",
    "drop_carry",
    "endpoint_increment",
    "lift_increment",
    "minimum_increment",
    "twin_carry",
    "accept_equal_minimum",
    "cylinder_wrong_sign",
    "decoder_drop_anchor",
    "decoder_wrong_conductor",
    "coset_skip_first",
    "congruence_for_lift",
    "sign_truncated_decider",
    "sign_twin_carry",
)
WITNESS_MUTATIONS = MUTATIONS[:10]


class CheckFailure(AssertionError):
    pass


def require(ok: bool, message: str) -> None:
    if not ok:
        raise CheckFailure(message)


def step_plus(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def step_minus(x: int) -> int:
    return (3 * x - 1) // 2 if x & 1 else x // 2


def carry(word: tuple[int, ...]) -> int:
    """The +1 carry in 2^N F_w(x) = 3^k x + c_w."""
    c = 0
    for elapsed, bit in enumerate(word):
        c = (3 if bit else 1) * c + (1 << elapsed if bit else 0)
    return c


def affine_endpoint(z: int, word: tuple[int, ...]) -> tuple[int, int, int]:
    k = sum(word)
    c = carry(word)
    numerator = 3**k * z + c
    modulus = 1 << len(word)
    require(numerator % modulus == 0, "word is not the cylinder word of seed")
    return numerator // modulus, k, c


def follow_word(z: int, word: tuple[int, ...]) -> int:
    x = z
    for index, bit in enumerate(word):
        require((x & 1) == bit, f"parity mismatch at letter {index}")
        x = step_plus(x)
    return x


def cylinder_residue(word: tuple[int, ...], mutation: str | None = None) -> int:
    modulus = 1 << len(word)
    c = carry(word)
    sign = 1 if mutation == "cylinder_wrong_sign" else -1
    return sign * c * pow(3 ** sum(word), -1, modulus) % modulus


def keyhole_residue(z: int, A: int, K: int, mutation: str | None = None) -> int:
    modulus = 1 << A
    D = abs(modulus - 3**K)
    if mutation == "decoder_wrong_conductor" and K == 1 and A >= 5:
        D -= 2
    require(1 < D < modulus and D & 1, "inadmissible keyhole rung")
    xhat = D * (z % modulus) % modulus
    return xhat % D


def kappa(z: int, A: int, mutation: str | None = None) -> tuple[int, ...]:
    high = keyhole_residue(z, A, 1, mutation)
    if mutation == "decoder_drop_anchor":
        return (high,)
    return (keyhole_residue(z, 4, 3, mutation), high)


def decode_kappa(reading: tuple[int, int], A: int) -> tuple[int, ...]:
    """Decode by the at-most-two canonical lifts at D=2^A-3."""
    anchor, high = reading
    modulus = 1 << A
    D = modulus - 3
    candidates: list[int] = []
    inv_D = pow(D, -1, modulus)
    for xhat in (high, high + D):
        if xhat < modulus:
            residue = xhat * inv_D % modulus
            if keyhole_residue(residue, 4, 3) == anchor:
                candidates.append(residue)
    return tuple(sorted(set(candidates)))


def coset_data(D: int, b: int, mutation: str | None = None) -> tuple[int, int, tuple[int, ...]]:
    require(D >= 3 and D & 1, "bad conductor")
    require(gcd(b, D) == 1, "coset base is not a unit")
    x = b % D
    orbit: list[int] = []
    seen: set[int] = set()
    while x not in seen:
        seen.add(x)
        orbit.append(x)
        x = 2 * x % D
    require(x == b % D, "doubling orbit did not close at its base")
    minimum_pool = orbit[1:] if mutation == "coset_skip_first" else orbit
    require(minimum_pool, "empty minimum pool")
    return min(minimum_pool), len(orbit), tuple(orbit)


def is_power_of_two_ratio(y: int, m: int) -> tuple[bool, int]:
    if m <= 0 or y < m or y % m:
        return False, -1
    q = y // m
    if q <= 0 or q & (q - 1):
        return False, -1
    return True, q.bit_length() - 1


@dataclass(frozen=True)
class Witness:
    z: int
    N: int
    word: tuple[int, ...]
    k: int
    c: int
    D: int
    b: int
    y: int
    h: int
    m: int


def make_terminal_witness(z: int) -> Witness:
    """For a tested convergent seed, stop at 1 and use its principal coset."""
    require(z >= 3, "candidate condition starts at z=3")
    x = z
    letters: list[int] = []
    steps = 0
    while x != 1:
        letters.append(x & 1)
        x = step_plus(x)
        steps += 1
        require(steps < 10000, "finite census trajectory cap exceeded")
    while len(letters) < 5 or (1 << len(letters)) <= z:
        # 1 -> 2 -> 1; preserve terminal value while raising the decoder height.
        letters.extend((1, 0))
    word = tuple(letters)
    y, k, c = affine_endpoint(z, word)
    N = len(word)
    b = 3**k * z + c
    D = (1 << N) - 3**k
    # Here b=2^N.  Thus b lies in the principal doubling coset <2>, whose
    # least positive representative is 1; do not enumerate its potentially
    # enormous order.
    require(b == 1 << N, "terminal witness did not land at 1")
    m = 1
    ok, h = is_power_of_two_ratio(y, m)
    require(ok, "terminal witness has no exact power-of-two lift")
    return Witness(z, N, word, k, c, D, b, y, h, m)


def validate_witness(w: Witness) -> None:
    require(w.z >= 3, "seed below quantified domain")
    require(w.N >= 5 and len(w.word) == w.N, "word/height mismatch")
    require(all(bit in (0, 1) for bit in w.word), "non-binary word")
    require(w.k == sum(w.word), "ones count mismatch")
    require(w.c == carry(w.word), "carry mismatch")
    reading = kappa(w.z, w.N)
    decoded = decode_kappa(reading, w.N)
    residue = w.z % (1 << w.N)
    require(residue not in (0, 1), "decoder is at its exceptional fiber")
    require(decoded == (residue,), f"keyhole decoder mismatch: {decoded} vs {residue}")
    require(cylinder_residue(w.word) == residue, "cylinder/keyhole word mismatch")
    require(w.D == (1 << w.N) - 3**w.k and w.D >= 3,
            "conductor identity or integer sign failed")
    require(w.b == 3**w.k * w.z + w.c, "carry-shifted base mismatch")
    require(w.b % (1 << w.N) == 0, "affine numerator is not integral")
    require(w.y == w.b // (1 << w.N), "endpoint quotient mismatch")
    require(follow_word(w.z, w.word) == w.y, "affine endpoint is not realized")
    require(gcd(w.b, w.D) == 1, "base is not a conductor unit")
    require(w.b == 1 << w.N, "finite evidence witness is not principal-coset")
    require(w.b % w.D == pow(2, w.N, w.D), "principal coset membership failed")
    require(w.m == 1, "principal coset minimum is not 1")
    ok, actual_h = is_power_of_two_ratio(w.y, w.m)
    require(ok and w.h == actual_h, "exact integer lift mismatch")
    x = w.y
    for _ in range(w.h):
        require(x % 2 == 0, "claimed zero-run has an odd value")
        x //= 2
    require(x == w.m, "zero-run did not land on the coset minimum")
    require(w.m < w.z, "coset minimum is not a strict descent")


def mutated_witness(w: Witness, name: str) -> Witness:
    if name == "word_bit_flip":
        word = (1 - w.word[0],) + w.word[1:]
        return replace(w, word=word)
    if name == "word_truncate":
        return replace(w, word=w.word[:-1])
    if name == "k_increment":
        return replace(w, k=w.k + 1)
    if name == "carry_increment":
        return replace(w, c=w.c + 1)
    if name == "conductor_shift":
        return replace(w, D=w.D + 2)
    if name == "drop_carry":
        return replace(w, b=3**w.k * w.z)
    if name == "endpoint_increment":
        return replace(w, y=w.y + 1)
    if name == "lift_increment":
        return replace(w, h=w.h + 1)
    if name == "minimum_increment":
        return replace(w, m=w.m + 1)
    if name == "twin_carry":
        return replace(w, c=-w.c)
    raise ValueError(name)


def check_affine(cap: int, mutation: str | None = None) -> dict[str, object]:
    require(mutation is None, "affine check has no direct mutation")
    instances = 0
    for z in range(1, cap + 1):
        x = z
        word: list[int] = []
        for _ in range(18):
            word.append(x & 1)
            x = step_plus(x)
            endpoint, _, _ = affine_endpoint(z, tuple(word))
            require(endpoint == x, f"affine identity failed at seed {z}")
            instances += 1
    return {"seeds": cap, "prefix_depth": 18, "instances": instances,
            "arithmetic": "exact integers"}


def check_cylinder(cap: int, mutation: str | None = None) -> dict[str, object]:
    residues_checked = 0
    for N in range(1, cap + 1):
        seen: set[int] = set()
        for word in product((0, 1), repeat=N):
            q = cylinder_residue(word, mutation)
            require(q not in seen, f"cylinder collision at N={N}, q={q}")
            seen.add(q)
            x = q
            for bit in word:
                require((x & 1) == bit, f"cylinder parity mismatch at N={N}")
                x = step_plus(x)
            require((3 ** sum(word) * q + carry(word)) % (1 << N) == 0,
                    "cylinder congruence failed")
            residues_checked += 1
        require(len(seen) == 1 << N, f"cylinder map not bijective at N={N}")
    return {"max_height": cap, "word_residues": residues_checked,
            "proof_model": "exhaustive full residue rings"}


def check_decoder(cap: int, mutation: str | None = None) -> dict[str, object]:
    residues = 0
    for A in range(5, cap + 1):
        fibers: dict[tuple[int, ...], list[int]] = {}
        for z in range(1 << A):
            fibers.setdefault(kappa(z, A, mutation), []).append(z)
            residues += 1
        collisions = sorted(tuple(values) for values in fibers.values() if len(values) > 1)
        require(collisions == [(0, 1)], f"decoder partition failed at A={A}: {collisions[:8]}")
        if mutation is None:
            for z in range(2, 1 << A):
                require(decode_kappa(kappa(z, A), A) == (z,),
                        f"closed decoder failed at A={A}, z={z}")
    return {"heights": f"5..{cap}", "residues": residues,
            "only_double_fiber": [0, 1]}


def check_coset(cap: int, mutation: str | None = None) -> dict[str, object]:
    unit_cosets = 0
    max_order = 0
    for D in range(3, cap + 1, 2):
        for b in range(1, D):
            if gcd(b, D) != 1:
                continue
            m, order, orbit = coset_data(D, b, mutation)
            require(1 <= m < D and len(set(orbit)) == order, "bad coset census")
            require(pow(2, order, D) == 1, "reported order does not close")
            require(all((b * pow(2, j, D)) % D in orbit for j in range(order)),
                    "coset not closed under doubling")
            if b == 1:
                require(m == 1, f"principal coset minimum changed at D={D}")
            unit_cosets += 1
            max_order = max(max_order, order)
    return {"odd_conductors": f"3..{cap}", "unit_bases": unit_cosets,
            "maximum_order_seen": max_order}


def check_lift(mutation: str | None = None) -> dict[str, object]:
    # Congruence alone is the constant-stride ghost: 6 == 1 (mod 5), but
    # no run of halvings takes 6 to 1.
    D, b, y, m = 5, 1, 6, 1
    _, _, orbit = coset_data(D, b)
    congruent = y % D in orbit
    exact, _ = is_power_of_two_ratio(y, m)
    accepted = congruent if mutation == "congruence_for_lift" else exact
    require(congruent and not accepted,
            "congruence-only ghost was accepted as an exact integer lift")
    equal_descent = 5 <= 5 if mutation == "accept_equal_minimum" else 5 < 5
    require(not equal_descent, "non-strict coset descent was accepted")
    exact_good, h = is_power_of_two_ratio(8, 1)
    require(exact_good and h == 3, "positive lift control failed")
    return {"ghost": {"D": D, "y": y, "m": m, "same_coset": congruent,
                        "power_of_two_lift": exact},
            "positive_control": {"y": 8, "m": 1, "h": h}}


def check_witness(cap: int, mutation: str | None = None) -> dict[str, object]:
    if mutation in WITNESS_MUTATIONS:
        base = make_terminal_witness(27)
        bad = mutated_witness(base, mutation)
        validate_witness(bad)
        return {"mutation": mutation, "accepted": True}
    max_N = -1
    max_seed = -1
    total_letters = 0
    for z in range(3, cap + 1):
        witness = make_terminal_witness(z)
        validate_witness(witness)
        if witness.N > max_N:
            max_N, max_seed = witness.N, z
        total_letters += witness.N
    require(max_N > 5, "witness census never left a fixed shallow window")
    return {"seeds": f"3..{cap}", "witnesses": max(0, cap - 2),
            "maximum_height": max_N, "first_seed_at_maximum": max_seed,
            "total_letters": total_letters,
            "scope": "finite evidence only; witnesses use tested convergence to 1"}


def check_sign(mutation: str | None = None) -> dict[str, object]:
    word = (1, 1, 0)
    c = carry(word)
    require(c == 5, "110 carry changed")
    plus_core = c // ((1 << 3) - 3**2)
    twin_core = -c // ((1 << 3) - 3**2)
    require((plus_core, twin_core) == (-5, 5), "signed fixed points changed")
    x = 5
    cycle = []
    for _ in range(3):
        cycle.append(x)
        x = step_minus(x)
    require(cycle == [5, 7, 10] and x == 5, "3n-1 twin control failed")
    if mutation == "sign_twin_carry":
        require(plus_core == twin_core, "planted sign erasure was detected")
    return {"word": "110", "plus_carry": c, "plus_core": plus_core,
            "minus_core": twin_core, "minus_cycle": cycle,
            "sign_site": "c_w changes sign; conductor does not"}


def check_corner(mutation: str | None = None) -> dict[str, object]:
    N, k = 84, 53
    exact_supercritical = 3**k > 2**N
    # Deliberately truncated display constant 1.584, never used for decisions.
    truncated_supercritical = 1584 * k > 1000 * N
    require(exact_supercritical and not truncated_supercritical,
            "truncated-constant control no longer separates the signs")
    decision = truncated_supercritical if mutation == "sign_truncated_decider" else exact_supercritical
    require(decision == exact_supercritical, "corner sign was decided by a truncated constant")
    return {"N": N, "k": k, "exact": "3^53 > 2^84",
            "truncated_display": "53*1.584 < 84 (wrong sign)",
            "decision": "exact integer power comparison"}


def run_checks(quick: bool, mutation: str | None = None) -> dict[str, object]:
    if mutation in WITNESS_MUTATIONS:
        return {"witness": check_witness(27, mutation)}
    if mutation == "cylinder_wrong_sign":
        return {"cylinder": check_cylinder(5, mutation)}
    if mutation in ("decoder_drop_anchor", "decoder_wrong_conductor"):
        return {"decoder": check_decoder(8, mutation)}
    if mutation == "coset_skip_first":
        return {"coset": check_coset(15, mutation)}
    if mutation == "congruence_for_lift":
        return {"lift": check_lift(mutation)}
    if mutation == "accept_equal_minimum":
        return {"lift": check_lift(mutation)}
    if mutation == "sign_truncated_decider":
        return {"corner": check_corner(mutation)}
    if mutation == "sign_twin_carry":
        return {"sign": check_sign(mutation)}
    require(mutation is None, f"unknown mutation: {mutation}")
    return {
        "affine": check_affine(80 if quick else 240),
        "cylinder": check_cylinder(9 if quick else 12),
        "decoder": check_decoder(12 if quick else 16),
        "coset": check_coset(45 if quick else 95),
        "lift": check_lift(),
        "witness": check_witness(2500 if quick else 20000),
        "sign": check_sign(),
        "corner": check_corner(),
    }


def run_normal_form_leg(output_dir: Path, quick: bool) -> dict[str, object]:
    command = [sys.executable, str(HERE / "normal_form.py"),
               str(output_dir / "normal_form")]
    if quick:
        command.append("--quick")
    proc = subprocess.run(command, text=True, capture_output=True, check=False)
    (output_dir / "normal_form.log").write_text(
        f"command: {' '.join(command)}\nreturncode: {proc.returncode}\n"
        f"--- stdout ---\n{proc.stdout}\n--- stderr ---\n{proc.stderr}\n",
        encoding="utf-8",
    )
    require(proc.returncode == 0, "normal-form leg failed")
    return json.loads(
        (output_dir / "normal_form" / "results.json").read_text(encoding="utf-8"))


def audit_mutations(output_dir: Path, quick: bool) -> dict[str, object]:
    mutation_dir = output_dir / "mutations"
    mutation_dir.mkdir(parents=True, exist_ok=True)
    rejected: list[str] = []
    for name in MUTATIONS:
        target = mutation_dir / name
        command = [sys.executable, str(Path(__file__).resolve()), str(target),
                   "--quick", "--mutation", name]
        proc = subprocess.run(command, text=True, capture_output=True, check=False)
        (mutation_dir / f"{name}.log").write_text(
            f"command: {' '.join(command)}\nreturncode: {proc.returncode}\n"
            f"--- stdout ---\n{proc.stdout}\n--- stderr ---\n{proc.stderr}\n",
            encoding="utf-8",
        )
        require(proc.returncode != 0, f"planted mutation was accepted: {name}")
        rejected.append(name)
    return {"attempted": len(MUTATIONS), "rejected": rejected,
            "fail_closed": len(rejected) == len(MUTATIONS)}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("output_dir", nargs="?", type=Path, default=HERE / "output")
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--mutation", choices=MUTATIONS)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    results = run_checks(args.quick, args.mutation)
    if args.mutation is not None:
        # Reaching here means the planted corruption escaped its target check.
        (args.output_dir / "MUTATION_ACCEPTED.json").write_text(
            json.dumps({"mutation": args.mutation, "results": results}, indent=2) + "\n",
            encoding="utf-8",
        )
        return 0
    results["mutation_audit"] = audit_mutations(args.output_dir, args.quick)
    results["normal_form_leg"] = run_normal_form_leg(args.output_dir, args.quick)
    results["claim_scope"] = (
        "Finite exact evidence for certificate mechanisms only; not a proof of K_cmd "
        "or of any universal Collatz statement."
    )
    results["checks"] = list(CHECKS) + ["normal_form_leg"]
    target = args.output_dir / "results.json"
    target.write_text(json.dumps(results, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(results, indent=2, sort_keys=True))
    print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (CheckFailure, ValueError) as exc:
        print(f"CHECK FAILED: {exc}", file=sys.stderr)
        raise SystemExit(1)
