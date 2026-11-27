---
name: theory/g2_divergence/L4769_uniform_run_cost
title: "Uniform linear cost for the ordered run bank"
desc: "A proposed five-bit charge per maximal three run would make the fixed-run height bound uniform and imply the relaxed envelope bound."
tags: []
sources: []
id: L4769
statement: |
  There is a real C such that every accepted literal word w starting
  with three from one ordinary source u in D={z>=4:v_2(z) in {2,3}}
  satisfies the following bound. Write u+4=4*3^m*h0, h0 positive odd
  and prime to three, let T=sum(d+1), O=sum d, k be the number of
  maximal three runs, and ell twice the length of the final two run,
  or zero if the word ends with three. With X=11*h0*3^(m+O-ell-2),
  T<=log_2(h0)+(1/10)log_2(X)+5k+C.
status: open
depends_on: []
created: 2026-10-27T19:15:26Z
updated: 2026-10-27T20:36:00Z
---

# Uniform linear cost for the ordered run bank

[[theory/g2_divergence/_index|..]]

***

**Standing.** Open. The constant is required to be uniform in the word,
source, run count and terminal depth. No independent grading of this
input's strength relative to L528 is claimed.

## Roadmap and verification

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/ordered_banks/uniform_cost|The conditional consumer proves this input implies L4764]],
but unrestricted H2 extraction would remain open. The
[[theory/g2_divergence/L4766_fixed_run_bank_height/_index|fixed-run theorem]] gives a constant depending on k and
does not establish this linear bound. Its exception induction identifies
the coefficient and hyperplane heights which still need uniform control.

[[theory/g2_divergence/L4768_least_source_coupling/_index|Least-source coupling]] supplies a finite first-test
domain at each word length. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/ordered_banks/evidence/_index|exact evidence]] tests 138590 localized cases
through twelve blocks with C=0 and retains a counterexample to the
stronger endpoint-precision version with C=0. Neither fact settles this
open statement. There is no proof page for the asserted uniform bound.

[[theory/g2_divergence/L4771_charged_periodic_power_bound/_index|The paid periodic comparison]]
closes a two-coordinate exceptional-line argument, but still charges
the prefix target and reduced-period denominator. Its restricted cube
consequence does not establish this all-word bound. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/ordered_banks/periodic_targets/run_obstructions|formal growing-run obstruction]]
also prevents deducing general long-run control from the stated
height-only seesaw and fixed-window budgets. The ordinary-integer
long-run charging implication remains open.
