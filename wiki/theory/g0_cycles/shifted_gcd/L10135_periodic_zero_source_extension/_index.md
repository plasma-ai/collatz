---
name: theory/g0_cycles/shifted_gcd/L10135_periodic_zero_source_extension
title: "L10135: Periodic zero sources retain an exact extra-input restriction"
desc: "The full-radius residue has an exact lap recursion and additional matching length; constant contexts have no outgoing zero edge at any radius."
tags: []
sources: []
id: "L10135"
statement: "Use the actual common-coast constant K and binary slopes 3^(266+w)/2^(422+w), w in {0,1}. For a positive-closing word of length m with complete multiplier P/Q, D=Q-P>0 and reduced fixed value p/q=KS/D, the least representative rho_r of its periodic context of radius r*m-1, r>=1, has modulus M_r=2*(P*Q)^r/3^w_0 and q*rho_r=p+M_r*k_r, 0<=k_r<q. Then k_(r+1)=(P*Q)^(-1)*k_r modulo q. After r*m prescribed inputs its value is (p+(2*P^(2r)/3^w_0)*k_r)/q. For q>1 the number of further inputs matching the same periodic spelling is the largest t with sum_(i<t)(422+w_i)<=v2(k_r), and is less than m. If the first extra periodic input is allowed, the next full-context carry is floor(3^(266+w_1)*k_r/(2^(422+w_0)*q)). For q=1, k_r=0 and the periodic matching is indefinite. For the actual K every constant context has no outgoing full-context zero edge at any radius; the same exclusion holds for positive-closing periodic references with 1<q<2^421. No exclusion of arbitrary switching or of the q=1 closing case is asserted."
status: proved
tier: 0
depends_on: ["L10120", "L10124", "L10130"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:48:47Z
---

# L10135: Periodic zero sources retain an exact extra-input restriction

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10135_periodic_zero_source_extension/_proof|_proof]]: Exact periodic residues, matching valuations, carry controls and all-radius constant-context exclusions.

[[theory/g0_cycles/shifted_gcd/L10135_periodic_zero_source_extension/evidence/_index|evidence/]]: Checks words 0,1,01,001,011,00011,0011011 at 1,2,3,5 laps; actual ordinary source congruences and complete prescribed rows; exact extra matching counts and residue updates; the positive 0-to-000 lift; and changed-constant fixed-point and carry-0,1,2 controls.

***

The [proof](_proof.md) retains the complete argument.

The index w_1 is cyclic, including m=1. The positive-closing hypotheses do not include the all-B rational fixed point; its negative reference is treated separately in the proof of the constant-context corollary. The no-edge conclusion concerns the least representative of the whole context, with its extra future input retained.

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L10120_common_coast_normal_form/_index|The valuation-coupled normal form]] supplies the actual map and its ordinary source; [[theory/g0_cycles/shifted_gcd/L10124_common_coast_phase_packing/_index|the context congruences]] define the least representative; [[theory/g0_cycles/shifted_gcd/L10130_period_radius_closing_residue/_index|the period-radius enclosure]] bounds the reduced numerator and identifies the closing residue.

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant is asserted. The finite checks do not establish the infinite conclusion without the proof.

**How to verify.** Read the proof and run the [local evidence](evidence/_index.md) from the repository root.

## Roadmap

The stated result is complete at this standing. The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/cyclic_sum_factors|cyclic-divisor sketch]] retains the unresolved target and the scope of the repairs.
