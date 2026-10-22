---
name: research/g1_tower/shared_break_ledger_l428/routes/stretch_exit_block_form
desc: |
  The stretch+exit S-unit block form: a maximal near-critical gap-1
  stretch composes through the bounded-bank bridge identity into a
  fixed-place relation with all interior carries 1 — the exit hop is
  the block's unique arithmetic-injection site, forcing any exit
  price into the injection currencies. First exact quanta: the
  ord-divisibility persistence law and the 3-adic write/erase
  dictionary at exit gaps. Posed: the block-level census; the
  record-increment law it was to price is dead on the rank-1 door's
  three walls.
tags: []
sources: []
status: open
created: 2026-07-30T00:10:00Z
updated: 2026-10-22T02:27:14Z
---

# research/g1_tower/shared_break_ledger_l428/routes/stretch_exit_block_form

[[research/g1_tower/shared_break_ledger_l428/routes/_index|..]]

***

**Status: open route (tier-0 throughout). Serves map gap g1 through the
rank-1 door's sharpened exit-price question
([[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]:
at the hop ending a maximal near-critical gap-1 non-increasing-bank
stretch, either g ≥ 2 — where the cofactor law is non-vacuous — or the
bank increases; what does the exit pay, in which currency, and does it
accumulate along H1?). The near-critical regime itself is already
excluded as a tail ([[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579]](iv));
this route prices the exits the exclusion forces.**

Correction: the rank-1 door's block-level census and
obstruction record (tier 0) correct three statements below — the
even-gap 3-adic write `1 + v_3(g/2)` holds only on the separated
valuation face, the cheap-window run cap of the supporting lemma is
false, and the record-increment law the posed census was to price is
dead on three walls — and the door reads the ord-lattice memory channel
as H1-free gap bookkeeping, not a globality source. The block form and
the ord-sieve law stand as stated.

## The block form (one substitution into the bridge identity)

Over a maximal near-critical stretch of length L with exit hop of gap
`g_L`, the bounded-bank bridge identity
([[theory/g1_tower/L580_bounded_bank_sunit_exclusion/_index|L580]](b), carried
verbatim) reads

    m_{L+1}·2^{A_{L+1}} = m_0·3^{D_0} + Σ_{i<L} 2^{A_i}·3^{D_{i+1}} + (2^{g_L} − 1)·2^{A_L},

with every interior carry `2^1 − 1 = 1`: the interior terms are pure
{2,3}-monomials with unit coefficients, and the block's entire non-{2,3}
arithmetic content sits at exactly three sites — the two endpoint
mantissas and the exit carry `2^{g_L} − 1`. **The exit hop is the unique
site where new arithmetic content is injected into the block ledger.**
The nondegeneracy audit (strictly ordered 2-adic valuations
`g_0 < A_1 < … < A_{L+1}`; exactly two odd terms; no vanishing proper
subsum) applies verbatim from the bridge leg. Archimedean structure:
consecutive interior terms have ratio `2·(2/3)^{d_{i+1}} < 1` for
`d ≥ 2` — a four-dominant-term relation with a geometrically dominated
staircase tail. Any exit-price law is therefore a statement about how
often and how heavily these injection sites fire, denominated in the
arithmetic-injection currencies and nothing else — any candidate whose
cost side is a function of other block data is pre-killed by hop
autonomy.

## The exact quanta (executed toy censuses; parent-scale census posed)

- **The ord-sieve persistence law.** If `p | gcd(m, m')` at any hop then
  `p | 2^g − 1`, i.e. `ord_p(2) | g` (the cofactor law, this claim's
  row, GLOBAL form only — local conditioning is vacuous per the door's
  repaired clause 1). Consequences, each exact: no prime persists
  through any gap-1 hop (near-critical stretches are total content
  churn); bank content persists consecutively only along gap words in
  the ord-lattice `{g : ord_p(2) | g}`; total shared log-content across
  an exit is < g bits; every wild gcd > 1 hop sits at an exit (the
  door's census: 16,632 of 152,980 hops, all at g ≥ 2; toy re-check
  3,411/3,411 shared primes obey the ord law). The published-sieve
  composition carries a mandatory typical-vs-adversarial split:
  Erdős–Murty's `ord_p(2) > p^{1/2+ε(p)}` (any `ε(p) → 0`) is a DENSITY
  statement over primes (all but `o(π(x))`), and the enemy picks its primes — for any
  gap `g`, Mersenne factors supply primes with `ord_p(2) | g` and `p`
  up to `2^g − 1`, where the per-instance floor `ord_p(2) ≥ log2(p+1)`
  is TIGHT. So the PER-INSTANCE content of the sieve composition is
  only `g ≥ log2 P` (already carried by the < g-bits arithmetic above);
  content above height P surviving an exit only at `g ≥ P^{1/2+o(1)}`
  is a TYPICAL-PRIME statement, usable for density/generic pricing
  only. Both halves remain aimed at the door's missing input (the
  memory channel of nonconsecutive low-bank returns), with the split
  carried wherever the import is consumed. (The door reads the
  consecutive ord-lattice channel as the `(g − 1)` gap currency in
  another coordinate, H1-free, and so not a globality source.)
- **The 3-adic dictionary.** `a = v_3(2^g − 1)` is 0 for g odd and
  `1 + v_3(g/2)` for g even (lifting the exponent). With
  `b = d + v_3(m)`, THEOREM U gives `v_3(m') = a` if `a < b`, `b` if
  `b < a`, and on the cancellation face `a = b` it may exceed both. So
  gap-1 regimes hold the bank 3-free and odd-gap exits erase to 3-free,
  but an even-gap exit WRITES exactly `1 + v_3(g/2)` ternary digits only
  on the separated face `b > a`: the door's block census finds 13,488
  failures of that write among 150,713 even-gap block exits, every one
  on `a = b` or `b < a` (smallest witness: the orbit of 241), and
  supersedes this route's earlier toy tally of 44,300/44,300. The
  bank's 3-adic content is a function of the gap and the entry state,
  not of the gap alone. A second injection currency, accumulating only
  through the exit schedule; it also shrinks the effective place set of
  the bridge equations at low returns.
- **Payment quantization on the bank rail.** Bank-increase exits pay on
  the lattice `{d·L3} + Z + ε` with strictly positive lattice part
  (strictness `m' ≤ m − 2` on nontrivial non-increasing gap-1 hops —
  Gersonides closure: `2^a − 3^b = 1` only at (1,0), (2,1); the unit
  rungs are the only integral rung-center members over all d, g —
  executed d ≤ 200 sweep with the L328-measure skeleton for d ≥ 100).
  Cheap exits live only at depths with `{d·L3} < δ`, whose spacing is
  the three-distance/Ostrowski structure of the continued fraction of
  log₂3 — exit-SCHEDULE combinatorics, not per-hop deficit pricing
  (the walled per-hop lane is not re-entered: L328 enters only as
  CF-control on the cheap-exit skeleton's sparsity). The door's
  obstruction record kills this cheap-exit Ostrowski skeleton as a
  globality candidate, with the cheap-window lemma below.

## The posed sub-problem (the first probe; census before imports)

The block-level wild census: over long orbits, assemble each maximal
stretch's block identity exactly, verify the valuation ordering, factor
each exit carry, and table (i) which exit-carry primes ever touch later
mantissas and through which gap words (the ord-lattice memory table),
(ii) the (g mod 2, v_3(m')) dictionary at exits, (iii) exit-type shares
stratified by stretch length against the entry-coset tree (the
parity-cylinder enumeration makes the exit distribution an exact
finite-table object, self-selection-free; pilot signal to reproduce:
type-A exit gaps oscillate with stretch length — at exact length 2 the
`g = 3` share is 0.7676 and the `g = 2` share 0.1499, while at exact
length 1 the shares invert to `g = 2` at 0.4859 and `g = 3` at 0.2728
(exact census fractions 24785/32287, 4840/32287, 26371/54272,
14804/54272; the entry-coset tree, conditioned on `g >= 2`, instead gives the
prefix-independent geometric law `P(g = t | g >= 2) = 2^{1−t}` for `t >= 2` — shares 1/2 and
1/4 always — so the oscillation is a property of the orbit-generated
entry multiset, not of Haar cylinders) — a screening table every
foreign import must reproduce). This census prices the currencies of the designed
record-increment law (the door's next pose: a lower bound on
Σ_exits [(g_exit − 1) + v_3-writes + access-deficit] ≥ φ(Q_n) under
suffix-record × first-failure × moving-threshold conditioning — a
dependence structure no published record-process, renewal, excursion,
or equidistribution theorem possesses) before any import is made. That
law is dead as posed, on the door's three walls: its `v_3` currency is
false as stated (the dictionary above), its cheap-window support lemma
is false, and its access currency is not a function of the conditioned
block data (post-tape universality). The door's block-level census
executes items (ii) and (iii) and reproduces the pilot fractions
24785/32287, 4840/32287 and 14804/54272; the census stands as a
screening instrument.
The supporting designed lemma — no orbit of `d ↦ ⌈d·L3⌉` stays in the
cheap window `{d : {d·L3} > 1 − δ}` more than N(δ) steps, which was to
extend the bank-denominated stretch-length cap to the full mixed
regime — is false: for every `0 < δ < 1` and every length some orbit
stays that long (simultaneous density of the powers of `log₂3` on the
torus, by Gelfond–Schneider and Kronecker–Weyl), and the toy caps
N(1/2) ≤ 12, N(1/4) ≤ 6, N(1/10) ≤ 3 fail at `d_0` = 15,252, 12,835
and 12,999 (the door's killed lane).

## Lens and fences

The [[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/moving_threshold_recurrence/_index|gap-one
recurrence screen]] coalesces the unit carries into a positive ESS equation
with `W+1` variables and group rank `W+1`. Its endpoint count, constants,
and moving-threshold packing are explicit, but the count supplies no
exit-payment lower bound and its proof is H1-free. The screen also gives
the exact geometric null's bank-quantum pushforward and the source-pd
necessary-barrier correction. It leaves this route open at the
recurrence-to-payment implication, with no new tower exclusion.

Completion pair: Z_2 (the ordered valuation word and the gap event) vs
R (the dominated archimedean staircase and the bank budget), through
the bridge identity (THEOREM U composed to blocks). The +1 enters as
the interior unit carries and the exit's Mersenne carry — the block
form is the +1's compounding made explicit; sign-site: the exit
alternatives themselves (`g ≥ 2` is a 2-adic event on `3^d·m − 1` where
the cofactor law is non-vacuous). Ghost: no bridge identity exists on
the ghost. Twin: carries negate; divergence-only conclusions are
ghost-tested instead — sign-light fragment status flagged. Fences run:
the cost side is arithmetic-injection currency only (never local
(E, |Δlog₂m|) forms — the door's clause-1 closure); per-exit-event and
per-stretch, never per-hop (the per-hop closure); H1-free quanta are
flagged shared-credit; nothing here is the rate law (the accumulation
question — does the payment accumulate along H1 — is exactly the
door's remaining object). Import obligations named: the order-sieve
statements and Kesten's bounded-remainder theorem are consumed at
statement level pending transcription; mints wait on a coordinated
claim-id allocation.
