---
name: theory/g1_tower/L942_binary_hankel_weighting
desc: |
  A complete binary contact-line family has exponentially large raw
  finite-state norms at the coupled scales. Dyadic weighting gives
  a uniform spectral certificate, and its exact common comparison
  remains bounded independently of the price enlargement.
tags: []
sources: []
id: L942
statement: |
  Let h>=3, 0<=u<=41, M=42h+u, alpha=2^(h-1),
  T=alpha z^h and G_j(T)=sum_(i<j)T^i. Define
  A_h=1+z+sum_(i=2)^(h-1)2^(i-1)z^i,
  Q=G_7(T)(1-T^9), and
  P=A_h G_7(T)G_9(T)+z[T^6 G_9(T)+T^8 G_7(T)].
  The pair is coprime, Q(0)=1, deg Q=s=15h,
  deg P=s-1, and height(P,Q)<=9 alpha^15.
  The Taylor coefficients c_i of P/Q, for 0<=i<M,
  satisfy c_0=1 and c_(i+1)/c_i in {1,2}. Its first
  nonbinary transition is at coefficient 62h+1, with ratio 3.
  Let s<=L and L+s<M. Let Lambda be the integer pairs
  (B_0,B_1) of degree at most L satisfying
  B_1 sum_(i<M)c_i z^i-B_0=0 mod z^M, and let S_H be
  the real span of all rows in Lambda of ordinary joint height
  at most H. For every H>=9 alpha^15, S_H is the full
  real contact space, with saturated integer basis
  z^j(P,Q), 0<=j<=L-s. Its dimension is L-s+1.
  Every nonzero evaluated pair at 0<q<1/4 has the same
  comparison 1<P(q)/Q(q)<2. If q=x/D is reduced, adjoining
  z(B_0,B_1)/(Dz-x) for individual zero-evaluated rows
  preserves this formal line and the common comparison.
  Put N=M-2s+1, K_(i,j)=c_(i+j),
  K_N_(i,j)=c_(N+i+j), 0<=i,j<s, and U=K^(-1)K_N.
  Then K is nonsingular. With W=diag(2^i)_(i=0)^(s-1),
  ||W U W^(-1)||_F^2<=225h 4^N<=9^N. If h>27+2u,
  U has an entry of magnitude alpha^25>4^N, so
  ||U||_F>4^N. Thus an automatic unweighted bound
  ||U||_F<=beta^N with a fixed beta<4 is false for this
  complete family, whereas its dyadically weighted version
  holds with beta=3.
  At k=2^n,d=n+6,D=3^d,M=ceil(16k/d), take
  h=floor(M/42), u=M-42h and L=floor(5M/8)+Delta.
  For every nonnegative Delta=o(M) and every positive H
  with log_2 H=(M/4)log_2 D+o(Md), all the conclusions,
  including the strict unweighted failure, hold eventually.
  They apply to every real V between S_H and S_(F H),
  for every F>=1, since these spaces already equal the full
  contact space. The finite binary windows can occupy every
  sufficiently late dyadic-start window of one infinite binary
  word. In particular the common comparison is bounded at
  q=2^(floor(log_2 D)-2)/D throughout this counterfamily.
status: proved
tier: 0
lean: Collatz.L942.claim
depends_on: []
created: 2026-10-21T20:32:53Z
updated: 2026-11-05T19:35:16Z
---

# theory/g1_tower/L942_binary_hankel_weighting

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L942_binary_hankel_weighting/_proof|_proof]]: Two periodic corrections give a long binary prefix and a full
contact line. Polynomial quotient identities exhibit an exponentially
large raw state entry and bound every dyadically weighted entry.

***

**Conventions.** The Frobenius norm is the square root of the
sum of the squared matrix entries. K and K_N use increasing
Taylor-coefficient indices, and U acts in the Krylov basis
formed by the columns of K. Ordinary joint height is the
maximum of the absolute coefficients of both row entries.
The full contact space is the real kernel of the stated
coefficient equations. A nonzero evaluated pair is a row
whose two evaluations are not both zero. The infinite binary
word is a coefficient-choice stream; no integer Collatz orbit
realizing it is asserted.

**Scope.** The failed implication concerns the ordinary norm
of this specified finite-state matrix. It is not a failure of
the exact scalar supplier, of every possible state norm, or
of signed literal exclusion. The common value lies in (1,2),
and the explicit weighted norm supplies a separate successful
certificate. The height statement covers all rows and all
enlarged prices, rather than a sampled basis. The asymptotic
threshold may depend on the sequences Delta and H.

## Significance

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/hankel_certificate|finite-state scalar argument]]
would bound a cheap common model using an upper bound beta<4
for the N-th root of a state norm. This family shows why raw
Krylov coordinates do not give that bound automatically.
Dyadic weighting recovers it without changing any paid row.
The argument therefore keeps state-coordinate conditioning
separate from the original contact and integer-weight prices.

## How to verify

Read [_proof.md](_proof.md). Its contact determinant argument
identifies the entire saturated lattice. Its fixed polynomial
quotient identities give every matrix entry and prove both
norm bounds for unbounded h. The coupled-scale conclusion and
single-word embedding are explicit in that proof.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/evidence/_index|public exact evidence]]
reconstructs small full prefixes and dense state matrices,
checks larger coupled positive and negative boundaries, and
checks the complete same-row literal interface. It reads the
retained family parameters; it does not use a cached search.

## Current standing

Proved, tier 0: author-recorded mathematics by Plasma AI.
The proof and executable controls have author checks only.
The declaration named in the `lean:` field, `Collatz.L942.claim`,
exists in the Lean corpus and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity
audit of that declaration are retained, so the tier stays 0.
No independent review, grade or resolution of L527 is asserted.

## Roadmap

The counterfamily and its weighted repair are closed at author
standing. The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/_index|arbitrary binary supplier]]
still owes a cofinal scalar bound or paid evaluated direction.
This theorem neither supplies the weighted bound for all such
models nor treats the formally rank-two/evaluated-line case.
