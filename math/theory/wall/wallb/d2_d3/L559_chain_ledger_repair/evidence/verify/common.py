"""Verifier-owned primitives, written independently of the author's code.

Exact-arithmetic discipline: every load-bearing comparison in this harness
uses Python arbitrary-precision integers or fractions.Fraction. No float
enters any check.

Two structurally different window engines:

* window_direct -- direct T-iteration (big-int branch-and-step), the same
  genre as the author's route.
* window_affine -- the affine-fold engine: the parity word is extracted by
  residue tracking modulo a shrinking power of two (never forming any
  intermediate orbit value), and the endpoint is produced in one shot as
  (A*x0 + B) >> k from folded affine coefficients with an exact
  divisibility assertion. This engine shares no bug class with direct
  iteration: a carry/branch bug in one cannot reproduce in the other.
"""


def nu2(a: int) -> int:
    if a == 0:
        raise ValueError("nu2(0) undefined")
    return (a & -a).bit_length() - 1


def T(x: int) -> int:
    return (3 * x + 1) >> 1 if x & 1 else x >> 1


def Cmap(x: int) -> int:
    return 3 * x + 1 if x & 1 else x >> 1


def k_horizon(x: int) -> int:
    return x.bit_length() - 1


def u_reads(x: int):
    """U_PRIMARY valuations in statement order (x, x+1, x-1, x+3, 3x+1)."""
    return (nu2(x), nu2(x + 1), nu2(x - 1), nu2(x + 3), nu2(3 * x + 1))


def window_direct(x0: int, k: int):
    """Parity word and endpoint of the k-window from x0 by direct iteration."""
    x = x0
    bits = []
    for _ in range(k):
        bits.append("1" if x & 1 else "0")
        x = T(x)
    return "".join(bits), x


def window_affine(x0: int, k: int):
    """Word by residue tracking, endpoint by one-shot affine fold.

    Word: y_j = T^j(x0) mod 2^(k-j) suffices to read the j-th parity for
    j < k; no full orbit value is ever formed.
    Endpoint: fold (A, B) with (A, B) <- (3A, 3B + 2^j) on odd steps, so
    T^k(x0) = (A*x0 + B) / 2^k exactly; the division is checked exact.
    """
    if k == 0:
        return "", x0
    y = x0 & ((1 << k) - 1)
    bits = []
    A, B = 1, 0
    for j in range(k):
        if y & 1:
            bits.append("1")
            A, B = 3 * A, 3 * B + (1 << j)
            y = (3 * y + 1) >> 1
        else:
            bits.append("0")
            y >>= 1
        y &= (1 << (k - j - 1)) - 1 if j + 1 < k else 0
    num = A * x0 + B
    assert num & ((1 << k) - 1) == 0, "affine fold: inexact division"
    return "".join(bits), num >> k


def hop_affine(x: int) -> int:
    return window_affine(x, k_horizon(x))[1]


def hop_direct(x: int) -> int:
    return window_direct(x, k_horizon(x))[1]


def hop_charter_same_clock(x: int) -> int:
    """Charter map C iterated on the SAME horizon clock k(x)."""
    y = x
    for _ in range(k_horizon(x)):
        y = Cmap(y)
    return y


class Check:
    """Minimal named-check collector; exit code 0 iff every check passed."""

    def __init__(self, leg: str):
        self.leg = leg
        self.failed = []
        self.n = 0

    def ok(self, name: str, cond: bool):
        self.n += 1
        tag = "PASS" if cond else "FAIL"
        print(f"[{self.leg}] {tag}: {name}")
        if not cond:
            self.failed.append(name)

    def finish(self) -> int:
        print(f"[{self.leg}] {self.n - len(self.failed)}/{self.n} checks passed")
        if self.failed:
            for name in self.failed:
                print(f"[{self.leg}] FAILED: {name}")
            return 1
        return 0
