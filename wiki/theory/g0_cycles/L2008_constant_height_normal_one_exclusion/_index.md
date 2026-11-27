---
name: theory/g0_cycles/L2008_constant_height_normal_one_exclusion
desc: "No odd-reversal constant-height twisted loop with forcing one can have every nonreversal exponent equal to one."
tags: []
sources: []
id: L2008
statement: |
  Let H>=1, B=2^H, and let alpha be a positive integer word of length t
  and total a. Let R be an odd-cardinality set of reversal positions with
  alpha_i>H for i in R, and alpha_i=1 for i outside R. Put E_i=sum_(j<i)
  alpha_j, chi_i=(-1)^(number of reversals before i),
  rho_s=sum_(i=0)^(t-1) chi_i 3^(t-1-i)2^E_i, and M=2^a+3^t.
  Then M does not divide (B-1)rho_s. Equivalently, the rational fixed
  loop 2^alpha_i w_(i+1)=epsilon_i(3w_i-1), with epsilon_i=-1 on R
  and +1 elsewhere, cannot have reduced denominator dividing B-1.
  This holds without a bound on length, reversal count or exponent profile,
  and without assuming 2^a>3^t.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T13:03:18Z
---

# theory/g0_cycles/L2008_constant_height_normal_one_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2008_constant_height_normal_one_exclusion/_proof|_proof]]: An integer crossing seed strictly decreases when every normal letter is one.

***

This necessary difference-conductor condition fails on an infinite family,
including arbitrary placements and sizes of exceptional divisions at reversal
letters. It therefore excludes every ordinary positive forcing-one source
in that family. It leaves normal letters greater than one untreated.

The proof uses the unreduced integer difference, not a separately chosen sum
loop. The general-forcing control in the evidence shows why forcing one is
essential.

**Standing.** Author-recorded, tier 0; no independent verification is asserted.

**How to verify.** Read the [proof](_proof.md) and run the
command in [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/coupled_blocks/evidence/_index|The shared exact evidence]]. Its finite tests supplement the argument and do not
certify a broader exclusion.

## Roadmap

The stated result is complete at author standing.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/coupled_blocks/_index|The consuming sketch]] records the remaining forcing-one
source problem and the scope of the tested repairs.
