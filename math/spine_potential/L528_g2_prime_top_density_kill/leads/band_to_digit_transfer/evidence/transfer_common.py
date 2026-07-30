#!/usr/bin/env python3
"""Exact common constructions for the 4.10 band-to-digit attack.

Standard library only.  This file is an implementation aid, not evidence by
itself; each evidence driver has its own exit-determining assertions.
"""

from __future__ import annotations

from itertools import product


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0)")
    n = abs(n)
    return (n & -n).bit_length() - 1


def carry_data(
    depths: list[int], gaps: list[int], n: int
) -> tuple[int, int, int]:
    """Return (H_n,D_n,C_n).

    `depths` must contain d_0,...,d_n and `gaps` g_0,...,g_{n-1}.
    """
    if len(depths) <= n or len(gaps) < n:
        raise ValueError("insufficient word data")
    h = dsum = carry = 0
    for k in range(n):
        carry = 3 ** depths[k] * carry + (1 << h) * ((1 << gaps[k]) - 1)
        dsum += depths[k]
        h += gaps[k] + depths[k + 1]
    return h, dsum, carry


def seed_residue(depths: list[int], gaps: list[int], n: int, extra_bit: bool) -> int:
    """Residue of the infinite seed from the finite carry formula.

    With `extra_bit=False`, return modulo 2^H.  With `extra_bit=True`,
    return the odd cylinder residue modulo 2^(H+1).
    """
    h, dsum, carry = carry_data(depths, gaps, n)
    exponent = h + int(extra_bit)
    modulus = 1 << exponent
    if extra_bit:
        return ((1 << h) - carry) * pow(3, -dsum, modulus) % modulus
    return (-carry) * pow(3, -dsum, modulus) % modulus


def greedy_depths(count: int) -> list[int]:
    """The filed target rho_j ~ 2 log_2(j+2) greedy gap-one word."""
    result: list[int] = []
    dsum = 0
    for j in range(count):
        if j < 74:
            depth = 2
        else:
            depth = (
                2
                if 3**dsum < (1 << (dsum + j)) * (j + 2) ** 2
                else 1
            )
        result.append(depth)
        dsum += depth
    return result


def _block(m: int) -> str:
    return "10" + "110" * m


P_CODE = _block(3) + _block(4)
Q_CODE = _block(4) + _block(3)
MEMBER_C_START = "PQQQPQPPPPPP"


def member_c_parity(min_letters: int) -> str:
    """Build the explicit member c from its filed closed formula."""
    codes = MEMBER_C_START
    run = 3
    while len(codes) * len(P_CODE) < min_letters:
        codes += "P" * run + "Q"
        run += 1
    return "".join(P_CODE if symbol == "P" else Q_CODE for symbol in codes)


def depths_from_gap_one_parity(word: str, count: int) -> list[int]:
    """Read one-run lengths, checking that every completed zero gap is one."""
    depths: list[int] = []
    i = 0
    while i < len(word) and len(depths) < count:
        if word[i] != "1":
            i += 1
            continue
        j = i
        while j < len(word) and word[j] == "1":
            j += 1
        depths.append(j - i)
        if len(depths) == count:
            break
        z = j
        while z < len(word) and word[z] == "0":
            z += 1
        if z == len(word):
            break
        if z - j != 1:
            raise AssertionError(f"non-gap-one segment at parity index {j}")
        i = z
    if len(depths) < count:
        raise ValueError("member c prefix too short")
    return depths


def member_c_depths(count: int) -> list[int]:
    # There are many more parity letters than anchor depths; overallocate.
    parity = member_c_parity(4 * count + 100)
    return depths_from_gap_one_parity(parity, count)


def named_words(count: int) -> dict[str, tuple[list[int], list[int]]]:
    return {
        "greedy_band": (greedy_depths(count), [1] * (count - 1)),
        "member_c": (member_c_depths(count), [1] * (count - 1)),
        "constant_plus_twin_control": ([2] * count, [1] * (count - 1)),
    }


def exhaustive_small_words(max_depth: int = 3, max_gap: int = 3, hops: int = 3):
    """Yield every small positive word with `hops` transitions."""
    for depths in product(range(1, max_depth + 1), repeat=hops + 1):
        for gaps in product(range(1, max_gap + 1), repeat=hops):
            yield list(depths), list(gaps)

