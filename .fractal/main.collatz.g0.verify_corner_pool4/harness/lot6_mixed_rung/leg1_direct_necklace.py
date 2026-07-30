#!/usr/bin/env python3
"""Direct perturbed-necklace census for M21-X.

This route does not use lifted defect coordinates or normalization frames.
For every absolute cyclic seam pair, it rotates that pair to displayed
positions 1 and 2, changes the three affected letters directly, and evaluates
the two changed carry summands separately.  Exact numerators of consecutive
rotations are advanced by the concatenation law over the integers.
"""

from __future__ import annotations

import argparse
import json


CF = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1]
EXPECTED = {
    3: (2, 0),
    4: (4, 4),
    5: (14, 12),
    6: (18, 18),
    7: (104, 102),
    8: (226, 226),
    9: (5302, 5300),
    10: (10830, 10830),
    11: (26962, 26960),
    12: (37792, 37792),
    13: (64754, 64752),
}


def convergents() -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    pm2, qm2, pm1, qm1 = 0, 1, 1, 0
    for a in CF:
        p, q = a * pm1 + pm2, a * qm1 + qm2
        out.append((p, q))
        pm2, qm2, pm1, qm1 = pm1, qm1, p, q
    return out


def words() -> dict[int, list[int]]:
    out = {0: [1], 1: [2]}
    for j in range(2, len(CF)):
        out[j] = out[j - 1] * CF[j] + out[j - 2]
    return out


def rho_exact(word: list[int]) -> int:
    ans = 0
    power_two = 1
    for e in word:
        ans = 3 * ans + power_two
        power_two <<= e
    return ans


def changed_letters(t0: int, t1: int, t2: int, branch: str) -> tuple[int, int, int]:
    if branch == "P":
        return t0 + 2, t1 - 1, t2 - 1
    if branch == "N":
        return t0 - 1, t1 - 1, t2 + 2
    raise ValueError(branch)


def local_delta(t0: int, t1: int, q: int, branch: str, p3m2: int, p3m3: int) -> int:
    """Direct change of the carries at displayed heights 1 and 2."""
    if branch == "P":
        d1 = ((1 << (t0 + 2)) - (1 << t0)) * p3m2
        d2 = ((1 << (t0 + t1 + 1)) - (1 << (t0 + t1))) * p3m3
    elif branch == "N":
        d1 = ((1 << (t0 - 1)) - (1 << t0)) * p3m2
        d2 = ((1 << (t0 + t1 - 2)) - (1 << (t0 + t1))) * p3m3
    else:
        raise ValueError(branch)
    return d1 + d2


def perturb_original(word: list[int], branch: str, r: int) -> list[int]:
    q = len(word)
    z = list(word)
    if branch == "P":
        z[(r - 1) % q] += 2
        z[r] -= 1
        z[(r + 1) % q] -= 1
    else:
        z[(r - 1) % q] -= 1
        z[r] -= 1
        z[(r + 1) % q] += 2
    return z


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--control-admit-invalid", action="store_true")
    args = parser.parse_args()

    conv = convergents()
    standard = words()
    max_j = 3 if args.control_admit_invalid else 13
    levels: list[dict[str, int]] = []
    total_cyclic = total_interior = 0
    all_valid_hits: list[tuple[int, str, int]] = []
    all_formal_hits: list[tuple[int, str, int]] = []
    direct_rebuild_checks = 0

    for j in range(3, max_j + 1):
        p, q = conv[j]
        word = standard[j]
        assert len(word) == q and sum(word) == p
        modulus = abs((1 << p) - 3**q)
        p3m2, p3m3 = 3 ** (q - 2), 3 ** (q - 3)
        first_term = 3 ** (q - 1)
        initial_rho = rho_exact(word)
        rotated_rho = initial_rho
        cyclic_valid = interior_valid = 0
        valid_hits = interior_hits = 0

        # Cut i displays original seam r=i+1 at position 1.
        for i in range(q):
            r = (i + 1) % q
            t0, t1, t2 = word[i], word[(i + 1) % q], word[(i + 2) % q]
            for branch in ("P", "N"):
                new_local = changed_letters(t0, t1, t2, branch)
                valid = min(new_local) >= 1
                delta = local_delta(t0, t1, q, branch, p3m2, p3m3)
                candidate_rho = rotated_rho + delta
                hit = candidate_rho % modulus == 0
                if hit:
                    all_formal_hits.append((j, branch, r))
                if valid:
                    cyclic_valid += 1
                    valid_hits += int(hit)
                    if 1 <= r <= q - 2:
                        interior_valid += 1
                        interior_hits += int(hit)
                    if hit:
                        all_valid_hits.append((j, branch, r))

                # On small levels, rebuild the entire rotated perturbed word.
                if j <= 8:
                    rotated_word = word[i:] + word[:i]
                    rebuilt = list(rotated_word)
                    rebuilt[0], rebuilt[1], rebuilt[2] = new_local
                    assert rho_exact(rebuilt) == candidate_rho
                    direct_rebuild_checks += 1

            # Exact left-rotation recurrence:
            # rho(e v)=3^(q-1)+2^e rho(v), rho(v e)=3 rho(v)+2^(p-e).
            e = word[i]
            numerator = rotated_rho - first_term
            assert numerator % (1 << e) == 0
            suffix_rho = numerator >> e
            rotated_rho = 3 * suffix_rho + (1 << (p - e))

        assert rotated_rho == initial_rho
        levels.append(
            {
                "j": j,
                "cyclic_valid": cyclic_valid,
                "interior_valid": interior_valid,
                "valid_hits": valid_hits,
                "interior_hits": interior_hits,
            }
        )
        total_cyclic += cyclic_valid
        total_interior += interior_valid
        if not args.control_admit_invalid:
            assert (cyclic_valid, interior_valid) == EXPECTED[j]

    if args.control_admit_invalid:
        witness_word = perturb_original(standard[3], "N", 3)
        witness_rho = rho_exact(witness_word)
        witness_D = (1 << conv[3][0]) - 3 ** conv[3][1]
        witness = {
            "j": 3,
            "branch": "N",
            "r": 3,
            "word": witness_word,
            "rho": witness_rho,
            "D": witness_D,
            "quotient": witness_rho // witness_D,
        }
        print(json.dumps({"formal_hits": all_formal_hits, "witness": witness}, sort_keys=True))
        if (
            witness_word == [2, 1, 1, 0, 4]
            and witness_rho == 325
            and witness_D == 13
            and witness_rho % witness_D == 0
            and (3, "N", 3) in all_formal_hits
        ):
            print("CONTROL FLIPPED: admitting letter-invalid words exposes the 325=25*13 hit")
            return 1
        print("CONTROL DID NOT FLIP")
        return 0

    result = {
        "levels": levels,
        "cyclic_valid_total": total_cyclic,
        "interior_valid_total": total_interior,
        "valid_hits": all_valid_hits,
        "formal_hits_including_invalid": all_formal_hits,
        "direct_rebuild_checks_j3_to_j8": direct_rebuild_checks,
        "route": "exact rotation numerators plus direct three-letter perturbations",
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    if (
        total_cyclic == 146_008
        and total_interior == 145_996
        and not all_valid_hits
    ):
        print("REAL LEG PASS: direct necklace census has 146008/145996 valid sites and zero hits")
        return 0
    print("REAL LEG FAIL")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

