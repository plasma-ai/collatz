---
name: research/g0_cycles/w92_window_l229/leads/block_residue_automaton
desc: |-
  Open lead: the residue-side half of the zero-bin door's product
  automaton already exists in the corpus under two names -- L59(c)
  computes the full residue distribution of rho mod p as a unipotent
  transfer-matrix corner entry, and a block-length increment doubles
  every suffix of rho, so rho mod p is componentwise periodic in the
  block lengths with period ord_p(2); L531's Lemma T is its two-block
  shadow. The door's hinge reduces to word-class regularity alone.
  Tier-0 lead.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-10-07T20:58:00Z
---

# research/g0_cycles/w92_window_l229/leads/block_residue_automaton

[[research/g0_cycles/w92_window_l229/leads/_index|..]]

***

**Status: open.**

**Where it points.** The
[[research/g0_cycles/w92_window_l229/doors/zero_bin_automaton/_index|zero_bin_automaton
door poses (M92) as product-automaton emptiness at the corner cell --
per-prime 0-bin automata intersected with the block-constraint
automata -- hinging on whether the residual word-class is regular at
block granularity]], and through it the
[[research/g0_cycles/w92_window_l229/doors/m92_residue/_index|(M92)/(M92+)
residue target, the one statement whose truth closes m = 92 below the
brute-force floor]]. The observation: the residue-side component of
that product automaton already exists in the corpus, proved, under
two other names. The door's hinge therefore reduces to the word-class
half alone -- and that same classification is what L531 names as its
own outstanding consumer feed ("classification of bottom-slice words
into two-block translate directions").

**What it rests on.** Two recorded results supplying the residue half,
two pinning the word-class it must meet, each read at its own page's
strength:

- [[theory/g0_cycles/L59_unipotent_transfer_matrix_identity/_index|L59(c)
  computes the FULL residue distribution of rho mod p as the corner
  entry of a product of unipotent bidiagonal matrices read over the
  group ring Z[Z/p], in O(nkp) exact integer additions]]: the census
  is literally an automaton reading the parity word -- state = the
  accumulated group-ring entry, transition = one matrix factor. One
  further line, this lead's own observation and not yet a filed
  lemma: a unit increment of any block length shifts every later
  one-position q_i by one, doubling every suffix contribution of
  rho = sum_i 3^{k-i} 2^{q_i}, so rho mod p is componentwise periodic
  in the block-length coordinates with period ord_p(2) -- the residue
  tracker is finite-state AT BLOCK GRANULARITY, per prime.
- [[theory/g0_cycles/L531_deficit_ledger_trichotomy/_index|L531's Lemma T is
  the two-block shadow of the same fact: every two-block translate
  family satisfies S(w_s) = C0 + C1 (2/3)^s exactly, so its mod-p
  survivor set is empty, everything, or one class mod ord_p(2/3)]] --
  the fixed-cell slice of the block periodicity, already proved with
  realized branch certificates.
- [[theory/g0_cycles/L370_duty_atlas_descent/_index|L370 identifies the
  descent atlas's rung-184 sector with the corner window W92*
  itself]]: the word-class whose regularity is the hinge lives on one
  certified cell, in bijection with the surviving m = 92 corner
  population.
- [[theory/g2_divergence/cyc/L239_corner_reduction_theorem/_index|L239's
  Theorem E* presents that word-class in four equivalent realization
  forms at the elementary Cor-5 ceiling, transcendence-free end to
  end]]: the four presentations against which "regular at block
  granularity" would be decided.

**Honesty rider.** L531's all-survive branch is REALIZED at the corner
prime 17218217 -- million-member translate families at rung 93 on the
same corner cell, with C0 == C1 == 0 -- so the banked ledger prime
alone cannot be counted on to empty the corner: per-prime emptiness can
fail branch-wise at the only prime the ledger holds, as it does one
rung above m = 92. The value here is the reduction
shape -- the residue side is mechanical and finite per prime, the hinge
isolated to class regularity -- never a claim that the finite check
succeeds. And the residue calculus is sign-indifferent counting
infrastructure by L59's own fence, so the transported half can only
ever be the instrument of a residue argument, never the kill: the
m92_residue door's twin duty still gates any closing statement.
Navigation only: this lead asserts that the pieces compose, never
standing -- each endpoint's grade lives on its own page.

**What would upgrade it.** File the block-coordinate residue-automaton
lemma -- rho mod p factors through the block lengths mod ord_p(2), by
L59's transfer identity read on letter runs, generalizing Lemma T from
one translate direction to all block coordinates -- then decide
regularity of the corner word-class from the duty-atlas
parametrization. With both halves in hand, per-prime emptiness of the
product automaton becomes a finite check, and the (M92+) target is
measured honestly against L531's deficit ledger -- what a residue-side
kill must undercut is
[[theory/g0_cycles/L230_w92_closing_price/_index|L230's closing price, the
floor raise to X* = 2^73.8676 that closes m = 92 outright]]. A route
files when the block-coordinate lemma is written down together with
the word-class's block-granularity normal form; the lead dies if the
corner word-class is decided non-regular at block granularity -- the
door's no-branch, with the obstruction recorded there -- since the
residue half then survives as counting infrastructure but the
finite-check reduction is gone.
