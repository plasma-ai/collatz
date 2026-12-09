---
name: theory/g2_divergence/L4315_cofinal_genuine_pd_forks
title: Cofinal genuine balanced forks on a divergent H2 history
desc: |
  Full pd transitions force adjacent depth pairs; chronological contact triples yield genuine four-cut forks with exact primitive precision and all source weights retained.
tags: []
sources: []
id: L4315
statement: |
  Let z_0>=2 be one ordinary integer whose shifted shortcut orbit
  z_(t+1)=3z_t/2 for even z_t, (z_t+1)/2 for odd z_t diverges.
  Write d_t=v2(z_t); t is pd if 3d_(t+h)-2h<=3d_t for every h>=0.
  Suppose infinitely many pd times have d_t<=V. Then some fixed
  d<=V has cofinally many adjacent pd pairs (a,a+1) of depths (d+1,d).
  Beyond any cutoff, and for every K, three such starts a<b<c can
  be selected so that e_i=z_(i+d) have contacts
  r=v2(e_a-e_b)=v2(e_a-e_c)>=max(K,2) and s=v2(e_b-e_c)>=r+2.
  Put tau=(a,b,b+1,c+1), N=c+1, M=N+d,
  delta_E=e_a-e_b, delta_O=3(e_b-e_c)/2, g=gcd(delta_E,delta_O),
  alpha=delta_O/g, beta=delta_E/g and kappa=(alpha,-alpha,-beta,beta).
  This is a primitive balanced integer relation on the actual pd bank.
  For H_t=(P_t,R_t), z_t=P_t z_0+R_t, its original initial form
  2^N sum kappa_i H_(tau_i)=lambda(1,-z_0) has odd nonzero lambda.
  Every full shifted pair F_j=2^(N+d+j) sum kappa_i H_(tau_i+d+j),
  j>=0, has odd leading coefficient and odd complete content.
  The first failure satisfies F_1(z_0)=2^(M+1)delta_E delta_O/g!=0
  and has exact primitive precision M+s. Also
  ||kappa||_1>=2^(s-r)+2. There is no primitive-height conclusion.
status: proved
tier: 0
lean: Collatz.L4315.claim
depends_on: [L4314]
created: 2026-10-26T22:00:00Z
updated: 2026-12-09T08:08:24Z
---

# Cofinal genuine balanced forks on a divergent H2 history

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4315_cofinal_genuine_pd_forks/_proof|_proof]]: A decrease in the full pd-depth sequence is adjacent; its cofinal recurrence gives actual balanced forks with a certified genuine initial form.

***

**Standing.** Author-recorded conditional theorem, tier 0. The
[proof](_proof.md) establishes occurrence and genuineness under the
hypothetical divergent-H2 assumptions. It supplies neither useful
primitive height nor a proof of L528.
The declaration named in the `lean:` field, `Collatz.L4315.claim`,
exists in the Lean corpus and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, so the tier stays as recorded. The Lean
proof uses the four-value form of L4314.

The exact split evaluation uses
[[theory/g2_divergence/L4314_balanced_split_image/_index|L4314]].
The [shared evidence](../../../research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/evidence/_index.md)
checks the transition identities and the full forms on finite ordinary
histories. Those histories all converge and are controls only.

The depth ceiling of the selected bank is $d+1$, at most one greater
than the assumed H2 ceiling. Return gaps remain unrestricted. The
relation's odd multiplier need not be minimal in its lattice.

## Roadmap

The stated conditional occurrence of genuine four-cut forks under H2 is closed at author standing (tier 0), with `Collatz.L4315.claim` landed in the Lean corpus.

- [ ] Independent adversarial verification (tier 1) or whole-statement fidelity audit with a non-author clean Lean gate (tier 2).
- [ ] Bound return gaps and supply useful primitive height for the selected forks toward [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]].
