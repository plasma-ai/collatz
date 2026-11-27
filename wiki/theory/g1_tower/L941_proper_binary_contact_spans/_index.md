---
name: theory/g1_tower/L941_proper_binary_contact_spans
desc: |
  Complete affordable binary contact spans can have formal rank two
  while missing one kernel dimension, throughout the logarithmic
  price regime. An explicit cheap pair nevertheless separates at
  every prescribed evaluation point.
tags: []
sources: []
id: L941
statement: |
  Let h>=2, alpha=2^h, p=2h+1, M>=2p-1,
  L_0=M-p+1, delta>=0 and L=L_0+delta<M be integers.
  Let c_0=1 and c_(i+1)/c_i follow the periodic binary
  transition word 1^h 0^(h+1), and put H_M=sum_(i<M)c_i z^i.
  Define P=sum_(j<p)min(2^j,alpha)z^j, Q=1-alpha z^p,
  C=(2^(h(h+1))-1)/[(alpha-1)(2alpha-1)],
  e=floor((M+h+2)/p), and H_*=8(p+1)alpha^(e+2).
  Let K be the real space of pairs R=(A,B) of degree at most L
  with BH_M-A=0 mod z^M, and let S_T span all integral such
  pairs of ordinary joint coefficient height at most T.
  For T>=H_* satisfying 2(p+2)alpha^(delta+2)T<C,
  S_T is exactly the hyperplane in K defined by E_R(alpha)=0,
  where E_R=z^(-M)(PB-QA) is a polynomial of degree at most
  delta+1. The dimensions are dim K=2L-M+2 and
  dim S_T=2L-M+1. The span S_T has formal rank two and
  evaluated rank two at every real q other than 0 and alpha.
  In fact integral rows R_0=(P,Q), R_1 of degrees p,L_0,
  heights at most H_*, and full contact M satisfy
  det(R_0,R_1)=alpha^e z^M(z-alpha).
  Consequently these conclusions hold for every real V with
  S_H subset V subset S_(F H), whenever F>=1, H>=H_* and
  2(p+2)alpha^(delta+2)F H<C.
  At k=2^n,d=n+6,M=ceil(16k/d), choose L_0 as the largest
  integer <=floor(5M/8) with the parity of M, and h=(M-L_0)/2.
  For every nonnegative delta=o(M), every positive F and H
  with log_2 F=O(M), and log_2 H=(M/4)log_2(3^d)+o(Md),
  H>=H_* and 2(p+2)alpha^(delta+2)F H<C hold for all
  sufficiently large n. The
  indicated finite words can occupy all sufficiently late disjoint
  dyadic-start windows of one infinite binary word. Thus completeness,
  formal rank two and the full permitted asymptotic price
  do not imply affordability of the whole kernel. This family
  still supplies direct signed literal separation at the
  prescribed q=2^(floor(log_2(3^d))-2)/3^d, and the row R_0
  has the independent bounded comparison 1<=P(q)/Q(q)<2.
status: proved
tier: 0
lean: Collatz.L941.claim
depends_on: []
created: 2026-10-21T16:57:52Z
updated: 2026-11-10T20:25:33Z
---

# theory/g1_tower/L941_proper_binary_contact_spans

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L941_proper_binary_contact_spans/_proof|_proof]]: A periodic binary rational function gives an explicit cheap
determinant z^M(z-alpha). A large odd divisor at alpha forces
all affordable rows into a proper hyperplane, while preserving
independent evaluation at the prescribed small positive point.

***

**Conventions.** Formal rank is the rank of the integral
generators over Q(z), equivalently the rank over R(z) after
taking their real coefficient span. It is not the real
dimension of a coefficient space. Evaluated rank is
the dimension of the pairs (A(q),B(q)). Contact and all prices
refer to the original M and the ordinary joint coefficient
height. The asymptotic statement permits every specified
nonnegative degree enlargement delta=o(M); its threshold may
depend on those sequences.
Direct signed literal separation means that, for every real y
and u!=1, at least one of the two paid rows has
yB(q)+(1-u)A(q)!=0. In the displayed logarithmic family
u=2^d/3^d. Valuation statements for a rational shifted seed
use its additional literal block identity.

**Scope.** This refutes the shortcut that a complete affordable
span of formal rank two must be the full kernel. It does not
refute the binary scalar supplier or same-row literal separation.
The stated family has an explicit cheap independent evaluated
pair and a bounded-model exit. No failure of uniform width is
claimed. The strict finite inequality is part of the theorem.
The infinite binary word is a coefficient-choice stream; no
positive integer Collatz realization is asserted.

## Significance

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/_index|binary selection sketch]]
can encounter a proper complete priced span even after formal
rank becomes two. The obstruction survives the permitted
asymptotic height inflation and degree enlargement, and covers
all low-height rows. Testing the actual evaluated pair succeeds
without paying for the missing kernel direction.

This is the boundary case beyond the strict residual-degree
condition of [[theory/g1_tower/L756_renewal_degree_price/_index|L756]].
That condition forces affordable rows to share one rational
function. Here an explicit cheap second direction is present,
while a large odd divisor still excludes the last kernel direction.
The proof supplies all required identities independently; no
stronger reading of L756 is used.

## How to verify

Read [_proof.md](_proof.md). The proof constructs a small
Bezout relation, an odd common divisor at alpha, and an explicit
full-contact pair. Its coefficient-space dimension argument
covers every row below the stated height, not a selected basis.

Run the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/evidence/_index|exact controls]]
through their public entry point. They test the finite algebraic
identities, bounds, complete-prefix ranks where reconstructed,
and the same-row literal and integer-weight interface. The
asymptotic statement follows from the proof, not finite sampling.

## Current standing

Proved, tier 0: author-recorded mathematics by Plasma AI.
The proof and finite certificates have author checks only.
The declaration named in the `lean:` field, `Collatz.L941.claim`,
exists in the Lean corpus and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity
audit are retained, and no independent review or grade is asserted,
so the tier stays as recorded.
The conclusion about a certified complete prefix uses its stated
span inclusions; their construction remains an author-standing
input at its linked public page.

## Roadmap

The stated family and price interval are closed at author standing.
The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/_index|remaining supplier]]
must obtain a paid evaluated direction or a scalar estimate for
every arbitrary binary word; this example does not supply that
universal step.
