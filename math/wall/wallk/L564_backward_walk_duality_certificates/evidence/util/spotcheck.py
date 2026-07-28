#!/usr/bin/env python3
"""Deep witnesses and stem closed forms, checked from the definition alone.

Independent of the census recursion: every representative here is rebuilt from
the summand rule for ``c_w`` and one modular inverse.
"""

from __future__ import annotations


def gamma(word: tuple[int, ...]) -> int:
    """``rep_{3^tau}(c_w 2^{-A})`` straight from the definition."""

    tau = len(word)
    budget, prefix = 0, []
    for letter in word:
        prefix.append(budget)
        budget += letter
    carry = sum(3 ** (tau - i) * (1 << prefix[i - 1]) for i in range(1, tau + 1))
    modulus = 3**tau
    return carry * pow(2, -budget, modulus) % modulus


def expand(display: str) -> tuple[int, ...]:
    """Expand the census display form, e.g. ``2^2.1121`` -> ``(2,2,1,1,2,1)``."""

    if "^" in display:
        head, tail = display.split(".", 1)
        return (2,) * int(head.split("^")[1]) + tuple(int(c) for c in tail)
    return tuple(int(c) for c in display)


# tau, display, claimed representative, which minimum it realises
WITNESSES = (
    (54, "122112112112211112221211212211112122112121212212111122", 971546410,
     "min off-stem; the deepest off-stem class below 10^9"),
    (53, "12211211211221111222121121221111212211212121221211112", 1295395213,
     "min odd off-stem"),
    (52, "2^2.11211211221111222121121221111212211212121221211112", 1295395213,
     "min odd off-stem"),
    (51, "122112112112211112221211212211112122112121212212111", 1151462411,
     "min odd off-stem"),
    (50, "12211211211221111222121121221111212211212121221211", 767641607,
     "min odd off-stem"),
)

STEM_DEPTHS = (54, 55, 60)


def run() -> None:
    """Print and assert every witness and closed form."""

    print("\nwitnesses, rebuilt from the definition")
    for tau, display, claimed, kind in WITNESSES:
        word = expand(display)
        assert len(word) == tau, (tau, len(word), display)
        value = gamma(word)
        odd = value if value % 2 else value + 3**tau
        assert claimed in (value, odd), (tau, value, odd, claimed)
        print(
            f"  tau={tau:3d}  gamma={value}  odd rep={odd}  "
            f"claimed={claimed}  ({kind})"
        )

    print("\nstems and their off-stem children, closed forms")
    for tau in STEM_DEPTHS:
        stem_a, stem_b = (2,) * tau, (2,) * (tau - 1) + (1,)
        assert gamma(stem_a) == 1 and gamma(stem_b) == 2, tau
        for name, word, closed in (
            ("1.2^tau", (1,) + stem_a, 1 + 3**tau),
            ("1.2^(tau-1)1", (1,) + stem_b, 2 + 2 * 3**tau),
        ):
            got = gamma(word)
            assert got == closed, (tau, name, got, closed)
            print(f"  tau={tau:3d}  {name:14s} rep = {got} = closed form")
        print(f"  tau={tau:3d}  stems carry representatives 1 and 2")


if __name__ == "__main__":
    run()
