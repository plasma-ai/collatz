#!/usr/bin/env python3
"""One-defect probe: the family's identities, its cover battery, and the
size step's m-free regime inequality, all in exact integer arithmetic.

Nine checks.  The first four re-verify the identities this route's material
consumes, on freshly generated data rather than archived output; the next
three exercise the exclusion battery exhaustively at small cells; the last
two check the size step's regime inequality is SOUND -- it never certifies a
configuration whose carry is outside the band it claims.

1. block identity -- rho(w) equals the route's displayed
   S(w) = 3^K - 2^A + SUM_b 2^{e_b}(2^{h_b}-1)3^{K-t_b}, on seeded random
   words and on the classical cycles of both signs;
2. six-monomial collapse -- D(C) rho(w') equals the route's display of
   record, exhaustively on the 8,010-configuration formal box
   (m <= 5, k,h <= 4, |kappa|,|eta| <= 3, all b0, h' >= 0) and on a seeded
   batch outside it;
3. sign fence -- the (K,A) = (7,11) twin reconstruction: a Delta < 0
   one-defect cell whose carry IS divisible, exhibiting the 17-cycle under
   (3n-1)/2^v.  The Delta > 0 fence is therefore not decorative;
4. infinite-tail lemma -- on a max-excess-last rotation with
   2^max(h,h') >= 3^K, the carry satisfies 0 < rho < Delta, together with
   the two intermediate bounds A >= K+H+1 and rho <= 2^{A-H-2}(3^K-1);
5. cyclic invariance -- Delta | rho(w_{b0}) has the same truth value at
   every defect position b0, checked exhaustively at K <= 12 against
   literal per-rotation carries;
6. primitivity -- every word in the family is primitive, checked literally
   (not by a periodicity argument) at K <= 12;
7. exhaustive exclusion at K <= 14 -- zero configurations with
   Delta | rho, and zero configurations left undecided by the five-step
   battery (size bound, 3-adic pin, 2-adic pin, CRT join, head/pair fold);
8. size step, exact sufficient condition -- 3^K + V <= 2 Delta implies
   0 < rho < 2 Delta, where V = SUM_{b<m} 2^{e_b+g_b} 3^{K-t_b};
9. size step, m-FREE regime inequality -- with D(C) = 2^{k+h} - 3^k > 0 the
   bound on V telescopes to a form containing no m, in the cell data and the
   two circuit conductors; checked never to certify falsely.

It then aggregates the three sub-probes, each of which must exit 0:
wronskian_transfer/main.py (the decomposition of record: transfer identity,
Theorems A and B, uniform-closure constants, exact residue/CRT predicates,
twin and mirror controls, canonical cover table),
parameter_bounded_scan/direct_scan.py at the census box with the
fixed-K family checked to h = 100 (exit 2 on any positive integral hit),
and m_bound_negative_conductor/m_bound_negative_conductor.py at K = 2..30
(exit 2 on a violation or an empty negative stratum).  The receipt bounds of
the S3 driver (K <= 40) are documented on its index and are not rerun here.

Runtime: several seconds; exact arithmetic; standard library plus tools;
deterministic; exit 0 iff every check and every sub-probe passes.  Writes
output/results.json and each sub-probe's own output/.
"""

from __future__ import annotations

import json
import random
import subprocess
import sys
from pathlib import Path

WORD_SEED = 5261001
WORD_COUNT = 2000
OUTSIDE_SEED = 5268010
OUTSIDE_COUNT = 300
TAIL_SEED = 5260060
TAIL_COUNT = 1500
CYCLIC_K_MAX = 12
SCAN_K_MAX = 14


# --------------------------------------------------------------- primitives

def rho(word):
    """Carry sum: rho(w) = SUM_j 3^{K-1-j} 2^{E_j}, E_j = SUM_{i<j} w_i."""
    K = len(word)
    total = 0
    prefix = 0
    for index in range(K):
        total += 3 ** (K - 1 - index) * 2**prefix
        prefix += word[index]
    return total


def block_identity(word):
    """The route's S(w) = 3^K - 2^A + SUM_b 2^{e_b}(2^{h_b}-1)3^{K-t_b}."""
    K = len(word)
    total = 3**K - 2 ** sum(word)
    excess_so_far = 0
    for index, letter in enumerate(word):
        if letter > 1:
            t = index + 1
            excess = letter - 1
            total += (
                2 ** (t + excess_so_far) * (2**excess - 1) * 3 ** (K - t)
            )
            excess_so_far += excess
    return total


def one_defect_word(m, k, h, kappa, eta, b0):
    """The exponent word of C^{b0-1} C' C^{m-b0}, C=(k,h), C'=(k+kappa,...)."""
    word = []
    for block in range(1, m + 1):
        length = k + kappa if block == b0 else k
        excess = h + eta if block == b0 else h
        word.extend([1] * (length - 1))
        word.append(1 + excess)
    return tuple(word)


def six_monomial(m, k, h, kappa, eta, b0):
    """The route's display of record for D(C) * S(w')."""
    conductor = 2 ** (k + h) - 3**k
    weight = 3**k - 2**k
    prefix = (b0 - 1) * (k + h)
    suffix = m - b0
    return (
        weight
        * (
            2**prefix * 3 ** ((m - b0 + 1) * k + kappa)
            - 3 ** (m * k + kappa)
        )
        + conductor
        * (3 ** (k + kappa) - 2 ** (k + kappa))
        * 2**prefix
        * 3 ** (suffix * k)
        + weight
        * 2 ** (prefix + k + kappa + h + eta)
        * (2 ** (suffix * (k + h)) - 3 ** (suffix * k))
    )


def odd_step(x, sign):
    y = 3 * x + sign
    exponent = 0
    while y % 2 == 0:
        y //= 2
        exponent += 1
    return y, exponent


def h_cap(K):
    """floor(log2(3^K)) with no floating point."""
    q = 3**K
    cap = q.bit_length() - 1
    if not 2**cap < q < 2 ** (cap + 1):
        raise ValueError("incorrect exact excess cap")
    return cap


def is_primitive(word):
    blob = bytes(word)
    return (blob + blob).find(blob, 1) == len(blob)


def dyadic_band(P, Delta):
    """L, 2L with L a power of two and L*Delta <= P < 2L*Delta."""
    exponent = max(0, P.bit_length() - Delta.bit_length() - 1)
    while 2 ** (exponent + 1) * Delta <= P:
        exponent += 1
    while 2**exponent * Delta > P:
        exponent -= 1
    return 2**exponent, 2 ** (exponent + 1)


def band_meets(residue, modulus, L, U):
    """Does [L,U) hold an integer congruent to residue mod modulus?"""
    first = residue + -((-(L - residue)) // modulus) * modulus
    return first < U


def battery_step(P, Delta, lengths, excesses, A):
    """First firing step of the five-step battery, or 'residual'."""
    L, U = dyadic_band(P, Delta)
    M3 = 3 ** lengths[-1]
    e2 = lengths[0] + lengths[1] + excesses[0]
    M2 = 2**e2
    for name, modulus in (
        ("three_adic_pin", M3),
        ("two_adic_pin", M2),
        ("crt_join", M2 * M3),
    ):
        residue = (P * pow(Delta, -1, modulus)) % modulus
        if not band_meets(residue, modulus, L, U):
            return name
    m = len(lengths)
    if m == 2:
        later = [A]
    else:
        later = [
            sum(lengths[:j]) + sum(excesses[: j - 1])
            for j in range(3, m + 1, 2)
        ]
        tail = sum(lengths) + sum(excesses[:-1])
        if not later or later[-1] != tail:
            later.append(tail)
    for exponent in later:
        modulus = 2**exponent * M3
        residue = (P * pow(Delta, -1, modulus)) % modulus
        if not band_meets(residue, modulus, L, U):
            return "head_pair_fold"
    return "residual"


def head_bound(lengths, excesses, K):
    """V = SUM_{b<m} 2^{e_b+g_b} 3^{K-t_b}, exactly."""
    total = 0
    t = 0
    carried = 0
    for index in range(len(lengths) - 1):
        t += lengths[index]
        total += 2 ** (t + carried + excesses[index]) * 3 ** (K - t)
        carried += excesses[index]
    return total


# ------------------------------------------------------------------- checks

def check_block_identity():
    rng = random.Random(WORD_SEED)
    for _ in range(WORD_COUNT):
        K = rng.randint(1, 90)
        word = [rng.randint(1, 9) for _ in range(K)]
        if rng.randrange(2):
            for index in range(K):
                if rng.randrange(3):
                    word[index] = 1
        if rho(word) != block_identity(word):
            return False
    # the classical cycles of both signs: x*Delta == sign*rho(w)
    for x, word, sign in (
        (1, (2,), 1),
        (1, (1,), -1),
        (5, (1, 2), -1),
        (17, (1, 1, 1, 2, 1, 1, 4), -1),
    ):
        y = x
        for exponent in word:
            y, actual = odd_step(y, sign)
            if actual != exponent:
                return False
        if y != x:
            return False
        Delta = 2 ** sum(word) - 3 ** len(word)
        if x * Delta != sign * rho(word):
            return False
    return True


def check_display():
    counted = 0
    for m in range(1, 6):
        for k in range(1, 5):
            for h in range(1, 5):
                for kappa in range(-3, 4):
                    for eta in range(-3, 4):
                        if (kappa, eta) == (0, 0):
                            continue
                        if k + kappa < 1 or h + eta < 0:
                            continue
                        for b0 in range(1, m + 1):
                            word = one_defect_word(m, k, h, kappa, eta, b0)
                            left = (2 ** (k + h) - 3**k) * rho(word)
                            if left != six_monomial(m, k, h, kappa, eta, b0):
                                return False, counted
                            counted += 1
    if counted != 8010:
        return False, counted
    rng = random.Random(OUTSIDE_SEED)
    outside = 0
    while outside < OUTSIDE_COUNT:
        m = rng.randint(2, 12)
        k = rng.randint(1, 10)
        h = rng.randint(1, 10)
        kappa = rng.randint(-8, 8)
        eta = rng.randint(-8, 8)
        if (kappa, eta) == (0, 0) or k + kappa < 1 or h + eta < 0:
            continue
        if m <= 5 and k <= 4 and h <= 4 and abs(kappa) <= 3 and abs(eta) <= 3:
            continue
        b0 = rng.randint(1, m)
        word = one_defect_word(m, k, h, kappa, eta, b0)
        if (2 ** (k + h) - 3**k) * rho(word) != six_monomial(
            m, k, h, kappa, eta, b0
        ):
            return False, counted + outside
        outside += 1
    return True, counted + outside


def check_sign_fence():
    """The twin at (K,A)=(7,11): Delta<0, Delta | rho, and a 17-cycle."""
    word = one_defect_word(2, 3, 3, 1, -2, 1)
    K, A = len(word), sum(word)
    Delta = 2**A - 3**K
    carry = rho(word)
    if (K, A, Delta, carry) != (7, 11, -139, 2363):
        return False, None
    if Delta >= 0 or carry % Delta != 0:
        return False, None
    x = (-carry) // Delta
    y = x
    orbit = []
    for exponent in word:
        orbit.append(y)
        y, actual = odd_step(y, -1)
        if actual != exponent:
            return False, None
    if y != x or x != 17:
        return False, None
    return True, orbit


def check_tail_lemma():
    rng = random.Random(TAIL_SEED)
    tested = 0
    while tested < TAIL_COUNT:
        K = rng.randint(2, 34)
        cap = h_cap(K)
        m = rng.randint(2, max(2, min(K, 6)))
        k = rng.randint(1, max(1, (K - 1) // max(1, m - 1)))
        kp = K - (m - 1) * k
        if kp < 1:
            continue
        big = cap + 1 + rng.randint(0, 3)
        if rng.randrange(2):
            h, hp = big, rng.randint(1, cap)
        else:
            h, hp = rng.randint(1, cap), big
        if (kp, hp) == (k, h):
            continue
        H = max(h, hp)
        A = K + (m - 1) * h + hp
        Delta = 2**A - 3**K
        if Delta <= 0 or 2**H < 3**K:
            continue
        b0 = m if hp >= h else (1 if m == 2 else m - 1)
        carry = rho(one_defect_word(m, k, h, kp - k, hp - h, b0))
        if not 0 < carry < Delta:
            return False, tested
        if A < K + H + 1:
            return False, tested
        if carry > 2 ** (A - H - 2) * (3**K - 1):
            return False, tested
        tested += 1
    return True, tested


def enumerate_core(K_min, K_max):
    """The finite core: m>=2, k,k'>=1, K=(m-1)k+k', 1<=h,h'<=floor(log2 3^K),
    (k',h')!=(k,h), Delta>0.  The excess cap is the tail lemma's complement."""
    for K in range(K_min, K_max + 1):
        cap = h_cap(K)
        three = 3**K
        for m in range(2, K + 1):
            for k in range(1, K):
                if (m - 1) * k > K - 1:
                    break
                kp = K - (m - 1) * k
                for h in range(1, cap + 1):
                    for hp in range(1, cap + 1):
                        if (kp, hp) == (k, h):
                            continue
                        A = K + (m - 1) * h + hp
                        Delta = 2**A - three
                        if Delta > 0:
                            yield K, A, Delta, m, k, h, kp, hp


def check_cyclic_and_primitive():
    tuples = 0
    for K, A, Delta, m, k, h, kp, hp in enumerate_core(2, CYCLIC_K_MAX):
        truths = set()
        for b0 in range(1, m + 1):
            word = one_defect_word(m, k, h, kp - k, hp - h, b0)
            if len(word) != K or sum(word) != A:
                return False, False, tuples
            if not is_primitive(word):
                return True, False, tuples
            truths.add(rho(word) % Delta == 0)
        if len(truths) != 1:
            return False, True, tuples
        tuples += 1
    return True, True, tuples


def check_scan_and_regime():
    """Exhaustive exclusion at K <= SCAN_K_MAX, plus the two size-step
    sufficient conditions -- neither may certify falsely."""
    configurations = 0
    hits = 0
    residuals = 0
    exact_v = 0
    exact_v_unsound = 0
    mfree = 0
    mfree_unsound = 0
    for K, A, Delta, m, k, h, kp, hp in enumerate_core(2, SCAN_K_MAX):
        b0_size = m if hp >= h else (1 if m == 2 else m - 1)
        lengths = [kp if b == b0_size else k for b in range(1, m + 1)]
        excesses = [hp if b == b0_size else h for b in range(1, m + 1)]
        carry = rho(one_defect_word(m, k, h, kp - k, hp - h, b0_size))
        integral = carry % Delta == 0
        if integral:
            hits += 1
        in_band = 0 < carry < 2 * Delta

        # check 8: the exact sufficient condition for the size step
        V = head_bound(lengths, excesses, K)
        if 3**K + V <= 2 * Delta:
            exact_v += 1
            if not in_band:
                exact_v_unsound += 1

        # check 9: the m-free form, valid when the repeated conductor is >0
        conductor = 2 ** (k + h) - 3**k
        if conductor > 0:
            N = 2 ** (k + h)
            defect = 2 ** (kp + hp)
            if hp >= h:
                left = 3**K * defect * conductor + 2**A * 3**kp * N
                right = 2 * Delta * defect * conductor
            else:
                left = 3**K * N * defect * conductor + 2**A * (
                    3**k * defect * conductor + 3**kp * 3**k * N
                )
                right = 2 * Delta * N * defect * conductor
            if left <= right:
                mfree += 1
                if not in_band:
                    mfree_unsound += 1

        # check 7: the battery decides every configuration
        if in_band and carry != Delta:
            configurations += m
            continue
        for b0 in range(1, m + 1):
            word = one_defect_word(m, k, h, kp - k, hp - h, b0)
            this = rho(word)
            lengths_b = [kp if b == b0 else k for b in range(1, m + 1)]
            excesses_b = [hp if b == b0 else h for b in range(1, m + 1)]
            step = battery_step(this + Delta, Delta, lengths_b, excesses_b, A)
            if step == "residual":
                residuals += 1
            configurations += 1
    return {
        "configurations": configurations,
        "divisibility_hits": hits,
        "battery_residuals": residuals,
        "exact_v_certified": exact_v,
        "exact_v_unsound": exact_v_unsound,
        "m_free_certified": mfree,
        "m_free_unsound": mfree_unsound,
    }


def run_subprobes():
    """Run each sub-probe as a process; return {name: exit code}."""
    here = Path(__file__).parent
    for name in ("parameter_bounded_scan", "m_bound_negative_conductor"):
        (here / name / "output").mkdir(parents=True, exist_ok=True)
    commands = {
        "wronskian_transfer": [
            sys.executable, str(here / "wronskian_transfer" / "main.py"),
        ],
        "parameter_bounded_scan": [
            sys.executable, str(here / "parameter_bounded_scan" / "direct_scan.py"),
            "--baseline-m-max", "8", "--baseline-k-max", "6",
            "--baseline-h-max", "6", "--baseline-defect-max", "4",
            "--infinite-witness-h-max", "100",
            "--output", str(here / "parameter_bounded_scan" / "output" / "direct_scan.json"),
        ],
        "m_bound_negative_conductor": [
            sys.executable,
            str(here / "m_bound_negative_conductor" / "m_bound_negative_conductor.py"),
            "--K-min", "2", "--K-max", "30",
            "--output", str(here / "m_bound_negative_conductor" / "output" / "m_bound_k2_30.json"),
        ],
    }
    codes = {}
    for name, command in commands.items():
        print(f"SUBPROBE {name}")
        codes[name] = subprocess.run(command, check=False).returncode
    return codes


def main():
    results = {}

    results["block_identity"] = check_block_identity()
    display_ok, display_count = check_display()
    results["six_monomial_display"] = display_ok
    results["six_monomial_configurations"] = display_count
    fence_ok, orbit = check_sign_fence()
    results["sign_fence_twin"] = fence_ok
    results["twin_orbit"] = orbit
    tail_ok, tail_count = check_tail_lemma()
    results["infinite_tail_lemma"] = tail_ok
    results["infinite_tail_samples"] = tail_count
    cyclic_ok, primitive_ok, cyclic_tuples = check_cyclic_and_primitive()
    results["cyclic_invariance"] = cyclic_ok
    results["primitivity"] = primitive_ok
    results["cyclic_tuples"] = cyclic_tuples
    scan = check_scan_and_regime()
    results.update(scan)
    results["exhaustive_exclusion"] = (
        scan["divisibility_hits"] == 0 and scan["battery_residuals"] == 0
    )
    results["size_step_exact_condition_sound"] = scan["exact_v_unsound"] == 0
    results["size_step_m_free_condition_sound"] = scan["m_free_unsound"] == 0
    results["bounds"] = {
        "cyclic_and_primitivity_K_max": CYCLIC_K_MAX,
        "exhaustive_scan_K_max": SCAN_K_MAX,
        "random_word_count": WORD_COUNT,
        "random_word_seed": WORD_SEED,
        "outside_box_count": OUTSIDE_COUNT,
        "outside_box_seed": OUTSIDE_SEED,
        "tail_samples": TAIL_COUNT,
        "tail_seed": TAIL_SEED,
        "excess_cap": "1 <= h,h' <= floor(log2 3^K) (tail lemma complement)",
        "cell_sign": "Delta = 2^A - 3^K > 0",
    }

    booleans = [
        "block_identity",
        "six_monomial_display",
        "sign_fence_twin",
        "infinite_tail_lemma",
        "cyclic_invariance",
        "primitivity",
        "exhaustive_exclusion",
        "size_step_exact_condition_sound",
        "size_step_m_free_condition_sound",
    ]
    subprobe_codes = run_subprobes()
    results["subprobe_exit_codes"] = subprobe_codes
    results["subprobes_pass"] = all(code == 0 for code in subprobe_codes.values())
    booleans.append("subprobes_pass")
    results["all_pass"] = all(results[name] for name in booleans)

    for name in booleans:
        print(f"{'PASS' if results[name] else 'FAIL'} {name}")
    print(
        "COUNTS "
        f"display={results['six_monomial_configurations']} "
        f"tail_samples={results['infinite_tail_samples']} "
        f"cyclic_tuples={results['cyclic_tuples']} "
        f"scan_configurations={scan['configurations']} "
        f"hits={scan['divisibility_hits']} "
        f"residuals={scan['battery_residuals']} "
        f"exact_V_certified={scan['exact_v_certified']} "
        f"m_free_certified={scan['m_free_certified']}"
    )

    output = Path(__file__).parent / "output" / "results.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(results, indent=2, sort_keys=True) + "\n")
    return 0 if results["all_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
