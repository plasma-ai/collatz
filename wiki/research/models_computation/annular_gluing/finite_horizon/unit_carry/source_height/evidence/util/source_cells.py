"""Exact horizon-cell and source-interval construction for L5720.

All source variables are ordinary integers; a fixed affine word is a relaxation
until the one exact residue class is intersected with the feasible intervals.
No floating arithmetic, stochastic input, or independent choice of supports.
"""

from bisect import bisect_right
from math import isqrt
import sys
from pathlib import Path
import types

ROOT = next(
    (p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
)
PUBLIC_UTIL = (
    ROOT
    / 'wiki/research/models_computation/annular_gluing/finite_horizon/unit_carry/evidence/util'
)
package = types.ModuleType('unit_carry_evidence')
package.__path__ = [str(PUBLIC_UTIL)]
sys.modules.setdefault('unit_carry_evidence', package)
from unit_carry_evidence.windows import H, step, analyse

sys.set_int_max_str_digits(0)


def ceildiv(a, b):
    return -(-a // b)


def ceil_root_power_two(e, c=16):
    """ceil(2**(e/c)), for c=16; successive square roots are exact."""
    if c != 16:
        raise ValueError('This implementation specializes the exact c=16 root')
    if e <= 0:
        return 1
    if e % 16 == 0:
        return 1 << e // 16
    z = 1 << e
    for _ in range(4):
        z = isqrt(z)
    return z + 1


class Word:
    def __init__(self, word, mult=3, add=1, c=16):
        self.word, self.mult, self.add, self.c = (list(word), mult, add, c)
        self.A, self.C, self.P, self.w = ([0], [0], [1], [0])
        for a in self.word:
            if a < 1:
                raise ValueError('positive valuations required')
            self.C.append(mult * self.C[-1] + add * (1 << self.A[-1]))
            self.A.append(self.A[-1] + a)
            self.P.append(mult * self.P[-1])
            self.w.append(self.w[-1] + 19 - 10 * a)
        self.L = len(word)

    def K(self, t, m):
        b = self.P[t] * m + self.C[t]
        if b <= 0:
            raise ValueError('nonpositive affine state')
        return (b**self.c).bit_length() - 1 - (self.c - 1) * self.A[t]

    def residue(self):
        modulus = 1 << self.A[-1] + 1
        r = ((1 << self.A[-1]) - self.C[-1]) * pow(self.P[-1], -1, modulus) % modulus
        return (r, modulus)

    def failure(self, m):
        """Direct exact integer evaluation of the fixed word's real windows."""
        js = [
            bisect_right(self.A, self.K(0, m)) - 1,
            bisect_right(self.A, self.K(1, m)) - 1,
        ]
        T = js[1]
        if T >= self.L or js[0] >= self.L:
            return None
        js = [bisect_right(self.A, self.K(t, m)) - 1 for t in range(T + 1)]
        if any((j >= self.L or j < t for t, j in enumerate(js))):
            return None
        mus = [max(self.w[t : j + 1]) for t, j in enumerate(js)]
        failed = all(
            (self.rank_nondrop(m, t, mus[t] - mus[0]) for t in range(1, T + 1))
        )
        return (failed, T, js, mus)

    def rank_nondrop(self, m, t, gain):
        left, right = ((self.P[t] * m + self.C[t]) ** 10, m**10)
        e = 19 * t - gain
        if e >= 0:
            right <<= e
        else:
            left <<= -e
        return left >= right

    def cells(self, lo, hi):
        """Partition at every horizon transition; intersect every rank condition.

        None for failure interval means rank descent throughout the cell;
        incomplete cells are explicitly labeled, never used for pruning.
        """
        lo = max(
            lo,
            max((ceildiv((1 << a) - c, p) for a, c, p in zip(self.A, self.C, self.P))),
        )
        if lo > hi:
            return []
        tmax = min(self.L - 1, bisect_right(self.A, self.K(1, hi)) - 1)
        cuts = {lo, hi + 1}
        for t in range(tmax + 1):
            lowk, highk = (self.K(t, lo), self.K(t, hi))
            for s in range(bisect_right(self.A, lowk), bisect_right(self.A, highk)):
                e = self.A[s] + (self.c - 1) * self.A[t]
                threshold = ceildiv(
                    ceil_root_power_two(e, self.c) - self.C[t], self.P[t]
                )
                if lo < threshold <= hi:
                    cuts.add(threshold)
        cuts = sorted(cuts)
        output = []
        for low, next_low in zip(cuts, cuts[1:]):
            high = next_low - 1
            direct = self.failure(low)
            if direct is None:
                output.append(dict(lo=low, hi=high, complete=False))
                continue
            _, T, js, mus = direct
            endpoint = self.failure(high)
            if endpoint is None or endpoint[1:3] != direct[1:3]:
                raise AssertionError('missing horizon transition')
            f, g = (low, high)
            for t in range(1, T + 1):
                gain = mus[t] - mus[0]
                at_f, at_g = (
                    self.rank_nondrop(f, t, gain),
                    self.rank_nondrop(g, t, gain),
                )
                if self.C[t] >= 0:
                    if not at_f:
                        f, g = (1, 0)
                        break
                    if at_g:
                        continue
                    l, r = (f, g)
                    while l + 1 < r:
                        mid = (l + r) // 2
                        if self.rank_nondrop(mid, t, gain):
                            l = mid
                        else:
                            r = mid
                    g = l
                else:
                    if not at_g:
                        f, g = (1, 0)
                        break
                    if at_f:
                        continue
                    l, r = (f, g)
                    while l + 1 < r:
                        mid = (l + r) // 2
                        if self.rank_nondrop(mid, t, gain):
                            r = mid
                        else:
                            l = mid
                    f = r
            interval = [f, g] if f <= g else None
            output.append(dict(lo=low, hi=high, complete=True, T=T, failure=interval))
        return output


def actual_closure(m, hi=None, mult=3, add=1):
    """Actual word of m, long enough for every needed horizon at source hi."""
    if hi is None:
        hi = m
    word, ns, A, C, P = ([], [m], [0], [0], [1])
    budget = H(hi, 16)
    while True:
        n, a = step(ns[-1], mult, add)
        word.append(a)
        ns.append(n)
        C.append(mult * C[-1] + add * (1 << A[-1]))
        A.append(A[-1] + a)
        P.append(P[-1] * mult)
        if len(word) == 1:
            budget = max(
                budget, ((P[1] * hi + C[1]) ** 16).bit_length() - 1 - 15 * A[1]
            )
        if A[-1] <= budget:
            continue
        T = bisect_right(A, ((P[1] * hi + C[1]) ** 16).bit_length() - 1 - 15 * A[1]) - 1
        needed = max(
            (
                ((P[t] * hi + C[t]) ** 16).bit_length() - 1 - 15 * A[t]
                for t in range(T + 1)
            )
        )
        if A[-1] > needed:
            return word
        budget = max(budget, needed)


def occupancy(interval, r, modulus):
    if interval is None:
        return 0
    lo, hi = interval
    first = r + modulus * ceildiv(lo - r, modulus)
    return max(0, (hi - first) // modulus + 1)


def horizon_rule(m, word, c=16, mult=3, add=1):
    """First t (1<=t<=T, t<=len(word)) where the all-continuation horizon-nesting rule R3'
    certifies R(n_t) < R(m).  Returns (t, A_t) or None.  Exact integers only.

    Rule: with K_t = A_t + H(n_t), K_0 = H(m), D = max(0, K_t-K_0), every continuation has
    mu_t - mu_0 <= 9 D.  Hence b_t^10 * 2^(9D) < m^10 * 2^(19 t) forces R(n_t) < R(m).
    t <= T is certified by A_t - a_0 <= H(n_1).
    """
    K0 = H(m, c)
    A = C = 0
    n = m
    n1 = None
    for t, a in enumerate(word, start=1):
        C = mult * C + add * (1 << A)
        A += a
        b = mult**t * m + C
        if not b % (1 << A) == 0:
            raise AssertionError('b % (1 << A) == 0')
        n = b >> A
        if t == 1:
            n1 = n
        if A - word[0] > H(n1, c):
            return None
        D = max(0, A + H(n, c) - K0)
        if b**10 << 9 * D < m**10 << 19 * t:
            return (t, A)
    return None


def orbit_word(m, valuation_budget, mult=3, add=1):
    word, A, n = ([], 0, m)
    while A <= valuation_budget:
        n, a = step(n, mult, add)
        word.append(a)
        A += a
    return word
