#!/usr/bin/env python3
"""Disjoint integer reproduction of L587 finite exclusions and wrap bounds."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

# These are the frozen statement's convergent cells and their successors.
CELLS = {
    3: ((8, 5), (3, 2), (19, 12)),
    4: ((19, 12), (8, 5), (65, 41)),
    5: ((65, 41), (19, 12), (84, 53)),
    6: ((84, 53), (65, 41), (485, 306)),
    7: ((485, 306), (84, 53), (1054, 665)),
    8: ((1054, 665), (485, 306), (24727, 15601)),
}


def ceil_div(a: int, b: int) -> int:
    return -(-a // b)


def upper_mechanical(p: int, q: int) -> list[int]:
    return [ceil_div((i + 1) * p, q) - ceil_div(i * p, q) for i in range(q)]


def prefixes(word: list[int]) -> list[int]:
    out = [0]
    for letter in word:
        out.append(out[-1] + letter)
    return out


def rho_mod(word: list[int], modulus: int) -> int:
    value = 0
    power = 1
    for letter in word:
        value = (3 * value + power) % modulus
        if letter >= 0:
            power = power * pow(2, letter, modulus) % modulus
        else:
            power = power * pow(pow(2, -letter, modulus), -1, modulus) % modulus
    return value


def edited(word: list[int], raw: int, delta: int) -> list[int]:
    result = list(word)
    result[(raw - 1) % len(word)] += delta
    result[raw] -= delta
    return result


class DirectLevel:
    def __init__(self, j: int, control: bool = False):
        self.j = j
        (self.p, self.q), (self.pp, self.qp), (_, self.qnext) = CELLS[j]
        self.modulus = abs((1 << self.p) - 3**self.q)
        if control and j == 4:
            self.modulus = 1
        self.true_modulus = abs((1 << self.p) - 3**self.q)
        self.prev_modulus = abs((1 << self.pp) - 3**self.qp)
        self.word = upper_mechanical(self.p, self.q)
        self.prefix = prefixes(self.word)
        self.base = rho_mod(self.word, self.modulus)
        # Rotate right once so the cyclic wrap pair becomes interior seam 1.
        self.wrap_word = self.word[-1:] + self.word[:-1]
        self.wrap_prefix = prefixes(self.wrap_word)
        self.wrap_base = rho_mod(self.wrap_word, self.modulus)
        self.pow3 = [pow(3, self.q - 1 - s, self.modulus) for s in range(1, self.q)]

    def direct_residue(self, raw: int, delta: int) -> int:
        if self.modulus == 1:
            return 0
        if raw == 0:
            # The right rotation turns (q-1,0) into interior pair (0,1).
            e = self.wrap_prefix[1]
            change = pow(2, e, self.modulus) * (
                pow(2, delta, self.modulus) - 1
                if delta >= 0
                else pow(pow(2, -delta, self.modulus), -1, self.modulus) - 1
            )
            return (self.wrap_base + self.pow3[0] * change) % self.modulus
        e = self.prefix[raw]
        factor = (
            pow(2, delta, self.modulus)
            if delta >= 0
            else pow(pow(2, -delta, self.modulus), -1, self.modulus)
        )
        return (self.base + self.pow3[raw - 1] * pow(2, e, self.modulus) * (factor - 1)) % self.modulus

    def mu_max(self) -> int:
        exponent = self.q - self.qp - 7
        mu = 0
        while (1 << (2 * (mu + 1))) * self.qnext**2 <= 3**exponent:
            mu += 1
        return mu


def small_census(control: bool) -> tuple[bool, list[str]]:
    expected = {3: (1, 0), 4: (0, 0), 6: (0, 0)}
    lines: list[str] = []
    ok = True
    for j in (3, 4, 6):
        level = DirectLevel(j, control)
        hits = valid_hits = 0
        for raw in range(level.q):
            for delta in (2, -2):
                word = edited(level.word, raw, delta)
                hit = rho_mod(word, level.modulus) == 0
                hits += int(hit)
                valid_hits += int(hit and min(word) >= 1)
        lines.append(
            f"SMALL j={j} modulus={level.modulus} configs={2*level.q} "
            f"hits={hits} valid_hits={valid_hits}"
        )
        ok &= (hits, valid_hits) == expected[j]
    return ok, lines


def claimed_census(control: bool) -> tuple[bool, list[str]]:
    expected_max = {5: 11, 7: 185, 8: 265}
    expected_configs = {5: 902, 7: 113220, 8: 352450}
    total = hits = wraps = odd_wraps = odd_wrap_bound_failures = 0
    sampled_direct_mismatches = wrap_direct_mismatches = 0
    lines: list[str] = []
    ok = True
    for j in (5, 7, 8):
        level = DirectLevel(j, control)
        max_mu = level.mu_max()
        local_hits = 0
        for mu in range(1, max_mu + 1):
            for raw in range(level.q):
                for delta in (mu, -mu):
                    residue = level.direct_residue(raw, delta)
                    local_hits += int(residue == 0)
                    if mu in {1, max_mu}:
                        rebuilt = rho_mod(edited(level.word, raw, delta), level.modulus)
                        # At raw=0 the O(1) route uses a right rotation, so
                        # residues differ by a unit; divisibility must agree.
                        sampled_direct_mismatches += int(
                            (residue == 0) != (rebuilt == 0)
                            if raw == 0
                            else residue != rebuilt
                        )
            for delta in (mu, -mu):
                wraps += 1
                wrap_direct_mismatches += int(
                    (level.direct_residue(0, delta) == 0)
                    != (rho_mod(edited(level.word, 0, delta), level.modulus) == 0)
                )
                if mu % 2:
                    odd_wraps += 1
                    v = level.p if delta > 0 else level.p - mu
                    x0 = 3 * (1 << (level.p + level.pp - 2 - v))
                    x1 = ((1 << mu) - 1) * level.prev_modulus
                    target = 3**level.q
                    odd_wrap_bound_failures += int(
                        not (9 * level.qnext * x0 < target and 9 * level.qnext * x1 < target)
                    )
        configs = 2 * level.q * max_mu
        total += configs
        hits += local_hits
        lines.append(
            f"CLAIM j={j} mu_max={max_mu} configs={configs} hits={local_hits}"
        )
        ok &= max_mu == expected_max[j]
        ok &= configs == expected_configs[j]
        ok &= local_hits == 0
    lines.append(
        f"TOTAL claim_configs={total} hits={hits} wrap_rows={wraps} "
        f"odd_wrap_rows={odd_wraps} odd_wrap_bound_failures={odd_wrap_bound_failures} "
        f"sampled_direct_mismatches={sampled_direct_mismatches} "
        f"wrap_direct_mismatches={wrap_direct_mismatches}"
    )
    ok &= total == 466_572 and hits == 0
    ok &= wraps == 922 and odd_wraps == 464 and odd_wrap_bound_failures == 0
    ok &= sampled_direct_mismatches == 0 and wrap_direct_mismatches == 0
    return ok, lines


def page_fidelity(subject: Path) -> tuple[bool, list[str]]:
    card = subject.joinpath("_index.md").read_text()
    proof = subject.joinpath("_proof.md").read_text()
    checks = {
        "CARD_466572": "466,572 configurations" in card,
        "CARD_922": "all 922 wrap rows" in card,
        "PROOF_W0": "(W0)" in proof,
        "PROOF_W1": "(W1)" in proof,
        "PROOF_WM": "(WM)" in proof,
        "PROOF_MU_BOUND": "(q_j - q_{j-1} - 2 Q - 7) / (2 log_3 2)" in proof,
    }
    return all(checks.values()), [f"{key}={value}" for key, value in checks.items()]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--subject", required=True, type=Path)
    parser.add_argument("--control", action="store_true")
    args = parser.parse_args()
    page_ok, page_lines = page_fidelity(args.subject.resolve())
    small_ok, small_lines = small_census(args.control)
    claim_ok, claim_lines = claimed_census(args.control)
    for line in page_lines + small_lines + claim_lines:
        print(line)
    ok = page_ok and small_ok and claim_ok
    print(f"{'PASS' if ok else 'FAIL'} DISJOINT_DIRECT_REPRODUCTION")
    print("CONTROL=" + str(args.control))
    print("VERDICT=" + ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
