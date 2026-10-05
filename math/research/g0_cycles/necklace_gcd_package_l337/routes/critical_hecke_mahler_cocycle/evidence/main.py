#!/usr/bin/env python3
"""Exact-arithmetic Mahler/Hecke probe for the L337 standard-word ladder.

This script calibrates against L261/L337 and then tests four concrete
"Mahler system" candidates:

1. the exact bivariate prefix polynomial H_w(X,Y);
2. a phase-corrected finite Hecke boundary sum for rho;
3. the corresponding lattice-cell (area) sum;
4. two tempting stronger forms: an unphased comparison using
   e(n)=max{j:3^j<=2^n}, and a single autonomous monomial substitution.

It records the first failing rung of each failed candidate.  A failed
candidate is an obstruction only to that formula, not to all possible Mahler
reformulations.  It also checks the closed standard-word phase law at the ten
certified rungs and across 243 auxiliary continued-fraction families, and
records diagnostics for the all-level effective asymptotic proved in the
entry's phase_law_and_asymptotic.md page.

Runtime: seconds; integers only except human-readable decimal ratios; standard
library only; deterministic; exit 0 iff all calibration and verdict checks
complete.  Writes output/results.json.
"""

from __future__ import annotations

import hashlib
import itertools
import json
import math
from pathlib import Path


CF = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23]
EXPECTED = [
    (1, 1), (2, 1), (3, 2), (8, 5), (19, 12),
    (65, 41), (84, 53), (485, 306), (1054, 665), (24727, 15601),
]


def convergents(terms: list[int]) -> tuple[list[int], list[int]]:
    p = [terms[0], terms[0] * terms[1] + 1]
    q = [1, terms[1]]
    for a in terms[2:]:
        p.append(a * p[-1] + p[-2])
        q.append(a * q[-1] + q[-2])
    return p, q


def standard_words(terms: list[int]) -> list[tuple[int, ...]]:
    words = [(1,), (2,)]
    for j in range(2, len(terms)):
        words.append(words[j - 1] * terms[j] + words[j - 2])
    return words


def rho(word: tuple[int, ...]) -> int:
    r = 0
    e = 0
    for letter in word:
        r = 3 * r + (1 << e)
        e += letter
    return r


def determinant(word: tuple[int, ...]) -> int:
    return (1 << sum(word)) - 3 ** len(word)


def coeffs(j: int, p: list[int], q: list[int]) -> tuple[int, int]:
    a = CF[j]
    c = sum(
        3 ** ((a - 1 - t) * q[j - 1] + q[j - 2])
        * 2 ** (t * p[j - 1])
        for t in range(a)
    )
    d = 2 ** (a * p[j - 1])
    return c, d


def prefix_points(word: tuple[int, ...]) -> list[tuple[int, int]]:
    """Exponent pairs (i,E_i) occurring in H_w(X,Y)."""
    out = []
    e = 0
    for i, letter in enumerate(word):
        out.append((i, e))
        e += letter
    return out


def poly_concat_points(u: tuple[int, ...], v: tuple[int, ...]):
    """H_uv = H_u + X^|u| Y^E(u) H_v, represented by support."""
    left = prefix_points(u)
    shift_i, shift_e = len(u), sum(u)
    return left + [(i + shift_i, e + shift_e) for i, e in prefix_points(v)]


def lower_mechanical_binary(a: int, q: int) -> bytes:
    return bytes(((i + 1) * a // q - i * a // q) for i in range(q))


def mechanical_word(a: int, q: int, t: int) -> bytes:
    """W(a,q,t), represented by its successive floor increments."""
    assert 0 <= a <= q and 0 <= t < q
    return bytes(
        ((n + 1) * a + t) // q - (n * a + t) // q
        for n in range(q)
    )


def parity_profile(word: tuple[int, ...]) -> bytes:
    """Length-sum(word) profile with ones at the prefix exponents E_i."""
    out = bytearray(sum(word))
    e = 0
    for letter in word:
        out[e] = 1
        e += letter
    return bytes(out)


def mid_cell_profile(h: int, q: int) -> bytes:
    """The L363 half-cell mechanical profile w_mid(h,q)."""
    return bytes(
        (2 * q * (n + 1) - 1) // (2 * h)
        - (2 * q * n - 1) // (2 * h)
        for n in range(h)
    )


def phase_for_standard(word: tuple[int, ...], p: int, q: int) -> tuple[int, int]:
    """Return (cyclic shift, rational phase numerator t) for e_i-1."""
    binary = bytes(letter - 1 for letter in word)
    lower = lower_mechanical_binary(p - q, q)
    shift = (lower + lower).find(binary)
    assert 0 <= shift < q
    t = (shift * (p - q)) % q
    return shift, t


def boundary_hecke_sum(p: int, q: int, t: int) -> int:
    """3^(q-1) H(1/3,2) along the phase-t rational slope boundary."""
    a = p - q
    return sum(
        3 ** (q - 1 - i) * 2 ** (i + (i * a + t) // q)
        for i in range(q)
    )


def inverse_columns(word: tuple[int, ...]) -> list[int]:
    """Column i(k) whose vertical cell has level k."""
    out = []
    i = 0
    e = 0
    p = sum(word)
    while len(out) < p:
        k = len(out)
        while i < len(word) and e + word[i] <= k:
            e += word[i]
            i += 1
        out.append(i)
    return out


def lattice_area_sum(word: tuple[int, ...]) -> int:
    q = len(word)
    return sum(2 ** k * 3 ** (q - 1 - i)
               for k, i in enumerate(inverse_columns(word)))


def comparison_e(max_n: int) -> list[int]:
    """Exact e(n)=max{j:3^j<=2^n}, with no logarithms."""
    out = []
    j = 0
    pow3 = 1
    next3 = 3
    pow2 = 1
    for n in range(max_n):
        if n:
            pow2 *= 2
        while next3 <= pow2:
            j += 1
            pow3 = next3
            next3 = pow3 * 3
        out.append(j)
    return out


def digest(n: int) -> str:
    mag = abs(n).to_bytes(max(1, (abs(n).bit_length() + 7) // 8), "big")
    return hashlib.sha256((b"-" if n < 0 else b"+") + mag).hexdigest()


def main() -> None:
    p, q = convergents(CF)
    words = standard_words(CF)
    assert list(zip(p, q)) == EXPECTED
    assert all((sum(w), len(w)) == EXPECTED[j] for j, w in enumerate(words))

    rhos = [rho(w) for w in words]
    ds = [determinant(w) for w in words]

    # L337 N1 and N2 calibration.
    for j in range(2, len(CF)):
        c, d = coeffs(j, p, q)
        assert rhos[j] == c * rhos[j - 1] + d * rhos[j - 2]
        assert ds[j] == c * ds[j - 1] + d * ds[j - 2]
    for j in range(1, len(CF)):
        assert (
            rhos[j] * ds[j - 1] - rhos[j - 1] * ds[j]
            == (-1) ** j * 2 ** (p[j] + p[j - 1] - 2)
        )

    # Exact bivariate prefix-polynomial concatenation, including the
    # CF-driven non-autonomous substitution/cocycle.
    for u in words:
        for v in words[:4]:
            assert prefix_points(u + v) == poly_concat_points(u, v)
    for j in range(2, len(CF)):
        u, v, a = words[j - 1], words[j - 2], CF[j]
        built = ()
        points = []
        for _ in range(a):
            points = poly_concat_points(built, u) if built else prefix_points(u)
            built += u
        points = poly_concat_points(built, v)
        assert built + v == words[j]
        assert points == prefix_points(words[j])

    # The finite Hecke boundary sum with its necessary rational phase.
    phase_rows = []
    for j, w in enumerate(words):
        shift, t = phase_for_standard(w, p[j], q[j])
        expected_shift = (
            0 if j < 2 else
            1 if j % 2 == 0 else
            q[j] - q[j - 1] + 1
        ) % q[j]
        assert shift == expected_shift
        assert t == p[j] - q[j] - (j % 2)
        e = 0
        for i, letter in enumerate(w):
            assert e == (i * p[j] + t) // q[j]
            e += letter
        hs = boundary_hecke_sum(p[j], q[j], t)
        assert hs == rhos[j]

        # Dedupe/bridge to the already-proved L363 rotation framework.
        # The parity profile has one-positions
        # E_i=floor((i*p+t)/q), hence deviations E_i*q-i*p are exactly
        # {t-q+1,...,t}.  L363 writes that block as
        # {p-m-q+1,...,p-m}, so this standard word has m=p-t=q+(j mod 2).
        profile = parity_profile(w)
        middle = mid_cell_profile(p[j], q[j])
        profile_rotation = (middle + middle).find(profile)
        assert 0 <= profile_rotation < p[j]
        l363_m = ((q[j] * profile_rotation - 1) % p[j]) + 1
        assert l363_m == q[j] + (j % 2)
        e = 0
        deviations = []
        for i, letter in enumerate(w):
            deviations.append(e * q[j] - i * p[j])
            e += letter
        assert sorted(deviations) == list(range(t - q[j] + 1, t + 1))

        phase_rows.append({
            "j": j, "p": p[j], "q": q[j], "rotation": shift,
            "rotation_closed_form": expected_shift,
            "phase_numerator": t, "phase_denominator": q[j],
            "L363_profile_rotation": profile_rotation,
            "L363_m": l363_m,
            "L363_m_closed_form": q[j] + (j % 2),
        })

    # Independent mutation surface for the all-level phase lemma: every
    # auxiliary CF [1;1,a_2,...,a_6] with a_i in {1,2,3}.
    auxiliary_phase_checks = 0
    for tail in itertools.product((1, 2, 3), repeat=5):
        terms = [1, 1, *tail]
        pp, qq = convergents(terms)
        ww = standard_words(terms)
        for j, w in enumerate(ww):
            shift, t = phase_for_standard(w, pp[j], qq[j])
            expected_shift = (
                0 if j < 2 else
                1 if j % 2 == 0 else
                qq[j] - qq[j - 1] + 1
            ) % qq[j]
            assert shift == expected_shift
            assert t == pp[j] - qq[j] - (j % 2)
            auxiliary_phase_checks += 1

    # Direct hostile surface for the adjacent-fraction factorization used in
    # phase_law_and_asymptotic.md.  This is exhaustive over the stated bounded domain, not
    # a proof of the unbounded lemma.
    adjacent_factorization_checks = 0
    for q1 in range(1, 31):
        for q2 in range(1, q1 + 1):
            for a1 in range(q1 + 1):
                for a2 in range(q2 + 1):
                    sigma = a1 * q2 - a2 * q1
                    if sigma not in (-1, 1):
                        continue
                    for c in range(1, 5):
                        aa, qq = c * a1 + a2, c * q1 + q2
                        if sigma == 1:
                            phases = (aa, a1 - 1, a2)
                            if not (
                                0 <= phases[0] < qq
                                and 0 <= phases[1] < q1
                                and 0 <= phases[2] < q2
                            ):
                                continue
                            lhs = mechanical_word(aa, qq, phases[0])
                            rhs = (
                                mechanical_word(a1, q1, phases[1]) * c
                                + mechanical_word(a2, q2, phases[2])
                            )
                        else:
                            phases = (aa - 1, a1, a2 - 1)
                            if not (
                                0 <= phases[0] < qq
                                and 0 <= phases[1] < q1
                                and 0 <= phases[2] < q2
                            ):
                                continue
                            lhs = mechanical_word(aa, qq, phases[0])
                            rhs = (
                                mechanical_word(a1, q1, phases[1]) * c
                                + mechanical_word(a2, q2, phases[2])
                            )
                        assert lhs == rhs, (a1, q1, a2, q2, c, sigma)
                        adjacent_factorization_checks += 1

    # Area form.  The telescoping identity A = 2 rho + D is exact for
    # every word, not merely for standard words.
    for w, rr, dd in zip(words, rhos, ds):
        area = lattice_area_sum(w)
        assert area == 2 * rr + dd
    for length in range(1, 7):
        for w in itertools.product((1, 2, 3), repeat=length):
            assert lattice_area_sum(w) == 2 * rho(w) + determinant(w)

    # Direct use of the unphased irrational comparison e(n) is tempting,
    # but it is not the standard-word phase.  Locate exact disagreements.
    e_inf = comparison_e(max(p))
    unphased_rows = []
    first_unphased_failure = None
    for j, w in enumerate(words):
        inv = inverse_columns(w)
        mismatch = [k for k, i in enumerate(inv) if i != e_inf[k]]
        area0 = sum(2 ** k * 3 ** (q[j] - 1 - e_inf[k])
                    for k in range(p[j]))
        candidate = (area0 - ds[j])
        holds = candidate % 2 == 0 and candidate // 2 == rhos[j]
        assert holds == (not mismatch)
        if not holds and first_unphased_failure is None:
            first_unphased_failure = j
        unphased_rows.append({
            "j": j, "mismatch_count": len(mismatch),
            "first_mismatches": mismatch[:12],
            "candidate_identity_holds": holds,
        })
    assert first_unphased_failure == 3

    # A single autonomous exponent substitution would give a fixed integer
    # matrix M with v_(j+1)=M v_j.  The first two transitions force the
    # Fibonacci matrix [[1,1],[1,0]], which fails exactly when a_3=2.
    def fibM(v):
        return (v[0] + v[1], v[0])
    fixed_sub_rows = []
    first_fixed_failure = None
    for j in range(len(p) - 1):
        predicted = fibM((p[j], q[j]))
        actual = (p[j + 1], q[j + 1])
        holds = predicted == actual
        if not holds and first_fixed_failure is None:
            first_fixed_failure = j + 1
        fixed_sub_rows.append({
            "from_j": j, "predicted_next": predicted, "actual_next": actual,
            "holds": holds,
        })
    assert first_fixed_failure == 3

    ladder = []
    theta_float = math.log2(3)
    for j in range(len(p)):
        normalized_ratio = rhos[j] / (q[j] * 3 ** (q[j] - 1))
        epsilon_float = p[j] - q[j] * theta_float
        core_scaled_float = (
            epsilon_float * (rhos[j] / ds[j]) / q[j]
        )
        effective_B = None
        effective_bound_holds_float = None
        if j + 1 < len(q):
            effective_B = (
                (1 + 1 / q[j]) / q[j + 1]
                + (1 + (j % 2)) / q[j]
            )
            effective_bound_holds_float = (
                abs(math.log2(
                    normalized_ratio / (3 / (4 * math.log(2)))
                )) < effective_B
            )
            assert effective_bound_holds_float
        ladder.append({
            "j": j, "p": p[j], "q": q[j],
            "D_sign": (ds[j] > 0) - (ds[j] < 0),
            "rho_bits": rhos[j].bit_length(),
            "D_abs_bits": abs(ds[j]).bit_length(),
            "rho_sha256_signed_binary": digest(rhos[j]),
            "D_sha256_signed_binary": digest(ds[j]),
            "critical_block_ratio_side": (
                "above_1" if 2 ** p[j] > 3 ** q[j] else "below_1"
            ),
            "critical_gap_abs_bits": abs(2 ** p[j] - 3 ** q[j]).bit_length(),
            "critical_gap_sha256_signed_binary": digest(
                abs(2 ** p[j] - 3 ** q[j])
            ),
            "rho_over_q_times_3_to_q_minus_1_float": normalized_ratio,
            "epsilon_times_rho_over_qD_float": core_scaled_float,
            "effective_error_exponent_B_float": effective_B,
            "effective_bound_holds_float_diagnostic": effective_bound_holds_float,
        })

    out = {
        "calibration": {
            "L261_convergents_exact_match": True,
            "L337_N1_exact_all_10": True,
            "L337_N2_exact_all_10": True,
            "area_identity_all_words_letters_1_to_3_length_at_most_6": True,
            "standard_word_rotation_closed_form_all_10": True,
            "L363_rotation_parameter_m_eq_q_plus_parity_all_10": True,
            "auxiliary_phase_checks_across_243_families": auxiliary_phase_checks,
            "adjacent_factorization_exhaustive_bounded_checks": {
                "q1_max": 30,
                "q2_le_q1": True,
                "c_range": [1, 4],
                "valid_phase_instances": adjacent_factorization_checks,
            },
        },
        "survives": {
            "prefix_polynomial_cocycle": (
                "H_uv=H_u+X^|u|Y^E(u)H_v; along the CF ladder this "
                "is an exact non-autonomous finite polynomial system."
            ),
            "phase_corrected_Hecke_boundary_sum": phase_rows,
            "lattice_area_identity": "A_j = 2*rho_j + D_j at all 10 rungs",
            "L363_dedupe_bridge": (
                "The parity profile of standard word j is the L363 rotation "
                "with m=q_j+(j mod 2).  Thus L363 already supplies a stronger "
                "all-rotation coefficient budget on the supercritical "
                "subsequence; the Hecke coefficient estimate is not a new "
                "route to R-a/R-b."
            ),
        },
        "fails": {
            "unphased_e(n)_comparison": {
                "first_failing_rung": first_unphased_failure,
                "rows": unphased_rows,
            },
            "single_autonomous_Fibonacci_substitution": {
                "first_failing_rung": first_fixed_failure,
                "rows": fixed_sub_rows,
            },
        },
        "analytic_obstruction": (
            "At (X,Y)=(1/3,2), the block monomial is "
            "X^q_j Y^p_j=2^p_j/3^q_j, alternating around and converging "
            "to 1.  The exact cocycle is therefore evaluated on its "
            "critical/noncontracting boundary; a standard contracting "
            "Mahler-effectivity theorem cannot be imported without a new "
            "boundary estimate."
        ),
        "all_level_asymptotic_candidate_proof": {
            "limit": "3/(4*log(2))",
            "limit_float": 3 / (4 * math.log(2)),
            "signed_core_limit": "1/(4*log(2)^2)",
            "signed_core_limit_float": 1 / (4 * math.log(2) ** 2),
            "statement": (
                "rho_j/(q_j*3^(q_j-1))->3/(4*log(2)); phase_law_and_asymptotic.md "
                "gives a candidate proof of the all-level standard-word "
                "phase law and the residue-permutation limit"
            ),
            "proof": "phase_law_and_asymptotic.md",
        },
        "ladder": ladder,
        "verdict": (
            "A genuine phase-corrected finite Hecke-Mahler polynomial "
            "cocycle survives, but the direct unphased comparison and the "
            "fixed autonomous substitution both fail first at rung 3.  "
            "As an effectivity route this is dead: L363 already proves a "
            "stronger all-rotation coefficient budget on the supercritical "
            "subsequence, while R-a and R-b are supply/timing statements not "
            "recoverable from coefficient size alone.  The phase bridge and "
            "two-sided asymptotic remain useful structural partial results."
        ),
    }
    path = Path(__file__).parent / "output" / "results.json"
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    print("P2 exact checks: PASS")
    print(f"wrote {path}")
    print("survivor: phase-corrected finite Hecke boundary + area identity")
    print("candidate all-level result: rho_j/(q_j*3^(q_j-1)) "
          "-> 3/(4*log(2)); see phase_law_and_asymptotic.md")
    print("failed candidates: unphased comparison at j=3; fixed substitution at j=3")
    print("route obstruction: L363 already has stronger coefficient control; "
          "R-a/R-b require supply/timing data")


if __name__ == "__main__":
    main()
