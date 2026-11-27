---
name: theory/g1_tower/L3286_odd_run_quartic_normal_form
desc: |
  Consecutive odd states give quartic short supply with bounded Taylor-box
  defect; persistent repeated factors of short pairs detect rational centers.
tags: []
sources: []
id: L3286
statement: |
  Let a>=3 be odd, epsilon in {1,-1}, n>=1, s>=0, U=s+n,
  V=nU, and F(X)=AX+C in Z[X] with A odd. Let rho be in Z_2
  with v2(F(rho))>=U+1. Put ell_r=a^r F-epsilon 2^(s+r),
  P_r=2^(n(n-r)) ell_r^n for r=0,...,n, and
  G=sum_r Z P_r+2^V Z[X]_(degree<=n).
  For the Taylor box B={Q:v2(H_k Q(rho))>=V-kU,0<=k<=n},
  G is contained in B, both have full rank, and
  2^D B is contained in G, where
  D=binom(n+1,3)+sum_(k=0)^n v2(binom(n,k)).
  The index [B:G] is a power of two at most 2^D.
  When n=4, D=15 and G contains two Q-linearly independent quartics
  of coefficient 1-norm at most 2^((5/2)U+8).
  Any non-squarefree gcd of two independent polynomials of degree at
  most four has a repeated rational linear factor.
  More generally, let U_j tend to infinity and let p_j,q_j be independent
  members of B_4(rho;4U_j,U_j), each of norm at most
  2^((5/2)U_j+C_0), for a fixed real C_0. If rho is irrational over Q,
  the gcd of all p_j,q_j in every tail is squarefree. If rho=r/t is
  rational in lowest terms, t>0 odd, then (tX-r)^2 divides every
  sufficiently late p_j,q_j. This does not assert that each individual
  pair has squarefree gcd, nor give irrationality of an H1 seed.
  For n=2, write lambda_U for the shortest nonzero Euclidean length in
  {(b,c) in Z^2:v2(b rho+c)>=U}. There is a positive squarefree
  quadratic Q in G with ||Q||_1<=2^(2U+5)/lambda_U^2.
  Along U tending to infinity, lambda_U tends to infinity if and
  only if rho is irrational. Thus positive quadratics in these lattices
  with 2U-log2||Q||_1 tending to infinity exist cofinally if and
  only if rho is irrational.
status: proved
tier: 0
depends_on: [L3164, L3285]
created: 2026-10-26T17:00:00Z
updated: 2026-10-26T17:27:05Z
---

# theory/g1_tower/L3286_odd_run_quartic_normal_form

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3286_odd_run_quartic_normal_form/_proof|_proof]]: An explicit Vandermonde determinant bounds the local defect, and a
quadratic discriminant argument identifies persistent repeated factors.

[[theory/g1_tower/L3286_odd_run_quartic_normal_form/evidence/_index|evidence/]]: Exact Vandermonde indices, both lattice inclusions, quartic reductions,
original-bank controls, and formal long-run windows.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has no
independent review or formal verification. Its infinite assertions
come from the displayed determinant and factor arguments, not finite tests.

For a shortcut orbit of multiplier a and sign epsilon, keep the original
bank in `L_s(X)=A_s X+B_s`, with `L_s(M)=2^s x_s` and A_s odd.
Within an odd run use

    F=(a-2)L_s+epsilon 2^s,
    (a-2)L_(s+r)=a^r F-epsilon 2^(s+r).

Five consecutive odd states give the n=4 hypothesis. In particular,
arbitrarily late odd runs of length at least five, hence H1 for the
positive 3x+1 map, give cofinal quartic windows in the same bank.
All earlier shallow bursts remain in A_s and B_s.

This replaces the degree-64 supply in the
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/cross_window_escape|cross-window sketch]]
when long odd runs are available. The original Hankel lattice and
L3002 are not identified with this replacement. The remaining H1
arithmetic is exclusion of a persistent rational double factor;
the rational-center characterization does not prove that exclusion.
No whole-pillar result or strictly weaker keystone is asserted.

**Controls.** The 3x-1 positive fixed point satisfies the long-run
hypothesis and retains its bank-one double factor. The original seed
seven has no five-state odd run after its chosen exit; its retained
degree-64 construction still has the same bank-one root. A positive
5x+1 finite run is checked with the complete large-bank height cost.

**How to verify.** Read the proof and run the
[exact evidence](evidence/_index.md) from the repository root.

## Roadmap

The quartic supply and the characterization of persistent factors are
closed at author standing. Irrationality of the formal three-phase
seed, and exclusion of rational double-factor persistence under H1,
remain open. Combining polynomials from different windows does not
automatically preserve one window's precision or height bound.
The positive-quadratic alternative uses value divisibility and
positivity instead of a first-derivative margin. Its exact missing
input is growth of the shortest linear congruence vector; this is
irrationality, not a weaker certified intermediate statement.
