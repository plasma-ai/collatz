---
name: theory/g1_tower/L3363_full_prefix_repetition_certificates
desc: "A repeated expanding rational shadow yields an exact full-prefix affine certificate whose complete content and paid asymptotics separate two H1 schedules."
tags: []
sources: []
id: L3363
statement: |
  For the consecutive-depth word (1^2 0)^r_2 (1^3 0)^r_3 ...,
  r_d>=8, the real positive-three chart Y=4 satisfies the entire
  envelope and tending H1. Write its prefix before stage d as
  R_t=(a^O*Y+B_t)/2^t, t=O+E. For a in {3,5}, eta in {1,-1},
  D=a^d-2^(d+1), the form
  F(Y)=D*a^O*Y+D*B_t+eta*2^(t+d)
  has precision K=t+r_d(d+1) on every compatible bank. Its complete
  coefficient gcd is 1 at d=2 and a^(d-1) at d>=3. It is the
  endpoint image of P=1-2q^d at cutoff n=O+d, with paid norm
  a^O(a^d+2^(d+1))/g. In the positive-three case S_n<=4. The
  paid margin of this particular form tends to minus infinity for
  r_d=8 and plus infinity for r_d=2^(d+1), at every fixed positive
  test bank. This excludes the latter special word from every positive
  integer bank, but does not supply a certificate for arbitrary H1.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:56:59Z
updated: 2026-10-27T15:56:59Z
---

# theory/g1_tower/L3363_full_prefix_repetition_certificates

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3363_full_prefix_repetition_certificates/_proof|_proof]]: A repeated expanding rational shadow yields an exact full-prefix affine certificate whose complete content and paid asymptotics separate two H1 schedules.

[[theory/g1_tower/L3363_full_prefix_repetition_certificates/evidence/_index|evidence/]]: Exact full-prefix repetition forms, complete gcds, roots and coefficient prices.

***

Author-recorded, tier 0. The written argument and executable author checks have not received independent review. No whole-pillar proof is asserted.

The [proof](_proof.md) gives the stated scope and its limitations. The [evidence](evidence/_index.md) recomputes the declared finite checks.

## Roadmap

[[theory/g1_tower/L3362_formal_word_continuations/_index|The formal continuation theorem proves why these full-envelope words must still be distinguished from actual integer orbits]].

[[theory/g1_tower/L3360_direct_source_congruence/_index|The direct source lattice allows other independently priced directions when a repetition form loses]].
