#!/usr/bin/env python3
"""Independent fresh-parameter checks for the K^s => K certificate.

This driver intentionally imports no filed evidence.  It implements the carry,
rotation, 2-adic prefix, and signed shortcut definitions directly with Python
exact integers/Fractions.  The optional output directory defaults beside this
script so a verifier can rerun it without overwriting the preserved output.

Finite checks cannot establish KH1 or KH2.  They target the certificate seams:
the rotation/divisibility weakening, the exact 15/37 repetition obstruction,
the first all-word-census period not filed (p=25, in the fresh k=6 stratum),
and the finite cylinder identities used by K1's no-divergence implication.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
from fractions import Fraction
from pathlib import Path


Word = tuple[int, ...]


def carry(word: Word) -> int:
    """The +1 affine carry in time order."""
    c = 0
    for i, bit in enumerate(word):
        if bit:
            c = 3 * c + (1 << i)
    return c


def rotate(word: Word, j: int = 1) -> Word:
    j %= len(word)
    return word[j:] + word[:j]


def profile(word: Word) -> tuple[int, int, int]:
    p = len(word)
    k = sum(word)
    return p, k, (1 << p) - pow(3, k)


def direct_residues(word: Word) -> tuple[int, ...]:
    p, _k, delta = profile(word)
    assert p and delta > 0 and delta & 1
    return tuple(carry(rotate(word, j)) % delta for j in range(p))


def recurrence_residues(word: Word) -> tuple[int, ...]:
    """Residues generated from 2 r_{j+1} = 3^w_j r_j (mod Delta)."""
    p, _k, delta = profile(word)
    assert p and delta > 0 and delta & 1
    inv2 = (delta + 1) // 2
    r = carry(word) % delta
    rows: list[int] = []
    for bit in word:
        rows.append(r)
        r = (pow(3, bit) * r * inv2) % delta
    assert r == rows[0]
    return tuple(rows)


def spread(word: Word, crosscheck: bool = False) -> tuple[int, int, tuple[int, ...]]:
    rows = recurrence_residues(word)
    if crosscheck:
        assert rows == direct_residues(word)
    delta = profile(word)[2]
    return max(rows) - min(rows), delta, rows


def step(x: int, sign: int = 1) -> int:
    if x & 1:
        numerator = 3 * x + sign
        assert numerator % 2 == 0
        return numerator // 2
    return x // 2


def prefix(seed: int, length: int, sign: int = 1) -> tuple[Word, tuple[int, ...]]:
    x = seed
    word: list[int] = []
    values = [x]
    for _ in range(length):
        word.append(x & 1)
        x = step(x, sign)
        values.append(x)
    return tuple(word), tuple(values)


def v2(x: int) -> int:
    assert x > 0
    return (x & -x).bit_length() - 1


def tape_rows(word: Word) -> tuple[dict[str, int], ...]:
    """Return exact C_N, O_N and compatible R_N for successive prefixes."""
    c = 0
    odd = 0
    rows: list[dict[str, int]] = []
    for n, bit in enumerate(word, start=1):
        old_n = n - 1
        c = pow(3, bit) * c + bit * (1 << old_n)
        odd += bit
        modulus = 1 << n
        residue = (-c * pow(pow(3, odd), -1, modulus)) % modulus
        rows.append({"N": n, "O": odd, "C": c, "R": residue})
    return tuple(rows)


def check_rotation_identity_samples() -> dict[str, object]:
    # Deliberately irregular fresh periods, including p=25 beyond the filed
    # all-word cap.  Check the literal integer identity, not just congruence.
    words = (
        tuple(int(c) for c in "1100101010010110010101001"),
        tuple(int(c) for c in "10110100010111001010001101011"),
        tuple(int(c) for c in "1110010100101101010001101010011"),
    )
    checks = 0
    for word in words:
        p, _k, delta = profile(word)
        assert delta > 0
        for j in range(p):
            wj = rotate(word, j)
            lhs = 2 * carry(rotate(wj))
            rhs = pow(3, wj[0]) * carry(wj) + wj[0] * delta
            assert lhs == rhs
            checks += 1
        assert recurrence_residues(word) == direct_residues(word)
    return {"periods": [len(w) for w in words], "integer_identity_checks": checks}


def check_fresh_p25_k6_cell() -> dict[str, object]:
    """Exhaust p=25,k=6 modulo rotation by anchoring a one at position 0.

    Every rotation class has such a representative.  This is beyond the filed
    all-word census p<=24, and k=6 is outside its separately filed k<=5
    stratified probes.  Repeated representatives are harmless: the goal is a
    complete fresh cell check, not a necklace count.
    """
    p, k = 25, 6
    delta = (1 << p) - pow(3, k)
    assert delta > 0
    checked = 0
    divisible = 0
    min_spread: int | None = None
    minimizer: Word | None = None
    identity_crosschecks = 0
    for tail in itertools.combinations(range(1, p), k - 1):
        positions = (0,) + tail
        pos = set(positions)
        word = tuple(int(i in pos) for i in range(p))
        # The recurrence is derived from the rotation identity.  Cross-check
        # it by direct carry recomputation on a deterministic sparse subset.
        cross = checked % 997 == 0
        s, got_delta, rows = spread(word, crosscheck=cross)
        assert got_delta == delta
        identity_crosschecks += int(cross)
        # Both staged KH1 and the sharper 15/37 candidate survive this exact
        # finite cell.  These assertions are finite evidence only.
        assert 5 * s >= 2 * delta
        assert 37 * s >= 15 * delta
        if carry(word) % delta == 0:
            divisible += 1
            # The universal weakening proof says divisibility propagates to
            # every rotation and hence forces spread zero.
            assert set(rows) == {0} and s == 0
        if min_spread is None or s < min_spread:
            min_spread = s
            minimizer = word
        checked += 1
    assert checked == 42_504
    assert divisible == 0
    assert min_spread is not None and minimizer is not None
    return {
        "period": p,
        "ones": k,
        "delta": delta,
        "anchored_words": checked,
        "covers_every_rotation_class": True,
        "direct_engine_crosschecks": identity_crosschecks,
        "divisible_carries": divisible,
        "minimum_spread": min_spread,
        "minimum_ratio": f"{min_spread}/{delta}",
        "minimizer": "".join(map(str, minimizer)),
        "kh1_margin": 5 * min_spread - 2 * delta,
        "sharp_margin": 37 * min_spread - 15 * delta,
    }


def binary_necklaces(n: int):
    """Generate one lexicographically least representative per binary necklace.

    This is the elementary prefix-period recursion: at position t, first copy
    the symbol p places back; changing it to a larger symbol starts a new
    candidate period t.  A word is emitted exactly when its final candidate
    period divides n.
    """
    a = [0] * (n + 1)

    def visit(t: int, p: int):
        if t > n:
            if n % p == 0:
                yield tuple(a[1 : n + 1])
            return
        a[t] = a[t - p]
        yield from visit(t + 1, p)
        if a[t - p] == 0:
            a[t] = 1
            yield from visit(t + 1, t)

    yield from visit(1, 1)


def euler_phi(n: int) -> int:
    out = n
    p = 2
    x = n
    while p * p <= x:
        if x % p == 0:
            while x % p == 0:
                x //= p
            out -= out // p
        p += 1
    if x > 1:
        out -= out // x
    return out


def fixed_weight_necklaces(n: int, k: int) -> int:
    # Burnside/Möbius-free fixed-weight necklace count.
    total = 0
    for d in range(1, math.gcd(n, k) + 1):
        if math.gcd(n, k) % d == 0:
            total += euler_phi(d) * math.comb(n // d, k // d)
    assert total % n == 0
    return total // n


def check_full_p25_necklaces() -> dict[str, object]:
    """Exhaust every subcritical rotation class at the first unfiled period."""
    n = 25
    total_necklaces = 0
    eligible = 0
    expected_eligible = 0
    per_weight: dict[str, int] = {}
    min_num: int | None = None
    min_den: int | None = None
    minimizer: Word | None = None
    kh1_violations = 0
    sharp_violations = 0
    divisible = 0

    for k in range(1, n + 1):
        if (1 << n) > pow(3, k):
            expected_eligible += fixed_weight_necklaces(n, k)

    for word in binary_necklaces(n):
        total_necklaces += 1
        k = sum(word)
        delta = (1 << n) - pow(3, k)
        if k == 0 or delta <= 0:
            continue
        eligible += 1
        per_weight[str(k)] = per_weight.get(str(k), 0) + 1
        s, got_delta, _rows = spread(word)
        assert got_delta == delta
        kh1_violations += int(5 * s < 2 * delta)
        sharp_violations += int(37 * s < 15 * delta)
        divisible += int(carry(word) % delta == 0)
        if min_num is None or s * min_den < min_num * delta:
            min_num, min_den, minimizer = s, delta, word

    # Burnside's total binary necklace count and the independent fixed-weight
    # count jointly certify enumeration completeness.
    expected_total = sum(pow(2, math.gcd(n, shift)) for shift in range(n)) // n
    assert total_necklaces == expected_total == 1_342_184
    assert eligible == expected_eligible
    assert eligible == sum(per_weight.values())
    assert kh1_violations == sharp_violations == divisible == 0
    assert min_num is not None and min_den is not None and minimizer is not None
    return {
        "period": n,
        "all_binary_necklaces": total_necklaces,
        "eligible_subcritical_nonzero_necklaces": eligible,
        "fixed_weight_formula_match": True,
        "per_weight": per_weight,
        "divisible_carries": divisible,
        "kh1_violations": kh1_violations,
        "sharp_15_over_37_violations": sharp_violations,
        "minimum_ratio": f"{min_num}/{min_den}",
        "minimizer": "".join(map(str, minimizer)),
        "minimum_period": n,
    }


def check_repetition_floor() -> dict[str, object]:
    base = tuple(int(c) for c in "001101")
    base_spread, base_delta, base_rows = spread(base, crosscheck=True)
    assert (base_delta, base_spread) == (37, 15)
    repetitions: list[dict[str, object]] = []
    # Far outside the six displayed margins on the card.
    for m in (37, 41):
        word = base * m
        s, delta, rows = spread(word, crosscheck=True)
        scale = delta // base_delta
        assert delta % base_delta == 0
        assert rows == tuple(scale * base_rows[j % len(base)] for j in range(len(word)))
        assert s == scale * base_spread
        assert 37 * s == 15 * delta
        assert 5 * s - 2 * delta == delta // 37
        repetitions.append(
            {
                "m": m,
                "period": len(word),
                "delta_bits": delta.bit_length(),
                "scale_bits": scale.bit_length(),
                "spread": s,
                "attainment": "37*spread = 15*delta",
                "kh1_margin": 5 * s - 2 * delta,
            }
        )
    # A different repetition checks invariance without equality at 15/37.
    other = tuple(int(c) for c in "11010100")
    s1, d1, r1 = spread(other, crosscheck=True)
    repeated = other * 19
    sm, dm, rm = spread(repeated, crosscheck=True)
    factor = dm // d1
    assert dm % d1 == 0 and rm == tuple(factor * r1[j % len(other)] for j in range(len(repeated)))
    assert sm * d1 == s1 * dm
    return {
        "base_delta": base_delta,
        "base_spread": base_spread,
        "attained_ratio": "15/37",
        "fresh_repetitions": repetitions,
        "nonextremal_control": {
            "base": "11010100",
            "m": 19,
            "base_ratio": f"{s1}/{d1}",
            "normalized_invariance": True,
        },
    }


def check_weakening_faces() -> dict[str, object]:
    # Divisibility propagation: a fresh long trivial word has all carry
    # residues zero and therefore cannot meet KH1.  K0 excludes this word as
    # trivial; the point is to expose the exact KH1=>nondivisibility seam.
    trivial = (1, 0) * 17
    s, delta, rows = spread(trivial, crosscheck=True)
    assert carry(trivial) % delta == 0
    assert set(rows) == {0} and s == 0
    assert not (5 * s >= 2 * delta)

    # KH2=>K1 is pure quantifier logic.  Powers of two meet every tested
    # dyadic window; double-exponential support has infinitely many digits but
    # exhibits arbitrarily late empty dyadic windows.
    dense_support = {1 << j for j in range(0, 18)}
    dense_windows = 0
    for n in range(1, 1 << 17):
        assert any(n <= j < 2 * n for j in dense_support)
        dense_windows += 1
    sparse_support = {1 << (1 << j) for j in range(0, 6)}
    empty_windows: list[tuple[int, int]] = []
    sparse_sorted = sorted(sparse_support)
    for left, right in zip(sparse_sorted, sparse_sorted[1:]):
        n = left + 1
        if 2 * n <= right:
            assert not any(n <= j < 2 * n for j in sparse_support)
            empty_windows.append((n, 2 * n))
    assert len(empty_windows) >= 3
    return {
        "trivial_period": len(trivial),
        "trivial_delta": delta,
        "divisible_and_zero_spread": True,
        "dense_support_windows": dense_windows,
        "sparse_infinite_support_empty_windows": empty_windows,
        "scope": "ambient digit-space controls; no DIV* realization asserted",
    }


def check_cylinders_fresh() -> dict[str, object]:
    seeds = (3_000_001, 4_194_303, 7_654_321, 12_345_679)
    selected: list[dict[str, object]] = []
    compatibility = 0
    affine = 0
    squeeze = 0
    for seed in seeds:
        word, values = prefix(seed, 173)
        rows = tape_rows(word)
        for index, row in enumerate(rows):
            n = int(row["N"])
            odd = int(row["O"])
            c = int(row["C"])
            residue = int(row["R"])
            endpoint = values[n]
            assert (1 << n) * endpoint == pow(3, odd) * seed + c
            assert residue == seed % (1 << n)
            affine += 1
            if index:
                assert residue % (1 << (n - 1)) == int(rows[index - 1]["R"])
                compatibility += 1
            p_n = Fraction(pow(3, odd), 1 << n)
            s_n = Fraction(c, pow(3, odd))
            assert endpoint == p_n * (seed + s_n)
            assert p_n * (1 + s_n) <= endpoint <= seed * p_n * (1 + s_n)
            squeeze += 1
        selected.append(
            {
                "seed": seed,
                "N": len(word),
                "endpoint": values[-1],
                "R_N": int(rows[-1]["R"]),
                "seed_bits": seed.bit_length(),
                "nu_equals_seed_after_bitlength": all(
                    int(row["R"]) == seed for row in rows if int(row["N"]) >= seed.bit_length()
                ),
            }
        )
    assert all(row["nu_equals_seed_after_bitlength"] for row in selected)
    return {
        "seeds": selected,
        "affine_checks": affine,
        "compatibility_checks": compatibility,
        "squeeze_checks": squeeze,
    }


def check_sign_site() -> dict[str, object]:
    # The 3x-1 twin cycle is a falsifier for transporting the subcritical
    # +1 spread law verbatim to the opposite criticality side.
    seed = 17
    word, values = prefix(seed, 11, sign=-1)
    assert values[-1] == seed
    p, k, plus_delta = profile(word)
    assert (p, k, plus_delta) == (11, 7, -139)
    super_delta = -plus_delta
    plus_c = carry(word)
    minus_c = -plus_c
    assert minus_c % super_delta == 0
    for j in range(p):
        assert (-carry(rotate(word, j))) % super_delta == 0
    # The +1 and -1 fixed-point numerators differ exactly at the accumulated
    # affine carry, not at the scale 3^k/2^p.
    assert Fraction(minus_c, (1 << p) - pow(3, k)) == seed
    return {
        "twin_seed": seed,
        "word": "".join(map(str, word)),
        "period": p,
        "ones": k,
        "supercritical_conductor": super_delta,
        "minus_carry": minus_c,
        "all_rotated_residues_zero": True,
        "sign_site": "the +1/-1 enters the affine carry at each odd letter",
    }


def check_mutation_controls() -> dict[str, bool]:
    base = tuple(int(c) for c in "001101")
    s, delta, _rows = spread(base, crosscheck=True)
    controls: dict[str, bool] = {}
    # A falsely strengthened floor 16/37 must die at the exact family.
    controls["strengthened_16_over_37_dies"] = not (37 * s >= 16 * delta)
    # Dropping the affine carry breaks the finite cylinder identity.
    seed = 3_000_001
    word, values = prefix(seed, 37)
    row = tape_rows(word)[-1]
    controls["erased_carry_dies"] = (
        (1 << 37) * values[-1] != pow(3, int(row["O"])) * seed
    )
    # A one-off mutation of the rotation recurrence must disagree with the
    # independently recomputed literal residues.
    p, _k, d = profile(base)
    inv2 = (d + 1) // 2
    r = carry(base) % d
    mutated = []
    for bit in base:
        mutated.append(r)
        r = (pow(3, bit) * r * inv2 + 1) % d
    controls["shifted_rotation_dies"] = tuple(mutated) != direct_residues(base)
    # Treating mere infinite support as KH2 must die on the sparse control.
    sparse = {1 << (1 << j) for j in range(0, 6)}
    n = (1 << (1 << 3)) + 1
    controls["k1_substituted_for_kh2_dies"] = not any(n <= j < 2 * n for j in sparse)
    assert all(controls.values())
    return controls


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output_dir",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("output") / "ks_fresh",
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    report = {
        "rotation_identity": check_rotation_identity_samples(),
        "fresh_p25_k6": check_fresh_p25_k6_cell(),
        "full_p25_necklaces": check_full_p25_necklaces(),
        "repetition_floor": check_repetition_floor(),
        "weakening_faces": check_weakening_faces(),
        "cylinders": check_cylinders_fresh(),
        "sign_site": check_sign_site(),
        "mutation_controls": check_mutation_controls(),
    }
    path = args.output_dir / "report.json"
    path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print("K_S FRESH-PARAMETER CHECKS PASS")
    print(json.dumps(report, indent=2, sort_keys=True))
    print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
