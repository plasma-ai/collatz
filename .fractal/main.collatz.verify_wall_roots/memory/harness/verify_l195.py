#!/usr/bin/env python3
"""Independent exact-arithmetic attacks on frozen claim L195.

This is a verifier of the frozen artifact at commit
5a653c701af5d55cf8c7e46b001febf8b2d43c72.  It exits zero exactly when
the independently recomputed facts printed below are present, including the
two statement-level defects found by Legs B/C/D.  A corrected artifact should
therefore make this frozen-pin verifier fail rather than silently turn green.

No floating-point value is created by this verifier.  Leg D reproduces the
author's ``Random.random() < 0.5`` branch using the equivalent integer
comparison on the two underlying MT19937 words.
"""

from __future__ import annotations

import argparse
import ast
import importlib.util
import random
import sys
from fractions import Fraction
from pathlib import Path

PIN = "5a653c701af5d55cf8c7e46b001febf8b2d43c72"
FORMS = ((1, 0), (1, 1), (1, -1), (1, 3), (3, 1))


def nu2_division(n: int) -> int:
    """Compute nu2 by repeated exact division, not the author's bit trick."""
    if n == 0:
        raise ValueError("nu2(0)")
    n = abs(n)
    out = 0
    while n % 2 == 0:
        n //= 2
        out += 1
    return out


def affine_window(x0: int, k: int, m: int) -> dict[str, object]:
    """Obtain a T-window without iterating T.

    At depth i, ``2^i*x_i = A*x0 + cp``.  The parity is read from bit i of
    that numerator, and the affine pair is composed.  Thus this route uses
    affine composition rather than either author's forward orbit-list route.
    """
    if x0 < 1 or k < 0 or m < 0:
        raise ValueError("expected x0 >= 1, k >= 0, m >= 0")
    a = 1
    cp = 0
    odd_count = 0
    word: list[int] = []
    states: list[int] = []
    for i in range(k):
        numerator = a * x0 + cp
        scale = 1 << i
        if numerator % scale:
            raise AssertionError(("affine divisibility", x0, k, i))
        xi = numerator // scale
        states.append(xi)
        odd = xi % 2
        word.append(odd)
        if odd:
            a *= 3
            cp = 3 * cp + scale
            odd_count += 1
    numerator = a * x0 + cp
    scale = 1 << k
    if numerator % scale:
        raise AssertionError(("endpoint divisibility", x0, k))
    xk = numerator // scale
    endpoint_singular = any(
        c * x0 + b == 0 or c * xk + b == 0 for c, b in FORMS
    )
    d = (
        None
        if endpoint_singular
        else tuple(
            nu2_division(c * xk + b) - nu2_division(c * x0 + b)
            for c, b in FORMS
        )
    )
    modulus = 1 << m
    return {
        "o": odd_count,
        "D": d,
        "h0": x0 % modulus,
        "h1": xk % modulus,
        "cp": cp,
        "x_end": xk,
        "word": tuple(word),
        "states": tuple(states) + (xk,),
    }


def load_author(pin_tree: Path):
    tools_tree = pin_tree / "tools"
    sys.path.insert(0, str(tools_tree))
    source = (
        pin_tree
        / "math/wall/wallb/d2_d3/L195_instrument_crosscheck/evidence/main.py"
    )
    spec = importlib.util.spec_from_file_location("frozen_l195_author", source)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot import {source}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def fields(v: dict[str, object]) -> tuple[object, ...]:
    return (v["o"], tuple(v["D"]), v["h0"], v["h1"])


def leg_a(author) -> None:
    """Structurally disjoint affine-composition reproduction."""
    rng = random.Random(0x195A11)
    cases: list[tuple[int, int, int]] = []
    bit_sizes = (9, 31, 65, 129, 203, 257, 333)
    moduli = (0, 2, 4)
    for i in range(384):
        bits = bit_sizes[rng.randrange(len(bit_sizes))]
        x0 = (1 << bits) | rng.getrandbits(bits)
        if rng.getrandbits(1):
            x0 += 1
        k = rng.randrange(131)
        m = moduli[rng.randrange(len(moduli))]
        cases.append((x0, k, m))
    for j in (2, 3, 4, 5, 8, 16, 31, 64, 127, 202, 257, 333):
        starts = (
            1 << j,
            (1 << j) - 1,
            (1 << j) + 1,
            3 * (1 << j) - 1,
            3 * (1 << j) + 1,
        )
        for x0 in starts:
            for k in (0, 1, 2, min(j, 130), min(j + 3, 130)):
                cases.append((x0, k, moduli[(j + k) % len(moduli)]))
    for x0 in range(2, 65):
        for k in (1, 2, 7, 19, 40):
            cases.append((x0, k, moduli[(x0 + k) % len(moduli)]))

    compared = 0
    endpoint_singular = 0
    max_bits = 0
    max_k = 0
    first_good: tuple[dict[str, object], dict[str, object]] | None = None
    for x0, k, m in cases:
        independent = affine_window(x0, k, m)
        if x0 == 1 or independent["x_end"] == 1:
            endpoint_singular += 1
            continue
        frozen = author.window_data(x0, k, author.U_PRIMARY, m)
        if fields(independent) != fields(frozen):
            raise AssertionError(
                ("MATCH-EXACT failure", x0, k, m, independent, frozen)
            )
        if independent["cp"] != frozen["cp"]:
            raise AssertionError(("cp mismatch", x0, k, m))
        if (independent["x_end"] << k) != 3 ** independent["o"] * x0 + independent[
            "cp"
        ]:
            raise AssertionError(("endpoint identity", x0, k, m))
        if first_good is None:
            first_good = (independent, frozen)
        compared += 1
        max_bits = max(max_bits, x0.bit_length())
        max_k = max(max_k, k)

    if first_good is None:
        raise AssertionError("empty comparison corpus")
    independent, frozen = first_good
    mutated = dict(frozen)
    mutated["o"] = int(mutated["o"]) + 1
    if fields(independent) == fields(mutated):
        raise AssertionError("negative control failed to detect a wrong odd count")
    if max_bits <= 201:
        raise AssertionError(("fresh corpus failed to exceed author reach", max_bits))

    print("LEG A PASS: affine-composition evaluator MATCH-EXACT")
    print(
        f"  compared={compared}; endpoint-singular-excluded={endpoint_singular}; "
        f"max_start_bits={max_bits}; max_k={max_k}"
    )
    print(
        "  DISJOINTNESS: frozen evaluators build forward orbit lists; this leg "
        "composes 2^i*x_i=A_i*x0+cp_i and obtains x_k by exact division."
    )
    print(
        "  WOULD_FAIL_IF: any (x0,k,m) gives a different (o,D,h0,h1), cp, "
        "or endpoint identity; the o+1 negative control is detected."
    )


def independent_s1(x: int, p: int, q: int) -> int:
    """Largest K by monotone binary search on the defining integer predicate."""
    if x < 1 or p < 1 or q < 1:
        raise ValueError("positive arguments required")
    xp = x**p

    def holds(k: int) -> bool:
        return (1 << (k * q)) <= xp

    hi = 1
    while holds(hi):
        hi *= 2
    lo = 0
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if holds(mid):
            lo = mid
        else:
            hi = mid
    return lo


def leg_b(author) -> None:
    rates = ((1, 2), (1, 1), (2, 1), (2, 3), (7, 13), (17, 5))
    xs = list(range(1, 301))
    for j in (1, 2, 3, 17, 64, 127, 200, 333):
        xs.extend((1 << j, (1 << j) - 1, (1 << j) + 1))
    checked = 0
    equality_boundaries = 0
    for p, q in rates:
        for x in xs:
            expected = independent_s1(x, p, q)
            got = author.s1_window(x, p, q)
            if got != expected:
                raise AssertionError(("s1 mismatch", x, p, q, expected, got))
            xp = x**p
            if (1 << (got * q)) == xp:
                equality_boundaries += 1
            if not ((1 << (got * q)) <= xp < (1 << ((got + 1) * q))):
                raise AssertionError(("s1 boundary inequalities", x, p, q, got))
            checked += 1

    s2_value = author.s2_window(3, Fraction(1, 3))
    s2a_value = author.s2a_window(3, 5, Fraction(1, 3))
    if s2_value != Fraction(2, 3) or s2a_value != Fraction(17, 3):
        raise AssertionError(("unexpected exact s2 boundary", s2_value, s2a_value))
    if s2_value.denominator == 1 or s2a_value.denominator == 1:
        raise AssertionError("chosen s2/s2a counterexample unexpectedly integral")

    print("LEG B: s1 PASS; s2/s2a INTEGRALITY GAP CONFIRMED")
    print(
        f"  s1_cases={checked}; exact_power_boundaries={equality_boundaries}; "
        "binary-search route agrees at every case."
    )
    print(
        "  WITNESS: x=3, c=1/3 gives s2 k=2/3 and s2a(a=5) k=17/3, "
        "not a nonnegative integer window length; the pinned statement gives "
        "no c-integrality/domain fence."
    )
    print(
        "  WOULD_FAIL_IF: any s1 defining inequality disagrees, or the named "
        "s2 witness becomes an integer/raises under an explicit domain guard."
    )


def source_float_sites(path: Path) -> tuple[list[tuple[int, str]], list[int]]:
    source = path.read_text(encoding="utf-8")
    tree = ast.parse(source)
    constants: list[tuple[int, str]] = []
    random_calls: list[int] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            constants.append((node.lineno, repr(node.value)))
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr == "random"
        ):
            random_calls.append(node.lineno)
    return sorted(constants), sorted(random_calls)


def leg_c(author, pin_tree: Path) -> None:
    if not (2**84 < 3**53 and 3**306 < 2**485):
        raise AssertionError("integer enclosure witness failed")
    cap_raised = False
    try:
        author._cmp_L3_to_frac(author._POW_BIT_CAP + 1, 1)
    except OverflowError:
        cap_raised = True
    if not cap_raised:
        raise AssertionError("certified comparison returned at cap exhaustion")

    l195 = (
        pin_tree
        / "math/wall/wallb/d2_d3/L195_instrument_crosscheck/evidence/main.py"
    )
    l167 = (
        pin_tree
        / "math/g0_cycles/L167_marf_no_decrease_certificate/evidence/util/marf.py"
    )
    l195_constants, l195_random = source_float_sites(l195)
    l167_constants, l167_random = source_float_sites(l167)
    if l195_constants != [(258, "0.5")] or l195_random != [258]:
        raise AssertionError(
            ("frozen float-leak signature changed", l195_constants, l195_random)
        )
    if l167_constants or l167_random:
        raise AssertionError(("unexpected canonical float site", l167_constants))

    print("LEG C: REFUTATION CONFIRMED — float on a claim-bearing path")
    print("  enclosure witnesses PASS; fail-loud power cap raises OverflowError.")
    print(
        "  WITNESS: frozen L195 evidence/main.py:258 executes "
        "`rng.random() < 0.5` to choose each random-battery member."
    )
    print(
        "  This directly falsifies the statement clause `floats appear nowhere "
        "on a claim-bearing path`: the float branch selects the finite corpus "
        "whose 371 count and MATCH-EXACT result are claim content."
    )
    print(
        "  WOULD_FAIL_IF: the float literal/call disappears, moves, or the "
        "certified comparison returns instead of raising beyond its cap."
    )


def integer_random_lt_half(rng: random.Random) -> bool:
    """Exact integer emulation of CPython Random.random() < 1/2.

    Random.random forms a 53-bit numerator from 27 and 26 high bits of two
    successive MT19937 words.  This consumes the same two words but never
    creates the quotient.
    """
    a = rng.getrandbits(32) >> 5
    b = rng.getrandbits(32) >> 6
    numerator = (a << 26) | b
    return numerator < (1 << 52)


def leg_d(author) -> None:
    rng = random.Random(20260713)
    skipped: list[tuple[int, int, int, int, int, int]] = []
    clean_compared = 0
    for attempt in range(400):
        bits = rng.choice([8, 16, 30, 60, 120, 200])
        x0 = rng.getrandbits(bits) | (1 << bits) | 1
        if integer_random_lt_half(rng):
            x0 += 1
        k = rng.randrange(1, 65)
        m = rng.choice([0, 2, 4])
        independent = affine_window(x0, k, m)
        states = tuple(independent["states"])
        if 1 not in states:
            continue
        first_hit = states.index(1)
        endpoint = int(independent["x_end"])
        skipped.append((attempt, x0, k, m, first_hit, endpoint))
        if endpoint != 1:
            frozen = author.window_data(x0, k, author.U_PRIMARY, m)
            if fields(independent) != fields(frozen):
                raise AssertionError(
                    ("clean skipped mismatch", attempt, x0, k, m)
                )
            clean_compared += 1

    endpoint_one = sum(row[-1] == 1 for row in skipped)
    endpoint_two = sum(row[-1] == 2 for row in skipped)
    if (len(skipped), endpoint_one, endpoint_two, clean_compared) != (
        29,
        16,
        13,
        13,
    ):
        raise AssertionError(
            (
                "skip classification changed",
                len(skipped),
                endpoint_one,
                endpoint_two,
                clean_compared,
            )
        )
    witness = next(row for row in skipped if row[0] == 18)
    if witness != (18, 392, 37, 4, 20, 2):
        raise AssertionError(("named skip witness changed", witness))
    # At both endpoints, every U_PRIMARY form is nonzero.
    for c, b in FORMS:
        if c * witness[1] + b == 0 or c * witness[-1] + b == 0:
            raise AssertionError(("witness endpoint form vanishes", c, b))

    print("LEG D: OVERBROAD SKIP WITNESS CONFIRMED")
    print(
        "  author_seed_attempts=400; skipped=29; endpoint_1=16; "
        "endpoint_2_clean=13; all 13 clean skipped windows also MATCH-EXACT."
    )
    print(
        "  WITNESS: attempt=18, x0=392, k=37, m=4, first internal hit of "
        "1 at index 20, endpoint x_k=2.  Because D reads endpoints only, "
        "u=x-1 is 391 initially and 1 finally; nu2(0) is never read."
    )
    print(
        "  WOULD_FAIL_IF: exact integer reconstruction does not give the "
        "29/16/13 split, or any allegedly clean witness has a vanishing "
        "endpoint form."
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--pin-tree",
        type=Path,
        default=Path(__file__).resolve().parents[2] / "tmp/pin_tree",
    )
    parser.add_argument(
        "--leg", choices=("a", "b", "c", "d", "all"), default="all"
    )
    args = parser.parse_args()
    pin_tree = args.pin_tree.resolve()
    author = load_author(pin_tree)
    try:
        displayed_pin_tree = pin_tree.relative_to(Path.cwd().resolve())
    except ValueError:
        displayed_pin_tree = Path("<external-pin-tree>")
    print(f"PIN: {PIN}")
    print(f"PIN_TREE: {displayed_pin_tree}")
    if args.leg in ("a", "all"):
        leg_a(author)
    if args.leg in ("b", "all"):
        leg_b(author)
    if args.leg in ("c", "all"):
        leg_c(author, pin_tree)
    if args.leg in ("d", "all"):
        leg_d(author)
    print("HARNESS VERDICT: frozen L195 is refuted-as-stated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
