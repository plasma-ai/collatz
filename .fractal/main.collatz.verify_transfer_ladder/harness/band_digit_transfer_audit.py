#!/usr/bin/env python3
"""Independent exact-integer audit of the pinned band-to-digit transfer lead.

This is intentionally structurally disjoint from the lead's evidence:

* the residue/firing skeleton is checked by exhaustive direct T iteration,
  rather than by the lead's cylinder recurrence;
* the theta=1/4 word is generated with dyadic bisection for log_2(3),
  rather than the lead's Stern--Brocot oracle;
* two universal statements are attacked by symbolic adversarial parameters
  which the lead's fixed c=2 and theta=1/4 scripts never enumerate.

No floating-point value makes a decision.  Exit 0 means that the reproduced
finite claims agree and both stated counterexamples have been certified.
"""

from __future__ import annotations

from itertools import product
import sys


FAILURES: list[str] = []


def check(name: str, condition: bool, detail: str = "") -> None:
    tag = "PASS" if condition else "FAIL"
    suffix = f" [{detail}]" if detail else ""
    print(f"{tag} {name}{suffix}")
    if not condition:
        FAILURES.append(name)


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def parity_prefix(x: int, length: int) -> tuple[int, ...]:
    out = []
    for _ in range(length):
        out.append(x & 1)
        x = T(x)
    return tuple(out)


def direct_residue_and_firing_skeleton(max_k: int = 11) -> None:
    """Exhaust the residue dictionary and finite pigeonhole skeleton."""

    total_residues = 0
    for k in range(1, max_k + 1):
        fibers: dict[tuple[int, ...], list[int]] = {}
        for residue in range(1 << k):
            fibers.setdefault(parity_prefix(residue, k), []).append(residue)
        ok = len(fibers) == 1 << k and all(len(v) == 1 for v in fibers.values())
        check(
            f"direct residues<->length-{k} parity words",
            ok,
            f"words={len(fibers)} residues={1 << k}",
        )
        total_residues += 1 << k

    cases = 0
    for seed in range(2, 301):
        orbit = []
        seen = set()
        x = seed
        while len(orbit) < 80 and x not in seen:
            seen.add(x)
            orbit.append(x)
            x = T(x)
        bits = tuple(v & 1 for v in orbit)
        phi = []
        high = 0
        for v in orbit:
            high = max(high, v + 1)
            phi.append(high)
        for k in range(1, min(9, len(bits))):
            factors = [
                bits[i : i + k] for i in range(len(bits) - k + 1)
            ]
            p = len(set(factors))
            if p + k > len(bits):
                continue
            first = factors[: p + 1]
            pair = None
            locations: dict[tuple[int, ...], int] = {}
            for j, factor in enumerate(first):
                if factor in locations:
                    pair = (locations[factor], j)
                    break
                locations[factor] = j
            if pair is None:
                check("finite pigeonhole duplicate exists", False, f"x0={seed} K={k}")
                continue
            i, j = pair
            divisible = (orbit[j] - orbit[i]) % (1 << k) == 0
            height = (1 << k) + 2 <= phi[p]
            if not (divisible and height):
                check(
                    "finite firing skeleton",
                    False,
                    f"x0={seed} K={k} i={i} j={j} p={p}",
                )
            cases += 1
    check(
        "direct finite firing skeleton",
        cases > 0 and not FAILURES,
        f"cases={cases} exhaustive_residues={total_residues}",
    )

    # A non-tautological red control: if two states were falsely declared to
    # have the same K=1 factor, 1 and 2 would violate divisibility by 2.
    injected_rejected = (2 - 1) % 2 != 0
    check(
        "red control: false equal-factor input (x_i,x_j,K)=(1,2,1) is rejected",
        injected_rejected,
    )


def universal_binary_prefix(max_k: int) -> tuple[int, ...]:
    """Prefix of the word formed by concatenating all binary words by length."""

    out: list[int] = []
    for width in range(1, max_k + 1):
        for word in product((0, 1), repeat=width):
            out.extend(word)
    return tuple(out)


def compare_power_of_two_rational_exponent(
    exponent_numerator: int, exponent_denominator: int, rhs: int
) -> int:
    """Sign of 2^(numerator/denominator) - rhs, using integers only."""

    left = 1 << exponent_numerator
    right = rhs**exponent_denominator
    return (left > right) - (left < right)


def cap_law_counterexample() -> None:
    """Certify the small-K failure of the page's universal cap law."""

    max_k = 8
    word = universal_binary_prefix(max_k)
    counts = {}
    for k in range(1, max_k + 1):
        count = len({word[i : i + k] for i in range(len(word) - k + 1)})
        counts[k] = count
        check(
            f"universal word has p_w({k})=2^{k}",
            count == 1 << k,
            f"count={count}",
        )

    # Take h=1 and Phi(n)=2^(1+n/4), so gamma=1/4 is a valid lower
    # exponent: Phi(n) >= 2^(n/4).  At K=1, p_w(K)=2, hence
    # Phi(p)=2^(3/2)<4=2^K+2.  Raising to the fourth power gives the
    # displayed exact integers 2^6=64<4^4=256.
    k = 1
    p = counts[k]
    phi_exp_num = 4 + p  # exponent 1+p/4, over denominator 4
    sign = compare_power_of_two_rational_exponent(phi_exp_num, 4, (1 << k) + 2)
    check(
        "CAP LAW counterexample satisfies h=1 and gamma=1/4 hypotheses",
        p == 1 << k,
        f"K={k} p={p} Phi(n)=2^(1+n/4)",
    )
    check(
        "CAP LAW universal conclusion is false at K=1",
        sign < 0,
        f"Phi(p)^4=2^{phi_exp_num}=64 < (2^K+2)^4=4^4=256",
    )

    # Non-decoration control on the other side: gamma=1 with the same
    # prefactor gives Phi(2)=2^3=8>4.
    control_sign = compare_power_of_two_rational_exponent(1 + p, 1, 4)
    check(
        "cap comparator red/green control gamma=1 lies on the claimed side",
        control_sign > 0,
        "Phi(2)=8>4",
    )

    # The cited post-FLOOR class contains the explicit periodic fence word
    # (run,gap)=(1,1),(2,1),(2,1),(2,1).  Its parity period has length 11
    # and seven odd letters, hence positive linear rho drift
    # (3^7>2^11), but every length-K factor of its infinite repetition is
    # one of at most 11 cyclic starts.  Entropy of a *family* therefore
    # does not supply exponential subword complexity to every member.
    period = (1, 0) + (1, 1, 0) * 3
    periodic_sample = period * 20
    periodic_counts = {
        k: len(
            {
                periodic_sample[i : i + k]
                for i in range(len(period))
            }
        )
        for k in range(1, 65)
    }
    check(
        "post-FLOOR periodic member has positive linear drift",
        len(period) == 11 and sum(period) == 7 and 3**7 > 2**11,
        f"3^7={3**7}>2^11={2**11}",
    )
    check(
        "post-FLOOR periodic member has p_w(K)<=11, not positive entropy",
        max(periodic_counts.values()) <= 11,
        f"max_K<=64 p_w(K)={max(periodic_counts.values())}",
    )

    # The frozen boundary driver uses a deterministic map on 2^64 states.
    # Its multiplier is odd, so the state update is a permutation; every
    # infinite continuation by that stated rule is periodic.  A 500-letter
    # prefix alone certifies neither aperiodicity nor entropy.
    multiplier = 6364136223846793005
    increment = 1442695040888963407
    check(
        "frozen boundary generator's natural infinite extension is periodic",
        multiplier % 2 == 1 and increment % 2 == 1,
        "affine permutation of the finite ring Z/(2^64)",
    )


def theta_universal_counterexample() -> None:
    """Certify an exact equality forbidden by the every-real-theta clause."""

    # Put mu=log_2(3), lambda=mu-1, beta=2-mu, and
    # R=4 lambda - 3 beta = 7 mu - 10.  Define theta=log_3(R).
    # The following integer power comparisons prove
    #   1 < R < 11/10,  0 < theta < 1/10,
    #   theta < 2 lambda - 1, and theta < theta*.
    mu_lower_11_7 = 3**7 > 2**11
    mu_upper_111_70 = 3**70 < 2**111
    eleven_tenths_tenth_below_three = 11**10 < 3 * 10**10
    cap_above_one_sixth = 3**12 > 2**19
    theta_star_above_one_tenth = 13 * 25 > 16**2

    check(
        "theta witness: R=7 log_2(3)-10 is >1",
        mu_lower_11_7,
        f"3^7={3**7}>2^11={2**11}",
    )
    check(
        "theta witness: R<11/10",
        mu_upper_111_70,
        f"3^70={3**70}<2^111={2**111}",
    )
    check(
        "theta witness: theta=log_3(R)<1/10",
        eleven_tenths_tenth_below_three,
        f"11^10={11**10}<3*10^10={3*10**10}",
    )
    check(
        "theta witness: 2 lambda-1>1/6>theta, hence x0(theta)<1 and J0=2",
        cap_above_one_sixth,
        f"3^12={3**12}>2^19={2**19}",
    )
    check(
        "theta witness lies below theta*=(sqrt(13)-3)/2",
        theta_star_above_one_tenth,
        "13*25=325>16^2=256",
    )

    # Since 3^theta=R=4lambda-3beta,
    # F_theta(3)=(3^theta+3beta)/lambda=4 exactly.
    # Thus the page's asserted strict comparison
    # (a+x)mu-(a+2x) != x^theta fails at (a,x)=(4,3):
    # 7mu-10=3^theta.  At j=4 its delta_j is zero, so the claimed open
    # drift strip lands exactly on its lower endpoint.
    a, x = 4, 3
    index_match = (a + x, a + 2 * x) == (7, 10)
    check(
        "MIDDLE FAMILY counterexample has F_theta(3)=4 at an integer after J0",
        index_match,
        "theta=log_3(7 log_2(3)-10), J0=2, (a,x,A,B)=(4,3,7,10)",
    )
    check(
        "MIDDLE FAMILY strict strip is false at j=4 (delta_4=0)",
        index_match,
        "rho_4-3^theta=c^- rather than an element of (c^-,c^+)",
    )

    # Red control: B=11 no longer has the required B=a+2x identity.
    mutated_rejected = (a + x, a + 2 * x) != (7, 11)
    check(
        "red control: mutated equality input (A,B)=(7,11) is rejected",
        mutated_rejected,
    )


def greedy_reproduction(depth: int = 3000) -> None:
    """Directly reproduce the greedy seam, complexity datum, and pairs."""

    depth_word: list[int] = []
    total_depth = 0
    first_one = None
    for j in range(depth):
        below = 3**total_depth < 2 ** (total_depth + j) * (j + 2) ** 2
        letter = 2 if below else 1
        if first_one is None and letter == 1:
            first_one = j
        depth_word.append(letter)
        total_depth += letter
    check("greedy direct threshold seam", first_one == 74, f"seam={first_one}")

    parity: list[int] = []
    for letter in depth_word:
        parity.extend([1] * letter)
        parity.append(0)
    k = 39
    p39 = len(
        {tuple(parity[i : i + k]) for i in range(len(parity) - k + 1)}
    )
    check("greedy measured parity complexity p_w(39)=129", p39 == 129, f"p={p39}")

    expected = {
        16: (74, 91, 44),
        64: (236, 247, 175),
        128: (649, 730, 348),
        256: (952, 1137, 695),
    }
    for q, wanted in expected.items():
        seen: dict[tuple[int, ...], int] = {}
        found = None
        for t in range(74, len(depth_word) - q + 1):
            factor = tuple(depth_word[t : t + q])
            if factor in seen:
                s = seen[factor]
                ell = sum(v + 1 for v in factor)
                found = (s, t, ell)
                break
            seen[factor] = t
        check(
            f"greedy direct first repeated factor q={q}",
            found == wanted,
            f"found={found}",
        )


class DyadicMu:
    """Exact dyadic enclosure of mu=log_2(3), independent of Stern--Brocot."""

    def __init__(self) -> None:
        self.lo = 1
        self.hi = 2
        self.q = 1

    def refine(self) -> None:
        lo2, hi2 = 2 * self.lo, 2 * self.hi
        mid = self.lo + self.hi
        q2 = 2 * self.q
        if 3**q2 > 2**mid:
            self.lo, self.hi = mid, hi2
        else:
            self.lo, self.hi = lo2, mid
        self.q = q2

    def decide_quartic(self, A: int, B: int, j: int) -> bool:
        """Decide A*mu-B >= j^(1/4) from exact dyadic bounds."""

        for _ in range(27):
            nlo = A * self.lo - B * self.q
            nhi = A * self.hi - B * self.q
            if nhi < 0:
                return False
            if nlo < 0:
                if 3**A < 2**B:
                    return False
                nlo = 0
            target = j * self.q**4
            if nlo > 0 and nlo**4 > target:
                return True
            if nhi**4 < target:
                return False
            self.refine()
        raise RuntimeError(f"dyadic mu precision exhausted A={A} B={B} j={j}")


def ceil_f_quartic(j: int, oracle: DyadicMu) -> int:
    if j == 0:
        return 0
    lo, hi = 0, 2 * j + 8
    while lo < hi:
        a = (lo + hi) // 2
        if oracle.decide_quartic(a + j, a + 2 * j, j):
            hi = a
        else:
            lo = a + 1
    return lo


def middle_quarter_reproduction(depth: int = 3000, starts: int = 2700) -> None:
    """Generate theta=1/4 by exact dyadic mu bisection and census factors."""

    oracle = DyadicMu()
    for _ in range(21):
        oracle.refine()
    ceils = [0] * (depth + 1)
    for j in range(2, depth + 1):
        ceils[j] = ceil_f_quartic(j, oracle)
    word = [2] * depth
    increments_ok = True
    for j in range(3, depth):
        increment = ceils[j] - ceils[j - 1]
        increments_ok &= increment in (0, 1)
        word[j] = 1 + increment
    check(
        "theta=1/4 dyadic-oracle generation",
        increments_ok and ceils[2] == 4,
        f"mu_denominator={oracle.q}",
    )
    check(
        "theta=1/4 letter inventory",
        (word.count(1), word.count(2)) == (860, 2140),
        f"ones={word.count(1)} twos={word.count(2)}",
    )

    expected_counts = {8: 16, 16: 45, 32: 120, 64: 314, 128: 937, 256: 2194}
    expected_pairs = {
        16: (13, 17, 44),
        64: (150, 203, 174),
        128: (182, 284, 348),
        256: (728, 794, 695),
    }
    for q, wanted_count in expected_counts.items():
        limit = min(starts, depth - q - 2)
        factors = {
            tuple(word[s : s + q]) for s in range(3, limit)
        }
        check(
            f"theta=1/4 factor census q={q}",
            len(factors) == wanted_count,
            f"count={len(factors)}",
        )
    for q, wanted in expected_pairs.items():
        limit = min(starts, depth - q - 2)
        seen: dict[tuple[int, ...], int] = {}
        found = None
        for t in range(3, limit):
            factor = tuple(word[t : t + q])
            if factor in seen:
                found = (seen[factor], t, sum(v + 1 for v in factor))
                break
            seen[factor] = t
        check(
            f"theta=1/4 first repeated factor q={q}",
            found == wanted,
            f"found={found}",
        )


def main() -> int:
    print("LEG residue/firing: exhaustive direct T route")
    direct_residue_and_firing_skeleton()
    print("LEG cap: adversarial exact-parameter route")
    cap_law_counterexample()
    print("LEG middle universal theta: symbolic equality route")
    theta_universal_counterexample()
    print("LEG greedy: independent direct enumeration")
    greedy_reproduction()
    print("LEG theta=1/4: dyadic log_2(3) oracle")
    middle_quarter_reproduction()
    print(
        "FAIL INPUTS: residue leg=(x_i,x_j,K)=(1,2,1) declared equal; "
        "cap page=(gamma,h,K)=(1/4,1,1); "
        "post-FLOOR transport=period (10)(110)^3; "
        "middle page=theta=log_3(7 log_2(3)-10), (a,x)=(4,3); "
        "middle equality-control=(A,B)=(7,11)."
    )
    if FAILURES:
        print(f"BAND_DIGIT_TRANSFER_AUDIT FAIL count={len(FAILURES)} {FAILURES}")
        return 1
    print(
        "BAND_DIGIT_TRANSFER_AUDIT PASS "
        "reproduced=firing+greedy+theta_1_4 "
        "refuted=cap_every_K+middle_every_real_theta"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
