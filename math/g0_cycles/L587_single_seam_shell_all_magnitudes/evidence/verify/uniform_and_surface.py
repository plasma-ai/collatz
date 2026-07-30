#!/usr/bin/env python3
"""Exact finite stress test of L587's uniform certificate and proof surfaces.

This exhausts every integer magnitude in the claimed range at j=5,7,8,
not merely the sparse magnitude ladder in the frozen candidate evidence.  It
also checks every magnitude in the three extra ranges advertised in the claim
card.  The infinite tail remains an analytic proof obligation.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass


CF = (1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2)
CONVERGENTS = (
    (1, 1),
    (2, 1),
    (3, 2),
    (8, 5),
    (19, 12),
    (65, 41),
    (84, 53),
    (485, 306),
    (1054, 665),
    (24727, 15601),
    (50508, 31867),
)
ADVERTISED_SCAN_CEILINGS = {5: 16, 7: 192, 8: 256}


def standard_word(j: int) -> tuple[int, ...]:
    words = {0: (1,), 1: (2,)}
    for k in range(2, j + 1):
        words[k] = words[k - 1] * CF[k] + words[k - 2]
    return words[j]


def valuation_three(n: int) -> tuple[int, int]:
    exponent = 0
    while n % 3 == 0:
        n //= 3
        exponent += 1
    return exponent, n


def signed_power_mod(base: int, exponent: int, modulus: int) -> int:
    if modulus == 1:
        return 0
    if exponent >= 0:
        return pow(base, exponent, modulus)
    return pow(pow(base, -exponent, modulus), -1, modulus)


def magnitude_is_allowed(j: int, magnitude: int) -> bool:
    """Exact form of mu <= (q-q'-2 log_3(qnext)-7)/(2 log_3 2)."""

    _, q = CONVERGENTS[j]
    _, qprev = CONVERGENTS[j - 1]
    _, qnext = CONVERGENTS[j + 1]
    gap = q - qprev - 7
    return gap >= 0 and 2 ** (2 * magnitude) * qnext**2 <= 3**gap


def maximum_allowed_magnitude(j: int) -> int:
    magnitude = 0
    while magnitude_is_allowed(j, magnitude + 1):
        magnitude += 1
    return magnitude


@dataclass
class Level:
    j: int
    p: int
    q: int
    pprev: int
    qprev: int
    qnext: int
    conductor: int
    previous_conductor: int
    heights: tuple[int, ...]

    @classmethod
    def make(cls, j: int) -> "Level":
        p, q = CONVERGENTS[j]
        pprev, qprev = CONVERGENTS[j - 1]
        _, qnext = CONVERGENTS[j + 1]
        word = standard_word(j)
        heights = [0]
        for letter in word:
            heights.append(heights[-1] + letter)
        assert len(word) == q and heights[-1] == p
        return cls(
            j,
            p,
            q,
            pprev,
            qprev,
            qnext,
            2**p - 3**q,
            2**pprev - 3**qprev,
            tuple(heights),
        )

    def collapsed_residue(
        self, seam: int, delta: int, modulus: int | None = None
    ) -> int:
        if modulus is None:
            modulus = abs(self.conductor)
        magnitude = abs(delta)
        epsilon = 1 if delta > 0 else -1
        v = self.heights[seam] - (magnitude if delta < 0 else 0)
        b = self.q - 1 - seam
        a0 = self.p + self.pprev - 2
        return (
            (-1) ** self.j * signed_power_mod(2, a0, modulus)
            + epsilon
            * (2**magnitude - 1)
            * self.previous_conductor
            * signed_power_mod(2, v, modulus)
            * signed_power_mod(3, b, modulus)
        ) % modulus

    def certificates(self, seam: int, delta: int) -> tuple[dict, dict]:
        magnitude = abs(delta)
        epsilon = 1 if delta > 0 else -1
        v = self.heights[seam] - (magnitude if delta < 0 else 0)
        c, odd_three_free = valuation_three(2**magnitude - 1)
        exponents_two = (self.p + self.pprev - 2, v)
        exponents_three = (0, self.q - 1 - seam + c)
        coefficients = (1, odd_three_free * abs(self.previous_conductor))
        signs = (
            (-1) ** self.j,
            epsilon * (1 if self.previous_conductor > 0 else -1),
        )
        answers = []
        modulus = abs(self.conductor)

        for shift in (0, 1):
            a = (exponents_two[0], exponents_two[1] + shift * self.p)
            g = (exponents_three[0], exponents_three[1] - shift * self.q)
            lambda_two = min(a)
            lambda_three = min(g)
            e = (a[0] - lambda_two, a[1] - lambda_two)
            f = (g[0] - lambda_three, g[1] - lambda_three)
            terms = (
                coefficients[0] * 2 ** e[0] * 3 ** f[0],
                coefficients[1] * 2 ** e[1] * 3 ** f[1],
            )
            value = signs[0] * terms[0] + signs[1] * terms[1]
            unique_two = (e[0] == 0) != (e[1] == 0)
            unique_three = (f[0] == 0) != (f[1] == 0)
            witness = (unique_two and value % 2 != 0) or (
                not unique_two and unique_three and value % 3 != 0
            )
            size = 2 * terms[0] < modulus and 2 * terms[1] < modulus
            fires = (
                size
                and witness
                and 0 < abs(value) < modulus
                and value % self.conductor != 0
            )
            answers.append(
                {
                    "shift": shift,
                    "lambda_two": lambda_two,
                    "lambda_three": lambda_three,
                    "e": e,
                    "f": f,
                    "terms": terms,
                    "value": value,
                    "fires": fires,
                }
            )
        return answers[0], answers[1]


def exact_decimal_inequality_holds(magnitude: int) -> bool:
    """Whether 0.631*mu <= log_3(2^mu-1)+0.631, with no logarithms."""

    return 3 ** (631 * (magnitude - 1)) <= (2**magnitude - 1) ** 1000


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--control",
        action="store_true",
        help="replace one tested conductor by 1; the exclusion must go red",
    )
    args = parser.parse_args()

    checks: list[tuple[str, bool]] = []
    bounds = {j: maximum_allowed_magnitude(j) for j in (5, 7, 8)}
    print(f"exact_integer_mu_max={bounds}")

    for j in (5, 7, 8):
        level = Level.make(j)
        maximum = max(bounds[j], ADVERTISED_SCAN_CEILINGS[j])
        claim_hits = claim_unclosed = advertised_hits = 0
        configurations = claim_configurations = 0
        wrap_configurations = wrap_unclosed = 0
        shifts = [0, 0]

        for magnitude in range(1, maximum + 1):
            in_claim = magnitude <= bounds[j]
            in_advertised = magnitude <= ADVERTISED_SCAN_CEILINGS[j]
            for seam in range(1, level.q + 1):
                for delta in (magnitude, -magnitude):
                    configurations += 1
                    if in_claim:
                        claim_configurations += 1
                    test_modulus = None
                    if (
                        args.control
                        and j == 5
                        and magnitude == 1
                        and seam == 1
                        and delta == 1
                    ):
                        test_modulus = 1
                    is_hit = (
                        level.collapsed_residue(seam, delta, test_modulus) == 0
                    )
                    if in_claim:
                        claim_hits += int(is_hit)
                    if in_advertised:
                        advertised_hits += int(is_hit)

                    if in_claim:
                        certificates = level.certificates(seam, delta)
                        good = [c["shift"] for c in certificates if c["fires"]]
                        claim_unclosed += int(not good)
                        if good:
                            shifts[good[0]] += 1
                        if seam == level.q:
                            wrap_configurations += 1
                            wrap_unclosed += int(not good)

        print(
            f"j={j} claim_mu=1..{bounds[j]} "
            f"claim_configs={claim_configurations} claim_hits={claim_hits} "
            f"claim_unclosed={claim_unclosed} shifts={shifts} "
            f"wrap_configs={wrap_configurations} wrap_unclosed={wrap_unclosed}; "
            f"advertised_mu=1..{ADVERTISED_SCAN_CEILINGS[j]} "
            f"advertised_hits={advertised_hits}; total_configs_run={configurations}"
        )
        checks.extend(
            [
                (f"j={j} no hit in claimed range", claim_hits == 0),
                (
                    f"j={j} every claimed row has a two-shift certificate",
                    claim_unclosed == 0,
                ),
                (
                    f"j={j} every claimed wrap row has a certificate",
                    wrap_unclosed == 0,
                ),
                (
                    f"j={j} no hit through advertised scan ceiling",
                    advertised_hits == 0,
                ),
            ]
        )

    # Frozen-card mechanism counterexample: at j=5, mu=4 is allowed,
    # E_1=2, and delta=-4 gives V=-2, not V>=-1.
    level5 = Level.make(5)
    v_counterexample = level5.heights[1] - 4
    v_surface_refuted = magnitude_is_allowed(5, 4) and v_counterexample == -2
    print(
        "surface_witness_V: j=5 seam=1 delta=-4 "
        f"E_1={level5.heights[1]} V={v_counterexample} "
        f"allowed={magnitude_is_allowed(5, 4)}"
    )
    checks.append(("frozen card's V>=-1 sentence has an exact counterexample", v_surface_refuted))

    # Frozen proof section 5 says nu=0 in T at the wrap.  For mu=1,
    # c=v_3(1)=0 and the second 3-exponent is q-1-q+c=-1.
    c_one, _ = valuation_three(2**1 - 1)
    wrap_three_exponent = level5.q - 1 - level5.q + c_one
    wrap_nu = min(0, wrap_three_exponent)
    print(
        "surface_witness_wrap_nu: j=5 seam=q mu=1 "
        f"c={c_one} G1={wrap_three_exponent} nu={wrap_nu}"
    )
    checks.append(("frozen proof's wrap nu=0 sentence has an exact counterexample", wrap_nu == -1))

    # The decimal surrogate used in section 5 eventually reverses.  This
    # witness lies inside the exact j=9 claimed magnitude range.
    large_mu = 10_000
    large_allowed = magnitude_is_allowed(9, large_mu)
    decimal_holds = exact_decimal_inequality_holds(large_mu)
    exact_replacement_holds = 2**large_mu <= 2 * (2**large_mu - 1)
    print(
        "surface_witness_large_mu: j=9 mu=10000 "
        f"allowed={large_allowed} decimal_inequality_holds={decimal_holds} "
        f"exact_replacement_holds={exact_replacement_holds}"
    )
    checks.extend(
        [
            (
                "large-magnitude decimal inequality is false inside claim scope",
                large_allowed and not decimal_holds,
            ),
            (
                "the exact replacement mu*log_3(2)<=K+log_3(2) holds",
                exact_replacement_holds,
            ),
        ]
    )

    for name, passed in checks:
        print(f"{'PASS' if passed else 'FAIL'} {name}")
    verdict = all(passed for _, passed in checks)
    print(f"CONTROL={args.control}")
    print(f"VERDICT={'PASS' if verdict else 'FAIL'}")
    return 0 if verdict else 1


if __name__ == "__main__":
    raise SystemExit(main())
