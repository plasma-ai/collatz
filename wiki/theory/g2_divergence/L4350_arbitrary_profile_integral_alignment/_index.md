---
name: theory/g2_divergence/L4350_arbitrary_profile_integral_alignment
title: "Integral alignment for arbitrary shortcut profiles"
desc: "An odd-power clock aligns arbitrary starts of one shortcut orbit, with exact next-defect nonvanishing and complete primitive-height accounting."
tags: []
sources: []
id: L4350
statement: |
  Let x_t be one positive integer shortcut 3x+1 orbit, z_t=x_t+1,
  epsilon_t=x_t mod 2 and O(t)=sum_(j<t) epsilon_j. For starts
  0=t_0<...<t_n=T, set O_i(s)=O(t_i+s)-O(t_i),
  Omega_s=max_i O_i(s), lambda_(i,s)=3^(Omega_s-O_i(s)), and
  P_s=3^(Omega_(s+1)-Omega_s). For integral gamma_i,mu define
  N_s=sum_i gamma_i lambda_(i,s) z_(t_i+s)+mu and
  delta_s=sum_i gamma_i lambda_(i,s+1)(1-epsilon_(t_i+s))+mu(2-P_s).
  Then P_s is 1 or 3, 0<=Omega_s-O_i(s)<=T, and
  2N_(s+1)=P_s N_s+delta_s. If delta_s=0 for s<m and delta_m is odd,
  v_2(N_0)=m. Write 2^t z_t=3^O(t)z_0+E_t and
  A=sum_i gamma_i 3^O(t_i)2^(T-t_i),
  B=sum_i gamma_i E_(t_i)2^(T-t_i)+mu 2^T.
  Then 2^T N_0=A x_0+(A+B). If g=gcd(A,B)=2^e h with h odd,
  the primitive pair (A/g,(A+B)/g) has nonzero evaluation of exact
  valuation m+T-e and precision minus log_2 height at least
  m-1-log_2 W+log_2 h, where W=sum_i |gamma_i|(3/2)^t_i+|mu|.
  No equality of local odd counts, bounded return gap or interior-depth
  bound is required. For consecutive starts and n>=m+1, an odd leading
  order-(m+1) parity Hankel determinant supplies such an integral
  odd-next vector; these orders are cofinal if the positive orbit diverges.
  This last existence statement gives no height bound.
status: proved
tier: 0
lean: Collatz.L4350.claim
depends_on: []
created: 2026-10-26T13:11:02Z
updated: 2026-11-10T01:57:08Z
---

# Integral alignment for arbitrary shortcut profiles

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4350_arbitrary_profile_integral_alignment/_proof|_proof]]: An odd-power clock aligns arbitrary starts of one shortcut orbit, with exact next-defect nonvanishing and complete primitive-height accounting.

***

**Standing.** Author-recorded proof, tier 0. The declaration named in
the `lean:` field, `Collatz.L4350.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, and no
independent examination is recorded, so the tier stays 0. L528 remains
open.

The [proof](_proof.md) gives the conventions, deductions and scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/_index|weighted-completion sketch explains this result's role in the fixed-seed height problem]].

**How to verify.** Read the proof. From the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|shared evidence specifies the finite inputs and controls]];
the infinite conclusions rest on the written arguments.

## Roadmap

The stated proposition is proved at author standing. A uniform selected-height
bound for one hypothetical positive divergent H2 orbit remains open and is not
part of this proposition.
