---
name: theory/g0_cycles/L2554_corrected_block_trace/_proof
desc: "Averaging exact block rows and adding correlated integer corrections preserves the closed affine system."
tags: []
sources: []
created: 2026-10-28T01:13:25Z
updated: 2026-10-28T01:13:25Z
---

# theory/g0_cycles/L2554_corrected_block_trace/_proof

***

For a positive exponent word u of counts (k,a), define its prefixes S_j
and numerator N_u=sum_j m^(k-1-j)*2^S_j. Its affine map is
(m^k*x+b*N_u)/2^a. Consequently the actual source block rows are

    R*X_(s+1)=P*X_s+b*C_s.

Averaging the indices i+tr gives R*Y_(i+1)=P*Y_i+b*B_i, including
the wrap from i=r-1 to zero. Substitution of the integer corrections gives

    R*Z_(i+1)=P*Z_i+b*C'_i.

When C'_i=N_(v_i), these are precisely the affine block equations of the
concatenated positive word v. Its slope is P^r/R^r, which differs from
one. The cyclic block values therefore identify its unique fixed point
and all block boundary values.

The fine literal edges follow from the positive word formula, not from
the block equations alone. Its root is b*N_v/(R^r-P^r); rotation gives
each phase. Every numerator and the determinant are odd, so every phase
has odd reduced numerator and denominator. The equation
m*z+b=2^e*z_next therefore has exact 2-adic valuation e. This also
proves the seam. Since the source is positive, b and R^d-P^d have the
same sign. R^r-P^r has that same sign, so the target is positive.

The averaged and corrected boundary values belong to (n*q)^(-1)Z.
The native cycle denominator also divides R^r-P^r. The reduced
denominator is common to all phases: an odd prime dividing the
determinant divides neither m nor 2, and the literal edge equations
preserve its uncancelled valuation. Thus q_t divides both n*q and
abs(R^r-P^r). If n is coprime to the latter, q_t divides q.

The target has presented length rk and hence primitive period at most
rk, strictly below the original primitive length dk. For an ordinary
source with q=1, the coprimality hypothesis gives q_t=1. In the positive
unit-forcing m=3 case, a/k<2 rules out a repetition of the fixed odd
phase one, whose exponents would all be two. Thus the target is
nontrivial. Repeating v n times for comparison gives

    N_(v^n)=N_v*(R^d-P^d)/(R^r-P^r).

Its ordinarity consequently clears the whole original determinant.
This algebraic repetition is never used to change the source rank.

The hypotheses are substantive. For m=5,b=1,w=115|124|232,
q=16003, r=1 and n=3, raw averaging decodes to 214 with root 53/3.
Here R-P=3 and the factor three is introduced by n. Scaling the
forcing to 16003 makes the source ordinary but leaves the target
848159/3 nonintegral. Integer trace corrections do not remove that
fractional part. A separate native lattice projection can repair this
example, but it is a different construction.
