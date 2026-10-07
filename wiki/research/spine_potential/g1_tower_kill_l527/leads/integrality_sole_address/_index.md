---
name: research/spine_potential/g1_tower_kill_l527/leads/integrality_sole_address
desc: |
  Finite-window realized-word counting equals positional counting
  on the stated depth-word class. A candidate supply-side routing
  conclusion through L614's corollaries holds only in their
  finite-prefix reading, never on an integer orbit carrying DIV* and
  H1. The forest pincer's raw-count stall
  motivates a weighted transfer-operator approach; it does not
  exclude new constraints or other inputs.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T11:04:09Z
updated: 2026-10-07T22:12:44Z
---

# research/spine_potential/g1_tower_kill_l527/leads/integrality_sole_address

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/integrality_sole_address/evidence/_index|evidence/]]: The finite-window exchange-rate check: the source class of every depth
word at g = 1 is a residue class mod 2^L in the anchor (L the raw
prefix length), so its least member has at most L bits and realizes
the word — 775 words exhaustive over 1–3 hops plus four large rays,
zero violations. Realized-word counting equals positional counting.

***

**Status: open (candidate routing consequence; tier 0,
author-recorded). Rungs are labeled per sentence; the routing
identification at the end is prose judgment, not a theorem.** L614's
corollaries were found refuted as first stated on their
finite-prefix-to-integer transfer, and
[[theory/g1_tower/L614_supply_side_positional_saturation/_index|L614]]
restates them in the finite-prefix reading only: proved at tier 0 for
finite-prefix realizations of the word, with nothing claimed about an
integer orbit that itself carries DIV\* and H1. This page consumes them
in that reading.

## The saturation word and candidate routing inference

**(1) Saturation word (tier 0;
[[theory/g1_tower/L614_supply_side_positional_saturation/_index|L614]]).** There
is an explicit anchor word `w` satisfying `DIV*(w)` and `H1(w)` — by
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]] the *complete*
positional content of L527's horn — on which
[[theory/g1_tower/L600_post_tape_universality/_index|L600]] LEMMA A forces the
bank to rise strictly at **every** hop, for **every** source mantissa, and
whose finite prefixes are realized by positive integers with every bank
above any prescribed floor. L614 COROLLARY 1 asserts that no supply-side
instrument reading only positional data plus DIV\*, H1, and the displayed
L577/L578/L598/L600/L610/L612/L613 statements, with its landing index and
floor fixed by the word's data, can force a low bank landing on
finite-prefix realizations of `w`. It claims nothing about one actual
orbit carrying DIV\* and H1: the transfer from changing finite-prefix
realizers to one orbit was refuted as first stated and is not asserted.

**(2) Candidate routing inside L600's own trichotomy.** L600's COROLLARY
offers three inputs: (i) the infinite tail (divergence or H1's
quantifier); (ii) the seed's own bitlength; (iii) archimedean `x_N`
against the seed, which L326 pre-kills. L614 COROLLARY 2 states that,
because the witness has (i), **(i) consumed only as positional truth of
the word is insufficient for bank-level conclusions on finite-prefix
realizations**, and (iii) is dead; an instrument leaves COROLLARY 1's
class only by reading (i) on the orbit itself — for `w` this presupposes
the **integrality of `ν(w)`**, L601's address — by a seed-dependent
landing index or floor (route (ii)), or by an additive global currency
outside the display set. It does not claim (i) insufficient on an integer
orbit that itself carries DIV\* and H1, and the named display set does
not exhaust possible new inputs.

The routing question concerns the inference "we consume the infinite tail,
so we clear the post-tape class" —
[[theory/g1_tower/L610_two_run_hop_ceiling/_index|L610]] §4 states it in exactly
those words ("the infinite tail is consumed ONLY through L29(i)'s
divergence input"). A supply-side sketch using this route must explain how
its tail hypothesis and bank conclusion hold on the same realizations.
The corollaries, in their finite-prefix reading, do not establish a
blanket rejection rule for new tail-based arguments.

## The finite-window exchange rate (exact, tier 0, negative)

For the finite depth-word class here, mere realizability does not reduce
the positional count. The source class of a depth word is a
residue class modulo `2^{A_W+1}` in `m_0`, i.e. modulo
`2^{d_0+A_W+1} = 2^L` in the anchor, where `L = Σ_{i≤W} d_i + (W+1)` is
the raw prefix length through the terminal odd-run exit. Its least member
therefore has **at most `L` bits** and, by L30(ii), realizes the whole
word. So **every finite depth word of raw length `L` is realized by a
positive integer below `2^L`**: finite-window realized-word counting is
*identical* to positional counting. This count does not distinguish which
infinite words have one fixed integer seed. (The `w_0 = 1` scoping is
exact: the all-zero word's least positive realizer is `2^L` itself,
`L+1` bits.)

Verified by `evidence/main.py` (exits 0): 775 words exhaustive over 1–3
hops with coordinates in {1..5}, 0 violations; plus four large rays, e.g.
`d_0 = 99`, 5 hops, `L = 2074`, minimal realizer of 2073 bits, word exact.

```sh
python3 wiki/research/spine_potential/g1_tower_kill_l527/leads/integrality_sole_address/evidence/main.py
```

**Consequence within the stated counting class.** Discarding a prefix
solely because it lacks any positive integer realizer cannot improve
the raw positional count. This does not rule out finite computations
establishing additional restrictions or supporting a proved reduction.
A tail-coherent integrality theorem is one proposed continuation; the
broader routing conclusion reaches only as far as COROLLARY 2's
finite-prefix reading.

## Why the one grade that killed the analogous witness does not kill this one

[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]]'s ghost — the
same `⌈3d/2⌉` ray, read as abstract sizes rather than anchor depths — dies
class-wide at the backward-tree grade. The recorded mechanism is specific:
the ghost doors page records "S\* fails the first backward-tree axiom at
every ghost (**no ghost has preimages in the required geometry**)", and
[[theory/g2_divergence/bx/L96_backward_package_bx/_index|L96]] (tier 0,
Krasikov–Lagarias) records "the ghost-ray member S\* fails BX1".

**Proved, trivially, and it matters:** that mechanism cannot transfer.
Every anchor of every finite-prefix realization of `w` is a genuine
positive integer `x_i = 2^{d_i}m_i − 1`, so it has the unique even
preimage `2x_i` and the full odd-preimage law BX1 demands. The witness is
arithmetic exactly where L34's ghost is abstract. So the BX-grade death of
the *sparse-ray shape* leaves these finite-prefix witnesses standing.
It does not carry COROLLARY 2 past its finite-prefix reading. Whether some
*other* BX-grade argument reaches the witness is open (the probe rides
L614's roadmap).

## The convergence worth acting on — prose judgment, flagged as such

The forest pincer is already charted on
[[research/spine_potential/g1_tower_kill_l527/doors/unexplored_leads_tower/_index|unexplored_leads_tower]]:
complete invariance + backward-tree floor turns the tower kill into
counting, and its recorded stall is exact — "the raw pincer dies against
the trivial ceiling; it bites only with an **integrality-reading ceiling**
(realized-deep-word counting, or the weighted ceiling from the
depth-marked transfer-operator lead on the shallow door)."

**The candidate judgment:** the pincer's stall motivates an integrality
reading of `ν(w)`, the address COROLLARY 2 proposes from the supply side.
The raw finite-window count cannot perform that reading: its trivial
ceiling **is** `2^L`, and mere realized-word counting cannot beat it.
The *weighted / depth-marked transfer-operator* form named by the door is
a proposed repair of this particular count. A new restriction on the
counted words or another input may support a different argument. The
pincer's stall does not prove that every route must take the proposed
form, and the interpretation through COROLLARY 2 holds only in its
finite-prefix reading.

**The honest hazard, stated up front.** Route (ii) is the per-orbit
*ineffective* variant the door's
[[research/spine_potential/g1_tower_kill_l527/leads/ineffectivity_quantifier_note/_index|ineffectivity
quantifier note]] admits. An instrument pursuing this branch may be
non-uniform in seed bitlength. That weakening is available within the
proposed route; no affordability or existence statement follows.

## Standing disclosures

Tier 0 throughout; no promotion of own work. Consumes L577 (tier 1),
L578, L600, L601 (tier 0), L96 (tier 0), L379 (tier 1, fenced to the hop
identity), L30 (tier 1) and L34 (tier 1), cited at their filed standing;
on 2026-10-07 L577's tier, formerly grouped with the tier-0 rows, was
brought to the ledger's tier 1. Does **not**
consume NBT-Q, any L610 numerical bound, or any L591 face. **No novelty is
claimed:** L600/L601 already own the obstruction class and its integrality
address, the ray is L34's, the backward kit is Krasikov–Lagarias via L96,
and the corpus-wide Steiner / Simons–de Weger prior-art sweep remains owed.

## Historical assessment

An earlier assessment of this lead treated L614's corollaries and the
finite-window exchange rate as naming a sole supply-side address and
made that routing recommendation binding on the front's later attacks.
The assessment cited the S-unit/radical and coset
closures on the
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]
door as corroboration and proposed a tail-coherent theorem on the
integrality of `nu(w)`, TIF\*'s content, using a weighted/depth-marked
transfer operator. This is the historical strategy assessment, not a
current admission condition or a warrant for L614's corollaries beyond
their finite-prefix reading. The scoped counting result, proposed continuation,
and per-orbit ineffectivity qualification remain available as described
above.
