#!/usr/bin/env python3
"""Independent verifier for the certificate-admission-price docket lot.

The frozen author engine enumerates signed-state multisets and decides site
realizability by trying the six state orderings with an earliest-first greedy
placement.  This verifier deliberately does not import that engine.  It uses
an exhaustive bit-mask matching search for state realizability, and at (7,5)
also uses a separate site-first residue automaton.  The cyclic-gap identity is
checked by direct translation scans on a grid different from the author's.

Normal execution confirms the mathematical core and, when the two author JSON
receipts are supplied, confirms the exact counterexample to the advertised
four-control claim: the clean and ``--control twin`` mathematical payloads are
identical.  A verifier ``--control`` mutates one named leg.  Detection means
that leg alone fails, so control-detected exits zero.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path


PIN = "fcd08fb40b8834aa267eda51b37269f495dc6fba"
CF = (1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1)
P5 = 44_835_377_399
P6 = 657_030_219_467
D5_FACTORS = (19, 29, 17_021, P5)
D6_FACTORS = (11, 467, 11_979_433, P6)

CONTROLS = (
    "gap_off_by_one",
    "state_interval_include_r0",
    "drop_75_support_endpoint",
    "mutate_95_hit_count",
    "wrong_d6_factor",
)


def convergents(cf: tuple[int, ...] = CF) -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    pm2, pm1, qm2, qm1 = 0, 1, 1, 0
    for partial in cf:
        p = partial * pm1 + pm2
        q = partial * qm1 + qm2
        out.append((p, q))
        pm2, pm1 = pm1, p
        qm2, qm1 = qm1, q
    return out


def standard_words(cf: tuple[int, ...] = CF) -> list[tuple[int, ...]]:
    words = [(1,), (2,)]
    for level in range(2, len(cf)):
        words.append(words[-1] * cf[level] + words[-2])
    return words


def is_prime_64(number: int) -> bool:
    """Deterministic Miller--Rabin on the unsigned 64-bit range."""
    if number < 2:
        return False
    for prime in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if number % prime == 0:
            return number == prime
    odd, twos = number - 1, 0
    while odd % 2 == 0:
        odd //= 2
        twos += 1
    for base in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if base % number == 0:
            continue
        value = pow(base, odd, number)
        if value in (1, number - 1):
            continue
        for _ in range(twos - 1):
            value = value * value % number
            if value == number - 1:
                break
        else:
            return False
    return True


def trial_factor(number: int) -> list[int]:
    factors: list[int] = []
    while number % 2 == 0:
        factors.append(2)
        number //= 2
    divisor = 3
    while divisor * divisor <= number:
        while number % divisor == 0:
            factors.append(divisor)
            number //= divisor
        divisor += 2
    if number > 1:
        factors.append(number)
    return factors


def build_cell(level: int, conductor_level: int) -> dict:
    """Build state/site data directly from the standard word definitions."""
    conv = convergents()
    words = standard_words()
    p, q = conv[level]
    pr, qr = conv[conductor_level]
    word = words[level]
    heights = [0]
    for letter in word:
        heights.append(heights[-1] + letter)
    conductor = abs(2**pr - 3**qr)
    delta = 2**p - 3**q
    assert math.gcd(delta, conductor) == 1
    inverse_two = pow(2, -1, conductor)

    base = 0
    height = 0
    for letter in word:
        base = (3 * base + pow(2, height, conductor)) % conductor
        height += letter

    state_sites: dict[tuple[int, int], list[int]] = defaultdict(list)
    contribution: dict[tuple[int, int], int] = {}
    site_options: list[list[int]] = [[] for _ in range(q)]
    orbit_consistency = True

    def add(state: tuple[int, int], site: int, value: int) -> None:
        nonlocal orbit_consistency
        value %= conductor
        if state in contribution and contribution[state] != value:
            orbit_consistency = False
        contribution[state] = value
        state_sites[state].append(site)
        site_options[site].append(value)

    for site in range(1, q):
        z = qr * heights[site] - pr * site
        term = (
            pow(3, q - 1 - site, conductor)
            * pow(2, heights[site], conductor)
            % conductor
        )
        if word[site - 1] >= 2:
            add((z, -1), site, -term * inverse_two)
        if word[site] >= 2:
            add((z, 1), site, term)

    state_bits = {
        state: sum(1 << site for site in sites)
        for state, sites in state_sites.items()
    }
    return {
        "level": level,
        "conductor_level": conductor_level,
        "p": p,
        "q": q,
        "p_next": conv[level + 1][0],
        "q_next": conv[level + 1][1],
        "pr": pr,
        "qr": qr,
        "word": word,
        "heights": heights,
        "conductor": conductor,
        "delta": delta,
        "base": base,
        "state_sites": dict(state_sites),
        "state_bits": state_bits,
        "contribution": contribution,
        "site_options": site_options,
        "orbit_consistency": orbit_consistency,
        "window": q * conv[level + 1][1],
    }


def placement_witness(
    multiset: tuple[tuple[int, int], ...], cell: dict
) -> tuple[int, ...] | None:
    """Exhaustive bit-mask matching, not ordered earliest-first greedy."""
    sites = cell["state_sites"]
    bits = cell["state_bits"]
    occurrences = sorted(multiset, key=lambda state: (len(sites[state]), state))

    def search(index: int, forbidden: int, picked: tuple[int, ...]) -> tuple[int, ...] | None:
        if index == len(occurrences):
            return tuple(sorted(picked))
        available = bits[occurrences[index]] & ~forbidden
        while available:
            bit = available & -available
            available -= bit
            site = bit.bit_length() - 1
            neighborhood = (1 << (site - 1)) | (1 << site) | (1 << (site + 1))
            answer = search(index + 1, forbidden | neighborhood, picked + (site,))
            if answer is not None:
                return answer
        return None

    return search(0, 0, ())


def pin_parameters(cell: dict, modulus: int) -> tuple[int, int, dict]:
    return (
        cell["base"] % modulus,
        pow(cell["delta"], -1, modulus),
        {state: value % modulus for state, value in cell["contribution"].items()},
    )


def cyclic_gaps(support: list[int], modulus: int) -> list[int]:
    assert support and support == sorted(set(support))
    return [
        (support[(index + 1) % len(support)] - support[index]) % modulus
        or modulus
        for index in range(len(support))
    ]


def gap_count(support: list[int], modulus: int, window: int) -> int:
    return sum(max(0, gap - window) for gap in cyclic_gaps(support, modulus))


def direct_count(support: tuple[int, ...], modulus: int, window: int) -> int:
    support_set = set(support)
    return sum(
        all((start + offset) % modulus not in support_set for offset in range(1, window + 1))
        for start in range(modulus)
    )


def gap_identity_leg(control: str | None) -> dict:
    checked = mismatches = iff_mismatches = 0
    boundary_rows = []
    for modulus in range(2, 11):
        for size in range(1, modulus + 1):
            for support in itertools.combinations(range(modulus), size):
                gaps = cyclic_gaps(list(support), modulus)
                for window in range(1, modulus + 3):
                    if control == "gap_off_by_one":
                        formula = sum(max(0, gap - window + 1) for gap in gaps)
                    else:
                        formula = sum(max(0, gap - window) for gap in gaps)
                    direct = direct_count(support, modulus, window)
                    mismatches += formula != direct
                    iff_mismatches += (direct > 0) != (max(gaps) > window)
                    checked += 1
    for modulus, support, window in (
        (12, (0, 4, 8), 3),
        (12, (0, 4, 8), 4),
        (12, (0, 4, 8), 5),
        (7, (3,), 7),
        (7, tuple(range(7)), 1),
    ):
        gaps = cyclic_gaps(list(support), modulus)
        boundary_rows.append(
            {
                "modulus": modulus,
                "support": list(support),
                "window": window,
                "max_gap": max(gaps),
                "direct": direct_count(support, modulus, window),
                "formula": sum(max(0, gap - window) for gap in gaps),
            }
        )
    passed = mismatches == 0 and iff_mismatches == 0 and all(
        row["direct"] == row["formula"] for row in boundary_rows
    )
    return {
        "name": "gap identity and admission iff",
        "pass": passed,
        "detail": {
            "route": "per-translation disjointness scan over moduli 2..10 and W through ell+2",
            "nonempty_support_cases": checked,
            "formula_mismatches": mismatches,
            "iff_mismatches": iff_mismatches,
            "boundary_rows": boundary_rows,
            "empty_support": {
                "direct_avoiding_translates": 7,
                "gap_formula": "undefined: there is no next support point",
                "scope": "the cyclic-gap datum therefore presupposes nonempty S",
            },
            "derivation": (
                "between consecutive support points a,b at lifted distance d, "
                "the starts are a through b-W-1, exactly max(0,d-W); "
                "the previous support point assigns each avoiding start uniquely"
            ),
        },
    }


def state_interval_row(cf: tuple[int, ...], r: int) -> dict:
    conv = convergents(cf)
    words = standard_words(cf)
    pr, qr = conv[r]
    target = words[r + 2]
    heights = [0]
    for letter in target:
        heights.append(heights[-1] + letter)
    states = {qr * heights[site] - pr * site for site in range(1, len(target))}

    base_word = words[r]
    base_heights = [0]
    for letter in base_word:
        base_heights.append(base_heights[-1] + letter)
    prefix_states = [
        qr * base_heights[site] - pr * site for site in range(len(base_word))
    ]
    epsilon = qr * conv[r + 1][0] - pr * conv[r + 1][1]
    expected = qr + cf[r + 2]
    consecutive = max(states) - min(states) + 1 == len(states)
    return {
        "r": r,
        "actual": len(states),
        "expected": expected,
        "consecutive": consecutive,
        "prefix_distinct": len(set(prefix_states)) == qr,
        "prefix_consecutive": max(prefix_states) - min(prefix_states) + 1 == qr,
        "epsilon": epsilon,
        "zero_repeats_at_qr": qr < len(target) and heights[qr] * qr - pr * qr == 0,
        "pass": (
            len(states) == expected
            and consecutive
            and len(set(prefix_states)) == qr
            and max(prefix_states) - min(prefix_states) + 1 == qr
            and abs(epsilon) == 1
            and qr < len(target)
            and heights[qr] * qr - pr * qr == 0
        ),
    }


def state_interval_leg(control: str | None) -> dict:
    standard = [state_interval_row(CF, r) for r in range(1, len(CF) - 2)]
    adversarial = []
    # This is deliberately a different family from the author's {1,2,3,4}^5:
    # it crosses the sparse directive alphabet {1,2,5}^5.
    for tail in itertools.product((1, 2, 5), repeat=5):
        cf = (1, 1) + tail
        for r in range(1, 5):
            adversarial.append(state_interval_row(cf, r))

    words = standard_words(CF)
    conv = convergents(CF)
    p0, q0 = conv[0]
    heights = [0]
    for letter in words[2]:
        heights.append(heights[-1] + letter)
    r0_actual = len({q0 * heights[s] - p0 * s for s in range(1, len(words[2]))})
    r0_prediction = q0 + CF[2]
    failures = sum(not row["pass"] for row in standard + adversarial)
    if control == "state_interval_include_r0":
        failures += r0_actual != r0_prediction
    return {
        "name": "r>=1 state-interval law",
        "pass": failures == 0,
        "detail": {
            "standard_rows": len(standard),
            "standard_failures": sum(not row["pass"] for row in standard),
            "standard_receipts": standard,
            "adversarial_family": "(a2,...,a6) in {1,2,5}^5",
            "adversarial_rows": len(adversarial),
            "adversarial_failures": sum(not row["pass"] for row in adversarial),
            "r0_kill": {"actual": r0_actual, "false_prediction": r0_prediction},
            "proof_invariants": (
                "q_r distinct prefix values of diameter <q_r are consecutive; "
                "whole s_r increments 0, whole s_{r+1} increments +/-1; "
                "a_{r+2}+1 shifts overlap; the state 0 at site q_r permits "
                "deleting the empty prefix exactly for r>=1"
            ),
        },
    }


def conductor_order_leg() -> dict:
    conv = convergents()
    p5, q5 = conv[5]
    d5 = abs(2**p5 - 3**q5)
    d6 = abs(2 ** conv[6][0] - 3 ** conv[6][1])
    bezout_a, bezout_b = 46, 29
    g = pow(2, bezout_a, P5) * pow(pow(3, bezout_b, P5), -1, P5) % P5
    claimed_order = (P5 - 1) // 2
    order_factors = trial_factor(claimed_order)
    exact_order = pow(g, claimed_order, P5) == 1 and all(
        pow(g, claimed_order // prime, P5) != 1 for prime in set(order_factors)
    )
    passed = (
        (p5, q5) == (65, 41)
        and q5 * bezout_a - p5 * bezout_b == 1
        and d5 == math.prod(D5_FACTORS)
        and d6 == math.prod(D6_FACTORS)
        and all(is_prime_64(factor) for factor in D5_FACTORS + D6_FACTORS)
        and exact_order
        and (P5 - 1) // claimed_order == 2
        and [factor for factor in D6_FACTORS if factor > 497_157_067] == [P6]
    )
    return {
        "name": "shared conductor, generator, order, and factor data",
        "pass": passed,
        "detail": {
            "D5": d5,
            "D5_factors": list(D5_FACTORS),
            "D6": d6,
            "D6_factors": list(D6_FACTORS),
            "all_factors_prime": all(is_prime_64(factor) for factor in D5_FACTORS + D6_FACTORS),
            "bezout": [bezout_a, bezout_b],
            "G_mod_P": g,
            "order": claimed_order,
            "order_factorization": order_factors,
            "order_exact": exact_order,
            "index": (P5 - 1) // claimed_order,
            "D6_primes_above_W9": [factor for factor in D6_FACTORS if factor > 497_157_067],
        },
    }


def cell_75_leg(control: str | None) -> dict:
    cell = build_cell(7, 5)
    base, inverse, contribution = pin_parameters(cell, P5)
    states = sorted(cell["state_sites"])
    state_support = set()
    realized = 0
    for multiset in itertools.combinations_with_replacement(states, 3):
        if placement_witness(multiset, cell) is not None:
            realized += 1
            state_support.add(
                (base + sum(contribution[state] for state in multiset)) % P5
                * inverse
                % P5
            )

    # Independent site-first automaton: retain only pick count, adjacency bit,
    # and perturbation residue.  It neither constructs nor consumes state triples.
    dynamic: dict[tuple[int, bool], Counter[int]] = {(0, False): Counter({0: 1})}
    for site in range(1, cell["q"]):
        next_dynamic: dict[tuple[int, bool], Counter[int]] = {}
        for (chosen, previous_selected), counts in dynamic.items():
            skip = next_dynamic.setdefault((chosen, False), Counter())
            skip.update(counts)
            if chosen < 3 and not previous_selected:
                take = next_dynamic.setdefault((chosen + 1, True), Counter())
                for value in cell["site_options"][site]:
                    delta = value % P5
                    for residue, multiplicity in counts.items():
                        take[(residue + delta) % P5] += multiplicity
        dynamic = next_dynamic
    perturbations: Counter[int] = Counter()
    perturbations.update(dynamic.get((3, False), Counter()))
    perturbations.update(dynamic.get((3, True), Counter()))
    automaton_support = {
        (base + residue) % P5 * inverse % P5 for residue in perturbations
    }

    support = sorted(automaton_support)
    removed = None
    if control == "drop_75_support_endpoint":
        gaps = cyclic_gaps(support, P5)
        index = gaps.index(max(gaps))
        removed = support[(index + 1) % len(support)]
        support.remove(removed)
    gaps = cyclic_gaps(support, P5)
    avoiding = sum(max(0, gap - cell["window"]) for gap in gaps)
    union_bound = P5 - len(support) * cell["window"]
    expected_union_bound = P5 - 31_939 * 203_490
    passed = (
        cell["orbit_consistency"]
        and (cell["p"], cell["q"], cell["pr"], cell["qr"]) == (485, 306, 65, 41)
        and len({state[0] for state in states}) == 46
        and len(states) == 57
        and realized == 32_444
        and sum(perturbations.values()) == 7_295_302
        and state_support == automaton_support
        and len(support) == 31_939
        and cell["window"] == 203_490
        and not any(1 <= value <= cell["window"] for value in support)
        and max(gaps) == 15_529_759
        and avoiding == 38_793_475_555
        and union_bound == expected_union_bound == 38_336_110_289
        and avoiding - union_bound == 457_365_266
    )
    return {
        "name": "(7,5) support, exact gap count, and MISS",
        "pass": passed,
        "detail": {
            "route": "bit-mask state feasibility cross-checked by a site-first residue automaton",
            "z_states": len({state[0] for state in states}),
            "signed_states": len(states),
            "realized_state_triples": realized,
            "site_configurations": sum(perturbations.values()),
            "state_and_automaton_support_equal": state_support == automaton_support,
            "support_size": len(support),
            "window": cell["window"],
            "in_window": sum(1 <= value <= cell["window"] for value in support),
            "least_positive": min(value for value in support if value),
            "max_gap": max(gaps),
            "certifying_phases": avoiding,
            "union_bound": union_bound,
            "overlap_surplus": avoiding - union_bound,
            "control_removed_residue": removed,
        },
    }


def cell_95_leg(control: str | None) -> dict:
    cell = build_cell(9, 5)
    base_p, inverse_p, contribution_p = pin_parameters(cell, P5)
    base_m, inverse_m, contribution_m = pin_parameters(cell, cell["conductor"])
    states = sorted(cell["state_sites"])
    cp = [contribution_p[state] for state in states]
    cm = [contribution_m[state] for state in states]
    examined = raw_hits = legal_hits = illegal_hits = conductor_hits = 0
    least_p = None
    least_states = None
    least_sites = None
    least_m = None

    for i in range(len(states)):
        partial_p_i = base_p + cp[i]
        partial_m_i = base_m + cm[i]
        for j in range(i, len(states)):
            partial_p = partial_p_i + cp[j]
            partial_m = partial_m_i + cm[j]
            for k in range(j, len(states)):
                pin_p = (partial_p + cp[k]) % P5 * inverse_p % P5
                pin_m = (
                    (partial_m + cm[k]) % cell["conductor"]
                    * inverse_m
                    % cell["conductor"]
                )
                examined += 1
                if pin_m:
                    least_m = pin_m if least_m is None else min(least_m, pin_m)
                    conductor_hits += pin_m <= cell["window"]
                if 1 <= pin_p <= cell["window"]:
                    raw_hits += 1
                    multiset = (states[i], states[j], states[k])
                    witness = placement_witness(multiset, cell)
                    if witness is None:
                        illegal_hits += 1
                    else:
                        legal_hits += 1
                        if least_p is None or pin_p < least_p:
                            least_p = pin_p
                            least_states = multiset
                            least_sites = witness

    if control == "mutate_95_hit_count":
        legal_hits -= 1
    legal_sites = (
        least_sites is not None
        and all(b - a >= 2 for a, b in zip(least_sites, least_sites[1:]))
        and all(
            any(site in cell["state_sites"][state] for state in least_states)
            for site in least_sites
        )
    )
    passed = (
        cell["orbit_consistency"]
        and cell["delta"] > 0
        and cell["window"] == 497_157_067
        and len({state[0] for state in states}) == 299
        and len(states) == 563
        and examined == math.comb(len(states) + 2, 3) == 29_900_930
        and raw_hits == 330_814
        and illegal_hits == 9
        and legal_hits == 330_805
        and least_p == 2_212
        and least_states == ((-152, 1), (-146, -1), (-35, -1))
        and legal_sites
        and conductor_hits == 0
        and least_m == 14_809_323_195
    )
    return {
        "name": "(9,5) same-prime HIT and full-conductor MISS",
        "pass": passed,
        "detail": {
            "route": "streamed all state multisets; candidate legality by exhaustive bit-mask matching",
            "delta_positive": cell["delta"] > 0,
            "z_states": len({state[0] for state in states}),
            "signed_states": len(states),
            "multisets_examined": examined,
            "raw_in_window_mod_P": raw_hits,
            "illegal_in_window_mod_P": illegal_hits,
            "legal_in_window_mod_P": legal_hits,
            "least_in_window_mod_P": least_p,
            "least_witness_states": [list(state) for state in least_states] if least_states else None,
            "least_witness_sites": list(least_sites) if least_sites else None,
            "least_witness_pairwise_nonadjacent": legal_sites,
            "in_window_mod_D5": conductor_hits,
            "least_positive_mod_D5": least_m,
            "window": cell["window"],
        },
    }


def cell_96_leg(control: str | None) -> dict:
    cell = build_cell(9, 6)
    base_p, inverse_p, contribution_p = pin_parameters(cell, P6)
    base_m, inverse_m, contribution_m = pin_parameters(cell, cell["conductor"])
    states = sorted(cell["state_sites"])
    support = set()
    realized = hits_p = hits_m = 0
    for multiset in itertools.combinations_with_replacement(states, 3):
        if placement_witness(multiset, cell) is None:
            continue
        realized += 1
        pin_p = (
            (base_p + sum(contribution_p[state] for state in multiset)) % P6
            * inverse_p
            % P6
        )
        pin_m = (
            (base_m + sum(contribution_m[state] for state in multiset))
            % cell["conductor"]
            * inverse_m
            % cell["conductor"]
        )
        support.add(pin_p)
        hits_p += 1 <= pin_p <= cell["window"]
        hits_m += 1 <= pin_m <= cell["window"]

    support_sorted = sorted(support)
    gaps = cyclic_gaps(support_sorted, P6)
    factors = list(D6_FACTORS)
    if control == "wrong_d6_factor":
        factors[-1] += 2
    passed = (
        cell["orbit_consistency"]
        and cell["delta"] > 0
        and cell["conductor"] == math.prod(factors)
        and cell["window"] == 497_157_067
        and len(states) == 154
        and realized == math.comb(len(states) + 2, 3) == 620_620
        and len(support) == 586_526
        and hits_p == 453
        and hits_m == 0
        and max(gaps) == 16_390_447
        and max(gaps) < cell["window"]
        and gap_count(support_sorted, P6, cell["window"]) == 0
    )
    return {
        "name": "(9,6) all-phase certificate impossibility",
        "pass": passed,
        "detail": {
            "route": "complete state-multiset scan with exhaustive bit-mask site matching",
            "delta_positive": cell["delta"] > 0,
            "D9_coordinates": [cell["p"], cell["q"]],
            "D6": cell["conductor"],
            "factor_input": factors,
            "signed_states": len(states),
            "realized_state_triples": realized,
            "residues_mod_prime": len(support),
            "in_window_mod_prime": hits_p,
            "in_window_mod_conductor": hits_m,
            "max_gap": max(gaps),
            "window": cell["window"],
            "certifying_phases": gap_count(support_sorted, P6, cell["window"]),
        },
    }


def author_twin_honesty_leg(clean_path: Path, twin_path: Path, source_path: Path) -> dict:
    clean = json.loads(clean_path.read_text())
    twin = json.loads(twin_path.read_text())
    clean_payload = dict(clean)
    twin_payload = dict(twin)
    for payload in (clean_payload, twin_payload):
        for key in ("control", "control_detected", "status"):
            payload.pop(key, None)
    clean_bytes = json.dumps(clean_payload, sort_keys=True, separators=(",", ":")).encode()
    twin_bytes = json.dumps(twin_payload, sort_keys=True, separators=(",", ":")).encode()
    source = source_path.read_text()
    direct_branch = (
        'if args.control == "twin":' in source
        and 'report["control_detected"] = report["twin_control"]["all_inhabited"]' in source
    )
    equal = clean_bytes == twin_bytes
    passed = (
        clean.get("status") == "pass"
        and twin.get("status") == "control-detected"
        and twin.get("control_detected") is True
        and equal
        and direct_branch
    )
    return {
        "name": "advertised fourth author control has no planted defect",
        "pass": passed,
        "detail": {
            "clean_status": clean.get("status"),
            "twin_status": twin.get("status"),
            "twin_control_detected": twin.get("control_detected"),
            "payload_equal_after_only_mode_fields_removed": equal,
            "clean_payload_sha256": hashlib.sha256(clean_bytes).hexdigest(),
            "twin_payload_sha256": hashlib.sha256(twin_bytes).hexdigest(),
            "source_directly_assigns_normal_inhabitedness_to_detection": direct_branch,
            "exact_refutation": (
                "--control twin changes no mathematical datum or expected value; "
                "it labels the clean all_inhabited=True fact as control_detected"
            ),
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("output_dir", nargs="?", type=Path, default=Path("output"))
    parser.add_argument("--control", choices=CONTROLS)
    parser.add_argument("--author-clean", type=Path)
    parser.add_argument("--author-twin", type=Path)
    parser.add_argument("--author-source", type=Path)
    args = parser.parse_args()
    author_args = (args.author_clean, args.author_twin, args.author_source)
    if any(author_args) and not all(author_args):
        parser.error("--author-clean, --author-twin, and --author-source travel together")

    legs = [
        gap_identity_leg(args.control),
        state_interval_leg(args.control),
        conductor_order_leg(),
        cell_75_leg(args.control),
        cell_95_leg(args.control),
        cell_96_leg(args.control),
    ]
    if all(author_args):
        legs.append(author_twin_honesty_leg(*author_args))

    targets = {
        "gap_off_by_one": "gap identity and admission iff",
        "state_interval_include_r0": "r>=1 state-interval law",
        "drop_75_support_endpoint": "(7,5) support, exact gap count, and MISS",
        "mutate_95_hit_count": "(9,5) same-prime HIT and full-conductor MISS",
        "wrong_d6_factor": "(9,6) all-phase certificate impossibility",
    }
    failed = [leg["name"] for leg in legs if not leg["pass"]]
    if args.control is None:
        status = "pass" if not failed else "fail"
        exit_code = 0 if not failed else 1
    else:
        target = targets[args.control]
        detected = target in failed and all(name == target for name in failed)
        status = "control-detected" if detected else "control-missed"
        exit_code = 0 if detected else 1

    report = {
        "schema": 1,
        "frozen_pin": PIN,
        "control": args.control,
        "route_disjointness": (
            "author: six-order earliest-first greedy over state multisets; "
            "verifier: exhaustive bit-mask matching plus a site-first residue automaton; "
            "identity verifier: direct translated-window scans"
        ),
        "legs": legs,
        "failures": failed,
        "page_verdict": "refuted-as-stated",
        "status": status,
    }
    args.output_dir.mkdir(parents=True, exist_ok=True)
    report_path = args.output_dir / "report.json"
    report_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    for leg in legs:
        print(f"leg={leg['name']} pass={str(leg['pass']).lower()}")
        print(json.dumps(leg["detail"], sort_keys=True))
    print(f"checks={len(legs)} failures={len(failed)}")
    print(f"report={report_path}")
    print("page_verdict=refuted-as-stated")
    if args.control:
        print(f"control={args.control}")
    print(f"status={status}")
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
