---
name: theory/g2_divergence/L9409_unbounded_paid_capture_leakage
title: "Unbounded amplitude leakage after an original-paid capture"
desc: "An explicit ordinary adjacent-pair family captures at clock 23 and reaches relative amplitude greater than a fixed positive power of its original before descent."
tags: []
sources: []
id: L9409
statement: |
  For shortcut 3x+1, there are arbitrarily large positive integers
  n=3 mod4, n=1 mod3 with the following properties. Set x_t=T^t(n),
  y_t=T^t(n-1), let q_x(t),q_y(t) count odd clocks strictly before t,
  and put k_t=q_x(t)-q_y(t), Q_t=3^k_t(y_t+1)/(x_t+1).
  If sigma=min{t:x_t<n}, with min(empty)=infinity, the first clock
  with k_t<0 and Q_t<=1 is tau=23, where k_tau=-2 and Q_tau=1.
  Some finite tau<t<sigma satisfies Q_t>n^(1/3388).
  The same paid output n-1 reaches 1 at a finite clock E, and
  D_y(s)=sup_{j>=0}{3 v2(y_{s+j}+1)-2j} is at most 3 for all s>=E.
  Hence no universal constant or universal subpolynomial function of n
  bounds Q after capture and before original descent on this domain.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T20:46:54Z
updated: 2026-10-28T20:56:13Z
---

# Unbounded amplitude leakage after an original-paid capture

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9409_unbounded_paid_capture_leakage/_proof|_proof]]: A finite exact seed pays the whole original floor; an integer exponent progression leaves enough source height for arbitrarily large output-cycle amplitude growth.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean
warrant is claimed. The [proof](_proof.md) uses a finite rational certificate
and an explicit congruence progression to construct ordinary integer pairs.
It proves every required source-floor inequality by induction; it does not
extrapolate a finite scan.

**Consequence.**
[[theory/g2_divergence/L9408_paid_capture_amplitude_bound/_index|The proposed paid-capture ceiling fails even when its constant two is replaced by any universal constant]].
The bound also fails for any function $f(n)=n^{o(1)}$. A larger
original-dependent bound, an eventual or cofinal bound, or a restriction
to actually divergent H2 sources is not refuted. The constructed outputs
converge, and the sources are not proved divergent or H2.

**How to verify.** Read the finite-to-arbitrary-length induction in the proof
and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index|shared exact evidence]].
Its `util/captures.py` reconstructs the rational seed, checks the displayed
modular identities and all finite floor inequalities, and replays an ordinary
finite-prefix control. It does not materialize the enormous progression
members or simulate their entire finite trajectories. Their properties
follow from the written induction and elementary growth inequalities.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/paid_carry|paid-carry sketch retains separate divergence and full-depth suppliers]].
This counterexample family supplies neither of those missing universal
construction steps.

## Roadmap

The stated family and its lower bound are proved at author standing.
No classification of all original-dependent bounds or all vertical
transport families is asserted.
