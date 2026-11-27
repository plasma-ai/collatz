---
name: theory/g0_cycles/L8662_matched_remainder_criteria
desc: "L8662: Bounded remainder congruences characterize complete integer cycles and paths with the same successor matching."
id: L8662
statement: >-
  Let e_0,...,e_(K-1) be positive integers, S_j=sum_(i<j)e_i,
  E=S_K, W_j=3^(K-1-j)2^S_j, C=sum_j W_j and D=2^E-3^K>0.
  For integers 0<=t_j<=floor((2^e_j-1)/18), put C_t=C-18 sum_j W_j t_j.
  The unique rational closed solution of 3x_j+1=2^e_j x_(j+1)+18t_j
  consists of positive odd integers prime to three if and only if C_t>0
  and D divides C_t. Such a solution either has every x_j=1, e_j=2,
  t_j=0, or has every x_j>=5. For a fixed odd endpoint m>=5 prime to
  three, the same word and remainder vector give a path of odd integers
  at least five prime to three ending at m if and only if
  N=2^E m-C_t>0 and v_3(N)=K; its source is N/3^K.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T05:01:44Z
updated: 2026-10-28T05:01:44Z
---

# theory/g0_cycles/L8662_matched_remainder_criteria

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8662_matched_remainder_criteria/_proof|_proof]]: Odd denominators and two-ended integrality retain every shared integer and propagate positivity.

***

The [proof](_proof.md) propagates integrality through the same matched
rows. The cyclic criterion uses odd denominators; the path criterion
uses the intersection of dyadic and ternary denominators.

**Standing.** Author-recorded, tier 0. These are exact feasibility
criteria. They do not exclude the zero-remainder integer branch.

## How to verify

Read the denominator and positivity arguments, then run the
[[research/g0_cycles/shared_integer_values/literal_matching/evidence/_index|exact evidence]].
It enumerates five small cyclic boxes, two complete endpoint boxes and
nine native controls. Finite enumeration is not the general proof.

## Roadmap

The stated equivalences have no remaining gap. The
[[research/g0_cycles/shared_integer_values/literal_matching/transport|minimum-source approach]]
needs a uniform inequality for the feasible bounded cost, or a
closure-sensitive exclusion of positive multiples of D.
