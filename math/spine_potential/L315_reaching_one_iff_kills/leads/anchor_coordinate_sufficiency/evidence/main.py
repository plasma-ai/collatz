#!/usr/bin/env python3
"""Exact finite evidence for the anchor-coordinate sufficiency lead.

All mathematical decisions use Python integers or Fraction.  The positional
OUTPUT_DIR defaults beside this script.  This driver checks finite mechanisms
for the sufficiency certificate (Sections 3-4) and the equivalence upgrade
(Section 10); it does not prove KA, KC, the forced package, B1, or any
infinite-orbit or infinite-word assertion.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
CHECKS = ("anchor", "horn", "b1", "cycle", "sign",
          "split", "cylinder", "gamma", "realizer", "cyclepair")
MUTATIONS = (
    "deposit_wrong_power", "rep_shift", "cylinder_wrong_sign",
    "horn_wrong_scale", "horn_accepts_h2",
    "master_drop_carry", "factor_drop_bank", "rep_shift_actual",
    "cycle_drop_terminal", "rotation_wrong_sign", "trivial_one_phase",
    "twin_plus_map", "sign_truncated_decider",
    "split_rep_shift", "split_floor_raised",
    "cylinder_modulus_raised", "cylinder_parity_flipped",
    "gamma_drop_increment", "gamma_ledger_off_by_one",
    "realizer_endpoint_shift", "realizer_drop_nesting",
    "cyclepair_trivial_negated", "cyclepair_parity_flipped",
)


class CheckFailure(AssertionError):
    pass


def require(ok: bool, message: str) -> None:
    if not ok:
        raise CheckFailure(message)


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def step(x: int) -> int:
    """The shortcut map T on all of Z (sign-agnostic formula)."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def rep3(c: int, n_steps: int, three_d: int, mutation: str | None = None) -> int:
    exponent = n_steps + (1 if mutation == "rep_shift" else 0)
    r = c * pow(pow(2, exponent, three_d), -1, three_d) % three_d
    return r or three_d


def cylinder_min(three_d: int, c: int, n_steps: int, mutation: str | None = None) -> int:
    modulus = 1 << n_steps
    sign = 1 if mutation == "cylinder_wrong_sign" else -1
    r = sign * c * pow(three_d, -1, modulus) % modulus
    return r or modulus


def block_rows(word, mutation: str | None = None):
    c = D = N = 0
    rows = []
    for d, g in word:
        exponent = d + (1 if mutation == "deposit_wrong_power" else 0)
        c = 3 ** d * c + (1 << N) * (3 ** d - 2 ** exponent)
        D += d
        N += d + g
        rows.append((3 ** D, 1 << N, c, D, N))
    return rows


def letterwise_carries(word):
    c = elapsed = 0
    rows = []
    for d, g in word:
        for _ in range(d):
            c = 3 * c + (1 << elapsed)
            elapsed += 1
        elapsed += g
        rows.append(c)
    return rows


def split(c: int, D: int, N: int, mutation: str | None = None):
    """Phi_j = nu_j + Gamma_j with nu_j integral: the exact anchor split."""
    q = 3 ** D
    exponent = N + (1 if mutation == "split_rep_shift" else 0)
    m = c * pow(pow(2, exponent, q), -1, q) % q or q
    nu, remainder = divmod((1 << N) * m - c, q)
    return m, nu, remainder, Fraction((1 << N) * m, q), Fraction(c, q)


def word_parities(word):
    """The letter-level parity word of a block word: d ones then g zeros."""
    out = []
    for d, g in word:
        out.extend([1] * d + [0] * g)
    return out


def eq_alphabet(hi: int):
    return tuple(product(range(1, hi + 1), repeat=2))


def check_anchor(cap: int, mutation: str | None) -> dict[str, object]:
    prefixes = words = 0
    alphabet = tuple(product(range(1, 4), repeat=2))
    for length in range(1, cap + 1):
        for word in product(alphabet, repeat=length):
            words += 1
            rows = block_rows(word, mutation)
            require([row[2] for row in rows] == letterwise_carries(word),
                    f"deposit/letter carry mismatch at {word}")
            prior_n = 0
            prior_phi = None
            for q, M, c, D, N in rows:
                prefixes += 1
                r = rep3(c, N, q, mutation)
                n_min = cylinder_min(q, c, N, mutation)
                require(r * M == q * n_min + c,
                        f"A1 instance failed at {word}, D={D}")
                phi = Fraction(r * M, q)
                require(phi == n_min + Fraction(c, q), "Phi normalization failed")
                require(n_min >= prior_n, "cylinder-minimum ladder decreased")
                require(prior_phi is None or phi > prior_phi, "Phi not strictly increasing")
                prior_n, prior_phi = n_min, phi
    return {"max_blocks": cap, "words": words, "prefixes": prefixes,
            "arithmetic": "exact integers and Fraction"}


def check_horn(mutation: str | None) -> dict[str, object]:
    # Missing-horn word: (d_j,g_j)=(j,1), j=1,2,... .
    D = N = 0
    inverse_scales = []
    for j in range(1, 81):
        D += j
        N += j + 1
        if mutation == "horn_wrong_scale" and j == 7:
            N += 1
        expected_D = j * (j + 1) // 2
        expected_N = expected_D + j
        require((D, N) == (expected_D, expected_N), f"scale formula failed at j={j}")
        inverse_scales.append(Fraction(2 ** N, 3 ** D))
    for j in range(1, len(inverse_scales)):
        ratio = inverse_scales[j] / inverse_scales[j - 1]
        require(ratio == Fraction(2 ** (j + 2), 3 ** (j + 1)),
                f"inverse-scale ratio failed at j={j}")
        require(ratio <= Fraction(8, 9), f"tail not geometrically dominated at j={j}")
    require(inverse_scales[-1] < inverse_scales[0], "NT calibration failed")
    h2_failures = 0
    for V in range(41):
        tail = range(76, 81)
        if mutation == "horn_accepts_h2":
            bad = [False for _ in tail]
        else:
            bad = [3 * (j + 1) > 2 + 5 * V for j in tail]
        require(all(bad), f"H2_V unexpectedly covers the tail at V={V}")
        h2_failures += len(bad)
    return {"word": "(d_j,g_j)=(j,1)", "prefix_cap": 80,
            "geometric_tail_ratio_cap": "8/9", "V_checked": "0..40",
            "tail_H2_failures": h2_failures,
            "universal_proof": "3(j+1)>2+5V eventually for each fixed V"}


def anchor_blocks(seed: int):
    x = seed
    elapsed = carry = D = 0
    bank = Fraction(1)
    while x != 1:
        require(x & 1 == 1, f"anchor seed became even: {x}")
        d = v2(x + 1)
        for _ in range(d):
            carry = 3 * carry + (1 << elapsed)
            elapsed += 1
            x = (3 * x + 1) // 2
        g = v2(x)
        for _ in range(g):
            bank *= Fraction(x + 2, x + 1)
            elapsed += 1
            x //= 2
        D += d
        yield d, g, D, elapsed, carry, bank, x


def odd_scale_table(seed: int) -> dict[int, tuple[int, int]]:
    """Independent Syracuse clock: p odd transitions, total denominator e_p."""
    x = seed
    p = exponent = 0
    table = {}
    while x != 1:
        require(x & 1 == 1, f"Syracuse point became even: {x}")
        y = 3 * x + 1
        valuation = v2(y)
        x = y >> valuation
        p += 1
        exponent += valuation
        table[p] = (3 ** p, 1 << exponent)
    return table


def check_b1(mutation: str | None) -> dict[str, object]:
    total = threshold = scale_subsequence = 0
    for seed in (27, 703, 871, 626331):
        odd_scales = odd_scale_table(seed)
        prior_N = prior_bank = 0
        for d, g, D, N, c, bank, x in anchor_blocks(seed):
            total += 1
            q, M = 3 ** D, 1 << N
            require(odd_scales[D] == (q, M),
                    f"anchor/Syracuse scale mismatch at seed={seed}, D={D}")
            scale_subsequence += 1
            master_rhs = q * seed + (0 if mutation == "master_drop_carry" else c)
            require(M * x == master_rhs, f"MASTER failed at seed={seed}, D={D}")
            used_bank = Fraction(1) if mutation == "factor_drop_bank" else bank
            require((x + 1) * M * used_bank.denominator
                    == (seed + 1) * q * used_bank.numerator,
                    f"anchor factorization failed at seed={seed}, D={D}")
            require(N > prior_N and bank >= prior_bank, "clock/bank monotonicity failed")
            prior_N, prior_bank = N, bank
            if (seed + 1) * bank < M:
                threshold += 1
                r = rep3(c, N, q)
                if mutation == "rep_shift_actual":
                    r += 1
                require(0 < x < q and r == x, f"B1 representative failed at seed={seed}")
                phi = Fraction(r * M, q)
                require(phi == (seed + 1) * bank - Fraction(M, q),
                        f"B1 display failed at seed={seed}")
    require((total, threshold) == (147, 140), f"B1 counts changed: {(total, threshold)}")
    return {"seeds": [27, 703, 871, 626331], "blocks": total,
            "past_threshold_blocks": threshold,
            "anchor_Syracuse_scale_checks": scale_subsequence}


def bits(mask: int, p: int) -> tuple[int, ...]:
    return tuple((mask >> i) & 1 for i in range(p))


def rotate(mask: int, p: int) -> int:
    return (mask >> 1) | ((mask & 1) << (p - 1))


def carry_direct(mask: int, p: int, mutation: str | None) -> tuple[int, int]:
    word = bits(mask, p)
    k = sum(word)
    c = 0
    terminal = max((i for i, b in enumerate(word) if b), default=-1)
    after = k
    for i, b in enumerate(word):
        if b:
            after -= 1
            if mutation == "cycle_drop_terminal" and i == terminal:
                continue
            c += 3 ** after * 2 ** i
    return k, c


def carry_recurrence(mask: int, p: int) -> tuple[int, int]:
    c = k = 0
    for i in range(p):
        b = (mask >> i) & 1
        c = 3 ** b * c + b * 2 ** i
        k += b
    return k, c


def trivial(mask: int, p: int, mutation: str | None) -> bool:
    if p % 2:
        return False
    phase0 = all(((mask >> i) & 1) == (i & 1) for i in range(p))
    phase1 = all(((mask >> i) & 1) == 1 - (i & 1) for i in range(p))
    return phase1 if mutation == "trivial_one_phase" else phase0 or phase1


def check_cycle(pcap: int, mutation: str | None) -> dict[str, object]:
    eligible = rotations = zeros = 0
    for p in range(1, pcap + 1):
        carries = {}
        ones = {}
        for mask in range(1, 1 << p):
            direct = carry_direct(mask, p, mutation)
            recurrent = carry_recurrence(mask, p)
            require(direct == recurrent, f"carry engines disagree at p={p}, mask={mask}")
            k, c = direct
            delta = 2 ** p - 3 ** k
            if delta <= 0:
                continue
            eligible += 1
            carries[mask], ones[mask] = c, k
            is_zero = c % delta == 0
            require(is_zero == trivial(mask, p, mutation),
                    f"finite KC classification failed at p={p}, mask={mask}")
            zeros += is_zero
        for mask, c in carries.items():
            shifted = rotate(mask, p)
            b = mask & 1
            delta = 2 ** p - 3 ** ones[mask]
            conductor_term = -delta if mutation == "rotation_wrong_sign" else delta
            require(2 * carries[shifted] == 3 ** b * c + b * conductor_term,
                    f"rotation identity failed at p={p}, mask={mask}")
            rotations += 1
    return {"period_cap": pcap, "subcritical_words": eligible,
            "rotation_identities": rotations, "trivial_zero_words": zeros}


def shortcut(n: int, sign: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n + sign) // 2


def check_sign(mutation: str | None) -> dict[str, object]:
    corner_cells = [(3, 2), (5, 3), (12, 8), (53, 34), (1054, 665)]
    comparisons = []
    for p, k in corner_cells:
        exact = 3 ** k > 2 ** p
        truncated = 15849 * k > 10000 * p
        got = truncated if mutation == "sign_truncated_decider" else exact
        require(got == exact, f"integer criticality decision corrupted at {(p,k)}")
        comparisons.append((p, k, exact))
    require((3 ** 665 > 2 ** 1054) and not (15849 * 665 > 10000 * 1054),
            "truncated-constant control no longer disagrees")
    twin_cycles = ((1,), (5, 7, 10), (17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34))
    steps = 0
    sign = 1 if mutation == "twin_plus_map" else -1
    for cycle in twin_cycles:
        x = cycle[0]
        observed = []
        for _ in cycle:
            observed.append(x)
            x = shortcut(x, sign)
            steps += 1
        require(tuple(observed) == cycle and x == cycle[0], f"twin control failed at {cycle[0]}")
    # Explicit deposit/bank break-site for the 5-cycle anchor phase.
    for j in range(1, 9):
        c_minus = -5 * sum(9 ** (j - 1 - i) * 8 ** i for i in range(j))
        require(8 ** j * 5 == 9 ** j * 5 + c_minus, "twin deposit identity failed")
        require(Fraction(8, 9) ** j < 1, "twin bank control failed")
    # Negative seeds keep nonpositive orbits: the floor nu >= 1 has teeth.
    for seed in range(-40, 1):
        x = seed
        for _ in range(60):
            require(x <= 0, f"a nonpositive seed escaped upward from {seed}")
            x = step(x)
    return {"integer_power_cells": comparisons, "twin_steps": steps,
            "twin_5_cycle": [5, 7, 10, 5], "bank_factor": "8/9",
            "nonpositive_orbit_seeds": "-40..0 over 60 steps"}


# --------------------------------------------------- equivalence checks (S10)
def check_split(cap: int, hi: int, mutation: str | None) -> dict[str, object]:
    """Phi = nu + Gamma exactly, nu a POSITIVE integer, Phi >= 1 + Gamma."""
    prefixes = 0
    nu_floor = None
    phi_floor = None
    for length in range(1, cap + 1):
        for word in product(eq_alphabet(hi), repeat=length):
            for q, M, c, D, N in block_rows(word):
                prefixes += 1
                m, nu, remainder, phi, gamma = split(c, D, N, mutation)
                require(remainder == 0, f"nu not integral at {word}, D={D}")
                require(phi == nu + gamma, f"split identity failed at {word}")
                floor = 2 if mutation == "split_floor_raised" else 1
                require(nu >= floor, f"nu below its floor at {word}, nu={nu}")
                require(phi >= 1 + gamma, f"Phi floor failed at {word}")
                nu_floor = nu if nu_floor is None else min(nu_floor, nu)
                phi_floor = phi if phi_floor is None else min(phi_floor, phi)
    return {"prefixes": prefixes, "min_nu": nu_floor, "min_Phi": str(phi_floor),
            "alphabet": f"(d,g) in [1,{hi}]^2", "max_blocks": cap}


def check_cylinder(cap: int, hi: int, mutation: str | None) -> dict[str, object]:
    """nu_j lies in the j-prefix cylinder: its T-orbit runs the word to m_j.

    This is the step that upgrades the abstract split into a realizer, and the
    step that forces nu_j >= 1 (a nonpositive seed keeps a nonpositive orbit).
    """
    prefixes = negatives = 0
    for length in range(1, cap + 1):
        for word in product(eq_alphabet(hi), repeat=length):
            parities = word_parities(word)
            for q, M, c, D, N in block_rows(word):
                prefixes += 1
                m, nu, _, _, _ = split(c, D, N)
                modulus = 1 << (N + 1 if mutation == "cylinder_modulus_raised" else N)
                require((3 ** D * nu + c) % modulus == 0,
                        f"cylinder membership failed at {word}, D={D}")
                x = nu
                for t in range(N):
                    want = parities[t]
                    if mutation == "cylinder_parity_flipped":
                        want = 1 - want
                    require(x % 2 == want, f"parity mismatch at {word}, step {t}")
                    x = step(x)
                require(x == m, f"cylinder endpoint != rep at {word}, D={D}")
                require(m >= 1 and nu >= 1, f"nonpositive seed at {word}")
                negatives += 1 if nu < 1 else 0
    return {"prefixes": prefixes, "nonpositive_seeds": negatives,
            "endpoint_rule": "orbit of nu_j ends at rep_{3^D}(c 2^-N)"}


def check_gamma(cap: int, hi: int, mutation: str | None) -> dict[str, object]:
    """Gamma strictly increases with increment exactly 2^{-rho}(1-(2/3)^d),
    and the increment is strictly under the inverse scale R^{-1}."""
    words = 0
    for length in range(2, cap + 1):
        for word in product(eq_alphabet(hi), repeat=length):
            words += 1
            rows = block_rows(word)
            gamma_prev = None
            for index, (q, M, c, D, N) in enumerate(rows):
                gamma = Fraction(c, 3 ** D)
                if gamma_prev is not None:
                    _, _, c0, D0, N0 = rows[index - 1]
                    d = D - D0
                    inverse_scale = Fraction(1 << N0, 3 ** D0)
                    expected = inverse_scale * (1 - Fraction(2, 3) ** d)
                    if mutation == "gamma_drop_increment":
                        expected = inverse_scale
                    require(gamma - gamma_prev == expected,
                            f"Gamma increment wrong at {word}, block {index}")
                    bound = inverse_scale
                    if mutation == "gamma_ledger_off_by_one":
                        bound = expected / 2
                    require(gamma - gamma_prev < bound,
                            f"increment not under the ledger term at {word}")
                require(gamma >= Fraction(1, 3), f"Gamma floor failed at {word}")
                gamma_prev = gamma
    return {"words": words, "increment": "2^{-rho_j}(1-(2/3)^{d_{j+1}})",
            "floor": "1/3", "bound": "increment < R_j^{-1}"}


def check_realizer(mutation: str | None) -> dict[str, object]:
    """On realized prefixes the ladder nu_j is nondecreasing and bounded by the
    seed; the cylinders nest.  This is Lemma G's pigeonhole in finite form."""
    rows = 0
    stabilized = 0
    for seed in (27, 703, 871, 626331):
        x, elapsed, c, D = seed, 0, 0, 0
        prior_nu = 0
        prior_modulus = 1
        for _ in range(400):
            if x == 1:
                break
            d = v2(x + 1)
            for _ in range(d):
                c = 3 * c + (1 << elapsed)
                elapsed += 1
                x = (3 * x + 1) // 2
            g = v2(x)
            elapsed += g
            x >>= g
            D += d
            rows += 1
            m, nu, remainder, phi, gamma = split(c, D, elapsed)
            require(remainder == 0, "nu not integral on a realized prefix")
            endpoint = nu + 1 if mutation == "realizer_endpoint_shift" else nu
            require(1 <= nu <= seed, f"nu outside [1, seed] at seed={seed}")
            require((3 ** D * endpoint + c) % (1 << elapsed) == 0,
                    f"realized cylinder membership failed at seed={seed}")
            require(nu >= prior_nu, f"nu ladder decreased at seed={seed}")
            nesting = (1 << elapsed) % prior_modulus == 0
            if mutation == "realizer_drop_nesting":
                nesting = (1 << elapsed) % (prior_modulus * 3) == 0
            require(nesting, f"cylinder moduli stopped nesting at seed={seed}")
            require(phi == nu + gamma, "split identity failed on a realized prefix")
            stabilized += 1 if nu == prior_nu else 0
            prior_nu, prior_modulus = nu, 1 << elapsed
    return {"realized_prefixes": rows, "repeat_nu_steps": stabilized,
            "seeds": [27, 703, 871, 626331]}


def cycle_carry(mask: int, p: int) -> tuple[int, int]:
    ones = [i for i in range(p) if (mask >> i) & 1]
    return len(ones), sum(3 ** sum(1 for t in ones if t > i) * 2 ** i for i in ones)


def is_trivial(mask: int, p: int) -> bool:
    if p % 2:
        return False
    return (all(((mask >> i) & 1) == (i & 1) for i in range(p))
            or all(((mask >> i) & 1) == 1 - (i & 1) for i in range(p)))


def check_cyclepair(pcap: int, mutation: str | None) -> dict[str, object]:
    """KC <-> L526 in finite form: on every subcritical word, Delta | c_w holds
    exactly when x_w = c_w/Delta is a genuine positive T-cycle point, and every
    such point is 1 or 2."""
    eligible = realized = 0
    realizers = set()
    for p in range(1, pcap + 1):
        for mask in range(1, 1 << p):
            k, c = cycle_carry(mask, p)
            delta = 2 ** p - 3 ** k          # integer power comparison, no logs
            if delta <= 0:
                continue
            eligible += 1
            divides = c % delta == 0
            if not divides:
                continue
            realized += 1
            n = c // delta
            require(n >= 1, f"nonpositive cycle realizer at p={p}, mask={mask}")
            x = n
            for t in range(p):
                want = (mask >> t) & 1
                if mutation == "cyclepair_parity_flipped":
                    want = 1 - want
                require(x % 2 == want,
                        f"realizer parity != word at p={p}, mask={mask}")
                x = step(x)
            require(x == n, f"realizer is not p-periodic at p={p}, mask={mask}")
            triv = is_trivial(mask, p)
            if mutation == "cyclepair_trivial_negated":
                triv = not triv
            require(triv, f"a NONTRIVIAL word divided at p={p}, mask={mask}")
            realizers.add(n)
    require(realizers == {1, 2}, f"cycle realizer set changed: {sorted(realizers)}")
    return {"period_cap": pcap, "subcritical_words": eligible,
            "dividing_words": realized, "realizers": sorted(realizers)}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_dir", nargs="?", type=Path, default=HERE / "output")
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--only", choices=CHECKS)
    parser.add_argument("--mutation", choices=MUTATIONS)
    parser.add_argument("--skip-mutations", action="store_true", help=argparse.SUPPRESS)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    selected = (args.only,) if args.only else CHECKS
    eq_cap, eq_hi = (2, 3) if args.quick else (3, 3)
    runners = {
        "anchor": lambda: check_anchor(3 if args.quick else 4, args.mutation),
        "horn": lambda: check_horn(args.mutation),
        "b1": lambda: check_b1(args.mutation),
        "cycle": lambda: check_cycle(10 if args.quick else 12, args.mutation),
        "sign": lambda: check_sign(args.mutation),
        "split": lambda: check_split(eq_cap + 1, eq_hi, args.mutation),
        "cylinder": lambda: check_cylinder(eq_cap, eq_hi, args.mutation),
        "gamma": lambda: check_gamma(eq_cap + 1, eq_hi, args.mutation),
        "realizer": lambda: check_realizer(args.mutation),
        "cyclepair": lambda: check_cyclepair(10 if args.quick else 12, args.mutation),
    }
    results = {"scope": "finite exact consistency evidence", "checks": {}}
    try:
        for name in selected:
            results["checks"][name] = runners[name]()
            print(f"PASS {name}")
    except CheckFailure as exc:
        print(f"FAIL {selected}: {exc}")
        return 1
    (args.output_dir / "results.json").write_text(json.dumps(results, indent=2, sort_keys=True) + "\n")
    (args.output_dir / "report.md").write_text(
        "# Anchor-coordinate finite evidence\n\n" +
        "\n".join(f"- **{name}:** `{json.dumps(value, sort_keys=True)}`"
                  for name, value in results["checks"].items()) + "\n")
    if args.mutation is None and not args.only and not args.skip_mutations:
        cmd = [sys.executable, str(HERE / "mutation_audit.py"),
               str(args.output_dir / "mutation_audit.json")]
        if args.quick:
            cmd.append("--quick")
        proc = subprocess.run(cmd, text=True, capture_output=True, check=False)
        print(proc.stdout, end="")
        if proc.returncode:
            print(proc.stderr, end="", file=sys.stderr)
            print("FAIL mutation_audit")
            return proc.returncode
        print("PASS mutation_audit")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
