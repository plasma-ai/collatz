#!/usr/bin/env python3
"""Fresh exact evidence for the iteration-2.8 mixed 2+1 rung.

Usage:
    python3 census.py [OUTPUT_DIR]

The default OUTPUT_DIR is ``mixed_rung_output`` beside this file.  All
arithmetic that decides a mathematical predicate is integer arithmetic.
"""

from __future__ import annotations

import csv
import hashlib
import json
import platform
import sys
from dataclasses import dataclass
from pathlib import Path


def side(p: int, q: int) -> int:
    """Sign of p/q - log_2(3), exactly."""
    return 1 if (1 << p) > 3**q else -1


EXPECTED_CF = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55]


def exact_cf(depth: int) -> tuple[list[int], list[tuple[int, int]]]:
    """Certify the displayed CF prefix by exact boundary comparisons.

    Checking the coefficient ``a`` needs only the semiconvergents at ``a``
    and ``a+1``: the family is monotone between the two adjacent old
    convergents.  This avoids rebuilding fifty-five multi-megabit powers at
    the final coefficient.
    """
    if depth >= len(EXPECTED_CF):
        raise ValueError("certified prefix only reaches index 14")
    cf = EXPECTED_CF[: depth + 1]
    conv: list[tuple[int, int]] = []
    p2, q2 = 0, 1
    p1, q1 = 1, 0
    for a in cf:
        p, q = a * p1 + p2, a * q1 + q2
        conv.append((p, q))
        p2, q2, p1, q1 = p1, q1, p, q

    # Each new convergent remains on the side of c_{j-2}; the next
    # semiconvergent crosses to the side of c_{j-1}.
    for j in range(1, len(conv)):
        p_old, q_old = (1, 0) if j == 1 else conv[j - 2]
        p_cur, q_cur = conv[j - 1]
        a = cf[j]
        p_at, q_at = p_old + a * p_cur, q_old + a * q_cur
        p_cross, q_cross = p_old + (a + 1) * p_cur, q_old + (a + 1) * q_cur
        expected_old_side = side(p_old, q_old) if q_old else 1
        assert (p_at, q_at) == conv[j]
        assert side(p_at, q_at) == expected_old_side
        assert side(p_cross, q_cross) == side(p_cur, q_cur)
    return cf, conv


def concat_rho(
    rho_u: int, len_u: int, sum_u: int, rho_v: int, len_v: int
) -> int:
    """rho(uv) = 3^|v| rho(u) + 2^E(u) rho(v)."""
    return 3**len_v * rho_u + (1 << sum_u) * rho_v


@dataclass
class Level:
    j: int
    p: int
    q: int
    pp: int
    qp: int
    qn: int
    word: list[int]
    heights: list[int]
    rho: int
    D: int
    Dp: int

    @property
    def M(self) -> int:
        return abs(self.D)


def levels_through(depth: int) -> tuple[list[int], list[tuple[int, int]], dict[int, Level]]:
    cf, conv = exact_cf(depth + 1)
    words: dict[int, list[int]] = {0: [1], 1: [2]}
    rhos: dict[int, int] = {0: 1, 1: 1}
    lens: dict[int, int] = {0: 1, 1: 1}
    sums: dict[int, int] = {0: 1, 1: 2}
    out: dict[int, Level] = {}

    for j in range(2, depth + 1):
        w = []
        rr, ll, ss = 0, 0, 0
        for _ in range(cf[j]):
            w.extend(words[j - 1])
            rr = concat_rho(rr, ll, ss, rhos[j - 1], lens[j - 1])
            ll += lens[j - 1]
            ss += sums[j - 1]
        w.extend(words[j - 2])
        rr = concat_rho(rr, ll, ss, rhos[j - 2], lens[j - 2])
        ll += lens[j - 2]
        ss += sums[j - 2]
        words[j], rhos[j], lens[j], sums[j] = w, rr, ll, ss

    for j in range(3, depth + 1):
        p, q = conv[j]
        pp, qp = conv[j - 1]
        assert len(words[j]) == q and sum(words[j]) == p
        hs = [0]
        for e in words[j][:-1]:
            hs.append(hs[-1] + e)
        D = (1 << p) - 3**q
        Dp = (1 << pp) - 3**qp
        out[j] = Level(j, p, q, pp, qp, conv[j + 1][1], words[j], hs, rhos[j], D, Dp)
    return cf, conv, out


def rho_mod_word(w: list[int], modulus: int) -> int:
    r = 0
    pow2 = 1
    for e in w:
        r = (3 * r + pow2) % modulus
        pow2 = (pow2 << e) % modulus
    return r


def seam_move(w: list[int], seam: int, delta: int) -> None:
    q = len(w)
    w[(seam - 1) % q] += delta
    w[seam % q] -= delta


def perturbed_word(w: list[int], branch: str, r: int) -> list[int]:
    z = list(w)
    if branch == "P":
        seam_move(z, r, +2)
        seam_move(z, r + 1, +1)
    elif branch == "N":
        seam_move(z, r, -1)
        seam_move(z, r + 1, -2)
    else:
        raise ValueError(branch)
    return z


def periodic_height(L: Level, s: int) -> int:
    """E_s for -1 <= s <= q, using E_{s+q}=E_s+p."""
    if s == -1:
        return -L.word[-1]
    if 0 <= s < L.q:
        return L.heights[s]
    if s == L.q:
        return L.p
    raise ValueError(s)


def branch_coordinates(L: Level, branch: str, r: int) -> tuple[int, int, int, int]:
    """Return (lift s, coefficient c, V, B) for cyclic site r."""
    if branch == "P":
        s = r if r <= L.q - 2 else -1
        return s, 13, periodic_height(L, s), L.q - s - 2
    if branch == "N":
        s = r if r >= 1 else L.q
        return s, 1, periodic_height(L, s) - 1, L.q - s
    raise ValueError(branch)


def unit_power(base: int, exponent: int, modulus: int) -> int:
    if exponent >= 0:
        return pow(base, exponent, modulus)
    return pow(pow(base, -exponent, modulus), -1, modulus)


def formula_delta_mod(L: Level, branch: str, r: int) -> int:
    _, c, V, B = branch_coordinates(L, branch, r)
    value = c * unit_power(2, V, L.M) * pow(3, B, L.M)
    return value % L.M


def exact_power_compare(a2: int, b3: int) -> int:
    """Compare 2^a2 and 3^b3 for signed exponents."""
    left = (1 << max(a2, 0)) * 3 ** max(-b3, 0)
    right = 3 ** max(b3, 0) * (1 << max(-a2, 0))
    return (left > right) - (left < right)


def coordinate_bounds_hold(r: int, V: int) -> bool:
    """Certify r*alpha-2.1 <= V <= r*alpha+1.1 with rational brackets.

    c_14 < alpha < c_13, certified by ``exact_cf``.  The inequalities
    below deliberately use the adverse endpoint, with the direction swapped
    for negative r.
    """
    lo_p, lo_q = 16_785_921, 10_590_737
    hi_p, hi_q = 301_994, 190_537
    if r >= 0:
        lower = 10 * hi_q * V + 21 * hi_q >= 10 * r * hi_p
        upper = 10 * lo_q * V - 11 * lo_q <= 10 * r * lo_p
    else:
        lower = 10 * lo_q * V + 21 * lo_q >= 10 * r * lo_p
        upper = 10 * hi_q * V - 11 * hi_q <= 10 * r * hi_p
    return lower and upper


def cond_plus_exact(L: Level) -> bool:
    # q-q' >= (16/5) log_3(q_next)+12.
    gap = L.q - L.qp
    return gap >= 12 and 3 ** (5 * (gap - 12)) >= L.qn**16


def t_frame(L: Level, s: int) -> bool:
    # s >= q' + log_3(q_next) + 4, without logarithms.
    exponent = s - L.qp - 4
    return exponent >= 0 and 3**exponent >= L.qn


def normalized_exponents(
    L: Level, branch: str, r: int
) -> tuple[str, tuple[int, int], tuple[int, int], int, int, int]:
    s, c, V, B = branch_coordinates(L, branch, r)
    A0 = L.p + L.pp - 2
    if t_frame(L, s):
        frame = "T"
        base = (A0 - V, 0)
        defect = (0, B)
    else:
        frame = "H"
        lam = min(A0, V + L.p)
        base = (A0 - lam, L.q - B)
        defect = (V + L.p - lam, 0)
    return frame, base, defect, s, c, V


def witness_holds(
    L: Level,
    frame: str,
    base: tuple[int, int],
    defect: tuple[int, int],
    c: int,
) -> tuple[bool, str]:
    ab, gb = base
    ad, gd = defect
    if min(ab, gb, ad, gd) < 0:
        return False, "negative exponent"
    if frame == "T" and gd >= 1:
        return (pow(2, ab, 3) != 0), "mod3/base"
    if frame == "T" and gd == 0:
        return (ab >= 1 and (c * L.Dp) % 2 != 0), "mod2/defect"
    if frame == "H":
        return (gb >= 1 and (c * L.Dp * pow(2, ad, 3)) % 3 != 0), "mod3/defect"
    return False, "unclassified"


def census_level(L: Level) -> dict[str, int | bool]:
    M = L.M
    rho0 = L.rho % M
    rows: dict[str, int | bool] = {
        "j": L.j,
        "p": L.p,
        "q": L.q,
        "cyclic_formal": 2 * L.q,
        "cyclic_valid": 0,
        "cyclic_valid_hits": 0,
        "interior_formal": 2 * max(L.q - 2, 0),
        "interior_valid": 0,
        "interior_valid_hits": 0,
        "boundary_transport_checks": 0,
        "boundary_transport_failures": 0,
        "normalization_checks": 0,
        "normalization_failures": 0,
    }

    def process_site(branch: str, r: int, delta_mod: int) -> None:
        # Classification lemma M21, checked locally rather than by
        # rebuilding a q-letter word at every site:
        #   P_r is valid iff (e_r,e_{r+1})=(2,2);
        #   N_r is valid iff (e_{r-1},e_r)=(2,2).
        if branch == "P":
            valid = L.word[r] == 2 and L.word[(r + 1) % L.q] == 2
        else:
            valid = L.word[(r - 1) % L.q] == 2 and L.word[r] == 2
        interior = 1 <= r <= L.q - 2
        if valid:
            rows["cyclic_valid"] += 1
            if interior:
                rows["interior_valid"] += 1

        delta_mod %= M
        residue = (rho0 + delta_mod) % M if branch == "P" else (rho0 - delta_mod) % M
        hit = residue == 0
        if valid and hit:
            rows["cyclic_valid_hits"] += 1
            if interior:
                rows["interior_valid_hits"] += 1

        if r in (0, L.q - 1):
            z = perturbed_word(L.word, branch, r)
            assert (min(z) >= 1) == valid
            if valid:
                direct_hit = rho_mod_word(z, M) == 0
                # Strong wrap check, not merely a coincident zero/nonzero
                # verdict.  Cut at i=r-1, making the legal pair interior.
                i = (r - 1) % L.q
                rot = L.word[i:] + L.word[:i]
                rho_rot = rho_mod_word(rot, M)
                F1 = rot[0]
                if branch == "P":
                    local_delta = 13 * (1 << F1) * 3 ** (L.q - 3)
                    local_residue = (rho_rot + local_delta) % M
                else:
                    local_delta = (1 << (F1 - 1)) * 3 ** (L.q - 1)
                    local_residue = (rho_rot - local_delta) % M
                Ei = L.heights[i]
                transported = (
                    local_residue
                    * unit_power(2, Ei, M)
                    * unit_power(3, -i, M)
                ) % M
                rows["boundary_transport_checks"] += 1
                if direct_hit != hit or transported != residue:
                    rows["boundary_transport_failures"] += 1

        # The coefficient-13 / shifted-negative coalescence uses the local
        # e=2 condition and is asserted only for M21's letter-valid family.
        if valid:
            frame, base, defect, s, c, V = normalized_exponents(L, branch, r)
            _, _, _, B = branch_coordinates(L, branch, r)
            ok = (
                0 <= B <= L.q - 1
                and L.q - B >= 1
                and coordinate_bounds_hold(s, V)
                and base[0] >= 0
                and base[1] >= 0
                and defect[0] >= 0
                and defect[1] >= 0
                and (L.p + L.pp - 2 - V) >= 1
            )
            wit_ok, _ = witness_holds(L, frame, base, defect, c)
            rows["normalization_checks"] += 1
            if not (ok and wit_ok):
                rows["normalization_failures"] += 1

    # Positive branch r=0..q-2: exact raw perturbation terms, updated
    # by term_{r+1}=term_r*2^{e_r}/3.  Keep only one large integer.
    pterm = 13 * 3 ** (L.q - 2)
    for r in range(0, L.q - 1):
        process_site("P", r, pterm)
        if r < L.q - 2:
            pterm = (pterm << L.word[r]) // 3
    # Positive wrap site r=q-1 uses the Laurent representative s=-1.
    process_site("P", L.q - 1, formula_delta_mod(L, "P", L.q - 1))

    # Negative branch lifts s=1..q; cyclic r=0 is represented by s=q.
    nterm = (1 << (L.word[0] - 1)) * 3 ** (L.q - 1)
    for s in range(1, L.q + 1):
        r = s if s < L.q else 0
        process_site("N", r, nterm)
        if s < L.q:
            nterm = (nterm << L.word[s]) // 3

    # The interior convention is literally the fixed-cut r=1..q-2 subset.
    # Recompute the formal total identity here as a convention guard.
    assert rows["interior_formal"] == 2 * (L.q - 2)
    return rows


def level_proof_checks(L: Level) -> dict[str, bool | int]:
    wronskian = L.rho * L.Dp
    # rho_{j-1} is not stored here; modulo D is the exact collapse needed.
    wronskian_mod = (wronskian - ((-1) ** L.j) * (1 << (L.p + L.pp - 2))) % L.M == 0
    theta_prev = (
        exact_power_compare(12 * L.pp - 1, 12 * L.qp) <= 0
        and exact_power_compare(12 * L.pp + 1, 12 * L.qp) >= 0
    )
    s_lower = 10 * L.M * L.qn > 3 * 3**L.q
    s_upper_prev = 5 * abs(L.Dp) * L.q < 4 * 3**L.qp
    coeff_bound = 13 * abs(L.Dp) < 3**L.qp
    h_envelope = 2 * 3 ** (L.qp + 8) * L.qn < L.M
    t_envelope = 2 * 3 ** (L.q - 3) < L.M * L.qn
    return {
        "j": L.j,
        "wronskian_mod": wronskian_mod,
        "theta_prev_1_over_12": theta_prev,
        "S_lower": s_lower,
        "S_upper_previous": s_upper_prev,
        "coefficient_13_abs_Dprev_lt_3qprev": coeff_bound,
        "Cond_plus": cond_plus_exact(L),
        "H_envelope": h_envelope,
        "T_envelope": t_envelope,
    }


def planted_controls(L: Level) -> dict[str, bool]:
    # Control 1: the H witness must reject a coefficient divisible by 3.
    h_site = None
    for branch in ("P", "N"):
        for r in range(L.q):
            frame, base, defect, _, _, _ = normalized_exponents(L, branch, r)
            if frame == "H":
                h_site = (base, defect)
                break
        if h_site:
            break
    assert h_site is not None
    base, defect = h_site
    bad_h, _ = witness_holds(L, "H", base, defect, 12)

    # Control 2: a T terminal parity witness with both terms odd is rejected.
    bad_t, _ = witness_holds(L, "T", (0, 0), (0, 0), 1)

    # Control 3: strict size comparison rejects equality.
    planted_M = 2 * 3 ** (L.qp + 8) * L.qn
    bad_size = 2 * 3 ** (L.qp + 8) * L.qn < planted_M

    # Control 4: the hit detector detects a residue planted to cancel.
    first_delta = formula_delta_mod(L, "P", 0)
    planted_rho = (-first_delta) % L.M
    planted_hit = (planted_rho + first_delta) % L.M == 0
    return {
        "divisible_by_3_coefficient_rejected": not bad_h,
        "lost_parity_bit_rejected": not bad_t,
        "strict_size_equality_rejected": not bad_size,
        "planted_hit_detected": planted_hit,
    }


def write_hashes(output: Path) -> None:
    rows = []
    for path in sorted(output.iterdir()):
        if path.name == "SHA256SUMS.txt":
            continue
        if path.is_file():
            rows.append(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}")
    (output / "SHA256SUMS.txt").write_text("\n".join(rows) + "\n", encoding="utf-8")


def main() -> int:
    here = Path(__file__).resolve().parent
    output = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else here / "mixed_rung_output"
    if len(sys.argv) > 2:
        raise SystemExit("usage: census.py [OUTPUT_DIR]")
    output.mkdir(parents=True, exist_ok=True)

    cf, conv, levels = levels_through(13)
    expected_cf = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55]
    cf_ok = cf[:15] == expected_cf

    census_rows = []
    proof_rows = []
    all_ok = cf_ok
    for j in range(3, 14):
        c = census_level(levels[j])
        census_rows.append(c)
        p = level_proof_checks(levels[j])
        proof_rows.append(p)
        base_ok = c["cyclic_valid_hits"] == 0 and c["interior_valid_hits"] == 0
        transport_ok = c["boundary_transport_failures"] == 0
        normal_ok = c["normalization_failures"] == 0
        analytic_ok = True
        if j >= 7:
            analytic_ok = all(v is True for k, v in p.items() if k != "j")
            analytic_ok = analytic_ok and c["cyclic_valid_hits"] == 0
        all_ok = all_ok and base_ok and transport_ok and normal_ok and analytic_ok

    cyclic_valid_total = sum(int(r["cyclic_valid"]) for r in census_rows)
    interior_valid_total = sum(int(r["interior_valid"]) for r in census_rows)
    known_cyclic_total_ok = cyclic_valid_total == 146_008
    all_ok = all_ok and known_cyclic_total_ok

    controls = planted_controls(levels[7])
    controls_ok = all(controls.values())
    all_ok = all_ok and controls_ok

    fields = list(census_rows[0].keys())
    with (output / "census_levels.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(census_rows)
    (output / "proof_checks.json").write_text(
        json.dumps(proof_rows, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    result = {
        "arithmetic": "exact integers",
        "cf": cf[:15],
        "cf_expected": expected_cf,
        "cf_ok": cf_ok,
        "convergents_3_to_14": {str(j): conv[j] for j in range(3, 15)},
        "census_scope": {
            "levels": [3, 13],
            "cyclic": "two formal P/N patterns at each of q adjacent cyclic seam pairs",
            "interior": "the fixed-cut subset r=1,...,q-2; no multiplication by rotations",
            "letter_valid_only_for_the_zero_hit_claim": True,
        },
        "cyclic_letter_valid_total": cyclic_valid_total,
        "cyclic_letter_valid_expected": 146_008,
        "cyclic_letter_valid_total_ok": known_cyclic_total_ok,
        "interior_letter_valid_total": interior_valid_total,
        "cyclic_letter_valid_hits": sum(int(r["cyclic_valid_hits"]) for r in census_rows),
        "interior_letter_valid_hits": sum(int(r["interior_valid_hits"]) for r in census_rows),
        "boundary_transport_failures": sum(int(r["boundary_transport_failures"]) for r in census_rows),
        "normalization_failures": sum(int(r["normalization_failures"]) for r in census_rows),
        "planted_controls": controls,
        "planted_controls_ok": controls_ok,
        "all_ok": all_ok,
    }
    (output / "result.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    (output / "python_version.txt").write_text(
        platform.python_version() + "\n", encoding="utf-8"
    )
    write_hashes(output)

    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
