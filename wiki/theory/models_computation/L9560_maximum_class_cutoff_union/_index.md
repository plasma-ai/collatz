---
name: theory/models_computation/L9560_maximum_class_cutoff_union
desc: "Bad first-exit cutoffs admit exact capped-maximum and finite-tail interval unions, with disjoint native prefix witnesses and a sufficient cofinal mass bound."
tags: []
sources: []
id: L9560
statement: |
  For a deterministic map T of positive integers, integer N>=2 and m>=0,
  put P_N(x)=min(N,sup_j T^j(x)), A_m,N(x)=min(N,max_(0<=j<=m) T^j(x))
  for 1<=x<N, and b_m,N(P)=min_(P_N(x)=P) A_m,N(x) for nonempty classes.
  If H(Y) is the maximum first exit time from [1,Y), then the integer set
  {2<=Y<=N:H(Y)>m} equals union_P (b_m,N(P),P], and also equals
  union_(1<=u<N) (max_(0<=j<=m) T^j(u),T^(m+1)(u)] intersect [2,N].
  Each class with b_m,N(P)<P has a minimizing witness whose first m+1
  values are distinct and whose prefix is disjoint from those of all other
  such classes. Hence (m+1)*#{P:b_m,N(P)<P}<=N-1.
  For N=2^q define Xi_m(N)=sum_P (P-max(b_m,N(P),N/2))_+.
  Xi_m(N)<N/2 ensures a cutoff Y in (N/2,N] with H(Y)<=m.
  If Xi_floor(Cq)(2^q)<2^(q-1) for infinitely many q and a fixed C>0,
  then H(Y)<=C' log2(Y) at unbounded cutoffs for every C'>C.
  The cofinal mass hypothesis is not asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T13:15:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/L9560_maximum_class_cutoff_union

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9560_maximum_class_cutoff_union/_proof|_proof]]: Bad first-exit cutoffs admit exact capped-maximum and finite-tail interval unions, with disjoint native prefix witnesses and a sufficient cofinal mass bound.

***

Author-recorded theorem, tier 0. The [[theory/models_computation/L9560_maximum_class_cutoff_union/_proof|proof]] gives the argument.

The [[research/record_depth_duality/escaping_images/cutoff_windows/_index|cutoff-window sketch]] states the conditional consumer and the exact remaining inputs. Its [[research/record_depth_duality/escaping_images/cutoff_windows/evidence/_index|executable evidence]] checks native witnesses and finite tests; it supplies no asymptotic premise or independent verification.

## Roadmap

The stated bad-cutoff interval-union decomposition and sufficient cofinal mass bound are closed at author standing (tier 0; no independent review or Lean formalization). Establishing that cofinal mass bound toward [[theory/models_computation/L9562_cofinal_logarithmic_escape/_index|L9562]] in [[research/record_depth_duality/escaping_images/cutoff_windows/_index|the cutoff-window sketch]] remains open.
