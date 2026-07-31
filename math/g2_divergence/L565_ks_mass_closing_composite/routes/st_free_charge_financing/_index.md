---
name: g2_divergence/L565_ks_mass_closing_composite/routes/st_free_charge_financing
desc: |
  Open route: finance the ST-free charge route honestly. The
  per-window "chain factor ~0.66j" has no carrying clause in any
  filed row, and the charged class hides a sliver between three
  distinct threshold constants; the repair is a gap-weighted
  census cap (or the D3-weld expansion) plus a three-way class
  split at g*(j), with the sliver leg financeable today from
  L343(a) and definitions. First probe: the j <= 14 exhaustive
  gap-weighted census against the 0.66j display and 2^j/j^3.
tags: []
sources: []
status: open
created: 2026-07-31T09:20:00Z
updated: 2026-07-31T09:20:00Z
---

# g2_divergence/L565_ks_mass_closing_composite/routes/st_free_charge_financing

[[g2_divergence/L565_ks_mass_closing_composite/routes/_index|..]]

***

**Status: open.** Recorded by its author; tier 0. Lead language throughout:
navigation for the front that owns the claim, never standing.

**The defect this route repairs.** The composite's ST-free charge route
(hypothesis (2)(ii): O(j^2) per window) prices each window as the tier-1
per-run cap 2L\*(j)-1
([[g2_divergence/div/L343_dwell_cap_theorem/_index|L343]](a)) times a
"chain factor ~0.66j" — and that factor is UNSOURCED: it occurs only inside
L565/L416's own statements, evidence docstrings, and the two G3 doors, and
no filed row states a per-window run-multiplicity bound of any shape. Its
two candidate sources both fail at scope level: L535's sharing constant
S_j = g\*(j)+G_eps(j)+1 is an unexpanded source object (tier 0, g\*-laden —
not ST-free in any scope-relevant sense), and the definitional bound
runs-per-window <= gap yields 0.66j exactly and only where gap < g\*(j),
while on long-gap windows the wedge's own ceiling (gamma < 1 + j^{3+eps}/2,
[[g2_divergence/div/L536_corridor_entrance_band_package/_index|L536]](v)/[[g2_divergence/div/L341_spray_window_census/_index|L341]])
admits up to ~j^{3+eps}/2 runs per window, so charging (2L\*-1) x gap gives
divergent level mass against the j^4-shaped count caps. Consequence, stated
plainly: on long-gap and up-exit beyond-threshold windows NEITHER charge
route is currently financed — the ST charge is unstated there (see
[[g2_divergence/L565_ks_mass_closing_composite/leads/lemma_st_statement_absence/_index|lemma_st_statement_absence]])
and the ST-free factor is missing mathematics, so "the fallback is already
financed" overdraws the record.

**The sliver.** Three distinct threshold functions ride one 0.66j-shaped
display: the far-band gap threshold r(j)+1 ~ j/log2(3) = 0.6309j
([[g2_divergence/div/L538_far_band_window_cap/_index|L538]]), the charged
class's boundary Theta_eps(j) = j/1.50658 = 0.6637j (L341(vi), T3a), and
the charge's own constant g\*(j) ~ j/h_inf = 0.6642j (L341's
capacity-crossing erratum; L536(i)'s evidence certifies 1/h_inf in
(0.6641, 0.6642)). The slope gap 1/1.5056439 - 1/1.50658 = 0.00041267 is
exact, so the band (Theta_eps(j), g\*(j)) — beyond-threshold, non-dipping
eligible, below the capacity crossing — holds ~0.95 integer gap values at
j = 2311 and grows without bound. On that sliver the chain factor IS
definitionally financed (runs <= gap <= g\*(j)), so the per-window charge
(2L\*(j)-1)(g\*(j)+1) ~ 0.88j^2 rides L343(a) plus definitions.

**The posed sub-problem.** Two independent legs, either of which lands the
route: (i) mint the gap-weighted per-level count cap
Sigma_g g N_j(g, non-dipping, gap > Theta_eps(j)) at the 2^j/j^3 shape —
L341(iii)'s census N_j(g,E) <= C(E-1,g-1)(2^{max(j-E,0)}+1) is already
gap-resolved, so the mint is a weighted summation of an existing census,
which retires the per-window factor entirely; or (ii) expand L535's D3 weld
(excess >= 2 forces an interior dip) far enough to confine non-dipping
windows to gap = O(j). Alongside either leg, re-pose the composite's citable
charge form as the three-way class split {gap >= g\*(j)} (ST leg, hostage to
the statement import) / {sliver: financed today at tier-1 + definitions} /
{residual long-gap and up-exit: the leg this route's mint must cover}.

**What landing buys.** Hypothesis (2)(ii) becomes real on the full charged
class — the composite's only honestly financed charge leg — and the
G3-door dependence reduces to the crossing class alone; with the count legs
at their recorded standing the charged sum's arithmetic (already exact in
this claim's evidence) cashes through L343(c) + L330(a) as the schema
states.

**First probe (cheap, decisive both ways).** Extend the L341-style
exhaustive orbit-free census (j = 10/12/14, exact integers, minutes of
runtime) to tabulate per level (i) the maximum runs chained by a returned
non-dipping beyond-threshold window and (ii) the gap-weighted count
Sigma_g g W_j(g) over gap > Theta_eps(j), against the 0.66j display and the
2^j/j^3 shape. Shape-consistent output validates the mint and re-poses
hypothesis (2)(ii) on it; a small-j window chaining more than ~0.66j runs
forces the citable form to demote the ST-free route to the
sliver-plus-corridor classes. Either outcome is a priced, filed-form
sharpening of this claim's charge financing.

**Sign-site.** The charged identity's +1s form a quartet, and the split
must respect it: one convention +1 (the charge/share endpoint — G4's
convention pin, movable only coherently with L535's sharing constant) and
three theorem +1s that cannot move (the census pin's exponent
2^{E+1} > 3^g, strict because the affine carry is positive — the +1 of
3x+1 itself; the crossing surplus #up = #down + 1 of L330(c); the carry's
positivity). No kill is claimed anywhere on this route: it finances a
CONDITIONAL cashing schema (this claim's own scoping), never an
unconditional DIV closure.

**Fences.** The graded dead terrain beside the kill shell
(forced_window_reduction) is not consumed or contradicted here; the
L585 regular-variation fence stands as the prosecution check on any
weight-design shortcut attempted in place of the mint.
