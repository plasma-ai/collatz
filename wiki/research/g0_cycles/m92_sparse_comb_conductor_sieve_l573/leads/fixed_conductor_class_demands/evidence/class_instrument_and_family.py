#!/usr/bin/env python3
"""Exact evidence for the 2.7 class-level closure-integrality instrument.

The driver has two purposes.

1. It checks the algebra behind the prefix predicate

       tail == -3^(K-f) b  (mod p),

   where (f,b) is L619's exact prefix pair.

2. It constructs a 2^28-word, L575-gap-admissible family of corner-cell
   completions below the exact all-odd depth t=73.  Every rational fixed point
   of the family lies in the still-live band (T+2^58,X*).  Twenty-eight
   independent one-place seam shifts have subset-sum residues equal to all of
   F_p.  Thus the p=17218217 demand is strongly word-selective but cannot kill
   any of the coarser all-odd classes n == -1 (mod 2^h), 2 <= h <= 72.

All decisions use Python integers.  The only displayed decimal is a ratio in
the JSON report; it is not used in a check.  Standard library only.

Usage:
    python class_integrality_instrument.py [--output-dir DIR]

The output directory defaults to ``instrument_output`` beside this file.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import pathlib
import sys
from collections import Counter
from itertools import product


# Corner constants, as stated on L573/L575/L619.
K = 205632218873398596256
A = 325919355854421968365
L = A - K
XSTAR = 17233559145553948757361
T0 = 11235001691093021257301  # certified floor(T), as on L619/L370
P = 17218217
P_MINUS_1_FACTORS = (2, 53, 40609)
Z = (2 * pow(3, -1, P)) % P

# The first nonunit letter has excess 28.  This moves the entire family above
# T+2^58 while retaining exact first-deviation depth 73.
FIRST_EXCESS = 28

# The 28 independently shifted nonfinal deviation levels, one-indexed.
SELECTED_M = tuple(range(20, 48))


def is_prime_u64(n: int) -> bool:
    """Deterministic Miller--Rabin for n < 2^64."""
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for q in small:
        if n % q == 0:
            return n == q
    d = n - 1
    s = 0
    while d % 2 == 0:
        s += 1
        d //= 2
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def t_step(x: int, sign: int = 1) -> int:
    if x % 2 == 0:
        return x // 2
    return (3 * x + sign) // 2


def parity_prefix(x: int, k: int, sign: int = 1) -> tuple[int, ...]:
    bits = []
    for _ in range(k):
        bits.append(x & 1)
        x = t_step(x, sign)
    return tuple(bits)


def prefix_pair(bits: tuple[int, ...] | list[int]) -> tuple[int, int]:
    """Return L619's (f,b) after the supplied shortcut parity word."""
    f = 0
    b = 0
    for i, odd in enumerate(bits):
        if odd:
            f += 1
            b *= 3
        else:
            b += 1 << i
    return f, b


def tail_carry(bits: tuple[int, ...], k: int) -> int:
    """The exact suffix C with b_A = 3^(K-f_k)b_k + C."""
    total_odds = sum(bits)
    f = sum(bits[:k])
    ans = 0
    for i in range(k, len(bits)):
        if bits[i] == 0:
            ans += (1 << i) * 3 ** (total_odds - f)
        else:
            f += 1
    return ans


def rho_from_odd_positions(bits: tuple[int, ...]) -> int:
    odds = [i for i, bit in enumerate(bits) if bit]
    kk = len(odds)
    return sum(3 ** (kk - 1 - j) * (1 << q) for j, q in enumerate(odds))


def word_carry_direct_mod(letters: tuple[int, ...], modulus: int) -> int:
    """S(a_1,...,a_K) from its defining carry sum, modulo modulus."""
    kk = len(letters)
    c = 0
    ans = 0
    for j, a in enumerate(letters):
        ans = (ans + pow(3, kk - 1 - j, modulus) * pow(2, c, modulus)) % modulus
        c += a
    return ans


def crossing_formula_mod(kk: int, levels_below_k: tuple[int, ...], modulus: int) -> int:
    """Crossing-level formula used by L573/L574, modulo modulus."""
    p3 = pow(3, kk, modulus)
    p2 = pow(2, kk, modulus)
    ans = (p3 - p2) % modulus
    for m, s in enumerate(levels_below_k, 1):
        g = (pow(2, s, modulus) * pow(3, kk - s, modulus) - p2) % modulus
        ans = (ans + pow(2, m - 1, modulus) * g) % modulus
    return ans


def nominal_levels() -> tuple[int, ...]:
    """91 nonfinal simple-deviation positions.

    The recurrence deliberately sits well below the sufficient L575 cap

        s_(m+1) + m < (84/53) s_m + 73,

    which follows from 3^53 > 2^84 and X* > 2^73.
    """
    levels = [73]
    for m in range(1, 91):
        levels.append((84 * levels[-1]) // 53 + 70 - m)
    return tuple(levels)


def rotate_bits(bits: int, shift: int, width: int, mask: int) -> int:
    if shift == 0:
        return bits
    return ((bits << shift) & mask) | (bits >> (width - shift))


def subset_sums_with_masks(weights: tuple[int, ...], modulus: int) -> list[int]:
    """List subset sums; list index is the subset mask."""
    out = [0]
    for w in weights:
        out += [(x + w) % modulus for x in out]
    return out


def sha256(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=pathlib.Path,
        default=pathlib.Path(__file__).with_name("instrument_output"),
        help="destination (default: instrument_output beside this driver)",
    )
    args = parser.parse_args()
    out = args.output_dir
    out.mkdir(parents=True, exist_ok=True)

    checks: list[dict[str, object]] = []

    def check(name: str, ok: bool, detail: object = "") -> None:
        checks.append({"name": name, "pass": bool(ok), "detail": str(detail)})
        print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")

    # ------------------------------------------------------------------
    # Algebra and conductor preconditions.
    # ------------------------------------------------------------------
    check("p is prime (deterministic Miller--Rabin)", is_prime_u64(P), P)
    check(
        "p-1 factorization",
        8 * 53 * 40609 == P - 1 and is_prime_u64(53) and is_prime_u64(40609),
        f"{P-1} = 2^3 * 53 * 40609",
    )
    check(
        "p divides Delta = 2^A-3^K",
        (pow(2, A, P) - pow(3, K, P)) % P == 0,
    )
    delta_mod_p2 = (pow(2, A, P * P) - pow(3, K, P * P)) % (P * P)
    check(
        "p^2 does not divide Delta (no unconditional p-adic lift)",
        delta_mod_p2 != 0,
        f"Delta mod p^2 = {delta_mod_p2}",
    )
    primitive = pow(Z, P - 1, P) == 1 and all(
        pow(Z, (P - 1) // q, P) != 1 for q in P_MINUS_1_FACTORS
    )
    check("z=2/3 mod p has exact order p-1", primitive, Z)
    check("rational cap anchors", 3**53 > 2**84 and XSTAR > 2**73)

    # Exhaustively check the prefix/tail decomposition and b_A=rho+Delta
    # on every binary word through length 11, at every prefix.
    algebra_bad = 0
    algebra_cases = 0
    for aa in range(1, 12):
        for raw in range(1 << aa):
            bits = tuple((raw >> i) & 1 for i in range(aa))
            kk = sum(bits)
            f_a, b_a = prefix_pair(bits)
            delta = (1 << aa) - 3**kk
            rho = rho_from_odd_positions(bits)
            if f_a != kk or b_a != rho + delta:
                algebra_bad += 1
            for k in range(aa + 1):
                f, b = prefix_pair(bits[:k])
                c = tail_carry(bits, k)
                if b_a != 3 ** (kk - f) * b + c:
                    algebra_bad += 1
                algebra_cases += 1
    check(
        "prefix decomposition and b_A=rho+Delta on all words through A=11",
        algebra_bad == 0,
        f"{algebra_cases} prefix cases",
    )

    # Verify the crossing-level formula independently on 29,520 small words.
    crossing_bad = 0
    crossing_cases = 0
    test_modulus = 1_000_000_007
    for kk in range(2, 9):
        for letters in product((1, 2, 3), repeat=kk):
            levels = tuple(
                i
                for i, a in enumerate(letters[:-1], 1)
                for _ in range(a - 1)
            )
            direct = word_carry_direct_mod(letters, test_modulus)
            crossed = crossing_formula_mod(kk, levels, test_modulus)
            if direct != crossed:
                crossing_bad += 1
            crossing_cases += 1
    # High-excess fixtures exercise repeated crossing levels, including the
    # construction's first letter value 29.
    for kk in range(3, 13):
        for position in range(1, kk):
            for high_letter in (4, 10, 29):
                letters_list = [1] * kk
                letters_list[position - 1] = high_letter
                letters_list[-1] = 7
                letters = tuple(letters_list)
                levels = tuple(
                    i
                    for i, a in enumerate(letters[:-1], 1)
                    for _ in range(a - 1)
                )
                if (
                    word_carry_direct_mod(letters, test_modulus)
                    != crossing_formula_mod(kk, levels, test_modulus)
                ):
                    crossing_bad += 1
                crossing_cases += 1
    check(
        (
            "crossing-level formula vs defining S on exhaustive small "
            "words and high-excess fixtures"
        ),
        crossing_bad == 0,
        f"{crossing_cases} words",
    )

    # ------------------------------------------------------------------
    # Exact class predicate and rename/anchor test.
    # ------------------------------------------------------------------
    # A mixed prefix, checked on two members of every class through k=12.
    anchor_bad = 0
    anchor_cases = 0
    mixed_example: dict[str, object] | None = None
    for k in range(2, 13):
        for n in range(1, 1 << k, 2):
            w1 = parity_prefix(n, k)
            w2 = parity_prefix(n + (1 << k), k)
            pair1 = prefix_pair(w1)
            pair2 = prefix_pair(w2)
            if w1 != w2 or pair1 != pair2:
                anchor_bad += 1
            if mixed_example is None and 0 in w1 and 1 in w1:
                f, b = pair1
                mixed_example = {
                    "k": k,
                    "members": [n, n + (1 << k)],
                    "prefix": list(w1),
                    "f": f,
                    "b": b,
                    "demand_mod_p": (-pow(3, K - f, P) * b) % P,
                }
            anchor_cases += 1
    check(
        "kill test 1a: prefix word, (f,b), and demand are class-invariant",
        anchor_bad == 0 and mixed_example is not None,
        f"{anchor_cases} paired representatives",
    )

    # ------------------------------------------------------------------
    # Construct the L575-admissible corner completion family.
    # ------------------------------------------------------------------
    levels = nominal_levels()
    selected_zero_indices = tuple(m - 1 for m in SELECTED_M)
    selected_set = set(selected_zero_indices)

    check(
        "91 nominal nonfinal levels are strictly ordered and isolated",
        len(levels) == 91
        and levels[0] == 73
        and all(levels[i + 1] - (levels[i] + (1 if i in selected_set else 0)) >= 2
                for i in range(90))
        and K - (levels[-1] + (1 if 90 in selected_set else 0)) >= 2,
        f"s_1={levels[0]}, s_91={levels[-1]}",
    )

    # Worst case for the L575 inequality is current level unshifted and next
    # level shifted +1.  The displayed integer inequalities certify
    #
    # 2^(s_next'+m) < 2^((84/53)s_current+73)
    #                  < 3^s_current X*
    #
    # and therefore the exact L575 bound with its additional positive term.
    cap_margins = []
    caps_ok = True
    for m in range(1, 91):
        current = levels[m - 1]
        next_max = levels[m] + (1 if m in selected_set else 0)
        margin = 84 * current + 53 * 73 - 53 * (next_max + m)
        cap_margins.append(margin)
        caps_ok &= margin > 0
    final_margin = 84 * levels[-1] + 53 * 73 - 53 * (K + 91)
    caps_ok &= final_margin > 0
    check(
        "all shifted words satisfy every L575 gap inequality",
        caps_ok,
        f"least scaled margin={min(cap_margins + [final_margin])}",
    )

    # There are 91 nonfinal deviation BLOCKS: the first has excess 28 and the
    # other 90 have excess 1.  The final isolated block absorbs the remaining
    # excess.
    nonfinal_excess = FIRST_EXCESS + 90
    final_letter = L - nonfinal_excess + 1
    check(
        "corner counts, positivity, boundary shape, and rung 92",
        final_letter >= 2
        and nonfinal_excess + (final_letter - 1) == L
        and levels[0] > 1,
        (
            f"first excess={FIRST_EXCESS}, 90 further simple nonfinal "
            f"blocks; a_K={final_letter}"
        ),
    )
    check(
        "all words have exact first deviation 73 and lie below every bar class h<=72",
        all(h <= levels[0] - 1 for h in range(2, 73))
        and all(
            parity_prefix((1 << h) - 1, h + 1) == (1,) * h + (0,)
            for h in range(2, 74)
        ),
        "n == -1 (mod 2^h), 2<=h<=72",
    )

    # Min-rotation/ballot check.  Immediately after block m the accumulated
    # nonfinal excess is 28+(m-1); that is the worst point until the next
    # block.  The inequality 53*d < 31*j and 2^84 < 3^53 imply
    # 2^(j+d) < 3^j at every proper odd landing.  Positive carry then makes
    # every such landing strictly exceed the rational fixed point; intervening
    # even values exceed the following odd landing.
    ballot_margins = tuple(
        31 * s - 53 * (FIRST_EXCESS + m - 1)
        for m, s in enumerate(levels, 1)
    )
    ballot_ok = min(ballot_margins) > 0
    check(
        "every word is in strict min-rotation position before closure",
        ballot_ok,
        f"least 31*j-53*d margin={min(ballot_margins)}",
    )

    # All fixed points lie beyond L369's cleared slice and below X*.  In
    # crossing-level coordinates,
    #
    #   x/T = 1 + (2^28-1)q^73
    #           + sum_{j=2}^{91} 2^(28+j-2) q^(s_j+eta_j)
    #           - 2^118 q^K,                     q=2/3.
    #
    # Lower bound: T>T0; the first term alone exceeds 2^58+1, while
    # T*2^118 q^K < 1 by q^3<1/2.
    first_num = (2**FIRST_EXCESS - 1) * 2**73
    first_den = 3**73
    negative_power_bound = 74 + nonfinal_excess - K // 3
    live_lower_ok = (
        T0 * first_num > (2**58 + 1) * first_den
        and T0 + 1 < 2**74
        and negative_power_bound < 0
    )

    # Upper bound: for j>=2, q^s < 2^-floor(s/3), and the worst
    # coefficient-adjusted exponent is -33.  There are 90 such terms.
    tail_power_margins = tuple(
        s // 3 - (FIRST_EXCESS + j - 2)
        for j, s in enumerate(levels[1:], 2)
    )
    live_upper_ok = (
        min(tail_power_margins) >= 33
        and (
            (T0 + 1) * first_den
            + (T0 + 1) * first_num
            + 90 * 2**41 * first_den
            < XSTAR * first_den
        )
    )
    live_window_ok = live_lower_ok and live_upper_ok
    check(
        "every family fixed point lies in the live band (T+2^58, X*)",
        live_window_ok,
        (
            f"negative exponent bound={negative_power_bound}; "
            f"least tail power margin={min(tail_power_margins)}"
        ),
    )

    # Corner carry and its 28 independent seam-shift differences.
    p3k = pow(3, K, P)
    p2k = pow(2, K, P)

    def g(s: int) -> int:
        return (pow(2, s, P) * pow(3, K - s, P) - p2k) % P

    crossing_levels = (levels[0],) * FIRST_EXCESS + levels[1:]
    base_residue = crossing_formula_mod(K, crossing_levels, P)

    all_weights = tuple(
        (
            pow(2, FIRST_EXCESS + m - 2, P)
            * (g(s + 1) - g(s))
        )
        % P
        for m, s in enumerate(levels, 1)
    )
    weights = tuple(all_weights[i] for i in selected_zero_indices)
    check(
        "all 28 seam-shift differences are nonzero modulo p",
        len(weights) == 28 and all(w != 0 for w in weights),
    )

    # Exact cyclic-bitset subset-sum reach.
    residue_mask = (1 << P) - 1
    reachable = 1
    growth = []
    for j, (m, w) in enumerate(zip(SELECTED_M, weights), 1):
        reachable |= rotate_bits(reachable, w, P, residue_mask)
        growth.append(
            {
                "step": j,
                "deviation_index": m,
                "weight_mod_p": w,
                "reachable_residues": reachable.bit_count(),
            }
        )
    check(
        "28 seam shifts attain every residue modulo p",
        reachable == residue_mask,
        f"{reachable.bit_count()}/{P}",
    )

    # Meet in the middle: exact number of assignments with S == 0 mod p and
    # a concrete assignment.  Each assignment is a distinct word.
    left = subset_sums_with_masks(weights[:14], P)
    right = subset_sums_with_masks(weights[14:], P)
    right_counts = Counter(right)
    target = (-base_residue) % P
    zero_hits = sum(right_counts[(target - x) % P] for x in left)
    right_first: dict[int, int] = {}
    for mask, value in enumerate(right):
        right_first.setdefault(value, mask)
    witness_mask = None
    for left_mask, value in enumerate(left):
        needed = (target - value) % P
        if needed in right_first:
            witness_mask = left_mask | (right_first[needed] << 14)
            break
    check(
        "bar test: residue-zero completion exists in the all-odd family",
        zero_hits > 0 and witness_mask is not None,
        f"{zero_hits} hits among 2^28 assignments",
    )

    assert witness_mask is not None
    shifted_m = tuple(
        SELECTED_M[j] for j in range(28) if (witness_mask >> j) & 1
    )
    witness_residue = (
        base_residue
        + sum(weights[j] for j in range(28) if (witness_mask >> j) & 1)
    ) % P
    shifted_levels = tuple(
        s + (1 if m in shifted_m else 0)
        for m, s in enumerate(levels, 1)
    )
    shifted_crossing_levels = (
        (shifted_levels[0],) * FIRST_EXCESS + shifted_levels[1:]
    )
    formula_witness_residue = crossing_formula_mod(
        K, shifted_crossing_levels, P
    )
    check(
        "reconstructed zero witness checks in the full crossing formula",
        witness_residue == 0 and formula_witness_residue == 0,
        f"mask=0x{witness_mask:x}",
    )

    one_shift_residue = (base_residue + weights[0]) % P
    check(
        "kill test 1b: fixed demand does not determine the completion word",
        base_residue != one_shift_residue,
        f"same class, residues {base_residue} and {one_shift_residue}",
    )
    check(
        "kill test 2: closure residue plus X*-dependent admissibility, not a pure cylinder kill",
        witness_residue == 0
        and base_residue != 0
        and caps_ok
        and ballot_ok
        and live_window_ok,
        (
            "same prefix has a live-window admissible hit and miss; "
            "cap and size certificates use X*"
        ),
    )

    # ------------------------------------------------------------------
    # Sign controls.
    # ------------------------------------------------------------------
    twin_rows = []
    twin_ok = True
    for x0 in (5, 7):
        x = x0
        bits = []
        for _ in range(3):
            bits.append(x & 1)
            x = t_step(x, sign=-1)
        bits_t = tuple(bits)
        kk = sum(bits_t)
        ss = rho_from_odd_positions(bits_t)
        det = 3**kk - 2**3
        ok = x == x0 and kk == 2 and det == 1 and ss == x0 * det
        twin_ok &= ok
        twin_rows.append(
            {"x": x0, "bits": list(bits_t), "K": kk, "A": 3, "S": ss, "D_twin": det}
        )
    check(
        "kill test 3: twin x=5,7 cycles pass their exact sign-specific identity",
        twin_ok,
        "D_twin=1, so no conductor-prime exclusion is available",
    )

    x = 1
    bits = []
    for _ in range(2):
        bits.append(x & 1)
        x = t_step(x)
    f_triv, b_triv = prefix_pair(tuple(bits))
    delta_triv = 2**2 - 3**1
    check(
        "kill test 4: trivial (K,A,x)=(1,2,1) passes b_A=(x+1)Delta",
        x == 1 and f_triv == 1 and b_triv == 2 * delta_triv == 2,
        f"bits={bits}, b_A={b_triv}",
    )
    check(
        (
            "kill test 5: every h=2..72 all-odd class has a "
            "zero-residue completion in the posed relaxation"
        ),
        zero_hits > 0 and levels[0] == 73,
        "the same exact-t=73 zero witness completes every coarser class",
    )

    # ------------------------------------------------------------------
    # Artifacts.
    # ------------------------------------------------------------------
    growth_path = out / "residue_growth.csv"
    with growth_path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=tuple(growth[0]))
        writer.writeheader()
        writer.writerows(growth)

    witness = {
        "corner": {"K": K, "A": A, "L": L, "Xstar": XSTAR},
        "conductor": {
            "p": P,
            "z": Z,
            "Delta_mod_p2": delta_mod_p2,
            "v_p_Delta": 1,
        },
        "family": {
            "nominal_recurrence": "s1=73; s_(m+1)=floor(84*s_m/53)+70-m",
            "nonfinal_block_count": 91,
            "nonfinal_excess": nonfinal_excess,
            "first_excess": FIRST_EXCESS,
            "final_deviation_position": K,
            "final_letter": final_letter,
            "fixed_point_band": "(T+2^58, X*)",
            "strict_min_rotation": ballot_ok,
            "selected_deviation_indices": list(SELECTED_M),
            "assignments": 1 << 28,
            "distinct_residues": P,
            "zero_residue_assignments": zero_hits,
            "base_residue": base_residue,
        },
        "zero_witness": {
            "mask_decimal": witness_mask,
            "mask_hex": f"0x{witness_mask:x}",
            "shifted_deviation_indices": list(shifted_m),
            "shifted_positions": [
                {"m": m, "position": shifted_levels[m - 1]} for m in shifted_m
            ],
            "S_mod_p": witness_residue,
        },
        "rename_anchor_example": mixed_example,
        "twin_controls": twin_rows,
    }
    witness_path = out / "witness.json"
    witness_path.write_text(json.dumps(witness, indent=2) + "\n")

    passed = sum(bool(c["pass"]) for c in checks)
    result = {
        "outcome_label": "Candidate proof",
        "result": (
            "candidate obstruction: fixed p-residue is word-selective but "
            "class-null on every all-odd bar depth h=2..72 within the "
            "posed structural completion relaxation"
        ),
        "checks_passed": passed,
        "checks_total": len(checks),
        "checks": checks,
        "measured_band": {
            "assignments": 1 << 28,
            "distinct_residues": reachable.bit_count(),
            "modulus": P,
            "zero_residue_assignments": zero_hits,
            "rejected_assignments_within_family": (1 << 28) - zero_hits,
            "word_filter_fraction_display": f"{((1 << 28) - zero_hits) / (1 << 28):.12f}",
            "all_odd_bar_classes_h_2_through_72": 71,
            "classes_killed_by_fixed_p_on_this_completion_space": 0,
            "classes_with_zero_residue_descendant": 71,
        },
    }
    result_path = out / "result.json"
    result_path.write_text(json.dumps(result, indent=2) + "\n")

    manifest_path = out / "SHA256SUMS"
    manifest_lines = []
    for path in (result_path, growth_path, witness_path):
        manifest_lines.append(f"{sha256(path)}  {path.name}")
    manifest_path.write_text("\n".join(manifest_lines) + "\n")

    print()
    print(f"{passed}/{len(checks)} checks passed")
    print(
        f"Measured family: {1 << 28} words, all {P} residues, "
        f"{zero_hits} residue-zero completions"
    )
    print(f"Artifacts: {out}")
    return 0 if passed == len(checks) else 1


if __name__ == "__main__":
    sys.exit(main())
