---
name: theory/g2_divergence/L4870_recurrent_lag_renewal_transport
title: "Actual recurrent odd-count lags and complete renewal transport"
desc: "Sharp equal-weight carry bounds select actual returns without an anchor price, and yield conditional full-depth and divergence transport to one fixed half-source."
tags: []
sources: []
id: L4870
statement: |
  Let T be shortcut 3x+1, n>=3 a positive odd ordinary integer,
  h=(n-1)/2, X_t=T^(t+1)(n), Y_t=T^t(h), and
   a_t=s_n(t+1)-s_h(t), where s counts odd steps before the indicated time.
  Define W(t)=(2/3)^t abs(Y_t-X_t) and
  D_z(t)=sup_(u>=0)(3 v2(T^(t+u)(z)+1)-2u).
  For p<q with a_p=a_q and X_p!=Y_p, let e be the number of even
  output steps between them. If e=0 then W(q)=W(p); if e>=1 then
  W(q)/W(p)<(2/3)^e. Suppose one integer A occurs as a_t cofinally and
  X_t!=Y_t for every t. Starting at any A-visit, select the first later
  A-visit at which W strictly decreases. These selected times t_i are
  cofinal and no output odd run spans two consecutive selected times.
  With ell_i=t_(i+1)-t_i and E_i=sup_(j>=i)(7ell_j-2(t_j-t_i)), one has
  D_h(t_i)<=48E_i/49. If n diverges, cofinal visits to A force h to
  diverge; if also liminf E_i is finite, h has H2. Independently, if
  visits to one A are cofinal and all successive visits after r_0 have
  gaps at most L, then for
  every t>=r_0 one has D_h(t)<=D_n(t+1)+8L. Thus a least divergent H2
  original cannot have such a bounded-gap lag, or a recurrent lag whose
  selected complete envelope has finite liminf. No recurrence or timing
  supplier is asserted.
status: proved
tier: 0
depends_on: [L4506, L4862]
created: 2026-10-27T19:15:00Z
updated: 2026-10-27T19:17:30Z
---

# Actual recurrent odd-count lags and complete renewal transport

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4870_recurrent_lag_renewal_transport/_proof|_proof]]: Sharp carry diameter, exact return selection, complete envelopes and their sourcewise limits.

[[theory/g2_divergence/L4870_recurrent_lag_renewal_transport/evidence/_index|evidence/]]: Deterministic finite domains, exact controls and limits of the mathematical checks.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes the stated result at its explicit hypotheses. No independent examination or L528 proof is claimed.

**Dependency roles.** [[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 identifies finite liminf of the complete depth envelope with H2]]. [[theory/g2_divergence/L4862_half_source_reset_depth_obstruction/_index|L4862 supplies the whole-original family used to test uniform timing supply]], not a recurrence premise. The equal-weight carry estimate and divergence implication are proved directly.

## Roadmap

The stated result is complete at author standing. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_returns|source-preserving sketch]] keeps actual occurrence, complete timing and the escaping-lag branches separate. No strictly weaker keystone is claimed.

## How to verify

Read the exact statement and [proof](_proof.md). From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4870_recurrent_lag_renewal_transport/evidence/main.py
```

The [[theory/g2_divergence/L4870_recurrent_lag_renewal_transport/evidence/_index|evidence scope]] states the exact finite domain and its limits.
