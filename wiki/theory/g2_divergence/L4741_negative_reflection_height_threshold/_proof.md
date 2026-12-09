---
name: theory/g2_divergence/L4741_negative_reflection_height_threshold/_proof
title: "Finite source catalog and exact reflection-height minima"
desc: "Positive affine forcing bounds every supplier; all possible periods of each extra word determine the exact least negative center."
tags: []
sources: []
created: 2026-10-29T05:00:00Z
updated: 2026-12-09T08:21:53Z
---

# Finite source catalog and exact reflection-height minima

***

**Verification.** Author-recorded finite computational proof and symbolic
reductions. No independent review is claimed. A paid word has price greater
than the complete price of the original at the common endpoint.

## Complete reflection bounds

For the construction lemmas, fix positive integers n,u and a realized odd
entry y=2^s n+d with s>=0, 0<=d<B*2^s, B<3, d=0 if s=0 and d odd otherwise.
An earlier source pays the original precisely when its word price Q exceeds
2^s. These are explicit hypotheses, not asserted for arbitrary words.

The following statements are proved for each specified positive n,u,B<3.
They do not require an assertion about the ultimate negative orbit.

Let U be any proposed earlier word with a positive integer source m, endpoint
y, and Q(U)>2^s. Its affine intercept is positive, so

    m < y/Q(U) < n+d/2^s < n+B.

If U starts with w of length L, m and -u have the same literal parity prefix.
The parity cylinder of any length-L word is a single residue modulo 2^L.
(This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.)
Consequently

    2^L divides m+u,    0 < m+u < n+B+u < n+u+3,
    hence 2^L < n+u+3.                             (P1)

This holds for every repetition count, including a partial final repetition.
It is stronger than bounding the prefix length indirectly through the word
multiplier. A contraction or expansion of the negative orbit cannot evade
(P1). It bounds the actual word length by original and reflected-source
height, with no numerical stopping assumption.

Write the base word as

    F_w(z)=(3^p z+C)/2^L,
    Delta=3^p-2^L,   R=3^p/2^L.

The literal negative endpoint is -a<0, so C=3^p u-2^L a>=0.
For R>1 the word contains an odd step, hence C>0. Put
A=C/Delta>0. The whole-copy inverse is

    m=(y+A)/R^r-A.

Its integrality is equivalent to

    3^(pr) divides Delta*y+C.

The quotient also gives an integer m: Delta divides the numerator because
3^p=2^L modulo Delta and Delta is coprime to both two and three. Positivity,
height and integrality give the complete repetition bound

    2^(Lr) < Delta*(n+3)+C.                       (P2)

Equivalently, the literal periodic prefix gives
2^(Lr) | Delta*m+C, whose positive value is smaller than the right side of
(P2). Full payment bounds s by 3^(pr)>2^(Lr+s). For each r,s, the entry
offset must satisfy

    d = -2^s n-C*Delta^(-1) modulo 3^(pr).

For s>=1, odd representatives are spaced by 2*3^(pr)>4*2^s, longer than
the entire interval 0<=d<B*2^s. Thus at most one odd d needs testing; for
s=0 only d=0 is allowed. These are exhaustive integer tests for this family under the protected-entry
hypotheses stated above.


## Partial final copies

Whole-copy repetition can miss a word that stops at another phase. The final
repair permits every

    U=w^r V,  r>=1,  V=w[:ell],  0<=ell<L.

It also permits R<1: a base word can contract while its partial final copy
has enough price to make U expand. This case was not silently omitted.

(P1) still bounds L. If R>1, (P2) still bounds r because the source starts
with w^r. To see the periodic congruence directly, multiply the affine
formula for w^r by Delta and reduce modulo 2^(Lr); the remaining term is
3^(pr)*(Delta*m+C). This gives 2^(Lr)|Delta*m+C.

If R<1, let H_w be the largest price of a proper prefix V, including the
empty prefix. Payment requires

    R^r H_w > 1.                                  (P3)

Since R<1, (P3) is a complete finite bound on r, even if a positive fixed
point of F_w exists. The case R=1 cannot occur for a nonempty word. Thus
contracting bases do not leave an unbounded untested case.

For each bounded r,ell, form the exact affine coefficients of U. If U has
k odd steps and length D, then

    Q(U)=3^k/2^D,
    d = C_U*2^(-D)-2^s n modulo 3^k,
    3^k > 2^(D+s).

The same odd-offset uniqueness applies. Every positive candidate is replayed
forward through U, then through the required equal-odd suffix of the unchanged
original. The full ratio is checked as 3^k/2^(D+s), not as a head-relative
improvement.


## Complete finite extremum

The finite instance is 1567 -> 4465 in eight shortcut steps with six
odd steps, price P=729/256. Its prefix is 11111010, and it has the protected
forcing bound B=51209/27945. The extra suffix after its earlier exponent-two
step has bound 421/115<4; the final such suffix has bound 287/115<4. Thus
the same entry factorization applies. In particular, this is a legal first
test of the proposed operation, not an infinite GE source.

First, all negative centers 1<=u<=1569 were tested in the whole-copy family,
with no necessary congruence in 65,815 parameter pairs. This varies the center
through the whole original-height interval, rather than checking just n and
n+2.

Then an independent forward calculation removed the need to extrapolate this
finite center test. Every ordinary source m paid into 4465 satisfies

    m < 4465/P = 1143040/729 < 1568.

The complete histories of all 1567 possible positive integers were replayed.
Each reached the 1,2 cycle, with at most 116 distinct states. Therefore no
unseen later segment can first reach 4465. Exactly six sources pay:

| m | Full ratio | Extra-prefix length | Extra odd steps | Least period allowing a partial last copy |
| --- | --- | --- | --- | --- |
| 703 | 3^43/2^67 | 62 | 43 | 59 |
| 937 | 3^44/2^69 | 64 | 44 | 59 |
| 1055 | 3^42/2^66 | 61 | 42 | 58 |
| 1249 | 3^45/2^71 | 66 | 45 | 65 |
| 1406 | 3^43/2^68 | 63 | 43 | 59 |
| 1407 | 3^43/2^68 | 63 | 43 | 60 |

All six have the same equal-count entry

    y=50165=32*1567+21,

followed by the same 13-step, six-odd suffix to 4465. Each extra prefix is
primitive as a whole-word power. Checking every possible period, including
periods that do not divide the prefix length, gives the last column. The
source 1406 is even; it was retained so the enumeration is over all positive
sources, not just normalized odd ones.

For a base length L in such a representation, the negative center must be
u=-m modulo 2^L. Here 2^L>m, so its least positive value is 2^L-m. The complete
source catalog consequently proves the following exact finite-instance
statements:

* For an extra prefix consisting of whole copies w^r, the least possible
  reflection center is 2^61-1055=2305843009213692897.
* Allowing a partial final copy w^r V lowers the least center to
  2^58-1055=288230376151710689, but no lower.

Both bounds are attained. For the second, take the actual 58-step prefix w
of -(2^58-1055). The known normalized source 1055 follows w followed by its
first three bits, reaching 50165 after 61 steps and 42 odd steps. Its literal
13-step suffix then reaches 4465 with full gain 3^42/2^66>1. The inverse implementation recovers this exact source and phase. This is a calibration of the construction; no universal acquisition is inferred.

The threshold is only for the canonical earlier word in the equal-count
factorization at this endpoint. It does not bound general inverse trees,
later first meetings, or arbitrary-H2 sources. It does show exactly why
negative centers of original height cannot be assumed to cover even this
already known paid ordinary merger.


## Controls and scope

The source-height inequality uses the positive 3x+1 intercept. It cannot be
copied with that sign to 3x-1. Native quinary prices and moduli are different;
the integer reflection -x-2 commutes with an odd 3x+1 step but has a defect
of -2 for an odd 5x+1 step. The evidence retains signed cycles and the
native-five merger control. No exclusion of either control is asserted.
