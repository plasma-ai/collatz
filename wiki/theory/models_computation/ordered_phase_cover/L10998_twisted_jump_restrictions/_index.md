---
name: theory/models_computation/ordered_phase_cover/L10998_twisted_jump_restrictions
desc: Coprime positive words of average exponent between one and two never have exactly two twisted level jumps; the mechanical case is nonintegral.
tags: []
sources: []
id: L10998
statement: |
  For a positive integer word a of length r>=2, with r<A=sum a<2r
  and gcd(r,A)=1, let P_j=sum_{i<j}a_i and
  n_{Aj mod r}=floor(jA/r)-P_j. Define
  kappa_q=2^{-n_{q-1}}-2^{-n_q} for q>0 and
  kappa_0=2^{-n_{r-1}-1}-2^{-n_0}.
  The support of kappa never has size two. If it has size one, the word is
  a cyclic rotation of the lower mechanical word and gcd(2^A-3^r,C_0)=1.
  Consequently no nonterminal positive ordinary odd 3x+1 cycle has M<=2h+1.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T23:00:00Z
updated: 2026-10-28T23:17:48Z
---

# theory/models_computation/ordered_phase_cover/L10998_twisted_jump_restrictions

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L10998_twisted_jump_restrictions/_proof|_proof]]: Proof with exact scope, original-unit arithmetic, and control checks.

***

For a positive integer word a of length r>=2, with r<A=sum a<2r
and gcd(r,A)=1, let P_j=sum_{i<j}a_i and
n_{Aj mod r}=floor(jA/r)-P_j. Define
kappa_q=2^{-n_{q-1}}-2^{-n_q} for q>0 and
kappa_0=2^{-n_{r-1}-1}-2^{-n_0}.
The support of kappa never has size two. If it has size one, the word is
a cyclic rotation of the lower mechanical word and gcd(2^A-3^r,C_0)=1.
Consequently no nonterminal positive ordinary odd 3x+1 cycle has M<=2h+1.

**Standing:** proved, tier 0 (author-recorded). No independent examination
or kernel construction is claimed. Any published-source qualification in the
proof remains part of this warrant.

**Significance:** Coprime positive words of average exponent between one and two never have exactly two twisted level jumps; the mechanical case is nonintegral.

The [proof](_proof.md) states the hypotheses and limitations. Reproduce the
finite checks from the repository root with
`uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/main.py`.
The [[research/models_computation/ordered_phase_cover/evidence/_index|shared evidence]] specifies its full and quick scopes.

## Roadmap

The stated result is closed at author level. The
[[research/models_computation/ordered_phase_cover/sketch|complete cycle-exclusion sketch]] distinguishes this result from
its missing all-source arithmetic consumer.
