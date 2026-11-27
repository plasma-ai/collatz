---
name: theory/models_computation/pair_trace/L7769_sublogarithmic_paid_certificates
desc: "Construct finite ordered digit certificates whose complete source cost is sublogarithmic along an unbounded sequence of horizons."
tags: []
sources: []
id: L7769
statement: |
  For every fixed positive shortcut Collatz source m, construct on an
  unbounded sequence H->infinity a finite polynomial bank with the L7762
  partition, root witnesses, radius 0<R_H<1 and features Psi_P.
  Let F_H=a_H log n+b_H k log 2+sum_P c_(P,H) Psi_P, with a_H,b_H>=0,
  c_P>=-M_H w_P on root features, c_P>=-gamma_(+,H) on plus features,
  c_P>=-gamma_(-,H) on minus features, and c_P>=0 on unpriced features.
  The prices M_H,gamma_(+,H),gamma_(-,H) are finite and nonnegative;
  there is no upper coefficient cap.
  Let h_low(x)=log B_n(1/2), h_top(x)=log(n/2^(bit_length(n)-1)),
  G_H=F_H+z_low,H*h_low+z_top,H*h_top with arbitrary finite real signed z's,
  and gamma_H=gamma_(+,H)+gamma_(-,H). Require the L7766 live four-block
  inequalities and put D_m=1+bit_length(m+1),
  P_m(H)=G_H(m)+M_H log(1/(1-R_H))+gamma_H log D_m
         +((-z_low,H)_++(-z_top,H)_+)*log 2.
  The proposed estimate is P_m(H)=o(log H) along that sequence.
status: open
depends_on: [L7762, L7766]
created: 2026-10-27T17:02:00Z
updated: 2026-10-27T17:10:48Z
---

# theory/models_computation/pair_trace/L7769_sublogarithmic_paid_certificates

[[theory/models_computation/pair_trace/_index|..]]

***

This is an **open** arithmetic construction, with no tier. The
[[theory/models_computation/pair_trace/L7762_joint_root_block_abel_bound/_index|joint-root and integer-evaluation budgets]]
and $0\le h_{\rm low},h_{\rm top}<\log2$ give the lower bound for
[[theory/models_computation/pair_trace/L7766_finite_paid_corrector_consumer/_index|the finite paid-cost consumer]].
The statement would imply L529 through that qualified consumer.
Its necessity, equivalence to L529 and strict weakness have not been
proved. No keystone standing is claimed.

The [[research/spine_potential/fixed_source_phase_discrepancy/paid_corrector|construction and dual]]
retains the original source payment. Positive coefficients may grow;
the cost they induce at the source is what must be bounded.
Banks and radii may vary. The stronger
[[theory/models_computation/pair_trace/L7763_uniform_joint_root_certificates/_index|uniform coefficient construction]]
would imply this one with the bounded-feature coefficients zero.

## Evidence

The [[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|retained rational inputs]]
give eight finite certificates on 27/31, long-prefix and translated
all-odd tests. All their polynomial coefficients are nonnegative;
negative payment comes only from a bounded binary feature.
Finite feasibility does not prove the asymptotic assertion.

## Roadmap

Bound arbitrary nonnegative dual weights after paying their signed
endpoint inventories, using ordered binary carry identities.
The bounded features exclude an exact former inventory; no general bound
is derived. The odd-run primitive supplies another exact tool, while its
even resets and weighted variation remain open.
