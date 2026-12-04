---
name: theory/models_computation/unit_return_trace/L8152_edited_word_coprimality/_refutation
title: "One mechanical edit above the height cutoff preserves full denominator — refutation"
desc: "Exact argument, hypotheses, and limitations."
created: "2026-10-28T02:56:41Z"
updated: 2026-10-28T02:56:41Z
---

# One mechanical edit above the height cutoff preserves full denominator — refutation

***

Take r=12401,b=7255,A=19656. Form the displayed mechanical word and
exchange positions 253 and 254, using zero-based indices. Set
D=2^19656-3^12401. Exact integer calculation gives

    gcd(C_w,D)=23,
    3701<=min(x)<3702,
    9778<=max(x)<9779,
    original unit denominator=D/23>1.

The retained formula is the entire input. The checker reconstructs C_w,
then verifies each of the 12401 equations
2^w_j*C_(j+1)=3*C_j+D and cyclic closure, with every phase numerator
odd. Since D is odd, this also verifies the exact dyadic valuations of
the rational phases. The gcd of r,A is one, which rules out a repeated
word. The exact minimum and maximum comparisons retain ordinary height.

The rotation comparison at cuts 1 and 148 has signed defect

    S=-2^19654-2^401*3^12147+2^168*3^12294,
    gcd(D,S)=23.

The checker independently reconstructs these three terms from the single
edit and verifies the Euclidean gcd. Nonzero unit summands do not make
their sum coprime to D.

There is also a short advance height bound. For a mechanical word every
cyclic prefix sum differs from j*A/r by less than one. With
A=ceil(r*log_2(3)), each of its r numerator summands exceeds 3^r/6,
so every phase numerator exceeds r*3^r/6. One adjacent swap changes
every cyclic prefix sum by at most one, hence every perturbed numerator
is at least half as large. Since D<3^r, every perturbed phase exceeds
r/12>1025. The retained exact bounds are stronger.

Two smaller counterexamples locate the failed extensions:

- For the primitive binary-exponent word (1,1,2,2,2,2), D=295 and
  gcd(C,D)=5. Its phases are (221,361,571,443,347,275)/59.
  Four positive unit swap terms 108,144,192,256 sum to 700,
  whose gcd with D is five.
- For base (1,2,1,2,2,1,2,2), exchange positions 4,5. The new
  word (1,2,1,2,1,2,2,2) has D=1631,C=13349,gcd=7 and denominator
  233. Its sparse defect is -2048+1728-1458=-1778, with gcd seven.

All three examples have a proper denominator, so all still satisfy the
weaker inequality gcd(D,S)<D needed to exclude that particular word.
No counterexample to that weaker assertion is claimed. Its uniform proof,
with actual word and height restrictions, remains open.
