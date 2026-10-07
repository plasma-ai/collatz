---
name: research/wall/value_floors/entry_germ_margin_law_l316/doors/truncation_bite
desc: |
  Classifying the class solutions below L316's attainment
  truncation: the two algebraic families (plus root -1 at r >= 3,
  minus root the pole) exist at every r; whether they are the ONLY
  sub-threshold class solutions is verified to r = 20 and open in
  general. Dormant -- the truncation itself is exact and proved;
  nothing downstream consumes the excluded region.
tags: []
sources: []
status: dormant
created: 2026-07-23T22:25:00Z
updated: 2026-10-07T21:11:31Z
---

# research/wall/value_floors/entry_germ_margin_law_l316/doors/truncation_bite

[[research/wall/value_floors/entry_germ_margin_law_l316/doors/_index|..]]

***

The attainment clause of
[[theory/wall/value_floors/L316_entry_germ_margin_law/_index|L316]] is
exact: the attainer E-set at a cell (c, r, d) is the
completion-congruence class truncated below by E >= r + 1 (forced
by the attainer word's arity) and, on the plus sign, by
2^E > rho_d (forced by positivity of the root). What the clause
does not characterize is the excluded region itself: which class
solutions land below the truncation at all.

Two one-parameter algebraic families always do: the plus cell
d = r - 2 at E = r - 2 for r >= 3 (rho_d = 3^r + 2^{r-2}, root
v_0 = -1) and the minus cell d = r - 1 at E = r - 1
(rho_d = 3^r - 2^{r-1}, root the pole v_0 = 1 with infinite germ).
In the checked range (r <= 20, both signs, every cell) they are the
ONLY sub-threshold class solutions. Proving that only-ness
uniformly in r is a statement about the discrete logarithm of
c rho_d base 2 modulo 3^r avoiding the excluded region (E <= r on
both signs, and also 2^E <= rho_d on the plus sign) except at the
two algebraic coincidences; nothing known forces it, and nothing
downstream consumes it -- the theorem's content is unaffected
either way. The door records the classification question for
whoever wants the excluded region mapped exactly.
