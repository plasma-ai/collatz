"""Exact checks for L546's excess identity and its two floors.

Clause (d) says 2^D = (x_0/x_g) prod_{i<g} (1 + 1/(3 x_i)), with D = E - g
log2 3.  Everything here is integer or Fraction arithmetic: the identity is
checked in cross-multiplied integer form, so no logarithm and no float ever
enters a verdict.
"""

from __future__ import annotations

from fractions import Fraction


class IdentityError(RuntimeError):
    """A window falsifying clause (d), (e) or (f)."""


def require(condition: bool, detail: str) -> None:
    """An optimization-immune check (explicit raise, never assert)."""
    if not condition:
        raise IdentityError(detail)


def orbit_of(x0: int, word: tuple[int, ...], step) -> list[int]:
    """Replay x_0, ..., x_{g-1}, verifying the recorded word as it goes."""
    orbit = []
    x = x0
    for valuation in word:
        orbit.append(x)
        x, observed = step(x)
        require(observed == valuation, f"word replay mismatch at x0={x0}")
    return orbit


def inspect_identity(window, step, counters: dict[str, int]) -> Fraction:
    """Check (d), (e), (f) on one returned window; return its run mass."""
    j, x0, xg, word = window.j, window.x0, window.xg, window.word
    g, E = window.g, window.E
    orbit = orbit_of(x0, word, step)

    # (d) 3^g x_0 prod(3 x_i + 1) == 2^E x_g prod(3 x_i), cross-multiplied.
    numerator_product = 1
    denominator_product = 1
    tail_product = 1
    run_mass = Fraction(0)
    for index, x in enumerate(orbit):
        numerator_product *= 3 * x + 1
        denominator_product *= 3 * x
        run_mass += Fraction(1, x)
        if index:
            tail_product *= x
    tail_product *= xg
    require(
        numerator_product == (1 << E) * tail_product,
        f"telescoping product fails: j={j}, x0={x0}",
    )
    require(
        3**g * x0 * numerator_product == (1 << E) * xg * denominator_product,
        f"excess identity fails: j={j}, x0={x0}",
    )
    counters["excess identities"] += 1

    # (d) corollary: 2^D > x_0/x_g pointwise, hence L341(i)'s pin.
    two_to_D = Fraction(1 << E, 3**g)
    require(two_to_D > Fraction(x0, xg), f"sharp pin fails: j={j}, x0={x0}")
    require(2 ** (E + 1) > 3**g, f"L341(i) pin fails: j={j}, x0={x0}")
    counters["pointwise pins"] += 1

    # (e) the rational criterion agrees with the integer expensiveness test.
    tax = Fraction(numerator_product, denominator_product)
    require(
        (two_to_D >= 4) == (tax * Fraction(x0, xg) >= 4),
        f"run-mass criterion disagrees with 2^D: j={j}, x0={x0}",
    )
    if two_to_D >= 4:
        require(tax > 2, f"(e) product bound fails: j={j}, x0={x0}")
        require(run_mass > Fraction(207, 100), f"(e) run mass fails: j={j}, x0={x0}")
    counters["run-mass criteria"] += 1

    # (f) the geometric floor, in integer form 3^t (x_i + 1) >= 2^t (x_g + 1).
    for index, x in enumerate(orbit):
        distance = g - index
        require(
            3**distance * (x + 1) >= 2**distance * (xg + 1),
            f"geometric floor fails: j={j}, x0={x0}, i={index}",
        )
        require(x >= 3, f"orbit value below 3: j={j}, x0={x0}, i={index}")
    counters["geometric floors"] += 1

    return run_mass


def ln2_lower_bound(terms: int = 4) -> Fraction:
    """Strict rational lower bound for ln 2 from 2 artanh(1/3), all terms > 0."""
    return 2 * sum(
        (Fraction(1, (2 * k + 1) * 3 ** (2 * k + 1)) for k in range(terms)),
        Fraction(0),
    )


def identity_gap_floor(j: int, dip_exponent: int = 0) -> int:
    """Least gap compatible with D >= 2 under clauses (e) and (f).

    Bounds every factor of clause (e)'s product below by the geometric floor,
    the constant floor 3, the optional dip floor 2^dip_exponent, and
    x_0 >= 2^j for the leading factor.  The bound increases with g, so the
    least g at which it passes 2 is a valid floor.
    """
    dip = 1 << dip_exponent
    block_top = (1 << j) + 1
    bound = 1 + Fraction(1, 3 * (1 << j))
    g = 1
    while bound <= 2:
        geometric = Fraction(2, 3) ** g * block_top - 1
        least = max(3, dip, -((-geometric.numerator) // geometric.denominator))
        bound *= 1 + Fraction(1, 3 * least)
        g += 1
        require(g < 10**6, f"gap-floor search runaway at j={j}")
    return g


def clause_a_gap_floor(j: int) -> int:
    """Least gap admitted by clause (a): (3/2)^g > (4/3) 2^(j-1) + 3."""
    target = Fraction(4, 3) * (1 << (j - 1)) + 3
    g = 1
    while Fraction(3**g, 1 << g) <= target:
        g += 1
    return g
