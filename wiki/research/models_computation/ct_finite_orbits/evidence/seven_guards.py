"""Standalone author checks of premature-reset guard failures.

The small fixture executes literal clock-free counter rows. The narrow-source
fixture checks exact arithmetic at accelerated macro boundaries; its enormous
mask is a finite set of bit positions and its reserve is affine in M. No claim
about an individual-CT compiler or a smaller generator bound is inferred.
Only the standard library is used. Ordinary Python and python -O run the same
checks. ``run_checks`` returns the coverage report; ``main`` prints it.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from fractions import Fraction
from math import ceil, gcd, isqrt

M = 16
DEN = 16
C = M + 1
H = M.bit_length() - 1
A_RESERVE = 4 * (H + 2) * (M + 2)
BONUS = A_RESERVE * (DEN + 1)


@dataclass
class State:
    """The ten clock-free counters of the small literal fixture."""

    D: int
    Y: int
    Z: int
    W: int
    Q: int
    U: int
    V: int
    B: int
    K: int
    E: int


def require(condition: bool, message: str) -> None:
    """Fail identically under ordinary and optimized Python."""
    if not condition:
        raise RuntimeError(message)


def canonical(n: int, mask: int = 18, reserve: int | None = None) -> State:
    """Construct a positive-one canonical configuration."""
    require(mask >= M and mask % 2 == 0, 'invalid canonical mask')
    return State(
        n,
        C,
        (mask - M) // 2,
        0,
        0,
        DEN - 1,
        0,
        0,
        2 * M + 1,
        A_RESERVE * n if reserve is None else reserve,
    )


def check_sector(s: State) -> None:
    """Check nonnegativity and the three intended sector invariants."""
    require(min(vars(s).values()) >= 0, 'negative counter')
    require(s.B + s.Y == C, 'I changed')
    require(s.K - s.Y - s.W - s.V == M, 'J changed')
    require(s.U + s.V == DEN - 1, 'R changed')


def acceptance(s: State) -> bool:
    """Test the common grow/restart endpoint guard, leaving Q unrestricted."""
    return (
        s.W == s.Y == s.V == 0
        and s.U == DEN - 1
        and s.B == C
        and s.K == M
        and s.Z >= 1
        and s.D >= 1
    )


def nonterminal_step(s: State) -> str | None:
    """Run one row other than grow or restart, using exact new reserve costs."""
    guards = [
        ('halve', s.W == 0 and s.Y >= 2 and s.K >= 2),
        (
            'scan',
            s.B >= M and s.K >= C and s.Z >= 1 and s.D >= 1 and s.U >= 1 and s.E >= 3,
        ),
        (
            'wrap',
            s.B >= M
            and max(C, DEN - 2) <= s.K
            and s.Z >= 1
            and s.D >= 1
            and s.U == 0
            and s.V == DEN - 1
            and max(0, 4 - DEN) <= s.E,
        ),
        ('mask', s.D == 0 and s.W >= 1 and s.Z >= 1 and s.B >= 1),
        ('restore', s.Z == 0 and s.W >= 1 and s.Q >= 1 and s.K >= 1),
    ]
    enabled = [name for name, valid in guards if valid]
    require(len(enabled) <= 1, 'ordinary rows overlap')
    if not enabled:
        return None
    name = enabled[0]
    mass = sum(vars(s).values())
    if name == 'halve':
        s.Y -= 2
        s.Z += 1
        s.B += 2
        s.K -= 2
        s.E += 1
    elif name == 'scan':
        s.D -= 1
        s.W += 1
        s.Q += 1
        s.U -= 1
        s.V += 1
        s.K += 2
        s.E -= 3
    elif name == 'wrap':
        s.D -= 1
        s.W += 1
        s.Q += 2
        s.U += DEN - 1
        s.V -= DEN - 1
        s.K += 2 - DEN
        s.E += DEN - 4
    elif name == 'mask':
        s.Y += 1
        s.Z -= 1
        s.B -= 1
        s.K += 1
    else:
        s.D += 1
        s.W -= 1
        s.Q -= 1
        s.K -= 1
        s.E += 2
    check_sector(s)
    require(sum(vars(s).values()) == mass, 'nongrow mass changed')
    return name


def to_acceptance(s: State) -> tuple[bool, int]:
    """Run ordinary rows until acceptance or halting in a finite fixture."""
    steps = 0
    while not acceptance(s):
        row = nonterminal_step(s)
        if row is None:
            return False, steps
        steps += 1
        require(steps < 1_000_000, 'finite fixture cutoff')
    return True, steps


def grow(s: State) -> None:
    """Apply one exact growth row."""
    require(acceptance(s) and s.Q >= 1, 'grow unavailable')
    s.D += 1
    s.Q -= 1
    s.E += BONUS
    check_sector(s)


def restart(s: State, *, relaxed: bool = False) -> None:
    """Apply restart, optionally dropping only the Q=0 requirement."""
    require(acceptance(s) and (relaxed or s.Q == 0) and s.E >= C, 'restart unavailable')
    mass = sum(vars(s).values())
    s.Y += C
    s.B -= C
    s.K += C
    s.E -= C
    check_sector(s)
    require(sum(vars(s).values()) == mass, 'restart changed mass')


def valuation_two(n: int) -> int:
    """Read the exponent of two in a positive integer."""
    require(n >= 1, 'positive input needed')
    return (n & -n).bit_length() - 1


def check_literal_boundary() -> dict[str, object]:
    """Check ordinary macros and literal repetitions of the relaxed-reset bank."""
    checked = 0
    for n in range(1, 129):
        for mask in range(M, 2 * M + 1, 2):
            s = canonical(n, mask, reserve=100_000)
            success, _ = to_acceptance(s)
            applicable = [
                r
                for r in range(mask.bit_length())
                if mask & (1 << r) and ((DEN + r) * n) % DEN == 0
            ]
            require(success == bool(applicable), 'ordinary macro applicability')
            if success:
                r = applicable[0]
                require(1 <= r <= 5, 'offset bound')
                target = ((DEN + r) * n) // DEN
                while s.Q:
                    grow(s)
                restart(s)
                require(target == s.D, 'ordinary multiplier')
                require(
                    M + (mask >> r) + 1 == s.Y + 2 * s.Z - 1,
                    'ordinary positive-one mask update',
                )
                require(
                    valuation_two(target) < valuation_two(n),
                    'ordinary macro did not lower v2',
                )
            checked += 1

    s = canonical(16)
    total_steps = 0
    for _ in range(4):
        old_n, old_e = s.D, s.E
        masks = []
        for slot in range(8):
            masks.append(s.Y + 2 * s.Z - 1)
            success, steps = to_acceptance(s)
            require(success, 'relaxed bank failed to reach an acceptance')
            total_steps += steps
            require(old_n == s.D, 'premature reset changed data')
            if slot < 7:
                require(s.Q > 0, 'premature restart did not bypass growth')
                restart(s, relaxed=True)
            else:
                require(old_n == s.Q, 'bank quotient is not N')
                while s.Q:
                    grow(s)
                    total_steps += 1
                restart(s)
        require(masks == [18, 26, 30, 32] * 2, 'mask bank changed')
        require(
            2 * old_n == s.D and s.Y + 2 * s.Z - 1 == 18,
            'bank did not return with doubled data',
        )
        require(old_e + (BONUS - 1) * old_n == s.E, 'reserve bank identity')
        require(s.E >= A_RESERVE * s.D, 'reserve did not sustain the next bank')
    return {
        'ordinary_macros': checked,
        'doubling_banks': 4,
        'literal_row_steps': total_steps,
        'final_data': s.D,
        'symbolic_mask_cycle': [18, 26, 30, 32, 18],
        'cycle_offsets': [1, 1, 1, 5],
    }


def check_source_parameters() -> tuple[
    int, int, int, int, tuple[int, int], tuple[int, ...]
]:
    """Check the complete finite scale inequalities of the halting fixture."""
    p, q, n, denominator = 5711, 5167, 15, 2
    rho, eta, bound = Fraction(21, 19), Fraction(11, 10000), Fraction(111, 100)
    require(
        all(value % k for value in (p, q) for k in range(2, isqrt(value) + 1)),
        'phase primes',
    )
    require(gcd(rho.numerator * rho.denominator, denominator) == 1, 'rho units')
    require(rho.denominator > 1 and rho - eta > 1, 'noninteger source ratio')
    upper = rho + 5 * eta
    require(upper < 1 + Fraction(1, 4 * denominator), 'source upper interval')
    require(upper - 1 < 2 * (rho - eta - 1), 'narrow source interval')
    theta = Fraction(p, q)
    require(rho - eta < theta < rho + eta, 'copy interval')
    d = denominator * p ** (n - 1) * q
    numerators = (denominator * p**n, 9 * q**n)
    root = Fraction(numerators[1], d)
    require(rho + eta < root < rho + 4 * eta, 'root interval')
    require(theta < root and rho + eta < bound, 'source order and ratio bound')
    coefficient_bound = ceil(2 * denominator * bound**n) + 1
    require(coefficient_bound > 9, 'root unit bound')
    pairs = [
        (u, j)
        for u in range(1, coefficient_bound + 1)
        for j in range(1 - n, 2)
        if (u, j) != (denominator, 0)
    ]
    delta = min(abs(Fraction(u, denominator) * rho**j - 1) for u, j in pairs)
    require(delta > 0, 'nonresonance')
    require(
        all(
            abs(Fraction(u, denominator) * (theta**j - rho**j)) < delta / 2
            for u, j in pairs
        ),
        'phase-ratio error',
    )
    epsilon = delta / 2
    width = ceil((upper - 1) / epsilon) + 3
    require(q > 2 * denominator * bound**n, 'phase-degree bound')
    require(
        min(p, q) > width * max(coefficient_bound, denominator), 'coefficient scale'
    )
    positions = tuple(m - d for m in numerators)
    ell, highest = positions
    require(0 < ell < highest and highest + 1 < 2 * ell, 'high source positions')
    require(Fraction(highest + 1, d) < upper - 1, 'malformed candidate bound')
    require(q ** (n + 1) > 2 * d, 'phase-count bound')
    require(epsilon * d >= width + 4, 'strengthened accepted-offset gap')
    require(highest - ell >= width + 4, 'strengthened genuine gap')
    return p, q, n, d, numerators, positions


def add_bit(mask: frozenset[int], position: int) -> frozenset[int]:
    """Add a power of two to a finite set of bit positions, with exact carry."""
    out = set(mask)
    while position in out:
        out.remove(position)
        position += 1
    out.add(position)
    return frozenset(out)


def plus_mask(
    mask: frozenset[int], positions: tuple[int, ...], shift: int
) -> frozenset[int]:
    """Compute M+floor(A/2**shift)+1 without expanding the integer mask."""
    out = frozenset(r - shift for r in mask if r >= shift)
    for position in positions:
        out = add_bit(out, position)
    return add_bit(out, 0)


def prime_valuation(value: int, prime: int) -> int:
    """Read one valuation of a positive integer."""
    require(value >= 1, 'positive value')
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def coefficient_nonnegative(pair: tuple[int, ...]) -> bool:
    """A sufficient exact nonnegativity test for an affine polynomial in M>=0."""
    return pair[0] >= 0 and pair[1] >= 0


def check_narrow_boundary() -> dict[str, object]:
    """Verify four repeatable banks in the actual narrow halting-source fixture."""
    p, q, n, d, numerators, positions = check_source_parameters()
    ell, highest = positions
    fixed = plus_mask(frozenset(positions), positions, ell)
    low = (1, highest - ell)
    require(fixed == frozenset((*positions, *low)), 'fixed sparse mask')
    require(plus_mask(fixed, positions, ell) == fixed, 'copy mask fixed point')
    require(1 < low[1] < ell, 'low positions')
    multiplier = 1 + p - q
    require(
        1 < multiplier < q < p and gcd(multiplier, p * q) == 1,
        'phase-preserving bank multiplier',
    )
    require(multiplier % 2 == 1 and d + 1 > q, 'parity and bonus scale')

    # a, L and b=q*a are affine polynomials in the unmaterialized integer M.
    a = (4 * (highest + 2), 8 * (highest + 2))
    bonus = tuple(value * (d + 1) for value in a)
    bank_coefficient = tuple(value * q for value in a)
    gap = (bonus[0] - bank_coefficient[0], bonus[1] - 1 - bank_coefficient[1])
    require(coefficient_nonnegative(gap), 'L-1 >= q*a')
    value = p ** (n - 2) * q
    reserve = tuple(value * entry for entry in bank_coefficient)
    checks = 0
    for _ in range(4):
        old = value
        require(prime_valuation(value, p) == n - 2, 'p phase changed')
        require(prime_valuation(value, q) == 1, 'q phase changed')
        require(value * numerators[0] % d == 0, 'genuine copy unavailable')
        copied = value * numerators[0] // d
        require(
            all(copied * numerator % d for numerator in numerators),
            'actual source did not halt after its copy',
        )
        for bit in low:
            require((d + bit) % p and (d + bit) % q, 'low numerator phase factor')
            require(value * (d + bit) % d != 0, 'dirty bit became applicable')
        applicable = [r for r in fixed if value * (d + r) % d == 0]
        require(applicable and min(applicable) == ell, 'copy priority')
        require(ell * value % d == 0, 'copy quotient integrality')
        increment = ell * value // d
        require(increment == (p - q) * value // q, 'copy quotient formula')
        per_pass_cost = (1, 3 * (highest + 2) * value + 1)
        budget = tuple(entry * value for entry in a)
        require(
            coefficient_nonnegative(
                tuple(x - y for x, y in zip(budget, per_pass_cost))
            ),
            'one pass exceeds a*N',
        )
        pending = 0
        for _ in range(q):
            for bit in (*low, ell):
                mixed = d * (value + pending) + bit * value
                require(
                    mixed % d == (bit * value) % d,
                    'pending quotient altered remainder test',
                )
                checks += 1
            pending += increment
            require(plus_mask(fixed, positions, ell) == fixed, 'postponed reset mask')
        require(pending == (p - q) * value, 'bank quotient')
        value += pending
        require(value == multiplier * old, 'bank data multiplier')
        reserve = (
            reserve[0] + bonus[0] * pending,
            reserve[1] + (bonus[1] - 1) * pending,
        )
        lower = tuple(value * entry for entry in bank_coefficient)
        require(
            coefficient_nonnegative(tuple(x - y for x, y in zip(reserve, lower))),
            'reserve failed at bank return',
        )
    return {
        'phase_parameters': {'n': n, 'p': p, 'q': q},
        'growth_multiplier': multiplier,
        'postponed_passes_per_bank': q,
        'checked_banks': 4,
        'remainder_checks': checks,
        'mask_representation': 'four sparse set positions',
        'reserve_representation': 'affine coefficients in M',
        'literal_microsteps_executed': False,
    }


def run_checks() -> dict[str, dict[str, object]]:
    """Return finite coverage; the owning prose supplies the infinite inductions."""
    return {
        'literal_boundary': check_literal_boundary(),
        'narrow_source_boundary': check_narrow_boundary(),
    }


def main() -> None:
    """Run all checks, with no dependence on assertion execution."""
    print(json.dumps(run_checks(), sort_keys=True))


if __name__ == '__main__':
    main()
