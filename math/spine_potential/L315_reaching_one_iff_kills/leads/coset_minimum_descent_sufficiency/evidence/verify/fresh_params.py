#!/usr/bin/env python3
"""Independent fresh-parameter attack on the K_cmd certificate.

This file intentionally imports no code from the filed lead.  It implements
the displayed definitions directly with Python's exact integers.  The optional
output directory defaults beside this script, so a verifier can copy/rerun it
without modifying the preserved result.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
from fractions import Fraction
from pathlib import Path


def carry(word: tuple[int, ...]) -> int:
    c = 0
    for i, bit in enumerate(word):
        if bit:
            c = 3 * c + (1 << i)
    return c


def shortcut_step(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def prefix(seed: int, length: int) -> tuple[tuple[int, ...], int]:
    x = seed
    bits: list[int] = []
    for _ in range(length):
        bits.append(x & 1)
        x = shortcut_step(x)
    return tuple(bits), x


def until_one(seed: int, cap: int = 100_000) -> tuple[tuple[int, ...], int]:
    x = seed
    bits: list[int] = []
    while x != 1 and len(bits) < cap:
        bits.append(x & 1)
        x = shortcut_step(x)
    assert x == 1, (seed, len(bits), x)
    return tuple(bits), x


def cylinder_residue(word: tuple[int, ...]) -> int:
    n = len(word)
    k = sum(word)
    return (-carry(word) * pow(pow(3, k), -1, 1 << n)) % (1 << n)


def keyhole_residue(a: int, k: int, z: int) -> int:
    modulus = 1 << a
    d = abs(modulus - pow(3, k))
    assert 1 < d < modulus and d & 1
    return ((d * (z % modulus)) % modulus) % d


def kappa(a: int, z: int) -> tuple[int, int]:
    return keyhole_residue(4, 3, z), keyhole_residue(a, 1, z)


def decoded_candidates(a: int, reading: tuple[int, int]) -> tuple[int, ...]:
    """Invert the high rung by its literal lift list, then filter at (4,3)."""
    anchor, high = reading
    modulus = 1 << a
    d = modulus - 3
    inv_d = pow(d, -1, modulus)
    out: list[int] = []
    x = high
    while x < modulus:
        z = (x * inv_d) % modulus
        if keyhole_residue(4, 3, z) == anchor:
            out.append(z)
        x += d
    return tuple(sorted(set(out)))


def coset_min_table(d: int) -> dict[int, int]:
    assert d >= 3 and d & 1
    table: dict[int, int] = {}
    for b in range(1, d):
        if math.gcd(b, d) != 1 or b in table:
            continue
        orbit: list[int] = []
        x = b
        while x not in orbit:
            orbit.append(x)
            x = (2 * x) % d
        assert x == b
        m = min(orbit)
        for y in orbit:
            table[y] = m
    return table


def v2(x: int) -> int:
    assert x > 0
    return (x & -x).bit_length() - 1


def literal_k2(y: int, m: int, z: int) -> tuple[bool, int | None]:
    for h in range(y.bit_length() + 1):
        if y == (1 << h) * m and m < z:
            return True, h
    return False, None


def check_decoder_fresh() -> dict[str, int]:
    # The filed exhaustive decoder stops at A=16.  A=17 is fresh and exhaustive.
    a = 17
    fibers: dict[tuple[int, int], list[int]] = {}
    for z in range(1 << a):
        fibers.setdefault(kappa(a, z), []).append(z)
    nonsingletons = sorted(tuple(v) for v in fibers.values() if len(v) != 1)
    assert nonsingletons == [(0, 1)]
    assert len(fibers) == (1 << a) - 1
    # Invert a deliberately irregular fresh sample through literal lifts.
    sample = (2, 3, 17, 65537, 100003, (1 << a) - 1)
    for z in sample:
        got = decoded_candidates(a, kappa(a, z))
        if z in (0, 1):
            assert got == (0, 1)
        else:
            assert got == (z,)
    return {"height": a, "residues": 1 << a, "fibers": len(fibers)}


def check_parity_bijection_fresh() -> dict[str, int]:
    # Filed cylinder exhaustivity stops at N=12.  Enumerate all N=13 words.
    n = 13
    seen: set[int] = set()
    affine_checks = 0
    for mask in range(1 << n):
        word = tuple((mask >> i) & 1 for i in range(n))
        q = cylinder_residue(word)
        assert q not in seen
        seen.add(q)
        actual, endpoint = prefix(q, n)
        assert actual == word
        numerator = pow(3, sum(word)) * q + carry(word)
        assert numerator % (1 << n) == 0
        assert endpoint == numerator // (1 << n)
        affine_checks += 1
    assert seen == set(range(1 << n))
    return {"height": n, "words": len(seen), "affine_checks": affine_checks}


def terminal_principal_witness(seed: int) -> dict[str, int]:
    word, endpoint = until_one(seed)
    assert endpoint == 1
    # Append 10 blocks until N>=5 and 2^N>seed, keeping endpoint 1.
    bits = list(word)
    while len(bits) < 5 or (1 << len(bits)) <= seed:
        bits.extend((1, 0))
    word = tuple(bits)
    n = len(word)
    actual, y = prefix(seed, n)
    assert actual == word and y == 1
    k = sum(word)
    c = carry(word)
    b = pow(3, k) * seed + c
    d = (1 << n) - pow(3, k)
    assert b == 1 << n
    assert d == pow(3, k) * (seed - 1) + c >= 6
    assert math.gcd(b, d) == 1
    assert decoded_candidates(n, kappa(n, seed)) == (seed,)
    table = coset_min_table(d) if d <= 2_000_000 else None
    # The principal coset has minimum 1 without enumerating a huge conductor:
    # multiplying the base 2^N by the group element 2^{-N} gives 1.
    assert (b % d) * pow(pow(2, n, d), -1, d) % d == 1
    if table is not None:
        assert table[b % d] == 1
    return {"seed": seed, "N": n, "k": k, "D_bits": d.bit_length(), "carry": c}


def check_normal_form_and_case_b() -> dict[str, object]:
    # Fresh word height N=13, k=8 gives the manageable fresh conductor 1631.
    n, k = 13, 8
    d = (1 << n) - pow(3, k)
    assert d == 1631
    minima = coset_min_table(d)
    checked = 0
    k2_true = 0
    forced_h = 0
    case_b: list[dict[str, object]] = []
    # Every length-13 word with eight ones, at three lifts placing z above 20,000.
    for ones in itertools.combinations(range(n), k):
        ones_set = set(ones)
        word = tuple(int(i in ones_set) for i in range(n))
        c = carry(word)
        q = cylinder_residue(word)
        for t in (3, 4, 5):
            z = q + t * (1 << n)
            assert z > 20_000
            actual, y = prefix(z, n)
            assert actual == word
            assert y == (pow(3, k) * z + c) // (1 << n)
            b = pow(3, k) * z + c
            if math.gcd(b, d) != 1:
                continue
            m = minima[b % d]
            literal, h = literal_k2(y, m, z)
            odd = y >> v2(y)
            normal = m == odd and odd < z
            assert literal == normal
            if literal:
                assert h == v2(y)
                k2_true += 1
                forced_h += int(h is not None)
                # The exact transfer must be actual: N steps plus h halvings land on m.
                x = z
                for _ in range(n + h):
                    x = shortcut_step(x)
                assert x == m < z
                if m > 1 and len(case_b) < 8:
                    case_b.append(
                        {
                            "z": z,
                            "word": "".join(map(str, word)),
                            "y": y,
                            "m": m,
                            "h": h,
                        }
                    )
            checked += 1
    assert checked > 3000 and k2_true > 0 and case_b
    # Lemma M on a fresh conductor range disjoint from the filed D<=151 sweep.
    odd_minima_checked = 0
    for fresh_d in range(153, 226, 2):
        table = coset_min_table(fresh_d)
        for m in set(table.values()):
            assert m & 1
            odd_minima_checked += 1
    return {
        "N": n,
        "k": k,
        "D": d,
        "normal_form_instances": checked,
        "literal_k2_true": k2_true,
        "forced_h_checks": forced_h,
        "fresh_odd_minima": odd_minima_checked,
        "case_b_examples": case_b,
    }


def check_kb_seed_three() -> dict[str, int]:
    # Finite height sweep corroborating the universal parity proof: if K2 holds
    # at z=3 then its odd coset minimum lies strictly between 0 and 3, hence is 1.
    z = 3
    admissible = 0
    k2 = 0
    nonprincipal = 0
    x = z
    word: list[int] = []
    for n in range(1, 81):
        word.append(x & 1)
        x = shortcut_step(x)
        if n < 5:
            continue
        k = sum(word)
        d = (1 << n) - pow(3, k)
        b = pow(3, k) * z + carry(tuple(word))
        if d < 3 or math.gcd(b, d) != 1 or d > 2_000_000:
            continue
        admissible += 1
        m = coset_min_table(d)[b % d]
        literal, _ = literal_k2(x, m, z)
        if literal:
            k2 += 1
            assert m == 1
            nonprincipal += int(m > 1)
    assert admissible and k2 and nonprincipal == 0
    return {"heights": 80, "enumerable_admissible": admissible, "k2": k2, "nonprincipal": nonprincipal}


def check_falsifier_controls() -> dict[str, object]:
    # Constant-stride/congruence ghost: 6 and 1 occupy the same doubling coset
    # modulo 5, but 6 is not an exact power-of-two lift of the minimum 1.
    d, y, m, z = 5, 6, 1, 7
    table = coset_min_table(d)
    assert table[y % d] == m
    literal, h = literal_k2(y, m, z)
    assert not literal and h is None

    # Twin transport: the +1 carry of 110 is 5.  Changing its sign moves the
    # formal fixed point from -5 to +5 and produces the exact 3x-1 cycle.
    word = (1, 1, 0)
    c = carry(word)
    denom = (1 << len(word)) - pow(3, sum(word))
    assert (c, denom) == (5, -1)
    assert Fraction(c, denom) == -5 and Fraction(-c, denom) == 5
    x = 5
    cycle = [x]
    for _ in word:
        x = (3 * x - 1) // 2 if x & 1 else x // 2
        cycle.append(x)
    assert cycle == [5, 7, 10, 5]
    return {
        "congruence_ghost": {
            "D": d,
            "y": y,
            "coset_minimum": m,
            "same_coset": True,
            "exact_power_of_two_lift": literal,
        },
        "sign_site": {
            "word": "110",
            "plus_carry": c,
            "plus_fixed": -5,
            "twin_fixed": 5,
            "twin_cycle": cycle,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output_dir",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("output") / "kcmd_fresh",
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    report = {
        "decoder": check_decoder_fresh(),
        "parity_bijection": check_parity_bijection_fresh(),
        "terminal_principal": [
            terminal_principal_witness(z) for z in (20001, 27027, 65535, 100003)
        ],
        "normal_form": check_normal_form_and_case_b(),
        "kb_seed_three": check_kb_seed_three(),
        "falsifier_controls": check_falsifier_controls(),
    }
    path = args.output_dir / "report.json"
    path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print("K_CMD FRESH-PARAMETER CHECKS PASS")
    print(json.dumps(report, indent=2, sort_keys=True))
    print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
