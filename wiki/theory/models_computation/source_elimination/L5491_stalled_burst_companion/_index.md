---
name: theory/models_computation/source_elimination/L5491_stalled_burst_companion
desc: "A half-height companion is below the original canonical rank on a stalled burst family and gives unequal-time mergers before forward rank descent."
tags: []
sources: []
id: L5491
statement: "Let K be a positive integer congruent to 2 modulo 3, and suppose 3^26 K-15=2^(k+4) v with k>=6 and v positive odd. Set n=2^36 K-5, p=2^(k-1) v-1 and q=3^(k-1) v. If q=7 modulo 8, then the shortcut 3x+1 map has the literal merger T^(k+42)(n)=T^(k+1)(p)=(3q-1)/4. The source word is (OOE)^12 EOEO O^k EE and the companion word is O^(k-1) EO. For the canonical rank obtained by removing even factors and replacing each factor of three in the odd part plus one by two, rho(p)=(3^25 K-5)/16<rho(n)=n+1. Every source value through the merger has rank at least rho(n). For every k>=6, the stated guard contains infinitely many positive K."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T04:20:00Z
updated: 2026-10-27T04:23:16Z
---

# theory/models_computation/source_elimination/L5491_stalled_burst_companion

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5491_stalled_burst_companion/_proof|_proof]]: The exact forty-letter prefix, an adjacent-height fold, original-rank eligibility and the absence of earlier rank descent.

***

The [proof](_proof.md) is author-recorded. The familiar adjacent-height
fold becomes useful here because its companion is proved smaller in
the **original** canonical rank, even when it is larger as an integer.
It supplies actual unequal-time mergers, rather than domination alone.

The [burst-switch analysis](../../../../research/models_computation/recursive_source_guards/_burst_switch.md)
derives this family from a failed prime-eleven comparison. It preserves
the complementary guard and the same replacement companion. The family
does not establish termination of every original source or extinction
of the remaining original-source mass.

Exact positive inputs and the executable replay are retained in the
[research evidence](../../../../research/models_computation/recursive_source_guards/evidence/_index.md).

## Roadmap

The displayed guard is covered by literal mergers before forward rank
payment. The complementary scaled pair (3q-1,q-1) still requires a
complete recursive guard catalogue; two first successor formulas are
available, but they are not a closed finite set of carries.
