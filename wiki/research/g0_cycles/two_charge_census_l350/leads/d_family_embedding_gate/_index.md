---
name: research/g0_cycles/two_charge_census_l350/leads/d_family_embedding_gate
desc: |
  Open literature lead: the d-family algebra here is the in-tree
  half of the published 3x+d embedding (Belaga-Mignotte, Exp.
  Math. 7:2 (1998)): every admissible cyclic word is an integer
  3x+d cycle at d its own determinant and its multiples prime
  to 6 -- so any (M92)/(M92+) residue candidate not consuming
  d = 1 integrality (D | rho at d = 1) is false in the member
  realizing the corner word class. A runnable general-d falsifier
  gate stronger than the c = +-1 twin gate. Tier-0 context.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-10-19T01:47:04Z
---

# research/g0_cycles/two_charge_census_l350/leads/d_family_embedding_gate

[[research/g0_cycles/two_charge_census_l350/leads/_index|..]]

***

**Status: open.** The corpus's d-family algebra is the in-tree
half of a published embedding, whose other half is the carded paper
cited below. In-tree:
[[theory/g0_cycles/L6_cycle_algebra_package/_index|L6 supplies the
rational side -- every parity vector is realized by a rational
T_d-cycle at d = +-1, and that cycle is integral iff D | rho]],
and this claim realizes pair statistics at its cell
(K, A) = (13, 21) (L350's corner cell, a small cell, not the m = 92
corner cell) as censuses of closed two-charge (3x+d)-type chains
riding the divisors of q = 2^21 + 3^13, the cofactor of the
doubled-cell determinant Delta2 = p q. Published (tier-0 context,
cited as literature, not refiled; carded on
[[../library/belaga_mignotte_1998_embedding_3x1_in_3xd/_index|its
card]]): E. G. Belaga and M. Mignotte,
"Embedding the 3x+1 Conjecture in a 3x+d Context", Experimental
Mathematics 7:2 (1998), 145-151, prove -- Prop. 3.11, via the
Prop. 3.6 integrality criterion, with Remark 3.13 stated without
proof for the multiples -- that every
admissible cyclic word (rotations distinct, 2^{p_k} > 3^k) is
realized as an integer 3x+d cycle with d the word's own
determinant 2^{p_k} - 3^k and with its multiples by positive
integers prime to 6 (Remark 3.13, page 149: an even or
3-divisible d leaves the paper's domain); the primitive
divisor-determined d = D/gcd(D, rho) follows from the same
criterion -- cf.
[[research/g0_cycles/area1_shell_l372/doors/bcz_gcd_upper_bound/_index|the
in-tree fibration lemma on L372's bcz_gcd_upper_bound door: every
word at cell (K, A) realizes exactly one primitive 3x+d cycle
with d = D/gcd(D, rho)]].

**The gate.** In the embedding no corner word class is ever empty
as dynamics: every admissible word IS an integer cycle somewhere
in the d-family, and d = 1 membership is exactly the integrality
event D | rho. So any candidate (M92)/(M92+) corner-emptying
residue statement that does not consume d = 1 integrality -- D |
rho at d = 1 -- is false in the 3x+d member realizing the corner
word class, falsely so by an exhibitable witness. This is a
runnable general-d falsifier gate strictly stronger than the
existing c = +-1 twin gate --
[[research/g0_cycles/w92_window_l229/doors/m92_residue/_index|the twin
duty on the (M92)/(M92+) door: any true statement implying (M92)
must consume Delta > 0, else the 3n-1 twin refutes it by
witness]] -- already run mechanically at the corner on
[[theory/g0_cycles/L228_w92_width_kill/_index|L228's twin-gate leg (the
realized 3n-1 cycles admitted at factors 2.5x-4.2x)]] and
[[theory/g0_cycles/L232_corner_harmonic_mean_pin/_index|L232's twin gate
on exact rationals (the 17-cycle's harmonic mean reproduced;
nothing that exists excluded)]]. The twin gate tests one member,
d = -1; the embedding gate tests a member per admissible word
class, and this claim's per-d' censuses at the divisors of q --
the honest 3x+149 cycle among them -- are already-enumerated
witnesses at its doubled cell (26, 42), a worked example of the
gate rather than witness data at the m = 92 corner cell where
(M92)/(M92+) live.

**Where it chains.** [[theory/g0_cycles/_index|The chapter's ranked
residue M92+ -- the one-bit-slack integrality statement at the
corner cell, what a genuinely new idea must prove, consuming
Delta > 0]]: the d-family gate prices in advance which
residue-statement shapes can possibly empty the corner trap,
before any candidate is spent on the one cell that matters.

**Upgrade.** Two steps. The first, holding the embedding statement
against the printed paper, is met at claims-checked grade: the
card reads Prop. 3.6, Prop. 3.11 and Remark 3.13 (pages 148-149)
clause by clause, proofs not verified, and the admissibility
hypotheses are exactly the two above, 2^{p_k} > 3^k and distinct
rotations; at a cell (K, A) with gcd(K, A) = 1 every word has
distinct rotations. The second is to wire a d-family control leg
into every M92+ residue candidate before it is spent: this claim's
censuses at (13, 21) show the witness shape, the m = 92 corner
cell needs its own realizing members, and a candidate that empties
a nonempty d-family member is refuted by witness before it says
anything about d = 1. **Kill:** if the printed criterion does not deliver
the realization at the corner word class as stated -- e.g. the
admissibility hypotheses exclude the corner cell's words -- this
entry records that verdict and the gate reverts to the c = +-1
twin gate alone.
