#!/usr/bin/env python3
"""Independent exact-arithmetic attacks on the pinned WELD package.

This file was written from the pinned prose definitions before the author's
evidence code was opened.  It uses only Python integers.  The two census routes
are deliberately different:

* word route: build every parity word, its cylinder carry, and its seed residue;
* residue route: never build a word, and enumerate the residue ring directly.

Exit zero means that the stated arithmetic checks and the exhibited
prefix-determined-lift countermodel all reproduced.  It is not an assertion of
the package's truth: the countermodel is an attack on clauses (e)--(f).
"""

from __future__ import annotations

from math import gcd, lcm


PIN = "89da162e0e860cd1f33198fa0d9eb0bb927b322a"
A = 19
K = 12
MOD = 1 << A
D = 3**K - 2**A
EXPECTED_COUNT = 249_944


def require(condition: bool, label: str) -> None:
    if not condition:
        raise AssertionError(label)


def expect_failure(label: str, check) -> None:
    """A mutation test passes only when the deliberately false check fails."""
    try:
        check()
    except AssertionError:
        print(f"PASS mutation rejected: {label}")
        return
    raise AssertionError(f"mutation was not rejected: {label}")


def factor(n: int) -> dict[int, int]:
    ans: dict[int, int] = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            ans[p] = ans.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        ans[n] = ans.get(n, 0) + 1
    return ans


def multiplicative_order(a: int, modulus: int) -> int:
    require(gcd(a, modulus) == 1, "order requires a unit")
    phi = modulus
    for p in factor(modulus):
        phi = phi // p * (p - 1)
    order = phi
    for q in factor(phi):
        while order % q == 0 and pow(a, order // q, modulus) == 1:
            order //= q
    require(pow(a, order, modulus) == 1, "computed order closes")
    return order


def bits(mask: int, length: int) -> list[int]:
    return [(mask >> i) & 1 for i in range(length)]


def cylinder_residue(word: list[int]) -> int:
    carry = 0
    ones = 0
    for i, bit in enumerate(word):
        if bit:
            carry = 3 * carry + (1 << i)
            ones += 1
    modulus = 1 << len(word)
    inverse = pow(pow(3, ones, modulus), -1, modulus)
    return (-carry * inverse) % modulus


def shortcut_word(seed: int, length: int) -> int:
    """Return the length-`length` parity word as a little-endian bit mask."""
    x = seed
    mask = 0
    for i in range(length):
        bit = x & 1
        mask |= bit << i
        x = (3 * x + 1) // 2 if bit else x // 2
    return mask


def two_sheet_family() -> tuple[set[int], set[int], set[int]]:
    order_23 = multiplicative_order(2, 23)
    order_311 = multiplicative_order(2, 311)
    order_d = multiplicative_order(2, D)
    require(order_d == lcm(order_23, order_311), "CRT order identity")
    require((order_23, order_311, order_d) == (11, 155, 1705),
            "orders modulo 23, 311, and 7153")
    subgroup = {pow(2, i, D) for i in range(order_d)}
    require(len(subgroup) == order_d, "subgroup cardinality")
    inv13 = pow(13, -1, D)
    plus = {(inv13 * h) % D for h in subgroup}
    minus = {(-x) % D for x in plus}
    require(plus.isdisjoint(minus), "the two sheets are disjoint")
    family = plus | minus
    require(len(family) == 3410, "two-sheet cardinality")
    return plus, minus, family


def word_route(family: set[int]) -> tuple[int, int]:
    """Enumerate words and derive their residues from the carry recurrence."""
    seen = bytearray(MOD)
    count = 0
    coherence_cells = 0
    d8 = abs(2**8 - 3**5)
    d19 = D
    twist = (-pow(3, 5 - 12, 1 << 8)) % (1 << 8)
    for mask in range(MOD):
        word = bits(mask, A)
        residue = cylinder_residue(word)
        require(not seen[residue], "word-to-residue injectivity at A=19")
        seen[residue] = 1
        x19 = residue * d19 % MOD
        if x19 % D in family:
            count += 1
        residue8 = cylinder_residue(word[:8])
        x8 = residue8 * d8 % (1 << 8)
        require(x8 == twist * x19 % (1 << 8),
                "coherence twist at consecutive rungs (8,5),(19,12)")
        coherence_cells += 1
    require(sum(seen) == MOD, "word-to-residue surjectivity at A=19")
    return count, coherence_cells


def residue_route(family: set[int]) -> int:
    """Enumerate the residue ring directly; no words or carries are built."""
    return sum(1 for residue in range(MOD)
               if (residue * D % MOD) % D in family)


def small_simulation_bijections() -> None:
    """A third route: simulate T on every residue representative."""
    for length in range(1, 13):
        modulus = 1 << length
        seen_words = {shortcut_word(seed, length) for seed in range(modulus)}
        require(len(seen_words) == modulus,
                f"T-simulation parity bijection at A={length}")
    print("PASS direct T-simulation bijections for every A=1..12")


def freeness_checks() -> None:
    """Check the CRT lift used by (a), independently for two rungs."""
    for a, k in ((8, 5), (19, 12)):
        modulus = 1 << a
        conductor = abs(3**k - modulus)
        inv_modulus = pow(modulus, -1, conductor)
        targets = range(min(conductor, 17))
        residues = range(modulus) if a == 8 else range(0, modulus, 4093)
        for residue in residues:
            xhat = residue * conductor % modulus
            for target in targets:
                m = (target - xhat) * inv_modulus % conductor
                lift = xhat + m * modulus
                require(lift % modulus == xhat, "lift preserves prefix")
                require(lift % conductor == target, "lift hits CRT target")
    print("PASS CRT freeness checks at (8,5) and sampled (19,12)")


def equidistribution_checks() -> None:
    for a, k, family in (
        (8, 5, {0, 1, 3}),
        (8, 5, set(range(13))),
        (19, 12, {0, 1, 7, 19, 311}),
    ):
        modulus = 1 << a
        conductor = abs(3**k - modulus)
        count = sum(
            1
            for residue in range(modulus)
            if (residue * conductor % modulus) % conductor in family
        )
        # |count - |F|*2^A/D| < |F|, checked after clearing D.
        require(abs(count * conductor - len(family) * modulus)
                < len(family) * conductor,
                f"strict O(|F|) census bound at {(a, k)}")
    print("PASS exact equidistribution error bounds")


def seed_one_checks() -> None:
    for a, k in ((8, 5), (19, 12)):
        conductor = abs(3**k - 2**a)
        word = [(i + 1) % 2 for i in range(a)]  # 1,0,1,0,...
        residue = cylinder_residue(word)
        xhat = residue * conductor % (1 << a)
        require(residue == 1, f"seed-one residue at {(a, k)}")
        require(xhat == conductor, f"seed-one canonical numerator at {(a, k)}")
        require(gcd(xhat, conductor) == conductor,
                f"seed-one full nonunit gcd at {(a, k)}")
    print("PASS seed-one nonunit witness at all standard rungs with A<=26")


def prefix_rule_countermodel() -> None:
    """Attack clauses (e)--(f)'s claimed exhaustive dichotomy.

    At (A,K)=(8,5), one fixed prefix-determined rule sends the canonical
    numerator to residue w_0 modulo D.  It therefore lands in F={0,1} for
    every word while its selected residue recovers a prefix bit.  A second
    reading with the unit family F={1} makes membership itself the nonconstant
    predicate w_0=1.  Neither rule is the existential statement of (a) or the
    canonical lift of (d), and neither reads a tail.
    """
    a, k = 8, 5
    modulus = 1 << a
    conductor = abs(3**k - modulus)  # 13
    inv_modulus = pow(modulus, -1, conductor)
    in_family = []
    noncanonical = 0
    for mask in range(modulus):
        word = bits(mask, a)
        residue = cylinder_residue(word)
        xhat = residue * conductor % modulus
        target = word[0]
        m = (target - xhat) * inv_modulus % conductor
        lift = xhat + m * modulus
        require(lift % modulus == xhat, "countermodel is a lift")
        require(lift % conductor == target, "countermodel target residue")
        require(lift % conductor in {0, 1},
                "countermodel always lands in its two-point family")
        membership = lift % conductor == 1
        require(membership == (word[0] == 1),
                "membership equals a nonconstant prefix predicate")
        in_family.append(membership)
        noncanonical += lift != xhat
    require(any(in_family) and not all(in_family),
            "countermodel membership is nonconstant")
    require(noncanonical > 0, "countermodel is genuinely noncanonical")
    print(
        "COUNTEREXAMPLE clauses (e)-(f): at (8,5), a fixed "
        "prefix-determined lift always lands in {0,1} and its residue is "
        "w_0; for the unit subfamily {1}, membership is w_0=1 "
        f"({sum(in_family)}/{modulus} prefixes; no tail read)"
    )


def mutation_tests(
    plus: set[int],
    count_word: int,
    sample_twist_lhs: int,
    sample_x19: int,
) -> None:
    expect_failure(
        "census changed by one",
        lambda: require(count_word == EXPECTED_COUNT + 1,
                        "mutated census constant"),
    )
    expect_failure(
        "two sheets forced to overlap",
        lambda: require(plus.isdisjoint(plus), "mutated sheet identity"),
    )
    expect_failure(
        "coherence sign flipped",
        lambda: require(
            sample_twist_lhs
            == pow(3, 5 - 12, 1 << 8) * sample_x19 % (1 << 8),
            "mutated coherence sign",
        ),
    )


def main() -> None:
    print(f"PIN {PIN}")
    require(D == 7153, "conductor")
    require(factor(D) == {23: 1, 311: 1}, "factorization 7153=23*311")
    plus, minus, family = two_sheet_family()
    print("PASS D=7153=23*311, ord_D(2)=1705, |F|=3410, sheets disjoint")

    count_word, coherence_cells = word_route(family)
    print(
        f"PASS word route: {count_word}/{MOD}; "
        f"{coherence_cells} exhaustive coherence cells"
    )
    count_residue = residue_route(family)
    print(f"PASS residue route (no words): {count_residue}/{MOD}")
    require(count_word == count_residue == EXPECTED_COUNT,
            "independent census agreement")

    small_simulation_bijections()
    freeness_checks()
    equidistribution_checks()
    seed_one_checks()
    prefix_rule_countermodel()

    sample_mask = 1
    word = bits(sample_mask, A)
    x19 = cylinder_residue(word) * D % MOD
    x8 = cylinder_residue(word[:8]) * abs(2**8 - 3**5) % (1 << 8)
    mutation_tests(plus, count_word, x8, x19)
    print("LOT_A_RESULT: arithmetic clauses reproduced; clauses (e)-(f) "
          "refuted-as-stated by an explicit prefix-only lift rule")


if __name__ == "__main__":
    main()
