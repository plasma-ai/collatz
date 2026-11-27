---
name: theory/g0_cycles/L1054_additive_congruence_compression_obstruction
desc: "Polynomial choices with controlled gcd loss cannot compress every primitive word."
tags: []
sources: []
id: L1054
statement: "For each odd prime K>=5 set A=bitlength(3^K)+1 and Delta=2^A-3^K. There is an explicit family W_K of exactly 2^(A-K)>2^(K/2) primitive positive rational cycle words with totals (K,A), all cyclic minima >K/36 and spread<16, whose numerators satisfy 0<rho<K Delta and are pairwise distinct. Each residue modulo Delta occurs at most K times. If finite rational choice sets M_K,N_K have denominators coprime to Delta and every M has gcd(numerator(M),Delta)<=G(K), then the congruence N=M rho modulo Delta covers at most K G(K) |M_K| |N_K| words of W_K. In particular polynomial choice counts and polynomial gcd loss cannot cover all W_K for arbitrarily large K, even when arbitrary additive multiples of Delta are allowed."
status: proved
tier: 0
depends_on: []
created: 2026-10-24T10:53:50Z
updated: 2026-10-24T10:53:50Z
---

# theory/g0_cycles/L1054_additive_congruence_compression_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1054_additive_congruence_compression_obstruction/_proof|_proof]]: Argument and exact scope for L1054.

[[theory/g0_cycles/L1054_additive_congruence_compression_obstruction/evidence/_index|evidence/]]: Exact executable author evidence for L1054.

***

This counting theorem permits identities
$N=M\rho-\Delta Q$ with completely unrestricted $Q$.
It rules out a specific class of all-word bounded-term compression,
rather than only monomial rescaling.

**Standing.** Author-recorded, tier 0; the prime-cell theorem is elementary.
No source theorem or numerical lower bound for logarithms is used.

**Scope.** A fixed number of rational S-unit terms with a fixed coefficient
alphabet and polynomially bounded exponents has only polynomially many
choices. The obstruction does not cover a rule available only when
$\Delta\mid\rho$, superpolynomially many choices, or sufficiently large
conductor gcd loss. It does not contradict a reduction on a sparse motif family.

Read [_proof.md](_proof.md) and run [the finite family checks](evidence/_index.md).

## Roadmap

The stated obstruction is closed at author standing. [[research/g0_cycles/uniform_gcd_cycle_exclusion/_index|the uniform cycle-exclusion sketch]] uses it to
separate all-word compression from the open integer-solution-only route.
