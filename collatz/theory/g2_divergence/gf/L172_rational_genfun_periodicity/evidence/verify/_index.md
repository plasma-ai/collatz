---
name: theory/g2_divergence/gf/L172_rational_genfun_periodicity/evidence/verify
desc: |
  Second-route check for L172 from the fresh-context adversarial
  round: an exotic-system sweep -- the claim is uniform in
  (a, k, sigma) but the primary evidence lives on 6 systems; this
  harness sweeps 100 (a in {3,5,7,9,11}, odd k in [-9, 9], both
  norms, seeds |n| <= 200; 14,708 closed orbits), verifying the
  Step-5 by-products a false proof would break (onset/period
  sharpening, return-map integrality, e >= 1, x* a cycle member,
  the C1 identity). Exit 0 = all survived.
tags: []
sources: []
created: 2026-07-24T04:50:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/gf/L172_rational_genfun_periodicity/evidence/verify

[[theory/g2_divergence/gf/L172_rational_genfun_periodicity/evidence/_index|..]]

[[theory/g2_divergence/gf/L172_rational_genfun_periodicity/evidence/verify/main.py|main.py]]: ...

***

**Provenance.** `main.py` was written by the fresh-context verifier of the
zeta/gf tail band during this claim's adversarial verification
round, delivered as a complete self-contained script and committed
here verbatim (the verifier-worktree path shim dropped where
present, the only edit; no flags parsed -- `--quick` is accepted
and ignored).

**What it adds.** structural coverage at 100 systems against the filed 6 -- the
uniformity of Lemma A exercised across the (a, k, sigma) space
rather than at its named instances.

**Runtime.** ~2 s.
