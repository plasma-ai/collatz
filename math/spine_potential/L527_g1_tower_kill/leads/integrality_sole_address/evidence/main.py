"""The finite-window exchange rate: is realized-deep-word counting an
integrality reading at FINITE length?

Answer: NO.  For a depth word of raw prefix length L, the source class is a
residue class modulo 2^L (mod 2^{A_W+1} in m_0, i.e. mod 2^{d_0+A_W+1} = 2^L
in the anchor), so its least member has at most L bits and realizes the word
(L30(ii)).  Hence every finite depth word is realized by a positive integer
below 2^L, and finite-window realized-word counting carries no information
beyond positional counting -- the "trivial ceiling" the charted forest
pincer dies against.

Exhaustive over all depth words of 1-3 hops with coordinates in {1..5}, plus
four large rays.  Exits 0 iff there are no violations.  Standard library
only; exact integers throughout.
"""

from __future__ import annotations

import itertools


def v2(n: int) -> int:
    """2-adic valuation of a positive integer."""
    return (n & -n).bit_length() - 1


def shortcut_T(x: int) -> int:
    """The shortcut map: (3x+1)/2 at odd x, x/2 at even x."""
    return (3 * x + 1) // 2 if x & 1 else x // 2


def raw_replay(x0: int, steps: int) -> tuple[list[int], list[int]]:
    """Iterate T itself.  Returns (values, parity word)."""
    xs, word, x = [x0], [], x0
    for _ in range(steps):
        word.append(x & 1)
        x = shortcut_T(x)
        xs.append(x)
    return xs, word


def ray_linear(d0: int, hops: int) -> list[int]:
    """The linear ray: d_i = d_0 + i."""
    return [d0 + i for i in range(hops + 1)]


def ray_ceil3over2(d0: int, hops: int) -> list[int]:
    """The variant ray d_{i+1} = ceil(3 d_i / 2) -- L34's ghost ray as depths."""
    ds = [d0]
    while len(ds) <= hops:
        ds.append(-((-3 * ds[-1]) // 2))  # exact ceil(3d/2)
    return ds


def source_class(ds: list[int]) -> tuple[int, int]:
    """Residue and modulus for m_0 realizing the depth word at g_i = 1.

    Derived here, not copied: THEOREM U at g=1 is m' 2^{d'+1} = 3^d m + 1, so
    with 2^{A_i} m_i = 3^{D_i} m_0 + C_i one gets A_{i+1} = A_i + d_{i+1} + 1,
    D_{i+1} = D_i + d_i, C_{i+1} = 3^{d_i} C_i + 2^{A_i}.  m_W odd is
    2^{A_W} || 3^{D_W} m_0 + C_W, i.e. m_0 = (2^{A_W} - C_W) 3^{-D_W} mod 2^{A_W+1}.
    """
    a = dsum = carry = 0
    for d, dp in zip(ds, ds[1:]):
        carry = pow(3, d) * carry + pow(2, a)
        dsum += d
        a += dp + 1
    mod = pow(2, a + 1)
    res = (pow(2, a) - carry) * pow(pow(3, dsum), -1, mod) % mod
    return res, mod


def minimal_realizer(ds: list[int]) -> tuple[int, int, bool]:
    """Least positive integer realizing the word, its raw length, exactness."""
    res, mod = source_class(ds)
    m0 = res if res % 2 else res + mod          # the class is odd
    x0 = pow(2, ds[0]) * m0 - 1
    L = sum(ds) + len(ds)                       # raw length through last exit
    _, word = raw_replay(x0, L)
    return x0, L, word == [b for d in ds for b in [1] * d + [0]]


def main() -> int:
    bad = tested = 0
    for hops in range(1, 4):
        for ds in itertools.product(range(1, 6), repeat=hops + 1):
            x0, L, ok = minimal_realizer(list(ds))
            tested += 1
            if not (ok and 0 < x0 < pow(2, L)):
                bad += 1
    print(f"small exhaustive: tested={tested}  violations={bad}")

    for ds in (ray_linear(99, 6), ray_linear(4, 10),
               ray_ceil3over2(99, 5), ray_ceil3over2(128, 4)):
        x0, L, ok = minimal_realizer(ds)
        print(f"  d0={ds[0]:4d} hops={len(ds)-1:2d}  raw_len L={L:6d}  "
              f"bits(minimal x0)={x0.bit_length():6d}  "
              f"x0<2^L={x0 < pow(2, L)}  word_exact={ok}")
        bad += 0 if (ok and x0 < pow(2, L)) else 1

    print()
    print("finite-window realized-word counting == positional counting")
    print("RESULT PASS" if bad == 0 else "RESULT FAIL")
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
