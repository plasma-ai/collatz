---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/auxiliary_modulus_vacuity
desc: |
  Closed (refuted): auxiliary-modulus programs against the closure demand are
  vacuous. The demand Delta | Sigma(w) is p-adically supported exactly
  on the primes of Delta: for any modulus M coprime to Delta the
  demand imposes no constraint mod M whatsoever, killing every
  auxiliary-modulus shadow — covering-congruence programs included.
  Reopen only for an instrument whose modulus provably shares a prime
  with Delta without naming it.
tags: []
sources: []
research_state: closed
review_status: unreviewed
created: 2026-07-31T05:20:35Z
updated: 2026-10-07T21:16:24Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/auxiliary_modulus_vacuity

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/_index|..]]

***

**Status: dead** (an obstruction entry: durable negative space,
tier-0 recorded). The Scope paragraph's former statement that no small
prime is known to divide Delta was corrected on 2026-10-07: at the
corner cell the determinant prime 17218217 divides Delta.

**The obstruction, one line.** The closure demand on a word w is
Delta | Sigma(w). For any auxiliary modulus M with gcd(M, Delta) = 1,
Delta is invertible mod M, so for every residue class s mod M there
exist integers Sigma with Sigma ≡ 0 (mod Delta) and Sigma ≡ s
(mod M): the demand is p-adically supported exactly on the primes of
Delta and imposes NO constraint at any coprime place. Any program
that studies the demand's shadow in Z/M — covering congruences,
auxiliary sieves, spectral analysis mod smooth M, CRT transfers to
convenient moduli — sees the full space and can never exclude a
word.

**Scope.** Every argument whose deciding step reads the closure
demand modulo an M chosen coprime to Delta (in particular every
fixed smooth M built from no known prime of Delta: Delta's full
factorization is unknown, and at the corner cell a small prime
factor is recorded: the determinant prime 17218217 of
[[theory/g0_cycles/L371_t_equals_f/_index|L371]](iv), tier 0).
Arguments reading the demand AT Delta itself, or at a genuine divisor
(which is banked progress -- L371(iv)'s modexp kill at 17218217 is
one), are out of scope.

**Reopen if** an instrument's modulus provably shares a prime with
Delta without naming it — the factorization-free gcd mechanism of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/_index|small-order
strata sieve]] is the recorded example of the legal shape (its
moduli H_d = gcd(2^d - 1, 3^d - 1) intersect Delta exactly on the
primes with small joint order), and any new proposal must exhibit the
same coupling property before spending depth.
