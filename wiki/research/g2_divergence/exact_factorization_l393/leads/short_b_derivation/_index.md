---
name: research/g2_divergence/exact_factorization_l393/leads/short_b_derivation
desc: |
  Worth-a-note lead: clause (b) (the fake-DIV cell is empty) follows
  in two lines from L325's own transfer identity 2^{e_p} x_p = 3^p x_0
  P_p together with L325(c), with no dip-cost quantification -- the
  route L393's recorded proof of (b) already takes. Same argument
  runs in the dual (x+1)-clock off an even-step bank. Grants no tier.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-29T12:20:00Z
updated: 2026-10-07T21:44:50Z
---

# research/g2_divergence/exact_factorization_l393/leads/short_b_derivation

[[research/g2_divergence/exact_factorization_l393/leads/_index|..]]

***

**Status: open. Tier 0, author-recorded, no independent pass. This lead grants
clause (b) no tier and changes no claim's standing** — it restates the
qualitative core of the recorded proof of (b) and adds its dual `(x+1)`-clock
form. On 2026-10-07 this page was corrected: the two-line route is the
tame-value bound L393's proof already runs for (b), not a shorter route. L393
is tier 0: its clauses (a)+(b) survived two ungraded fresh-context cycles,
which warrant no tier.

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

**Relation to the recorded proof.**
[[theory/g2_divergence/L393_exact_factorization/_proof|L393's proof]] empties
the fake-DIV cell by exactly this tame-value bound, `x_p = x_0 P_p R_p <=
x_0 P_p 2^W` with `P_inf < infinity` from L325(c) (L325(e) carries the same
bound), closing on pairwise distinct values where step 3 closes on
`x_p -> infinity`. The quantified dip cost of (b)'s statement ("a `W`-tame
time `p` with `x_p >= 2^d` has banked reciprocal mass
`sum_{j<p} 1/x_j >= 3 ln 2 (d - W - log2 x_0)`") is a separate quantitative
clause, derived after the emptiness from L325(c)'s lower constant, not a step
of the emptiness proof. So the derivation above is the recorded route, not a
shorter one, and nothing here contradicts the recorded proof.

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
is cashed out. The L393 row is tier 0; on its card clauses (a)+(b) survived two
independent fresh-context cycles, ungraded and so warranting no tier, and carry
landed kernel content with no `lean:` pin; the emptiness argument there is already the
two-line one off L325 (tier 1), so this lead offers no cheaper verification
target for (b). What it adds is the dual `(x+1)`-clock form, which no
independent pass has examined.

**Sign-site.** Both forms are `+1`-exclusive: erase the `+1` and `P == 1` and
`Q == 1`, the banks vanish, and the contradiction with divergence evaporates.
Consistent with L393(c)'s disjunctive fence — a word-count-only instrument sees
neither bank.

**What this lead does not do.** It files no claim, mints no id, proposes no tier
change, and does not touch this claim's doors. It runs no literature survey: the
`x+1` coordinates and `v2(T(x)+1) = v2(x+1) - 1` are elementary and already
recorded as such in this corpus, and no novelty is claimed for the dual form.

**Check.** `evidence/main.py` of the route
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/face_freeze_anchor_form/evidence/main.py|face_freeze_anchor_form/evidence/main.py]]
verifies the `(x+1)`-clock identity (2254 exact identities), the value-bound
equivalence (9016), and the finite-prefix bank-forcing step (7334 tame times, 83
forcing `Q_k > 1`), the first two each with a mutation control and the third
with a non-vacuity assertion. No separate probe is added
here; the asymptotic step is proof-only in either clock.
