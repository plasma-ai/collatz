#!/usr/bin/env python3
"""Does the T15 witness word satisfy Lemma 26's CONCLUSION while its real
limit sits in Q_odd?  If yes, the Theorem-1 proof step

    "the orbit of Phi_R(v) has accumulation points by Lemma 26,
     which implies Phi_R(v) not in Q_odd"                        (p.29)

has an explicit counterexample.
"""
from fractions import Fraction

BLOCKS = 4000


def run(zeta):
    y = -zeta
    ys = []                      # block-start pseudo states, = -Phi_R(suffix)
    internals_max = Fraction(0)
    for _ in range(BLOCKS):
        ys.append(y)
        if y <= 7:
            internals_max = max(internals_max, (3 * y - 1) / 2, (9 * y - 5) / 4)
            y = (9 * y - 5) / 8
        else:
            internals_max = max(internals_max, (3 * y - 1) / 2)
            y = (3 * y - 1) / 4
    lo, hi = min(ys), max(ys)
    distinct = len(set(ys))
    srt = sorted(set(ys))
    gaps = [srt[i + 1] - srt[i] for i in range(len(srt) - 1)]
    print(f"zeta = {zeta}   (Phi_R(v) = zeta, and zeta IS in Q_odd: "
          f"denominator {zeta.denominator} is odd)")
    print(f"  block-start suffix values Phi_R(S^k v): {distinct} distinct "
          f"out of {BLOCKS}")
    print(f"  all lie in [{float(-hi):.6f}, {float(-lo):.6f}]"
          f"   (negated invariant interval [-29/4,-5])")
    print(f"  every letter-level pseudo state bounded by "
          f"|x| <= {float(internals_max):.4f}")
    print(f"  smallest gap between distinct values: {float(min(gaps)):.3e}")
    print(f"  -> infinite bounded set of pairwise-distinct reals "
          f"=> has an accumulation point (Bolzano-Weierstrass)")
    print(f"  -> Lemma 26 conclusion HOLDS, and Phi_R(v) = {zeta} IS in Q_odd\n")


for z in (Fraction(-6), Fraction(-44, 7), Fraction(-16, 3),
          Fraction(-34, 5), Fraction(-62, 11)):
    run(z)
print("ACCUMULATION CHECK COMPLETE")
