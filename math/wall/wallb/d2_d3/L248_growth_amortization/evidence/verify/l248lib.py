"""Shared exact-arithmetic core for the L248 attack legs.

Fresh implementation written by the verify steward from the pinned claim
statement and proof (pin 516e138917a80a8d9eecd321dd40236f87efafa1).
Nothing here is copied from the author's evidence; the schedule
primitive, the direct-iteration hop, the read vectors, and the L3 sign
type are this steward's own routes.  Exact-arithmetic discipline: Python
big integers and fractions.Fraction only — no float touches any verdict
path.

Key primitive (structurally disjoint from the author's route): the
growing-window schedule k(x) = floor((p/q) * log2 x) is computed by
EXACT INTEGER POWER COMPARISON — k is the unique k >= 0 with
2^(q*k) <= x^p < 2^(q*(k+1)) — never via logs, floats, floor-period
subsequences, or the author's closed-form exponent recursion.
"""

from fractions import Fraction

from l247lib import Legs, T, v2, gamma_table  # noqa: F401  (shared 38.1 core)


def k_sched(x, p, q):
    """k(x) = floor((p/q) * log2 x) by exact power comparison (x >= 1)."""
    assert x >= 1 and p >= 0 and q >= 1
    xp = x ** p
    k = (p * (x.bit_length() - 1)) // q      # floor(p*(b-1)/q) <= true k
    while (1 << (q * (k + 1))) <= xp:
        k += 1
    assert (1 << (q * k)) <= xp
    return k


def hop_direct(x, k):
    """T^k(x) by direct single-step iteration; returns (y, parity word)."""
    y, word = x, []
    for _ in range(k):
        word.append("1" if y & 1 else "0")
        y = T(y)
    return y, "".join(word)


def reads5(x):
    """The five U_PRIMARY reads (nu2(x), nu2(x+1), nu2(x-1), nu2(x+3),
    nu2(3x+1)); defined for x >= 2 (x = 1 puts the x - 1 read at nu2(0),
    outside the domain — exactly the scoping lemma's edge)."""
    assert x >= 2
    return (v2(x), v2(x + 1), v2(x - 1), v2(x + 3), v2(3 * x + 1))


def dvec(x0, y):
    """Read-increment vector of the window x0 -> y."""
    return tuple(b - a for a, b in zip(reads5(x0), reads5(y)))


def l3_gt(p, q):
    """Exact: is L3 = log2 3 > p/q (q > 0)?  L3 > p/q iff 3^q > 2^p."""
    assert q > 0
    return True if p < 0 else 3 ** q > 2 ** p


class QL3:
    """Exact linear form a + b*L3 over Q; sign by power comparison.
    L3 is irrational, so the form is nonzero whenever b != 0."""

    def __init__(self, a, b=0):
        self.a, self.b = Fraction(a), Fraction(b)

    def __add__(self, o):
        return QL3(self.a + o.a, self.b + o.b)

    def scale(self, f):
        return QL3(self.a * f, self.b * f)

    def sign(self):
        a, b = self.a, self.b
        if b == 0:
            return (a > 0) - (a < 0)
        t = -a / b                        # compare L3 against t = p/q
        gt = l3_gt(t.numerator, t.denominator)
        return 1 if gt == (b > 0) else -1


# ---- minimal exact polynomials in c over Q (Fraction lists, low->high)

def padd(u, v):
    n = max(len(u), len(v))
    return [(u[i] if i < len(u) else Fraction(0))
            + (v[i] if i < len(v) else Fraction(0)) for i in range(n)]


def pscale(u, f):
    return [Fraction(f) * ci for ci in u]


def pmul(u, v):
    out = [Fraction(0)] * (len(u) + len(v) - 1)
    for i, a in enumerate(u):
        for j, b in enumerate(v):
            out[i + j] += a * b
    return out


def pzero(u):
    return all(ci == 0 for ci in u)
