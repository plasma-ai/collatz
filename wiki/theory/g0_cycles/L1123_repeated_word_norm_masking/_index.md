---
name: theory/g0_cycles/L1123_repeated_word_norm_masking
desc: "A positive nonintegral repeated word has no regular additive representative of odd norm below its full conductor."
tags: []
sources: []
id: L1123
statement: |
  In the notation of L1122, suppose the reduced denominator
  Delta/gcd(Delta,rho) is a prime p, p divides K and p^2 divides
  Delta. Then eta=(Delta/p)/(z-3) is integral over Z[1/2], and
  every regular y in (z-3,P) has odd determinant norm divisible
  by Delta. Thus mu_B=Delta despite gcd(Delta,rho)=Delta/p<Delta.
  The positive rational word (1,2,2)^5 is an instance, with
  (K,A,Delta,rho,G)=(15,25,19205525,88345415,3841105).
  Its odd values are 23/5,37/5,29/5, so it is nonintegral and
  nonprimitive. For a general reduced denominator q, integrality
  of (Delta/q)/(z-3) over Z[1/2] necessarily implies q divides K.
status: proved
tier: 0
depends_on: [L1122]
created: 2026-10-25T00:42:30Z
updated: 2026-10-25T00:42:30Z
---

# theory/g0_cycles/L1123_repeated_word_norm_masking

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1123_repeated_word_norm_masking/_proof|_proof]]: A monic polynomial for the divided inverse of beta forces full norm divisibility; a repeated positive rational word realizes it.

[[theory/g0_cycles/L1123_repeated_word_norm_masking/evidence/_index|evidence/]]: Exact repeated-word arithmetic, monic integral relation and product-order checks for the norm obstruction.

***

The [proof](_proof.md) shows that a finite overorder can hide the
coefficient-lattice failure of integer closure. Every additive norm then
retains the full conductor even though the word is nonintegral.

**Dependency role.**
[[theory/g0_cycles/L1122_additive_cycle_ideal_minimum/_index|L1122 identifies
the additive ideal with $(\beta,G)$ and gives the determinant interface]].

**Standing and scope.** Author-recorded, tier 0. This refutes the
all-word implication $G<\Delta\Rightarrow\mu_B<\Delta$, including
unrestricted additive support. It does not refute L526 or the corresponding
primitive-word selection problem. Passing to the primitive root before
forming the algebra removes this example. The necessary condition
$q\mid K$ concerns the stated overorder obstruction, not every possible
failure of small norm.

**Verification.** Read the elementary proof and run the exact instance check:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1123_repeated_word_norm_masking/evidence/main.py
```

## Roadmap

The obstruction is complete at author standing. Its
[[research/g0_cycles/uniform_gcd_cycle_exclusion/additive_norm_representatives/_index|primitive-word
scope and failed repairs]] leave uniform cycle exclusion open.
