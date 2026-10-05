---
name: research/g0_cycles/corner_prefix_budget_exclusion_l619/leads/minimality_free_mod_four_residue
desc: |
  Lead (tier 0): the corner-window mod-4 residue without
  minimality — every odd x in (T, X*] whose T-orbit closes at the
  corner cell satisfies x == 3 (mod 4), from clause (i) at k = 2 alone,
  because an even step at time 1 contributes 2/3 to the budget and
  2 t_0 > 3 (D + 1) puts the filed cap strictly below 2/3. Strengthens
  the class-enumeration justification from cycle minima to every
  window ELEMENT of a closing orbit. Novelty unassessed; very likely
  known in general form.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-08-05T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g0_cycles/corner_prefix_budget_exclusion_l619/leads/minimality_free_mod_four_residue

[[research/g0_cycles/corner_prefix_budget_exclusion_l619/leads/_index|..]]

[[research/g0_cycles/corner_prefix_budget_exclusion_l619/leads/minimality_free_mod_four_residue/evidence/_index|evidence/]]: Evidence for the minimality-free mod-4 residue lead -- main.py checks
the exact cap inequality 2 t_0 > 3 (D + 1) on the row's literal
constants, the parity mechanics on every odd x < 2^20 (x == 1 mod 4
has T(x) even and exact B_2 = 2/3; x == 3 mod 4 has B_2 = 0), and the
contradiction B_2 = 2/3 > (D+1)/t_0 as exact fractions. Stdlib only,
exit 0 iff all pass.

***

**Standing: lead, author-recorded (tier 0).** L619's clause (ii) proves
`x == 3 (mod 4)` for a nontrivial T-cycle MINIMUM, and the card's
enumeration remark rides that minimality. This lead records that at the
corner cell the same residue holds with NO minimality hypothesis — the
enumeration restriction to `x == 3 (mod 4)` prefixes covers every odd
window element of a closing orbit, not merely every cycle minimum.

## The observation

**Claim (consequence of L619's clause (i) at k = 2).** Every odd `x` in
the corner window `(T, X*]` whose T-orbit closes at the corner cell
(`T^A(x) = x` with exactly `K` odd steps) satisfies `x == 3 (mod 4)`.

*Derivation.* Suppose `x == 1 (mod 4)`, `x` odd. Then time 0 is an odd
step and `T(x) = (3x + 1)/2` is even (since `3x + 1 == 0 (mod 4)`), so
the length-2 parity prefix is (odd, even) and the prefix budget is
exactly `B_2 = 2^1/3^1 = 2/3`. But clause (i) at `k = 2` caps the
budget of any closing window element by `(D + 1)/t_0`, and

    2 t_0 = 22470003382186042514602
          > 17995672363382782500183 = 3 (D + 1),

so `(D + 1)/t_0 < 2/3` — contradiction. Hence `x == 3 (mod 4)` (whose
first two steps are odd, odd, with `B_2 = 0`). ∎

The arithmetic fact doing the work is that a single even step at time 1
already overruns the corner cap — the cap is that small because the
window floor `t_0` is astronomically larger than the window width `D`.

## What it rests on

Only L619's landed clause (i) (the `B_k < (D+1)/t_0` cap at `k = 2`,
which binds every odd closing window element with no minimality) and
the exact corner constants. A scratch kernel probe confirmed the
statement typechecks and closes against `Collatz.L619.claim`
(declaration name `conv_corner_window_three_mod_four`, derived from the
packaged partB at `k = 2` exactly as above); the probe bytes are NOT in
the tree — this record and the cheap re-derivation are the standing
warrant, and no kernel warrant is asserted.

## What it would establish

- The card's clause-(ii) enumeration remark ("the class enumeration
  over `x == 3 (mod 4)` prefixes loses no corner-cell cycle minimum")
  upgrades at the cell to: loses no corner-cell cycle ELEMENT — the
  same closure-only strength the card's class exclusion already has,
  extended to the residue coordinate.
- Any census or sieve consumer enumerating `x == 1 (mod 4)` prefixes at
  the cell can drop them for elements, not only minima.

## Upgrade path

Land it as a tracked kernel consequence beside the L619 triple (a
`Consequences.lean` deriving it from `partB` at `k = 2`), or fold it
into the card's clause-(ii) remark — either lands the strengthened
enumeration sentence on the card. Novelty is
unassessed against the literature and very likely known in general
form; scope is exactly the filed corner window and cell, nothing wider.

## Evidence

`evidence/main.py` — exact integers, standard library only, exit 0
required, < 1 s. Checks the exact cap inequality
`2 t_0 > 3 (D + 1)` on the row's literal constants (so
`(D + 1)/t_0 < 2/3` exactly); the parity mechanics on every odd
`x < 2^20` (odd `x == 1 (mod 4)` has `T(x)` even and exact prefix
budget `B_2 = 2/3`; odd `x == 3 (mod 4)` has `T(x)` odd and `B_2 = 0`);
and the budget arithmetic `B_2 = 2/3 > (D + 1)/t_0` as exact
fractions.
