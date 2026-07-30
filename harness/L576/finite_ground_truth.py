"""Definition-first finite ground truth for L576.

The author route searches staircase normalizations and residue witnesses.  This
leg instead evaluates rho itself.  A seam away from the wrap changes exactly
one prefix height.  A wrap move rescales every noninitial rho term, after which
the other seam again changes one term.  This gives exact O(1) updates without
using either collapse or any certificate case.
"""

from __future__ import annotations

import argparse
from itertools import combinations, product


CF = (1, 1, 1, 2, 2, 3, 1, 5, 2)
EXPECTED = {3: 4, 4: 0, 5: 0, 6: 0, 7: 0, 8: 0}


def convergents() -> list[tuple[int, int]]:
    pm2, pm1, qm2, qm1 = 0, 1, 1, 0
    out = []
    for a in CF:
        p, q = a * pm1 + pm2, a * qm1 + qm2
        out.append((p, q))
        pm2, pm1, qm2, qm1 = pm1, p, qm1, q
    return out


CONV = convergents()


def words() -> dict[int, tuple[int, ...]]:
    out = {0: (1,), 1: (2,)}
    for j in range(2, len(CF)):
        out[j] = out[j - 1] * CF[j] + out[j - 2]
    return out


WORDS = words()


def prefix_heights(word: tuple[int, ...] | list[int]) -> list[int]:
    out, height = [], 0
    for letter in word:
        out.append(height)
        height += letter
    return out


def rho_horner(word: tuple[int, ...] | list[int]) -> int:
    """Literal rho sum, reassociated but not collapsed."""
    height = 0
    value = 0
    for letter in word:
        if height < 0:
            raise ValueError("rho normalization has a negative prefix exponent")
        value = 3 * value + (1 << height)
        height += letter
    return value


def apply_moves(
    word: tuple[int, ...], seam1: int, d1: int, seam2: int, d2: int
) -> list[int]:
    """Apply cyclic seams numbered 1..q, with q the wrap."""
    moved = list(word)
    q = len(moved)
    for seam, direction in ((seam1, d1), (seam2, d2)):
        moved[(seam - 1) % q] += direction
        moved[seam % q] -= direction
    return moved


def rho_after_pair(
    base_rho: int,
    powers3: list[int],
    heights: list[int],
    q: int,
    seam1: int,
    d1: int,
    seam2: int,
    d2: int,
) -> int:
    """Evaluate the moved rho from its prefix-height definition."""

    def one_term_delta(seam: int, direction: int, extra_shift: int = 0) -> int:
        exponent = heights[seam] + extra_shift
        after = exponent + direction
        if min(exponent, after) < 0:
            raise AssertionError("unexpected negative prefix exponent")
        coefficient = powers3[q - 1 - seam]
        return coefficient * ((1 << after) - (1 << exponent))

    if seam2 != q:  # neither seam is the wrap (ordered seams)
        return (
            base_rho
            + one_term_delta(seam1, d1)
            + one_term_delta(seam2, d2)
        )

    # The wrap move (q,d2) sends e_0 to e_0-d2, hence every E_m for
    # 1<=m<q to E_m-d2.  The m=0 term stays 3^(q-1).
    initial = powers3[q - 1]
    rest = base_rho - initial
    if d2 == 1:
        if rest % 2:
            raise AssertionError("wrap-halved rho tail was not even")
        wrapped = initial + rest // 2
    else:
        wrapped = initial + 2 * rest
    return wrapped + one_term_delta(seam1, d1, extra_shift=-d2)


def canonical_rotation(word: list[int]) -> tuple[int, ...]:
    return min(tuple(word[k:] + word[:k]) for k in range(len(word)))


def minimum_prefix_rotation(word: list[int]) -> list[int]:
    running = 0
    prefixes = [0]
    for letter in word:
        running += letter
        prefixes.append(running)
    cut = min(range(len(word)), key=prefixes.__getitem__)
    return word[cut:] + word[:cut]


def j3_rotation_inventory(
    base: tuple[int, ...], modulus: int
) -> tuple[int, int, int]:
    occurrences = 0
    necklaces: set[tuple[int, ...]] = set()
    q = len(base)
    per_rotation = []
    for cut in range(q):
        rotated = base[cut:] + base[:cut]
        hits = 0
        for s1, s2 in combinations(range(1, q + 1), 2):
            for d1, d2 in product((1, -1), repeat=2):
                moved = apply_moves(rotated, s1, d1, s2, d2)
                normalized = minimum_prefix_rotation(moved)
                if rho_horner(normalized) % modulus == 0:
                    hits += 1
                    occurrences += 1
                    necklaces.add(canonical_rotation(moved))
        per_rotation.append(hits)
    return occurrences, len(necklaces), len(set(per_rotation))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--control", choices=("bad-conductor",), help="plant a mathematical fault"
    )
    args = parser.parse_args()
    failures = 0

    dimensions = all(
        len(WORDS[j]) == CONV[j][1] and sum(WORDS[j]) == CONV[j][0]
        for j in range(len(CF))
    )
    print(f"CHECK ladder_dimensions={dimensions}")
    failures += not dimensions

    hit_rows: dict[int, list[tuple[int, int, int, int, tuple[int, ...]]]] = {}
    for j in range(3, 9):
        p, q = CONV[j]
        word = WORDS[j]
        heights = prefix_heights(word)
        base_rho = rho_horner(word)
        powers3 = [3**k for k in range(q)]
        modulus = abs((1 << p) - 3**q)
        if args.control == "bad-conductor" and j == 4:
            modulus = 1
        hits = []
        total = 0
        literal_mismatches = 0
        for s1, s2 in combinations(range(1, q + 1), 2):
            for d1, d2 in product((1, -1), repeat=2):
                total += 1
                numerator = rho_after_pair(
                    base_rho, powers3, heights, q, s1, d1, s2, d2
                )
                moved = None
                if j <= 6:
                    moved = apply_moves(word, s1, d1, s2, d2)
                    literal_mismatches += numerator != rho_horner(moved)
                if numerator % modulus == 0:
                    if moved is None:
                        moved = apply_moves(word, s1, d1, s2, d2)
                    hits.append((s1, s2, d1, d2, tuple(moved)))
        expected_total = 4 * q * (q - 1) // 2
        valid_hits = sum(all(letter > 0 for letter in row[4]) for row in hits)
        literal_checked = j <= 6
        rotation_transport = all(
            (
                pow(3, cut, modulus) * base_rho
                - pow(2, sum(word[:cut]), modulus)
                * rho_horner(word[cut:] + word[:cut])
            )
            % modulus
            == 0
            for cut in range(q)
        )
        ok = (
            total == expected_total
            and len(hits) == EXPECTED[j]
            and valid_hits == 0
            and (not literal_checked or literal_mismatches == 0)
            and rotation_transport
        )
        failures += not ok
        hit_rows[j] = hits
        print(
            f"CHECK j={j} q={q} configs={total} hits={len(hits)} "
            f"letter_valid_hits={valid_hits} expected_hits={EXPECTED[j]} "
            f"literal_mismatches="
            f"{literal_mismatches if literal_checked else 'not_checked'} "
            f"rotation_transport={rotation_transport} ok={ok}"
        )

    print("J3_FIXED_HITS=")
    for row in hit_rows[3]:
        print(f"  seams={row[0:2]} signs={row[2:4]} word={row[4]}")

    p3, q3 = CONV[3]
    d3 = abs((1 << p3) - 3**q3)
    occurrences, necklaces, per_rotation_patterns = j3_rotation_inventory(
        WORDS[3], d3
    )
    rotation_ok = (
        occurrences == q3 * EXPECTED[3]
        and necklaces == 3
        and per_rotation_patterns == 1
    )
    failures += not rotation_ok
    print(
        "CHECK j3_cyclic_convention "
        f"fixed_configuration_orbits={EXPECTED[3]} "
        f"all_rotation_occurrences={occurrences} word_necklaces={necklaces} "
        f"uniform_per_rotation={per_rotation_patterns == 1} ok={rotation_ok}"
    )

    verdict = failures == 0
    print(f"FAILURES={failures}")
    print(f"VERDICT={'PASS' if verdict else 'FAIL'}")
    return 0 if verdict else 1


if __name__ == "__main__":
    raise SystemExit(main())
