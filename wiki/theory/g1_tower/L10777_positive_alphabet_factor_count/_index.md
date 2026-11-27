---
name: theory/g1_tower/L10777_positive_alphabet_factor_count
desc: |
  A sharp formal divisibility count for positive coefficient alphabets, with the singleton exception explicit.
tags: []
sources: []
id: L10777
statement: |
  Let G>=1 and let D be a nonempty finite set of positive integers, W=|D|. Let P in Z[x] be monic of degree k and divide (x^G-1)/(x-1). At most W^(G-k) polynomials C=sum_{j=0}^{G-1} c_j x^j with c_j in D are divisible by P. If W>=2, equality holds exactly when P=(x^G-1)/(x^p-1) for a divisor p of G (including P=1 when p=G). If W=1, equality holds for every allowed P. This is formal polynomial divisibility, not a distribution claim about integer specializations.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T04:35:06Z
---

# theory/g1_tower/L10777_positive_alphabet_factor_count

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10777_positive_alphabet_factor_count/_proof|_proof]]: A sharp formal divisibility count for positive coefficient alphabets, with the singleton exception explicit.

***

For a positive coefficient alphabet $D$, a degree-$k$ formal factor leaves at
most $|D|^{G-k}$ words. For $|D|\ge2$, equality characterizes the repetition
factor $(x^G-1)/(x^p-1)$, $p\mid G$. With one allowed coefficient every
permitted factor attains equality; that case must be separated.

The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/factor_scope|factor-scope
analysis]] explains its application to equal-clock blocks and why the count
supplies neither residual divisibility probabilities nor an integer-cycle
obstruction. Its explicit nonperiodic cancellation fixture is rational.


**Standing.** Proved at author-recorded tier 0 by the complete argument in
[_proof.md](_proof.md), with the published premises stated there. No independent
review or Lean verification is claimed.

**How to verify.** Read the proof and its exact scope, then run from the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/main.py
~~~

The finite checks test identities, integer anchors and specified controls.
They do not replace the infinite arguments or prove an unbounded cycle family.

## Roadmap

The stated claim has no remaining mathematical gap at author standing. The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/repunit_selection|unbounded-depth arithmetic selection and full decoder]]
remain open.
