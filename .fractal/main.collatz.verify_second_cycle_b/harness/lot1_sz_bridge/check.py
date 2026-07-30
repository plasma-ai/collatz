#!/usr/bin/env python3
"""Independent exact-arithmetic attack on L576's repaired Lemma-SZ bridge.

This is not a port of the frozen artifact's ``uniform_check.py``.  It obtains
the continued fraction of log_2(3) from certified rational logarithm
intervals, enumerates defect pairs in descending absolute-seam order, and
tests the claim directly by rotating each pair away from the cut and applying
the one-summand perturbation formula.  That direct route never uses the
D'/D'' collapse or the SZ case tree.

A separate leg independently evaluates the eight printed SZ predicates and
normalizes the resulting three monomials from their definitions.  It exhausts
j = 6, 7, 8 and pressure-tests the later a_j = 1 levels j = 12, 13 at seam
boundaries and terminal seams.

The run fails on any of the following inputs:

* a letter-valid formal hit at j = 3, or any divisibility hit at j = 4..8;
* a mismatch between the O(1) perturbation residue and a rebuilt-word residue;
* a j = 6..8 configuration not covered by the printed predicates;
* a predicted normalization that violates the fourfold size bound or has no
  W2/W3/W4 nonvanishing witness;
* a sampled j = 12 or 13 boundary/terminal configuration with the same defect;
* failure of any exact constant or cover interlock printed in Lemma SZ/CV.

Only integers and fractions from Python's standard library are used.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations, product


PINNED_CF = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55]


def log_bounds(n: int, terms: int = 240) -> tuple[Fraction, Fraction]:
    """Certified lower/upper bounds for log(n), using the atanh series."""
    z = Fraction(n - 1, n + 1)
    z2 = z * z
    power = z
    partial = Fraction(0)
    for k in range(terms + 1):
        partial += power / (2 * k + 1)
        power *= z2
    lower = 2 * partial
    first_den = 2 * terms + 3
    tail = 2 * power / (first_den * (1 - z2))
    return lower, lower + tail


def certified_cf(depth: int) -> list[int]:
    """Common CF prefix of a certified interval enclosing log(3)/log(2)."""
    l2, u2 = log_bounds(2)
    l3, u3 = log_bounds(3)
    lo, hi = l3 / u2, u3 / l2
    out: list[int] = []
    for _ in range(depth + 1):
        a_lo = lo.numerator // lo.denominator
        a_hi = hi.numerator // hi.denominator
        if a_lo != a_hi:
            raise AssertionError("log interval too wide to determine CF digit")
        a = a_lo
        out.append(a)
        lo_r, hi_r = lo - a, hi - a
        if lo_r <= 0:
            raise AssertionError("continued-fraction interval met an integer")
        lo, hi = 1 / hi_r, 1 / lo_r
    return out


def convergents(cf: list[int]) -> list[tuple[int, int]]:
    pm2, pm1, qm2, qm1 = 0, 1, 1, 0
    out = []
    for a in cf:
        p, q = a * pm1 + pm2, a * qm1 + qm2
        out.append((p, q))
        pm2, pm1, qm2, qm1 = pm1, p, qm1, q
    return out


def standard_words(cf: list[int], depth: int) -> dict[int, tuple[int, ...]]:
    words = {0: (1,), 1: (2,)}
    for j in range(2, depth + 1):
        words[j] = words[j - 1] * cf[j] + words[j - 2]
    return words


def prefix_heights(word: tuple[int, ...]) -> list[int]:
    heights = [0]
    running = 0
    for e in word[:-1]:
        running += e
        heights.append(running)
    return heights


def rho(word: tuple[int, ...]) -> int:
    q = len(word)
    return sum(3 ** (q - 1 - m) * 2 ** h
               for m, h in enumerate(prefix_heights(word)))


def apply_moves(
    word: tuple[int, ...], moves: tuple[tuple[int, int], tuple[int, int]]
) -> tuple[int, ...]:
    """Apply raw cyclic seam moves; seam s is between letters s-1 and s."""
    out = list(word)
    q = len(out)
    for s, d in moves:
        out[(s - 1) % q] += d
        out[s] -= d
    return tuple(out)


def rotation_data(
    word: tuple[int, ...], cut: int
) -> tuple[int, list[int], tuple[int, ...]]:
    rot = word[cut:] + word[:cut]
    q = len(rot)
    heights = prefix_heights(rot)
    terms = [3 ** (q - 1 - m) * 2 ** heights[m] for m in range(q)]
    return sum(terms), terms, rot


def direct_scan(
    j: int,
    words: dict[int, tuple[int, ...]],
    conv: list[tuple[int, int]],
) -> tuple[bool, int, int, int]:
    """Directly test all seam/sign pairs without either collapse."""
    word = words[j]
    p, q = conv[j]
    D = 2 ** p - 3 ** q
    modulus = abs(D)
    rotations = {c: rotation_data(word, c) for c in (0, 1, 2)}
    hits = []
    rebuild_mismatches = 0
    checked = 0
    # Descending pair order and (-,-),(-,+),(+,-),(+,+) sign order are
    # deliberately different from the frozen implementation.
    for b in range(q - 1, 0, -1):
        for a in range(b - 1, -1, -1):
            cut = 0 if a != 0 else (1 if b != 1 else 2)
            base_rho, terms, _ = rotations[cut]
            ta, tb = (a - cut) % q, (b - cut) % q
            if not (1 <= ta < q and 1 <= tb < q and ta != tb):
                raise AssertionError("cut policy left a moved seam at the cut")
            for da, db in product((-1, 1), repeat=2):
                delta_a = terms[ta] if da == 1 else -(terms[ta] // 2)
                delta_b = terms[tb] if db == 1 else -(terms[tb] // 2)
                residue = (base_rho + delta_a + delta_b) % modulus
                if residue == 0:
                    perturbed = apply_moves(word, ((a, da), (b, db)))
                    hits.append((a, b, da, db, min(perturbed) >= 1))
                # A deterministic, nonrandom guard against a faulty O(1)
                # perturbation formula.
                if (checked < 4 or
                        (a * 131 + b * 17 + (da + 2) * 5 + (db + 2))
                        % 9973 == 0):
                    perturbed = apply_moves(word, ((a, da), (b, db)))
                    rot = perturbed[cut:] + perturbed[:cut]
                    checked += 1
                    if rho(rot) % modulus != residue:
                        rebuild_mismatches += 1
    total = 4 * q * (q - 1) // 2
    valid_hits = sum(row[-1] for row in hits)
    expected = (len(hits), valid_hits) == ((4, 0) if j == 3 else (0, 0))
    ok = expected and rebuild_mismatches == 0
    print(
        f"DIRECT j={j} q={q} configurations={total} hits={len(hits)} "
        f"letter_valid_hits={valid_hits} rebuild_checks={checked} "
        f"rebuild_mismatches={rebuild_mismatches} ok={ok}"
    )
    if hits:
        print(f"  hit_rows={hits}")
    return ok, total, len(hits), valid_hits


def seam_v(heights: list[int], p: int, q: int, seam: int, sign: int) -> int:
    base = p if seam == q else heights[seam]
    return base - (1 if sign == -1 else 0)


def ge_power3(exponent: int, rhs: int) -> bool:
    return exponent >= 0 and 3 ** exponent >= rhs


def predicted_case(
    j: int,
    cf: list[int],
    conv: list[tuple[int, int]],
    s1: int,
    s2: int,
    v1: int,
) -> str | None:
    labels = predicate_labels(j, cf, conv, s1, s2, v1)
    return labels[0] if labels else None


def predicate_labels(
    j: int,
    cf: list[int],
    conv: list[tuple[int, int]],
    s1: int,
    s2: int,
    v1: int,
) -> list[str]:
    """Every printed Lemma-SZ predicate that fires, in its printed order."""
    q, qp, q2 = conv[j][1], conv[j - 1][1], conv[j - 2][1]
    qn = conv[j + 1][1]
    g = s2 - s1
    threshold = 49 * qn
    labels = []
    if cf[j] >= 2:
        if ge_power3(s1 - qp, threshold):
            labels.append("T2")
        if ge_power3(g - qp, threshold):
            labels.append("X2")
        if v1 <= conv[j - 1][0] - 2 and ge_power3(q - qp - g, threshold):
            labels.append("H2a")
        if v1 >= conv[j - 1][0] - 1 and ge_power3(q - s2, threshold):
            labels.append("H2b")
        return labels
    if ge_power3(qp - s2, threshold):
        labels.append("H2pp")
    if s2 >= qp and ge_power3(qp - g, threshold):
        labels.append("T2pp_beta")
    if ge_power3(g - q2, threshold):
        labels.append("X2pp")
    if s2 <= qp - 1 and ge_power3(s1, 16 * qn):
        labels.append("T2pp_alpha")
    return labels


SHIFT = {
    "T2": (0, 0),
    "X2": (1, 0),
    "H2a": (1, 1),
    "H2b": (1, 1),
    "H2pp": (1, 1),
    "T2pp_beta": (0, 0),
    "X2pp": (1, 0),
    "T2pp_alpha": (0, 0),
}


def normalized_certificate(
    j: int,
    cf: list[int],
    conv: list[tuple[int, int]],
    heights: list[int],
    s1: int,
    s2: int,
    d1: int,
    d2: int,
    label: str,
) -> tuple[bool, str, tuple[int, ...], tuple[int, ...]]:
    p, q = conv[j]
    pp, qp = conv[j - 1]
    p2, q2 = conv[j - 2]
    D = 2 ** p - 3 ** q
    if cf[j] >= 2:
        unit = 2 ** pp - 3 ** qp
        monomials = [
            ((-1) ** j, 1, p + pp - 2, 1),
            (d1 * (1 if unit > 0 else -1), abs(unit),
             seam_v(heights, p, q, s1, d1), q - s1),
            (d2 * (1 if unit > 0 else -1), abs(unit),
             seam_v(heights, p, q, s2, d2), q - s2),
        ]
    else:
        unit = 2 ** p2 - 3 ** q2
        monomials = [
            ((-1) ** (j - 1), 1, p - 2, q2 + 1),
            (d1 * (1 if unit > 0 else -1), abs(unit),
             seam_v(heights, p, q, s1, d1), q - s1),
            (d2 * (1 if unit > 0 else -1), abs(unit),
             seam_v(heights, p, q, s2, d2), q - s2),
        ]
    t1, t2 = SHIFT[label]
    shifted_a = [monomials[0][2], monomials[1][2] + t1 * p,
                 monomials[2][2] + t2 * p]
    shifted_b = [monomials[0][3], monomials[1][3] - t1 * q,
                 monomials[2][3] - t2 * q]
    lam, mu = min(shifted_a), min(shifted_b)
    e = tuple(a - lam for a in shifted_a)
    f = tuple(b - mu for b in shifted_b)
    magnitudes = tuple(
        monomials[k][1] * 2 ** e[k] * 3 ** f[k] for k in range(3)
    )
    value = sum(monomials[k][0] * magnitudes[k] for k in range(3))
    size_ok = all(4 * magnitude <= abs(D) for magnitude in magnitudes)
    ez = [k for k, exponent in enumerate(e) if exponent == 0]
    fz = [k for k, exponent in enumerate(f) if exponent == 0]
    witnesses = []
    if len(ez) % 2 == 1 and value % 2:
        witnesses.append("W2")
    if len(fz) == 1 and value % 3:
        witnesses.append("W3")
    if ez == [1, 2] and e[0] >= 2 and value % 4 == 2:
        witnesses.append("W4")
    return size_ok and bool(witnesses), "+".join(witnesses) or "NONE", e, f


def exact_threshold_positions(qn: int) -> int:
    target = 49 * qn
    exponent, power = 0, 1
    while power < target:
        exponent += 1
        power *= 3
    return exponent


def audit_cases(
    j: int,
    cf: list[int],
    conv: list[tuple[int, int]],
    words: dict[int, tuple[int, ...]],
    sampled: bool = False,
) -> bool:
    word = words[j]
    heights = prefix_heights(word)
    p, q = conv[j]
    if sampled:
        qp, q2, qn = conv[j - 1][1], conv[j - 2][1], conv[j + 1][1]
        k = exact_threshold_positions(qn)
        candidates = {
            1, 2, 3, q2 - 1, q2, q2 + 1, k - 1, k, k + 1,
            qp - k - 1, qp - k, qp - 1, qp, qp + 1, qp + k,
            q - k - 1, q - k, q - 2, q - 1, q,
        }
        seams = sorted(x for x in candidates if 1 <= x <= q)
        seam_pairs = list(combinations(seams, 2))
    else:
        seam_pairs = [
            (s1, s2)
            for s2 in range(q, 1, -1)
            for s1 in range(s2 - 1, 0, -1)
        ]
    total = misses = bad = 0
    by_case: dict[str, int] = {}
    witness_counts: dict[str, int] = {}
    first_failures = []
    for s1, s2 in seam_pairs:
        for d1, d2 in product((-1, 1), repeat=2):
            total += 1
            v1 = seam_v(heights, p, q, s1, d1)
            label = predicted_case(j, cf, conv, s1, s2, v1)
            if label is None:
                misses += 1
                if len(first_failures) < 5:
                    first_failures.append(("uncovered", s1, s2, d1, d2))
                continue
            cert_ok, witness, e, f = normalized_certificate(
                j, cf, conv, heights, s1, s2, d1, d2, label
            )
            by_case[label] = by_case.get(label, 0) + 1
            witness_counts[witness] = witness_counts.get(witness, 0) + 1
            if not cert_ok:
                bad += 1
                if len(first_failures) < 5:
                    first_failures.append(
                        ("mispredicted", label, s1, s2, d1, d2, e, f, witness)
                    )
    mode = "sampled-boundaries" if sampled else "exhaustive"
    ok = misses == 0 and bad == 0
    print(
        f"SZ {mode} j={j} q={q} configurations={total} uncovered={misses} "
        f"predicted_case_failures={bad} by_case={by_case} "
        f"witnesses={witness_counts} ok={ok}"
    )
    if first_failures:
        print(f"  first_failures={first_failures}")
    return ok


def audit_predicate_implications(
    j: int,
    cf: list[int],
    conv: list[tuple[int, int]],
    words: dict[int, tuple[int, ...]],
) -> bool:
    """Test every conditional implication in Lemma SZ, coverage irrelevant."""
    word = words[j]
    heights = prefix_heights(word)
    p, q = conv[j]
    fired = failures = 0
    by_case: dict[str, int] = {}
    first_failures = []
    for s2 in range(q, 1, -1):
        for s1 in range(s2 - 1, 0, -1):
            for d1, d2 in product((-1, 1), repeat=2):
                v1 = seam_v(heights, p, q, s1, d1)
                labels = predicate_labels(j, cf, conv, s1, s2, v1)
                for label in labels:
                    fired += 1
                    by_case[label] = by_case.get(label, 0) + 1
                    cert_ok, witness, e, f = normalized_certificate(
                        j, cf, conv, heights, s1, s2, d1, d2, label
                    )
                    if not cert_ok:
                        failures += 1
                        if len(first_failures) < 8:
                            first_failures.append(
                                (label, s1, s2, d1, d2, e, f, witness)
                            )
    ok = failures == 0
    print(
        f"SZ implications j={j} q={q} fired_predicates={fired} "
        f"failures={failures} by_case={by_case} ok={ok}"
    )
    if first_failures:
        print(f"  first_implication_failures={first_failures}")
    return ok


def constant_audit() -> bool:
    checks = {
        "K1 40^15*2^4 < 49^15": 40 ** 15 * 2 ** 4 < 49 ** 15,
        "K2a 40^1500*2^275 < 3^5211":
            40 ** 1500 * 2 ** 275 < 3 ** 5211,
        "K2b 3^1737 < 49^500": 3 ** 1737 < 49 ** 500,
        "K3 3^1237 < 16^500": 3 ** 1237 < 16 ** 500,
        "K4 40 < 49": 40 < 49,
        "R at q'=41: 4^60*2^197 < 205^60":
            4 ** 60 * 2 ** 197 < 205 ** 60,
        "CV D' tight interlock 49^3 < 3^11": 49 ** 3 < 3 ** 11,
        "CV D'' interlock 49^2*16 < 3^12": 49 ** 2 * 16 < 3 ** 12,
    }
    for name, ok in checks.items():
        print(f"CONSTANT {name}: {ok}")
    return all(checks.values())


def main() -> int:
    print("FAIL CONDITIONS: a direct divisibility hit, perturbation mismatch, "
          "uncovered SZ row, nonfiring predicted certificate, missing "
          "W2/W3/W4 witness, or false exact constant/interlock.")
    cf = certified_cf(14)
    print(f"CERTIFIED_CF={cf}")
    cf_ok = cf == PINNED_CF
    print(f"CF_PREFIX_MATCH={cf_ok}")
    conv = convergents(cf)
    words = standard_words(cf, 13)
    shape_ok = all(
        len(words[j]) == conv[j][1] and sum(words[j]) == conv[j][0]
        for j in words
    )
    print(f"WORD_RECURSION_SHAPE={shape_ok}")

    ok = cf_ok and shape_ok and constant_audit()
    direct_total = 0
    for j in range(3, 9):
        leg_ok, total, _, _ = direct_scan(j, words, conv)
        direct_total += total
        ok = leg_ok and ok
    print(f"DIRECT_TOTAL_CONFIGURATIONS={direct_total}")

    for j in (6, 7, 8):
        ok = audit_cases(j, cf, conv, words, sampled=False) and ok
    for j in range(4, 9):
        ok = audit_predicate_implications(j, cf, conv, words) and ok
    for j in (12, 13):
        ok = audit_cases(j, cf, conv, words, sampled=True) and ok

    print(f"LOT1_RESULT={'PASS' if ok else 'FAIL'}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
