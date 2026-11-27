---
name: theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator
title: "L2731: Exact cyclic denominator of the shifted gcd"
desc: "L2731: Exact cyclic denominator of the shifted gcd."
tags: []
sources: []
id: L2731
statement: "Let w=(e_0,...,e_(K-1)) have positive integer exponents, E=sum e_i and D=2^E-3^K>0. Put H=gcd_i(e_i-1)>0, M=2^H-1, t_i=(2^(e_i-1)-1)/M, S_j=sum_(i<j)e_i, C_0=sum_(j=0)^(K-1)3^(K-1-j)2^S_j and T_0=sum_(j=0)^(K-1)3^(K-1-j)2^S_j t_j, with C_i and T_i defined by rotation. The positive rational literal-unit 3x+1 cycle of this word is x_i=C_i/D, with 2^e_i x_(i+1)=3x_i+1 cyclically; write x_i=n_i/q with one common reduced positive odd denominator q and odd positive numerators n_i, and put G=gcd_i(n_i+q). Then tau=gcd(D,T_0)=gcd_i T_i, d=D/tau, U_i=T_i/tau, and G/(2q)=M/d. Moreover gcd_i U_i=1, 2^e_i U_(i+1)=3U_i+d t_i cyclically, q=d/gcd(M,d) and G/2=M/gcd(M,d). A failure d<M automatically has every cycle value greater than one; any counterexample to G<=2q therefore has H>=2 and log_2(3)<E/K<2."
status: proved
tier: 0
lean: Collatz.L2731.claim
depends_on: []
created: 2026-10-27T10:24:13Z
updated: 2026-11-23T16:45:28Z
---

# L2731: Exact cyclic denominator of the shifted gcd

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator/_proof|_proof]]: Author-recorded argument for L2731, with its hypotheses and limitations.

***

The [proof](_proof.md) retains exact cyclic closure and separates d from the original reduced denominator q. The exact-gcd hypothesis on H matters: a common divisor alone does not force gcd_i t_i=1.

**Standing.** Author-recorded, tier 0. The declaration named in the `lean:` field,
`Collatz.L2731.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the tier stays as recorded.

**How to verify.** Read the argument on this card and its companion page, where present. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|the shared exact evidence]] states the exact finite checks and their single command; those checks do not prove an open uniform assertion.

## Roadmap

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/_index|the shifted-gcd research sketch]] records the remaining global obligation and the tested repairs. The stated result is complete at author standing; it does not settle the global target.
