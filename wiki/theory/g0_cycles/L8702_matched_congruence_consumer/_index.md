---
name: theory/g0_cycles/L8702_matched_congruence_consumer
desc: "L8702: Odd endpoints refine segment and partition divisibility; two actual matched pairs force a modulus-780 certificate."
id: L8702
statement: >-
  On a cycle of positive odd integers under z -> (m z+c)/2^f, with m,c odd and f>=1, let g_P=gcd(C_P,2^s-m^r) for each actual segment P of length r and exponent sum s. Then h_P=(x_j-x_i)/g_P belongs to 2Z, and the sum H of h_P over any cyclic partition belongs to 4Z. Moreover, for m=3, suppose four cyclically ordered actual values X,Y,Xbar,Ybar satisfy Xbar=(X-c)/2 and Ybar=4Y-c, the incoming exponents at X and Y are odd, and the actual segment contents from Y to Xbar and from Ybar to X are divisible by 5 and 13 respectively. Then B_c=146Y-43X-17c belongs to 780Z. The corresponding sum using divisors 1,5,1,13 is H_c=2B_c/65 and belongs to 24Z. Thus any nonzero strict comparison with the respective modulus excludes ordinary integrality; zero is not excluded.
status: proved
tier: 0
depends_on: [L8698]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:49:17Z
---

# theory/g0_cycles/L8702_matched_congruence_consumer

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8702_matched_congruence_consumer/_proof|_proof]]: Endpoint parity, cyclic telescoping, and matched congruences give the strengthened arithmetic consumers.

***

The [proof](_proof.md) uses actual endpoint parity, cyclic telescoping,
and two specific opposite-pair equations. It allows signed odd forcing
when all displayed values remain positive. It supplies a consumer, not
a theorem that every cycle supplies suitable cuts or a nonzero value.

The [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/coupled_segments|complete matched calibration]]
has a strict unit certificate $603<B_1<604<780$. Its raw rectangle sums
do not have magnitude below four. Clearing its denominator changes the
forcing and the constant in $B_c$.

**Standing.** Author-recorded, tier 0. No independent review is claimed.

## How to verify

Read the proof and run the [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/evidence/_index|shared exact replay]].
It reconstructs the same complete source, checks all opposite-pair
rectangles, and checks the native signed and changed-forcing controls.

## Roadmap

The conditional divisibilities are proved at author standing. Uniform
actual cut selection and exclusion of the exact-zero branch remain open
in the linked research account.
