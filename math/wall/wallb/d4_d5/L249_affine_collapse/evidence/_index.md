---
name: wall/wallb/d4_d5/L249_affine_collapse/evidence
desc: |
  Machine evidence for L249: the exact collapse identity and label
  transport at members ~2^180 for all six (q, c) and all odd moduli
  in {3, 5, 7, 9, 15}, the memoryless corollary exhaustively,
  pointwise joint reconstruction and predicate set equality, anchor
  and four-family label responses with hard-asserted coverage,
  exact 1/m CRT shares, the six-way census identity (one sha256,
  cells 2^(N-A-1)), the twin relabeling, and the window constant
  negation.
tags: []
sources: []
created: 2026-07-24T03:53:23Z
updated: 2026-07-28T10:09:56Z
---

# wall/wallb/d4_d5/L249_affine_collapse/evidence

[[wall/wallb/d4_d5/L249_affine_collapse/_index|..]]

[[wall/wallb/d4_d5/L249_affine_collapse/evidence/main.py|main.py]]: Exact
verification of the affine collapse identity and modulus-uniform label
transport on all six (q, c) rigs, the memoryless corollary, pointwise and
predicate-level reconstruction, the killer-family label laws with CRT
non-eating, general-q anchors, the sign-blind census equality, and twin
conjugation.

[[wall/wallb/d4_d5/L249_affine_collapse/evidence/verify/_index|verify/]]:
Candidate independent verification code: word-side affine-collapse
reproduction including negative starts. Deterministic,
exact arithmetic, exit 0 = all named checks pass. The source report was
graded void on a reporting-ceremony omission, so this code carries no tier
or refutation warrant unless a contract-complete pass later adopts it.
Distinct wallb_verify2 keeper legs are now adopted below;
adoption is custody only and asserts neither tier nor refutation.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
`--quick` ~0.4 s, full ~1 s; 21 checks) checks, in order: the
collapse -- the exact identity n_i 2^(A_i) = q^i n_0 + C_i and the
label transport at every odd modulus in {3, 5, 7, 9, 15} on members
up to ~2^180 -- separately for all six (q, c); the memoryless
corollary at q in {3, 9} (label = c(-1)^a, never 0) and the q = 5
recurrence with c-recovery, exhaustively for odd n < 2^16 (2^13
quick); pointwise joint reconstruction from (n_0 mod m, word, c)
and predicate-level truth-set equality on seeded predicates; the
CLIMB anchor responses (affine form exact, mod-3 labels constant
-c, mod-5 labels 2-periodic via x -> 4x + 3, twin negated,
conjugation pairing) at t up to 186; the four-family label response
against the prefix window transport with >= 3 odd iterates
HARD-ASSERTED per member; general-q anchors at members ~2^188 with
the q = 9 memoryless-constant leg; the exact 1/m CRT shares on all
four killer layers at m in {3, 5}, t in {14, 186}; the sigma-leg
census (N = 14 full, 12 quick, depth 5): identical dicts c = +1 vs
c = -1 per q, every regular cell exactly 2^(N-A-1), ONE sha256
across all six (q, c), and the Syracuse-word-to-T-word mechanism
(length A + 1) on samples; the twin conjugation termwise with equal
valuation words; and the window constant negation
C_k^(q,-1) = -C_k^(q,+1). The census summary is written to
`output/joint_census.md` (courtesy snapshot, zero evidentiary
weight). The row emits no certificates; the first audits' external
canonical-checker gate is superseded by the self-contained legs
here.
