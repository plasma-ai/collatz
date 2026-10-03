---
name: research/g2_divergence/exact_factorization_l393/leads/short_b_derivation
desc: |
  Worth-a-note lead: clause (b) (the fake-DIV cell is empty) follows
  in two lines from L325's own transfer identity 2^{e_p} x_p = 3^p x_0
  P_p together with L325(c), with no dip-cost quantification. Same
  argument runs in the dual (x+1)-clock off an even-step bank. Grants
  no tier; may cheapen (b)'s verification or kernel lift.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-29T12:20:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/exact_factorization_l393/leads/short_b_derivation

[[research/g2_divergence/exact_factorization_l393/leads/_index|..]]

***

**Status: open. Tier 0, author-recorded, no independent pass. This lead grants
clause (b) no tier and changes no claim's standing** — it records a shorter
route to a statement already on file.

**What it says.** Clause (b) — no divergent orbit is cofinally tame with
convergent reciprocal sum — follows from two facts this claim already cites, in
two lines:

1. L325's transfer identity gives `y_p = x_p / R_p = x_0 P_p`, i.e.
   `x_p = R_p x_0 P_p`.
2. Cofinal tameness gives a fixed `W` with `R_p <= 2^W` for infinitely many `p`,
   so `x_p <= 2^W x_0 P_p` infinitely often.
3. If the reciprocal sum converges then `P_inf < infinity` by L325(c), so
   `x_p <= 2^W x_0 P_inf`, a constant, infinitely often — contradicting
   `x_p -> infinity`. Hence the reciprocal sum diverges. QED.

**Relation to the recorded proof.** This claim carries (b) with a quantified dip
cost ("a `W`-tame time `p` with `x_p >= 2^d` has banked reciprocal mass
`sum_{j<p} 1/x_j >= 3 ln 2 (d - W - log2 x_0)`"). That bound is the quantitative
refinement of the same mechanism; the derivation above is its qualitative
skeleton and needs no constants. Nothing here contradicts the recorded proof —
the two agree, which is the point: (b) is corroborated by a route that spends
only the identity and L325(c).

**The dual form, for the record.** The same argument runs on the `(x+1)` clock
with the bank on the even steps rather than the odd ones: with
`Q_k = prod_{i<k, x_i even}(1 + 1/(x_i+1))`, the exact identity
`x_k + 1 = (n+1) 3^{O(k)} 2^{-k} Q_k` turns L325(e)'s `W`-tameness into the
Archimedean value bound `x_k + 1 <= 2^W (n+1) Q_k`, and divergence then forces
`Q_k -> infinity`, hence `sum_{i even} 1/(x_i+1) = infinity`, hence
`sum_j 1/x_j = infinity` (the even values in the block after `x_j` are
`2x_{j+1}, ..., 2^{v_j-1} x_{j+1}`, whose reciprocals sum below `1/x_{j+1}`).
The two clocks are dual presentations of the oriented `+1`: it banks on the odd
steps in the `x` clock and on the even steps in the `(x+1)` clock.

**Why it might be worth acting on.** (b) is load-bearing wherever the DIV face
is cashed out, and it currently sits at tier 0. A two-line derivation off one
row (L325, tier 1; as of 2026-09-17 it read tier 1 and as of 2026-09-18 tier
0) plus one identity is a cheaper verification target than the dip-cost bound,
and a plausible kernel-lift candidate. This lead records the shorter route;
its independent verification remains open.

**Sign-site.** Both forms are `+1`-exclusive: erase the `+1` and `P == 1` and
`Q == 1`, the banks vanish, and the contradiction with divergence evaporates.
Consistent with L393(c)'s disjunctive fence — a word-count-only instrument sees
neither bank.

**What this lead does not do.** It files no claim, mints no id, proposes no tier
change, and does not touch this claim's doors. It runs no literature survey: the
`x+1` coordinates and `v2(T(x)+1) = v2(x+1) - 1` are elementary and already
recorded as such in this corpus, and no novelty is claimed for the dual form.

**Check.** `evidence/main.py` of the sibling route
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/face_freeze_anchor_form/evidence/main.py|face_freeze_anchor_form/evidence/main.py]]
verifies the `(x+1)`-clock identity (2254 exact identities), the value-bound
equivalence (9016), and the finite-prefix bank-forcing step (7334 tame times, 83
forcing `Q_k > 1`), each with a mutation control. No separate probe is added
here; the asymptotic step is proof-only in either clock.
