---
name: theory/g2_divergence/L965_simultaneous_output_quotient
title: The actual simultaneous output quotient and its correction space
desc: |
  L965: the smaller joint-division lattice has an explicit quotient of
  dimension e and a short integral correction space. Its rational
  classes admit low-degree representatives; a uniform small escaping
  integral class remains an additional requirement.
tags: []
sources: []
id: L965
statement: |
  Let eta be binary, S_j=sum_{i<j}eta_i, b_j=(2/3)^{S_j}, and
  F=sum_{j>=0}b_j X^j. Suppose det(b_{i+j+1})_{0<=i,j<s}!=0.
  Put r=ceil((2s-1)/3)>=128, N=3r+1, d=2r, n=d+1,
  a=d+ceil(r/2), m=min_{0<=k<=d}(S_{a-k}-S_{d-k}),
  L_k=2^{S_a-S_{a-k}}3^{S_{a-k}-m}, x=512/729, C=729X-512.
  For a pair R=(Q,P) of degree at most d, its centered coordinates
  are u_k=[X^k]Q/L_k, zero-padded through d, and its norm is
  max_k|u_k|. Let A_N={(Q,P): QF-P=0 mod X^N} over Q[X],
  h=ceil((d-s)/2), t=floor((d-s)/2), D0=d-h=s+t, and
  Hmid=n^7 3^{ceil(7r/4)}. Let S be every original-centered
  integral pair in A_N[D0] of norm at most Hmid, U=span_Q S,
  U_j=sum_{i=0}^j X^i U, and M=Q[X]U. Then M has rank two,
  det M is a rational unit times X^N Dmid, and, with
  kappa=codim_{A_N[D0]} U and delta=deg Dmid, delta<=kappa<=t.
  Suppose the evaluation of U at x has rank one and choose R0 in U
  with Q0(x)!=0. Put e=v_C Dmid and E=Dmid/C^e. Then
  1<=e<=delta. Define V={R in A_N[D0+t-e]: C^e R in U_t},
  J=V intersect the original centered integer lattice, W=U_{t-e},
  and Msat={R in A_N: C^e R in M}. One has W=V intersect M,
  and V/W maps isomorphically to Msat/M, of Q-dimension e.
  The map theta(R)=det(R0,R)/(X^N E) mod C^e is well-defined
  and identifies V/W with Q[X]/(C^e). Its value at x is nonzero
  exactly when R(x) leaves the line U(x). Every rational class has
  a representative in V of degree at most D0-1. Put Gamma=theta(J).
  W has an integral spanning family of centered norms at most
  Hcorr=3^{t-e}Hmid. For the quotient gauge induced by the centered
  sup norm, every gamma in Gamma of gauge B has an integral lift
  in J of norm at most B+(dim W)Hcorr/2 and degree at most D0+t-e.
  The image theta(J intersect A_N[D0-1]) is a full-rank sublattice
  of Gamma; no bound for its index, or for a small escaping class
  in Gamma, is asserted.
status: proved
tier: 0
depends_on: [L778, L783]
created: 2026-10-21T17:15:01Z
updated: 2026-10-21T17:15:01Z
---

# The actual simultaneous output quotient and its correction space

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L965_simultaneous_output_quotient/_proof|_proof]]: Bounded polynomial growth supplies exactly the correction space of
the smaller joint-division lattice. Local determinant division removes
all polynomial relations and isolates the remaining integral image.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. The
[_proof.md](_proof.md) proves the statement. It supplies the
correction-space hypotheses for this specific smaller output lattice.
It does not prove the uniform escaping height estimate, the local
fixed-source exclusion, or L528. No independent examination or Lean
warrant is claimed.

**Dependency roles.**
[[theory/g2_divergence/L778_centered_weighted_short_span/_index|L778
provides the original integral lift and integer-box fiber argument]],
and [[theory/g2_divergence/L783_weighted_root_division/_index|L783
provides integral joint division and contraction 217]]. Their consumed
proofs have author tier 0. The proof reproduces the lower-degree
qualification and the elementary module arguments needed here.
In the source-level application,
[[theory/g2_divergence/L777_uniform_weighted_order_height/_index|L777
supplies unbounded normal indices]]; the present single-level
statement assumes normality and rederives its module consequences.

**Scope.** S is the entire indicated short family. Rational membership
in U_t does not mean an integral combination of selected generators.
The integral image Gamma is taken only after intersecting V with
the original centered lattice. No list of prime supports replaces
that intersection. A rational low-degree representative does not
receive the consumer's low-degree height credit after a lift of
higher actual degree.

**How to verify.** Read the complete proof. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/simultaneous_output_selection/evidence/_index|finite
output evidence]] checks the required polynomial repairs, the
exceptional-prime control and finite integral output comparisons.
Those controls do not establish this unbounded algebraic proof or
the missing arithmetic estimate.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/simultaneous_output_selection/_index|simultaneous
output route]] must construct an escaping gamma in the actual Gamma
with its total lift cost bounded by the actual-degree consumer at
unbounded aligned levels of one fixed hypothetical source. The
quotient identification and paid correction term leave that estimate
open.
