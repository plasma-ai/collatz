"""Exact evidence: martingale calibration and L8988 witnesses.

Exact integer decisions only. The witnesses are true positive originals
m=2^a*3^b*d-1 with symbolic exponent b; the residue m mod 2^K fixes the first
K parity letters, and the price is charged at the original's coordinates
(a,b,d), never at the residue representative. Finite checks of Lemma A are a
sanity replay of a proved residue-average statement; they bound nothing for
one original.
"""

from fractions import Fraction as F
from pathlib import Path
import json

# (a, b, d, aligned u, odd count o) of every aligned L8988 failure found in the
# d=1 slices n=a+b<=3.01e10, a=3..6 (and a=2 for b<=1e8).
WITNESSES = [tuple(row[key] for key in ('a', 'b', 'd', 'u', 'o'))
             for row in json.loads((Path(__file__).resolve().parents[1]
                                     / 'assets/price_counterexamples.json').read_text())]


def need(ok, what):
    if not ok:
        raise AssertionError(what)


def witness(a, b, d, u, o, K=600):
    need(d % 2 and d % 3 and u % 4 == 0 and u < K - 8, "well-formed witness")
    mod = 1 << K
    x = ((1 << a) * pow(3, b, mod) * d - 1) % mod
    P = Q = 1
    letters = []
    for v in range(u):
        e = x & 1
        letters.append(e)
        x = (3 * x + 1) >> 1 if e else x >> 1
        P *= 3 if e else 1
        Q *= 2
        need(P >= Q, (a, b, v + 1, "every prefix of the true original is live"))
    need(P == 3 ** o and letters[:a] == [1] * a and letters[a] == 0, "forced run and count")
    lhs = P ** 3 * 2 ** (3 * a)
    rhs = (Q * (u + 1)) ** 3 * 3 ** (3 * a) * (b + 1) ** 2 * (d + 1) ** 3
    need(lhs > rhs, (a, b, u, "L8988 fails at this aligned live time"))
    # The calibrated price S_eps, eps=1/40, C=1, holds here: compare 40th powers.
    s_lhs = P ** 40 * 2 ** (40 * a)
    s_rhs = (Q ** 40) * 3 ** (40 * a) * ((b + 1) * (d + 1) * (u + 1)) ** 41
    need(s_lhs <= s_rhs, (a, b, u, "S_eps holds at the L8988 witness"))
    post = letters[a:]
    runs = [len(r) for r in "".join(map(str, post)).split("0") if r]
    return dict(source=f"2^{a}*3^{b}*{d}-1", a=a, b=b, d=d, u=u, o=o,
                ratio_cubed=str(F(lhs, rhs)), post_run_letters=len(post),
                post_run_odd=sum(post), longest_odd_run=max(runs))


def lemma_a(H, thresholds=(F(2), F(4), F(16), F(64), F(256))):
    """#{r mod 2^H: max_{u<=H} lambda_u(r) >= R} <= 2^H/R, replayed exactly."""
    counts = {R: 0 for R in thresholds}
    for r in range(1 << H):
        x, P, Q, best = r, 1, 1, F(1)
        for _ in range(H):
            e = x & 1
            x = (3 * x + 1) >> 1 if e else x >> 1
            P *= 3 if e else 1
            Q *= 2
            if P * best.denominator > best.numerator * Q:
                best = F(P, Q)
        for R in thresholds:
            counts[R] += best >= R
    need(all(counts[R] * R <= (1 << H) for R in thresholds), (H, "Doob count"))
    return dict(H=H, counts={str(R): c for R, c in counts.items()})


def run():
    rows = [witness(*w) for w in WITNESSES]
    need(len({(r["a"], r["b"]) for r in rows}) == 7, "seven failing originals")
    need(len({r["a"] + r["b"] for r in rows}) == 4, "four orbits of 3^n-1")
    return dict(witnesses=rows, lemma_a=[lemma_a(H) for H in (8, 12, 16)])


if __name__ == "__main__":
    print(json.dumps(run(), indent=1))
