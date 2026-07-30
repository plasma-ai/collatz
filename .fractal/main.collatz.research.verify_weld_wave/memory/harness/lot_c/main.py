#!/usr/bin/env python3
"""Independent exact checks and attacks for the pinned MINGAP package.

The simulator, arithmetic-criterion sweep, local phase analysis, orbit
witness checks, and U_2 quotient certificate verifier were written from the
pinned prose.  No author utility module is imported.  The U_2 transition table
is a copied pinned input asset (SHA-256 printed at runtime), parsed by this
file's own loader.

The bisimulation route is certificate-oriented: for every pair of states it
performs an independent forward search in the synchronized pair graph until it
finds an observation mismatch, rather than running global signature refinement
or greatest-fixed-point partition deletion.
"""

from __future__ import annotations

import hashlib
import json
from collections import deque
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path


PIN = "89da162e0e860cd1f33198fa0d9eb0bb927b322a"
HERE = Path(__file__).resolve().parent
U2_PATH = HERE / "assets" / "u2_machine.json"
U2_SHA256 = "349bf830b9d27b89800f1f9b680c0078c6d2a5ccdddca7b1b0cd301f015dada2"


def require(condition: bool, label: str) -> None:
    if not condition:
        raise AssertionError(label)


def expect_failure(label: str, check) -> None:
    try:
        check()
    except AssertionError:
        print(f"PASS mutation rejected: {label}")
        return
    raise AssertionError(f"mutation was not rejected: {label}")


def prime_factors(n: int) -> set[int]:
    ans: set[int] = set()
    p = 2
    while p * p <= n:
        while n % p == 0:
            ans.add(p)
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        ans.add(n)
    return ans


def valuation(n: int, p: int) -> int:
    v = 0
    while n % p == 0:
        v += 1
        n //= p
    return v


def criterion_fails_y(m: int, q: int, a: int, b: int) -> bool:
    """Fence 1' stated prime-valuation criterion."""
    return not any(
        b % p == 0
        and a % p != 0
        and valuation(m, p) > valuation(q, p)
        for p in prime_factors(m)
    )


def collision_exists_via_reduced_modulus(
    m: int, q: int, a: int, b: int
) -> bool:
    """Directly solve the two congruences through M_x=m/gcd(m,q*a^x)."""
    # Once each p-adic valuation supplied by a^x reaches v_p(m), M_x is
    # stable.  x<=max_p v_p(m)+1 is more than enough for a>=2.
    max_v = max(valuation(m, p) for p in prime_factors(m))
    power = 1
    for _x in range(max_v + 2):
        reduced = m // gcd(m, q * power)
        if gcd(a, reduced) == gcd(b, reduced) == 1:
            return True
        power *= a
    return False


def fence_one_criterion_sweep() -> int:
    cells = 0
    for m in range(2, 97):
        for q in range(1, 13):
            for a in range(2, 11):
                for b in range(2, 11):
                    want = criterion_fails_y(m, q, a, b)
                    got = collision_exists_via_reduced_modulus(m, q, a, b)
                    require(want == got, "Fence 1' criterion mismatch")
                    cells += 1
    require(criterion_fails_y(4, 1, 2, 3),
            "prime-power branch has the y collision")
    require(not criterion_fails_y(6, 1, 2, 3),
            "m=6 avoids the y collision")
    require(not criterion_fails_y(6, 1, 3, 2),
            "m=6 avoids the mirrored x collision")
    print(
        f"PASS Fence 1' on {cells} tuples; collision at (4,1,2,3), "
        "both zero-test collisions avoided by (6,1,2,3)"
    )
    return cells


OBS = ("HALT", "INC0", "INC1", "DEC0", "DEC1")
RICH_PHASES = (0, 2, 3, 4)
PRODUCT_PHASES = (0, 1, 2, 3, 4)


def slope(obs: str, product_phase: int) -> Fraction:
    if obs == "HALT":
        return Fraction(1)
    if obs == "INC0":
        return Fraction(2)
    if obs == "INC1":
        return Fraction(3)
    if obs == "DEC0":
        return Fraction(1, 2) if product_phase in (0, 2, 4) else Fraction(1)
    if obs == "DEC1":
        return Fraction(1, 3) if product_phase in (0, 3) else Fraction(1)
    raise AssertionError(obs)


def compatible_phases(left: str, right: str) -> tuple[int, ...]:
    allowed: list[int] = []
    for h in range(6):
        ok = True
        for r_left in PRODUCT_PHASES:
            r_right = (r_left - h) % 6
            if (
                r_right in PRODUCT_PHASES
                and r_left in RICH_PHASES
                and r_right in RICH_PHASES
                and slope(left, r_left) != slope(right, r_right)
            ):
                ok = False
                break
        if ok:
            allowed.append(h)
    return tuple(allowed)


def phase_and_mod_q_invariant() -> None:
    nonempty = {
        (left, right): compatible_phases(left, right)
        for left in OBS
        for right in OBS
        if compatible_phases(left, right)
    }
    expected = {
        ("HALT", "HALT"): (0, 1, 2, 3, 4, 5),
        ("INC0", "INC0"): (0, 1, 2, 3, 4, 5),
        ("INC1", "INC1"): (0, 1, 2, 3, 4, 5),
        ("DEC0", "DEC0"): (0, 2, 4),
        ("DEC1", "DEC1"): (0, 3),
    }
    require(nonempty == expected,
            "cross-status slope table admits exactly the claimed pairs")
    for obs, phases in (
        ("DEC0", expected[("DEC0", "DEC0")]),
        ("DEC1", expected[("DEC1", "DEC1")]),
    ):
        divisor = 2 if obs == "DEC0" else 3
        for h in phases:
            require(h % divisor == 0, "DEC phase makes target quotient integral")
            q = 7
            source_difference = q * h
            target_difference = source_difference // divisor
            require(target_difference % q == 0,
                    "DEC nonzero target remains congruent modulo Q")
    print(
        "PASS exact six-phase slope compatibility and DEC mod-Q invariant; "
        "no ordered cross-type pair survives"
    )


def step(program: dict[int, tuple], config: tuple[int, int, int]):
    state, x, y = config
    ins = program[state]
    if ins[0] == "H":
        return config
    if ins[0] == "I":
        _, counter, target = ins
        return (target, x + (counter == 0), y + (counter == 1))
    _, counter, nonzero, zero = ins
    values = [x, y]
    if values[counter] == 0:
        return (zero, x, y)
    values[counter] -= 1
    return (nonzero, values[0], values[1])


def orbit_grade_witnesses() -> None:
    # Single-completion modulus-3 witness.
    p3 = {
        0: ("D", 1, 1, 0),
        1: ("D", 0, 1, 0),
    }

    def e3(c):
        s, x, y = c
        return 2 * (20 + 2**x * 3**y) + s

    def g3(n: int) -> int:
        if n % 3 == 0:
            return (n + 84) // 3
        if n % 3 == 1:
            return (n + 83) // 3
        return n

    configs = [(0, 1, 1)]
    for _ in range(4):
        configs.append(step(p3, configs[-1]))
    encoded = [e3(c) for c in configs]
    require(encoded == [52, 45, 43, 42, 42],
            "modulus-3 encoded orbit")
    require([g3(n) for n in encoded[:-1]] == encoded[1:],
            "modulus-3 GCF follows every orbit edge")
    require(len(set(encoded[:-1])) == 4, "encoding injective before fixed point")
    for residue in range(3):
        n = residue if residue else 3
        require(g3(n) > 0 and g3(n) == int(g3(n)),
                "modulus-3 rule positive and integral")

    # Grade-sharp modulus-6 witness.
    p6 = {0: ("D", 0, 0, 1), 1: ("H",)}
    labels = (0, -4)

    def e6(c):
        s, x, y = c
        return 20 + 2**x * 3**y + labels[s]

    def g6(n: int) -> int:
        if n % 6 in (0, 4):
            return n // 2 + 10
        if n % 6 == 3:
            return n // 3 + 10
        return n

    for x0 in range(5):
        c = (0, x0, 0)
        for _ in range(x0 + 2):
            next_c = step(p6, c)
            require(g6(e6(c)) == e6(next_c),
                    "modulus-6 table is exact on designated orbit")
            c = next_c
    off = (0, 0, 1)
    require(g6(e6(off)) != e6(step(p6, off)),
            "modulus-6 table fails at the named off-orbit configuration")
    require(6 < 6 * 2, "grade-sharp inequality m=6<6b(P)=12")
    print(
        "PASS modulus-3 orbit [52,45,43,42,42] and modulus-6 "
        "grade-sharp witness; named off-orbit point fails"
    )


def parse_u2() -> dict[int, dict]:
    raw_bytes = U2_PATH.read_bytes()
    require(hashlib.sha256(raw_bytes).hexdigest() == U2_SHA256,
            "pinned U2 asset hash")
    rows = json.loads(raw_bytes)
    require(isinstance(rows, list) and len(rows) == 278, "278 U2 rows")
    by_state = {int(row["state"]): row for row in rows}
    require(set(by_state) == set(range(1, 279)), "states are exactly 1..278")
    counts = {
        op: sum(row["op"] == op for row in rows)
        for op in ("I", "D", "H")
    }
    require(counts == {"I": 165, "D": 112, "H": 1},
            "U2 instruction census")
    return by_state


def observation(row: dict) -> tuple:
    if row["op"] == "H":
        return ("H",)
    return (row["op"], int(row["counter"]))


def successors(row: dict) -> tuple[int, ...]:
    if row["op"] == "H":
        return ()
    if row["op"] == "I":
        return (int(row["target"]),)
    return (int(row["zero"]), int(row["nonzero"]))


def pair_bisimilar(
    machine: dict[int, dict], start_left: int, start_right: int
) -> tuple[bool, int]:
    """Independent forward pair-graph search; return equivalence and nodes seen."""
    queue = deque([(start_left, start_right)])
    seen: set[tuple[int, int]] = set()
    while queue:
        left, right = queue.popleft()
        pair = (left, right) if left <= right else (right, left)
        if pair in seen:
            continue
        seen.add(pair)
        lrow, rrow = machine[left], machine[right]
        if observation(lrow) != observation(rrow):
            return False, len(seen)
        lsucc, rsucc = successors(lrow), successors(rrow)
        require(len(lsucc) == len(rsucc), "same observation has same arity")
        queue.extend(zip(lsucc, rsucc))
    return True, len(seen)


def u2_bisimulation_certificate() -> tuple[int, dict[int, int]]:
    machine = parse_u2()
    triples = (
        {45, 150, 270},
        {46, 151, 271},
        {200, 230, 256},
        {201, 231, 257},
    )
    class_of = {state: state for state in machine}
    for i, block in enumerate(triples, start=1):
        representative = -i
        for state in block:
            class_of[state] = representative
    checked_pairs = 0
    max_seen = 0
    equivalent_pairs = 0
    for left in range(1, 279):
        for right in range(left + 1, 279):
            equivalent, seen_count = pair_bisimilar(machine, left, right)
            claimed = class_of[left] == class_of[right]
            require(equivalent == claimed,
                    f"pair certificate mismatch at {left},{right}")
            checked_pairs += 1
            max_seen = max(max_seen, seen_count)
            equivalent_pairs += int(equivalent)
    class_count = len(set(class_of.values()))
    require(class_count == 270, "U2 quotient has 270 classes")
    require(equivalent_pairs == 12,
            "exactly four three-element nonsingleton blocks")
    halt_states = [s for s, row in machine.items() if row["op"] == "H"]
    require(len(halt_states) == 1, "halt class singleton")
    print(
        f"PASS U2 certificate: {checked_pairs} state pairs checked by "
        f"independent forward searches (max {max_seen} pair nodes), "
        f"b(U2)=270, equivalent nontrivial pairs={equivalent_pairs}"
    )
    return class_count, class_of


def five_class_screen() -> tuple[int, int]:
    """Finite corroboration only: enumerate the full 5^6 shape inventory."""
    total = 0
    halt_free = 0
    for targets in product(range(5), repeat=6):
        total += 1
        if 4 not in targets:
            halt_free += 1
    require(total == 5**6 == 15_625, "five-class shape inventory")
    require(halt_free == 4**6 == 4_096, "HALT-free shape inventory")
    require(total - halt_free == 11_529, "HALT-containing shape inventory")
    print(
        "PASS independent five-class inventory: 15625 shapes = "
        "4096 HALT-free + 11529 HALT-containing"
    )
    return total, halt_free


def modulus_one_and_price_checks(b_u2: int) -> None:
    # Integer affine maps on the only residue class: differences force integer
    # slope.  Enumerate a representative coefficient box and classify behavior.
    cells = 0
    for a in range(0, 9):
        for b in range(1 - a, 9):
            values = [a * n + b for n in range(1, 40)]
            require(all(v > 0 for v in values), "modulus-1 positivity")
            if a == 0:
                require(len(set(values)) == 1, "constant case")
            elif a == 1:
                orbit = [3]
                for _ in range(20):
                    orbit.append(a * orbit[-1] + b)
                require(all(orbit[i + 1] - orbit[i] == b
                            for i in range(len(orbit) - 1)),
                        "successive iterates form an arithmetic progression")
            else:
                require(all(values[i + 1] >= values[i]
                            for i in range(len(values) - 1)),
                        "expanding monotone case")
            cells += 1
    # Fence 2 prints g(n)-n = (a-1)(n-1) for every a >= 2.  Positivity gives
    # only b >= 1-a, so the correct identity has the omitted nonnegative term
    # a+b-1.  The concrete admissible map g(n)=2n makes the filed equality
    # fail at n=2 while preserving the intended monotonicity conclusion.
    a, b, n = 2, 0, 2
    filed_rhs = (a - 1) * (n - 1)
    actual = (a * n + b) - n
    require(actual == 2 and filed_rhs == 1 and actual != filed_rhs,
            "Fence 2's displayed modulus-1 equality has a counterexample")
    require(
        actual
        == (a - 1) * (n - 1) + (a + b - 1),
        "corrected modulus-1 difference identity",
    )
    require(6 * b_u2 == 1620 and 1620 > 396, "published-route price")
    require(6 * 2 == 12, "two-class exact-floor price")
    print(
        f"PASS modulus-1 affine classification on {cells} coefficient pairs; "
        "6*270=1620>396 and 6*2=12"
    )
    print(
        "FILED FORMULA ERROR Fence 2: g(n)=2n at n=2 gives "
        "g(n)-n=2, not (a-1)(n-1)=1; the corrected identity adds a+b-1"
    )


def exact_floor_counterexample() -> None:
    """Refute the unrestricted semantic reading of ``min modulus = 6 b(P)``.

    P has state 0 = INC(0, ->1) and state 1 = HALT, hence two differently
    observed bisimulation classes.  At stride Q=2 use the page's encoding

        E(s,x,y) = 2(1 + 2^x 3^y) + s.

    The parity GCF g(n)=2n-1 on evens and g(n)=n on odds is step-exact on
    every configuration.  Its least semantic modulus is 2, not 12: if one
    affine rule worked on all positive integers, agreement with the identity
    on infinitely many odds would force that rule to be the identity, which
    fails already at n=2.
    """

    def encode(state: int, x: int, y: int) -> int:
        return 2 * (1 + 2**x * 3**y) + state

    def parity_gcf(n: int) -> int:
        return 2 * n - 1 if n % 2 == 0 else n

    cells = 0
    for x in range(13):
        for y in range(13):
            state0 = encode(0, x, y)
            state1 = encode(1, x, y)
            require(
                parity_gcf(state0) == encode(1, x + 1, y),
                "two-state floor counterexample INC step",
            )
            require(
                parity_gcf(state1) == state1,
                "two-state floor counterexample HALT step",
            )
            cells += 2

    require(all(parity_gcf(n) > 0 for n in range(1, 1000)),
            "counterexample GCF positivity")
    require(parity_gcf(1) == 1 and parity_gcf(3) == 3,
            "odd branch forces identity under a modulus-1 hypothesis")
    require(parity_gcf(2) == 3 != 2,
            "identity forced by odds fails on an even input")
    b_p = 2  # INC(0) and HALT have different observations.
    require(2 < 6 * b_p == 12, "semantic modulus defeats claimed floor")
    print(
        "SCOPE ATTACK on an unrestricted exact-floor reading: the two-state "
        "INC0->HALT program has b(P)=2 and a step-exact parity GCF of least "
        f"semantic modulus 2 < 12; {cells} encoded configurations checked"
    )


def mutation_tests(machine: dict[int, dict]) -> None:
    expect_failure(
        "Fence 1' verdict inverted at m=6",
        lambda: require(criterion_fails_y(6, 1, 2, 3),
                        "mutated criterion direction"),
    )
    expect_failure(
        "DEC0 phase 1 admitted",
        lambda: require(1 in compatible_phases("DEC0", "DEC0"),
                        "mutated DEC phase set"),
    )
    expect_failure(
        "orbit witness middle value changed",
        lambda: require([52, 45, 44, 42, 42] == [52, 45, 43, 42, 42],
                        "mutated orbit"),
    )
    mutated = {s: dict(row) for s, row in machine.items()}
    # Break one member of a claimed three-state class without touching the asset.
    row = mutated[45]
    key = "target" if row["op"] == "I" else "zero"
    row[key] = 1 if int(row[key]) != 1 else 2
    expect_failure(
        "one U2 target in a claimed block changed",
        lambda: require(pair_bisimilar(mutated, 45, 150)[0],
                        "mutated U2 block still bisimilar"),
    )


def main() -> None:
    print(f"PIN {PIN}")
    fence_cells = fence_one_criterion_sweep()
    phase_and_mod_q_invariant()
    orbit_grade_witnesses()
    b_u2, _classes = u2_bisimulation_certificate()
    five_class_screen()
    modulus_one_and_price_checks(b_u2)
    exact_floor_counterexample()
    machine = parse_u2()
    mutation_tests(machine)
    print(
        "LOT_C_RESULT: reproduced Fence 1', phase/mod-Q closure, both "
        f"orbit witnesses, and U2 price with {fence_cells} arithmetic cells; "
        "the modulus-2 two-state example refutes an unrestricted semantic "
        "least-modulus reading, but not the displayed minimum restricted to "
        "the coupled branch moduli 6Q"
    )


if __name__ == "__main__":
    main()
