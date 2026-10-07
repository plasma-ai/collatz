---
name: research/wall/wallb/d2_d3/horizon_non_closure_l301/leads/jumpx1_read_vector_classes
desc: |
  Lead for L301's successor repair: the exact closed form of the
  JUMP_X1 read vector at every t, its maximal constancy classes
  C(eps, v) partitioning Z \ {0, 1}, why the t == 3 (mod 4) qualifier is
  necessary, and two latent scope defects in L301's tracked evidence
  gate. Runnable probe under evidence/.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-27T12:21:19Z
updated: 2026-10-07T22:38:32Z
---

# research/wall/wallb/d2_d3/horizon_non_closure_l301/leads/jumpx1_read_vector_classes

[[research/wall/wallb/d2_d3/horizon_non_closure_l301/leads/_index|..]]

[[research/wall/wallb/d2_d3/horizon_non_closure_l301/leads/jumpx1_read_vector_classes/evidence/_index|evidence/]]: Probe for the JUMP_X1 constancy-class lead: forward simulation of
the tracked map through L301's own evidence module at every t in
[8, 100], the LTE closed forms to j <= 200, the class partition,
maximality, and the odd-t-only literal in the tracked gate. Exit 0
= green; runtime well under 10 s.

***

**Where it points.** L301 is refuted as stated on proof standing (its
part (iii) consumes rows that stood at tier 0 at verdict filing). Separately,
its part (ii) calls JUMP_X1 "a pure alpha row: every read constant" without
a parameter restriction while the proof extracts constancy only on
`t == 3 (mod 4)`. The successor row L558 states that qualifier in the
proposition. This lead records the sharper question the qualifier
invites — why 3 mod 4, whether
the restriction is necessary, and what the best available statement is —
whose answer L558 states as the full fiber partition: the strongest true
form rather than the minimal patch.

**The observation.** Write `Lm(j) = nu2(3^j - 1)`, `Lp(j) = nu2(3^j + 1)`.
For EVERY t >= 2, the JUMP_X1 increment vector over
`U_PRIMARY = (x, x+1, x-1, x+3, 3x+1)` is

    D(t) = (-1, 1, 1 + Lm(t-1), 1 + Lp(t-1), 1 + Lm(t)).

Derivation: `x_0 = 2(2^t - 1)`, so `k0 = t`; one even step gives `2^t - 1`,
then `T^j(2^t - 1) = 3^j 2^(t-j) - 1` by induction, so the word is
`0 1^(t-1)` and the endpoint is `2*3^(t-1) - 1`. Reading each coordinate at
window start and end (the endpoint's neighbors `2(3^(t-1) -+ 1)` and
`2(3^t - 1)` carry the 2-adic orders) gives the display. By LTE,
`Lm(j) = 1` (j odd) / `2 + nu2(j)` (j even) and `Lp(j) = 2` (j odd) / `1`
(j even), so splitting by the parity of t:

    t odd  (v = nu2(t-1) >= 1):  D = (-1, 1, 3 + v, 2,     2)
    t even (v = nu2(t)   >= 1):  D = (-1, 1, 2,     3, 3 + v)

Hence D is constant exactly on each class

    C(eps, v) = { t == eps + 2^v  (mod 2^(v+1)) },  eps in {0,1}, v >= 1,

of density `2^-(v+1)`; the classes partition Z \ {0, 1} (given t, take
`eps = t mod 2`, `v = nu2(t - eps)`; densities sum to 1), no two classes
carry the same vector (each is maximal), and D(t) is a function of
`(t mod 2, nu2(t(t-1)))` and nothing else. L301's grid class
`t == 3 (mod 4)` is exactly `C(1, 1)`, the densest odd class, with
`D = (-1, 1, 4, 2, 2)`.

**What this settles for the successor.**

1. The qualifier is necessary, not a proof artifact: D genuinely varies off
   any single class (six distinct read vectors on odd t alone in [8, 100]).
2. The refuted row's conclusion survives the repair: a pure-alpha slope row
   needs D constant along one infinite family, and every C(eps, v) is
   infinite — `t == 3 (mod 4)` suffices, so `alpha(L3 - 1) <= 0` and with
   the JUMP_X row `alpha = 0` are unharmed.
3. A strictly stronger statement is available at no extra cost: constancy on
   the full partition with its explicit v-dependence, covering every t.

**Two latent scope defects in L301's tracked evidence gate** (the same
restriction, baked in where the all-odd grid hides it):

- `evidence/main.py` (the read-vector assertion) writes the fourth
  coordinate `D_{x+3}` as the literal `2`. That is `1 + Lp(t-1)` at ODD t
  only; at even t the true value is 3. The tracked grid
  (`base_t = 163`, step 4) is entirely odd, so the run stays green and the
  restriction is invisible in the assertion itself. L558's evidence asserts
  the general closed form with its explicit parity split, so the
  restriction is visible where it is asserted and the odd-grid literal
  defect is not repeated there.
- `evidence/main.py` gates its grid reach at `bit_length >= 181`
  (i.e. >= 2^180) while the surrounding prose advertises members beyond
  2^190. The prose is true (grid t reaches 199); the gate is looser than
  the prose it backs — a one-line strengthening.

**What it rests on.** The runnable probe `evidence/main.py` here: forward
simulation of the tracked map through L301's own `window_profile` at every
`t in [8, 100]` (not only the mod-4 grid), independent re-derivation of both
LTE closed forms to `j <= 200`, the class partition, maximality, and the
odd-t-only literal, all as named checks, exit 0 = green.

**What would upgrade it.** Nothing further is owed: L558 states the
full-partition form with the proposition-level qualifier, carries the
parity-split closed form in its evidence, and its whole-statement
fresh-context pass returned refutation-failed with the dual dependency
grade. What this lead still tracks on its own are the two latent scope
defects above, live in L301's tracked evidence gate. The card stands as an
author-recorded observation; as a research note it carries no tier.

Related pages: [[theory/wall/wallb/d2_d3/L301_horizon_non_closure/_index|L301]] —
the refuted row whose statement defect this lead scopes;
[[theory/wall/wallb/d2_d3/L301_horizon_non_closure/_proof|L301 proof]] — the frozen
argument whose subsequence extraction the closed form generalizes;
[[theory/wall/wallb/d2_d3/L558_horizon_non_closure_repair/_index|L558]] — the
successor row stating the qualifier and full fiber partition.
