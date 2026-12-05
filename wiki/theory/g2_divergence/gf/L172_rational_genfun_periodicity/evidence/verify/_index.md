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
  the C1 identity). Exit 0 = all survived. Beside it: a focused
  review of the C3 attribution (2026-12-05; no tier).
tags: []
sources: []
created: 2026-07-24T04:50:00Z
updated: 2026-12-05T03:44:34Z
---

# theory/g2_divergence/gf/L172_rational_genfun_periodicity/evidence/verify

[[theory/g2_divergence/gf/L172_rational_genfun_periodicity/evidence/_index|..]]

[[theory/g2_divergence/gf/L172_rational_genfun_periodicity/evidence/verify/c3_attribution_review|c3_attribution_review]]: Report of a focused review, by an independent fresh-context reader
(GPT-6) on 2026-12-05, of one Standing sentence of L172: whether the
novelty framing of the Bell-Lagarias resolution is unaffected by the
prior-art check. Verdict false, with the replacement sentence, a
derivation of C3 from the cited sources, and the sentences of other
pages that carry the same credit. No tier.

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

**Focused review of the C3 attribution.**
[c3_attribution_review.md](c3_attribution_review.md) is the report of an
independent fresh-context reader (GPT-6), author of none of the pages it read,
filed as returned under a page header. It is separate from `main.py` and from
the round that produced it.

- **Subject.** One sentence of the card's Standing paragraph, on whether the
  novelty framing of the Bell-Lagarias resolution is unaffected by the
  prior-art check, read with the card, `_proof.md`, the
  `prior_art_positioning` door, the leads `lagarias_1990_cor21b` and
  `lane_hardening_pass`, the leads and doors indexes under
  `wiki/research/g2_divergence/gf/rational_genfun_periodicity_l172/`, and the
  library cards, transcriptions and page images the report names, as they
  stood on 2026-12-05. The report's line numbers are those of that day.
- **Verdict.** False. The report gives the sentence that is true, derives C3
  for the whole Bell-Lagarias family from the cited sources, and lists the
  sentences of other pages that carry the same credit. It finds shown the
  application of the finite-state deduction to this series and its combination
  with the published parity result, and finds neither the first appearance of
  that application nor priority for the assembled resolution established.
- **Scope.** A focused review: it carries no tier and is no review of the
  whole statement.
- **Not checked.** The literature scan in `_proof.md` and the lead's refresh,
  hence priority beyond the named works; the journal text of Bell-Lagarias
  against the held preprint; the proofs of the cited theorems; the rest of
  L172, its Lean proof, its evidence and its dependents.
- **Filing edit.** The sentence that named the three files the reader was
  given now says that the repository does not hold them. They are the
  commissioning charge, two short summaries of competing readings of the
  sentence, and an account of edits made to the research pages on 2026-10-31.
  The report cites the last two as "the competing readings" and "the October
  account", with line numbers of those files.
- **The text since.** The card's Standing lists where the pages now differ
  from the text the review read.
