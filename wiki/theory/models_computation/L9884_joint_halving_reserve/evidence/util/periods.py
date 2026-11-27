"""Finite dense-period detection; incomplete coverage is reported as such."""

from __future__ import annotations

from collections import Counter

from .reserve import coefficients, contrast, require, transition_table


def closed_component() -> set[int]:
    """Check both reachability directions for the component containing 41."""
    table = transition_table()
    seen = {41}
    order = [41]
    for q in order:
        for r in table[q]:
            if r not in seen:
                seen.add(r)
                order.append(r)
    reverse = {q: [] for q in seen}
    for q in seen:
        for r in table[q]:
            reverse[r].append(q)
    back = {41}
    order = [41]
    for q in order:
        for r in reverse[q]:
            if r not in back:
                back.add(r)
                order.append(r)
    require(seen == back and len(seen) == 20891, 'closed strongly connected component')
    return seen


def period(exponent: int, numerator: int) -> bytearray:
    """The literal real ternary period of numerator/2^exponent."""
    modulus = 2**exponent
    remainder = numerator
    digits = bytearray()
    while True:
        digit, remainder = divmod(3 * remainder, modulus)
        digits.append(digit)
        if remainder == numerator:
            break
        require(len(digits) < modulus, 'period bound')
    require(len(digits) == 2 ** (exponent - 2), 'exact period length')
    require(b'\x02' * 8 in digits + digits[:7], 'cyclic word contains the full reset')
    return digits


def cyclic_counts(digits: bytearray) -> Counter[int]:
    """Read twice to reach the unique reset-selected boundary state."""
    table = transition_table()
    state = 41
    for digit in digits:
        state = table[state][digit]
    start = state
    counts: Counter[int] = Counter()
    for digit in digits:
        counts[3 * state + digit] += 1
        state = table[state][digit]
    require(state == start, 'fixed period boundary state')
    return counts


def detection() -> dict[str, int]:
    """Recompute all finite necessary cuts and check the candidate respects them."""
    component = closed_component()
    detected = set()
    first_coset = set()
    uncut = coefficients('uncut_reserve.json')
    uncut_detected = False
    for exponent in range(16, 26):
        for numerator in (1, 5):
            digits = period(exponent, numerator)
            counts = cyclic_counts(digits)
            states = {transition // 3 for transition in counts}
            require(states <= component, 'cyclic counts stay in the closed component')
            nonzero = {
                3 * state + digit
                for state in states
                for digit in range(3)
                if contrast(counts, 3 * state + digit)
            }
            detected.update(nonzero)
            if numerator == 1:
                first_coset.update(nonzero)
            if exponent == 16 and numerator == 1:
                uncut_detected = any(
                    key[-1] in nonzero
                    for key, _ in uncut
                    if key[0] == 'sq_global' or (key[0] == 'sq' and key[1] == 41)
                )
    require(
        len(first_coset) == 19771 and len(detected) == 20920,
        'declared finite contrast detection counts',
    )
    require(uncut_detected, 'uncut candidate has positive first-period energy')
    for key, _ in coefficients():
        if key[0] == 'sq_global' or (key[0] == 'sq' and key[1] == 41):
            require(
                key[-1] not in detected, 'final reserve respects every detected cut'
            )
    return {
        'closed_states': len(component),
        'closed_contrasts': 3 * len(component),
        'first_coset_detected': len(first_coset),
        'both_cosets_detected': len(detected),
        'undetected': 3 * len(component) - len(detected),
    }
