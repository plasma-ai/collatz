---
name: theory/g1_tower/L13118_fixed_window_sunit_norm_decay/_proof
desc: Complete author proof on the published fixed-length S-unit finiteness premise, with full original content and explicit limits.
tags: []
sources: []
created: 2026-10-30T08:23:48Z
updated: 2026-10-30T08:23:48Z
---

# theory/g1_tower/L13118_fixed_window_sunit_norm_decay/_proof

## Published input

Use Evertse, *On sums of S-units and linear recurrences*, Compositio
Mathematica 53 (1984), Theorem 1, page 227, with c=1 and d=0. In a fixed
number field, for a fixed finite set S of places containing the infinite
places, there are finitely many projective S-unit solutions of a fixed
length homogeneous sum with no proper nonempty vanishing subsum.

The precise statement and its conventions are held at
[[../library/evertse_1984_sums_of_s_units/theorem_1|the exact published S-unit premise and its read scope]]. Its source is
[the published Numdam edition](https://www.numdam.org/item/CM_1984__53_2_225_0/). The source theorem is a
published premise, not re-proved here. The digest explicitly identifies
the print's v in S misprint in the definition; the transcription is left
as printed. No effective height bound or uniformity in the length is used.

## Reduction to a bounded minimal S-unit relation

Use the hypotheses of the statement. The proof only requires that a is
nonnegative with denominators supported in S_0, that at most K positive
deposits have the displayed two-term expansion, and that their real sum
B tends to zero. No orbit or relation among their clocks is required.
Drop the sequence subscript and put f(X)=X+alpha, beta=D f(C).

Every denominator of alpha is supported at the rational primes below
S_0. Indeed, a and the weights are S_0-integers, each deposit is a
2,3-integer, and1,eta is an integral basis. To check the latter directly,
an algebraic integer can be written(t+s sqrt(-11))/2 with integral
trace t and rational s. Its integral norm implies11s^2 is an integer,
so the denominator of s has square dividing11 and is one. Reduction
of t^2+11s^2 modulo4 then makes t and s have the same parity,
giving integral coordinates in1,eta. Multiplying the finitely many
terms by a sufficiently large product of rational primes below S_0
makes them integral at every finite place. Their coordinates are then
integers in this basis, so D has only those fixed primes.
The norm polynomial H has leading
coefficient D^2, so its entire coefficient content c divides D^2.
Nonrationality makes H(C)>0 and J=H/c a positive definite quadratic.

Suppose g(J)>=G along a sequence with B tending to zero, for a fixed
real G. The nonzero ordinary integer J(C) obeys J(C)<=C^2||J||_1.
Hence its odd quotient is at most C^2 2^(-2G). The identity
Norm(beta)=cJ(C), the fixed prime support of c, and this bounded odd
quotient imply that beta and beta' are units outside one fixed finite
set S of places, enlarged from S_0 by the places over rational primes
at most C^2 2^(-2G). We already include every place above2.
Both beta and beta' are algebraic integers; prime support of their
norms therefore gives the asserted S-unit property separately.

The exact conjugate difference is

    beta-beta'-D sum_j b_j(omega_j-omega_j')=0.

Expand b_j=2^(T_j+r_j)/3^L_j-2^T_j/3^L_j. There are at most4K+2
nonzero S-unit terms, retaining repeated coordinates as separate terms.
The complex absolute-value sum of all terms except beta,-beta' is at
most6WDB, since(2^r+1)/(2^r-1)<=3. Also

    |beta|>=D(C+a-WB).

As B tends to zero, C+a>7WB holds uniformly, because a>=0 and C>0.
Every minimal vanishing subsum containing beta must therefore contain
-beta'; the remaining terms alone are too small to cancel beta.
The published theorem applied to this minimal subsum gives finitely
many projective points. Its length is bounded by4K+2. Taking the
finite union over lengths and coordinate positions yields only finitely
many possible ratios beta/beta'.

On the other hand the exact difference gives

    |beta/beta'-1|<=2WB/(C+a-WB) -> 0

uniformly in all the stated data. A finite set cannot approach1 through
values different from1. Equality beta=beta' is impossible because
alpha is nonrational. This contradiction proves that for every fixed
G all sufficiently small B have g(J)<G, which is the stated uniform
decay. No bound on the number or height of projective points is used.

## Literal-source interpretation and limits

Actual complete deposits have exactly the required two-term expansion.
The full previous prefix is a nonnegative rational3-integer. The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/summable_sources|real source summability argument]]
supplies B tending to zero for windows whose starting block tends to
infinity on one divergent ordinary source, uniformly in the window end.
This corollary consumes that source argument at its recorded author
standing; the abstract theorem above assumes vanishing B explicitly.
Normalized period weights and arbitrary independent norm-one unit powers
fit after adjoining the places above5 to S_0. Rational images may give
affine squares and are excluded. If K grows, no common finite set of
projective ratios is provided by the proof.

## Verification and controls

This is a complete author-recorded deduction on the stated published
premise. Finite exact tests do not supply independent verification of
the infinite statement. One fixed positive ordinary C is used in the
integer bound; changing finite realizers cannot substitute for it.
The original source-seven guard9(M-7)/4096 still vanishes at seven.
No repeated signed cycle satisfies the divergent-source premise, and
no multiplier-five exclusion follows from these ternary field formulas.
