---
name: research/wall/wallk/distinct_chain_refinement_l165/doors/consolidated_open_set
desc: |
  Open: does the odd-root distinct-chain window 2^E v_0 > q^r hold
  at every q in {q odd : q - 1 a 2-power} = {3, 5, 9, 17, 33, ...}?
  The set is exactly the degenerate locus of the one-step witness
  family; searches at the four smallest members find no violation
  (q = 3 exhaustive per seed range, q = 5 fence-bounded and
  materially weaker, q = 9 and q = 17 depth-capped), and the
  structural bound v_r PROD(1 - 1/(q v_j)) < 1 constrains any
  violation. A genuine mathematical unknown, both directions live.
tags: []
sources: []
status: open
created: 2026-07-23T22:20:00Z
updated: 2026-10-07T20:58:04Z
---

# research/wall/wallk/distinct_chain_refinement_l165/doors/consolidated_open_set

[[research/wall/wallk/distinct_chain_refinement_l165/doors/_index|..]]

***

**Status: open.**

**The question.** For q odd with q - 1 a power of 2 -- exactly the
set {3, 5, 9, 17, 33, ...}, i.e. q = 2^m + 1 -- does every
forward Syracuse orbit segment of M_{q,-1} with pairwise-distinct
values (equivalently every odd-root backward chain, root-first
(v_0, ..., v_r)) satisfy the window 2^E v_0 > q^r?

**Why this set and no other.** The claim's one-step witness family
(oddpart(q - 1), 1) refutes the window at every other odd q, and it
degenerates -- collapses to the repeated chain (1, 1) -- exactly
when q - 1 is a 2-power. The open set is the degenerate locus of
the refutation instrument, not a horizon of any search. A
resolution must therefore find either a genuinely multi-step
violation mechanism or a proof that distinctness forces the window
when the depth-1 escape is unavailable.

**What is known.** In both directions the ground is thin but real.
Against a violation: the structural bound (statement clause (4))
says any violating chain keeps
v_r PROD_(j=1..r) (1 - 1/(q v_j)) < 1 over pairwise-distinct odd
values, so violations must hug the value floor, and each small odd
value can be spent only once; at q = 9 this excludes depths <= 2
outright (clause (5)); the searches find nothing -- q = 3
exhaustive over all segments from odd seeds <= 2*10^5 (the
length-500 segment cap never fires there: every segment reaches a
repeat first), q = 9 to depth 40 from odd seeds <= 10^5, q = 17 to
depth 20 from odd seeds <= 2*10^4. Toward caution: the q = 5
search is fence-bounded -- 97010 of its 10^5 odd seeds hit the
500-step cap with values still pairwise distinct, so at q = 5 only
depth-<=-500 prefixes are covered and the negative evidence is
materially weaker than the q = 3 leg; deep segments on the open
set are long precisely because M_{q,-1} trajectories there avoid
early repeats, which is also the regime where the product in the
bound has the most room to decay.

**What a resolution needs.** Either direction has a concrete
target. For a refutation: a distinct-valued odd-root segment at
some q = 2^m + 1 with 2^E v_0 < q^r, i.e. E + log2(v_0) < r log2(q)
-- the bound says its values must be spent near the floor, so a
search shaped by the bound (small odd values first, exact rational
bookkeeping of the running product) is the natural instrument, and
q = 5 with its unresolved deep segments is the natural first
target. For a proof: a mechanism converting pairwise-distinctness
into a budget floor when q - 1 is a 2-power -- the depth-1 collapse
(S(1) = 1 exactly on this set, since q * 1 - 1 = 2^m) suggests the
anchor value 1 plays a special role there, and the q = 9 depth-<=2
argument is the template for how the bound plus distinctness closes
small depths; what is missing is any handle uniform in depth.

**The same open set from the witness side.** The consumption witness L147 holds
this question as its
[[research/wall/sign_datum/sign_consumption_witnesses_l147/doors/odd_root_refinement/_index|odd_root_refinement]]
door, with the stakes stated there: either resolution sharpens the q = 3
witness, neither voids it. A resolution lands on both doors at once.
