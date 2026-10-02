---
name: research/spine_potential/g1_tower_kill_l527/leads/whole_history_weld_escape
desc: |
  The finite escape from the clearance-conditioned wall: whole-history
  and positive-density grammar conditioning evade the block-support
  restriction, and the escape is REAL on integers — three named seeds
  carry post-tape compliant pd anchors at V up to 12, where the measured
  ~1.5-1.6 bits/V cost law predicted. The staircase route is dead;
  PROPOSITION Delta makes the deficit law exact (candidate proof) — only
  the Delta-vs-grammar correlation stays open, the named claim-sized
  question.
tags: []
sources: []
research_state: candidate
review_status: needs_update
created: 2026-07-30T19:00:00Z
updated: 2026-09-07T06:00:46Z
---

# research/spine_potential/g1_tower_kill_l527/leads/whole_history_weld_escape

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/whole_history_weld_escape/evidence/_index|evidence/]]: Three exact-integer legs behind the escape -- the bounded whole-history compliant-prefix sweep over all odd seeds below 20000 reproducing the recorded census, direct full-orbit verification of the three named witnesses, and Proposition Delta's exact deficit law (a bijection onto odd residues, checked at N = 12 and 14) with the value-enumeration deviation reconciled as last-letter conditioning; main.py exits 0 iff every check is green.

[[research/spine_potential/g1_tower_kill_l527/leads/whole_history_weld_escape/verification_record|verification_record]]: Non-author adversarial disposition for this lead (an isolated
fresh-context verification scoped to PROPOSITION Δ only) —
refuted-as-stated on the mandatory dependency leg alone: the
filed proof consumes the live author-only L600 dictionary row.
PROPOSITION Δ itself survived every direct attack, including all
boundary and sample-space checks. The verdict stands as recorded; no
tier is asserted; the lead remains tier 0.

***

**Status: open; tier 0 throughout — author-recorded. Rung:
`Computational evidence` for the sweeps (extrapolations labeled as such);
`candidate proof` for Proposition Δ; one open question sized as a claim.**
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]],
[[theory/g1_tower/L578_clearance_financing_cap/_index|L578]] and
[[theory/g1_tower/L600_post_tape_universality/_index|L600]] are consumed at tier 0,
read live.

## 1. What this lead is about

The
[[research/spine_potential/g1_tower_kill_l527/leads/clearance_conditioned_wall/_index|clearance-conditioned
post-tape wall]] is cofinal only in finite sub-demands of `DIV* ∧ CG`
**supported on one late consecutive block of pd anchors**. Its witnesses
obtain post-tape placement with a transplantation prelude, and every prelude
anchor has depth exactly **1** (that lead's Lemma 1), so by L578(a) a pd
one carries `Q ≤ 5` and the threshold clause dies there. Measured (the
wall's prelude census): of its own 89-block witness, **87 prelude anchors
are pd, all of depth 1, all with `Q ≤ 4`, all violating `CG(4)`'s
threshold clause**; the very first anchor of the orbit is pd with
`d = 1, Q = 1`. CG-density (core anchors / all anchors to the core's end)
falls `4/94 → 5/151 → 6/239` as the schedule lengthens — the core grows
like `L` while the prelude grows like `log_3 y`, i.e. like the word
length.

So two finite (or near-finite) conditionings escape the wall's family:

- **whole-history**: `CG(V)`'s threshold clause at *every* pd anchor from
  index 0 to the block;
- **positive density**: the threshold clause on a set of pd anchors of
  density `≥ ρ`, for any fixed `ρ > 0`.

This lead records what happens when the whole-history demand is asked
properly — of words, and of integers.

## 2. The staircase route to it is dead (and why)

A whole-history witness cannot use a prelude, so a staircase witness must
start at the seed. Post-tape placement at scheduled anchor `i` then reads
exactly `Δ(w) ≥ N − r_i`, where

    Δ(w) := N − bitlength(R_N),      R_N ≡ −C_N·3^{−O_N} (mod 2^N)

is the **leading-zero deficit** of the word's own minimal lift (L600's
dictionary), and at the last scheduled anchor `N − r_i = d_last + 1`.

Measured (`Computational evidence`): across 28 near-critical staircases
(`d_0 ∈ {5, 6, 8, 12, 17, 24, 33}` × 3–6 levels, `N` up to 1406) and 9
perturbed schedules, `Δ ∈ {0,…,3}` **always**, against requirements of
6–540. The only sweep words achieving post-tape placement at their last
anchor are the two whose late anchors have depth 1 — `(10)^40`, whose
minimal lift is literally `R = 1` (the `1↔2` cycle, `Δ = 79`), and the
one-deep-run-then-shallow schedule — and both are killed by the threshold
clause via L578(a). Post-tape placement and the clearance-threshold clause
are in direct competition, and the competition is quantified — the same
tension that forces the wall's shallow prelude, seen from the other side.

**The staircase family cannot supply a whole-history witness, and the
reason is a tape statement about its own cylinder residue.**

## 3. But the escape route IS realizable — by ordinary integers

Asked directly of the positive integers rather than of staircase words,
the answer flips. Define, for an odd seed `n` from its full executed
orbit: the **compliant prefix** at threshold `V` = the longest prefix of
the pd-anchor list with every `Q > V`; a compliant pd anchor is
**post-tape** when its clock index is `≥ bitlength(n)`. A seed with `k`
post-tape compliant pd anchors satisfies a finite sub-demand naming
**every** pd-anchor index from 0 to the block — precisely the demand the
wall's family cannot realize.

Sweep of 1,500,000 odd seeds (`n ≤ 3·10^6`), exact integers
(`Computational evidence`):

```
     V  best k      seed  bits  compliant prefix  first post-tape clock  least seed with k>=2
     1      13   1853211    21                14                     23                  795
     2       9    480481    19                12                     20                  889
     3       9   1508911    21                12                     26                  889
     5       4    907611    20                 6                     26                 1915
     7       3    665067    20                 4                     20                33019
    10       2    655961    20                 3                     20               655961
    12       1     61081    16                 2                     17                    —
    15       1    378043    19                 2                     19                    —
    20       1    378043    19                 2                     19                    —
```

Seed 1853211 carries a **13-anchor** post-tape compliant block at `V = 1`;
seed 655961 a 2-anchor block at `V = 10` with clearances 11 and 19; seed
378043 a depth-13 post-tape pd anchor of clearance 22 at `V = 20`. Note
the realizers' shape: compliant post-tape runs of small depths (2–13) and
small clearances (2–22) — **not** staircases. That is why §2's word sweep
missed them.

## 4. Boundary test: the cost law is measured and predictive

Least seed with `k ≥ 2`, in bits: `9.6, 9.8, 9.8, 10.9, 15.0, 19.3` at
`V = 1, 2, 3, 5, 7, 10` — a slope of ≈ 1.4–1.7 bits of seed per unit
threshold from `V = 3` on (extrapolation, labeled as such). That law
placed `V = 12`'s first two-anchor witness near `2^22`; extending the
sweep to `4·10^7` odd seeds found it at **seed 7429887 = 2^22.8** — a
23-bit seed whose pd-anchor clearance prefix stays above 12 through two
post-tape anchors (clock 28 on, depths `[10, 5]`, clearances `[13, 14]`).
Updated slope ≈ 1.6 bits per unit `V` from `V = 7` on, putting `V = 15`
near `2^27.6` — an order of magnitude past that sweep. So the route is
alive at every threshold tested, and the remaining blanks are range, not
obstruction (`Computational evidence`; the extrapolation is not a proof).

## 5. PROPOSITION Δ — the deficit law is exact

> **PROPOSITION Δ (the exact deficit law; candidate proof).** Over the
> `2^{N−1}` parity words `w` of length `N` with `w_0 = 1`, the dictionary
> map `w ↦ R_N(w)` (L600: `R_N ≡ −C_N 3^{−O_N} (mod 2^N)`, the unique
> residue realizing the word) is a bijection onto the odd residues mod
> `2^N`. Hence, with `Δ(w) = N − bitlength(R_N(w))`:
>
>     #{w : Δ(w) ≥ K} = #{odd R < 2^{N−K}} = 2^{N−1−K}   (0 ≤ K ≤ N−1),
>
> i.e. `P(Δ ≥ K) = 2^{−K}` **exactly** — the geometric law is not
> approximate.
>
> *Proof.* Injectivity both ways on equal finite counts: every odd
> residue's orbit realizes a `w_0 = 1` word of length `N`, and L600's
> dictionary residue inverts it (the finite-level bijection is classical —
> Terras 1976 / Everett 1977 — and is the corpus's L600 dictionary
> content, cited not re-proved). The set `{Δ ≥ K}` is exactly the odd
> residues below `2^{N−K}`. ∎

**Reconciliation of the measured deviations.** An exhaustive sweep that
enumerates `value ∈ [2^{N−1}, 2^N)` with `word[k] = bit k of value`
silently conditions on `w_{N−1} = 1` in addition to `w_0 = 1` (`2^{N−2}`
words), and that conditioned family's histogram deviates from the exact
powers of two. Re-running the conditioned family reproduces such a sweep's
histogram exactly, so the deviation from powers of two is entirely the
last-letter conditioning, and on the full `w_0 = 1` family the law is
exact.

**Consequence.** The "uniformly random odd residue" model for `R_N`'s
leading zeros is not a heuristic — it is exactly right marginally. What
remains genuinely open in the whole-history cost analysis is therefore **only
the correlation between `Δ` and the grammar shape** — the conditional
distribution of `Δ` given a compliant-chain prefix (§2's competition:
post-tape placement vs the depth floor `δ ≥ ⌈Q/5⌉`), not the marginal.
Any future instrument aimed at "`Δ` bounded on near-critical staircases"
is a statement about that correlation, and the marginal law is no longer
evidence either way.

## 6. Standing, and the open question

- The wall's *conclusion* (no finite sub-demand forces an unread bit) is
  corroborated for whole-history demands by a second, structurally
  different family — ordinary integers with shallow-but-compliant pd
  anchors.
- The wall's *proof* does not reach those demands. Its cofinality clause
  must be read with the block-support restriction until the repair below
  lands.

> **The repair, sized as a claim.** For every
> `V ≥ 1` there is a positive integer with at least two post-tape
> compliant pd anchors at threshold `V` — a positive integer `n` whose
> pd-anchor clearance prefix stays above `V` through two anchors at clock
> `≥ bitlength(n)`.

An explicit construction, a counting argument, or a density argument over
the compliant residue classes would settle it; the measured ≈ 1.5·V bits
law gives a construction its target size. The **entry link is already
theorem-fed at every threshold**:
[[research/spine_potential/g1_tower_kill_l527/leads/post_tape_entry_theorem/_index|post_tape_entry_theorem]]
proves per-`V` first-link compliance on a zero-prelude Mersenne family and
constructs a `k = 2` witness at `V = 1` (`q = 1183`, `n = 2^{2366} − 1`),
localizing the open pivot to exactly one consecutive-pd link past the seed
horizon.

## Fences

1. **Rung honesty.** §§2–4 are computational evidence; the ≈ 1.5–1.6
   bits/V slope is an extrapolation, labeled as such. Proposition Δ is a
   candidate proof of the *marginal* law only; no bound on `Δ` given a
   grammar shape, and no existence theorem for §6's statement, is proved
   or implied.
2. **This bounds nothing about L527** and is not progress on H1.
3. The `(10)^40` and deep-then-shallow rows of §2 are not counterexamples
   to the wall — they are the shallow-anchor face the threshold clause
   forbids.
4. Odd seeds only in §3; an even seed's opening even segment belongs to no
   block (L577 fence 1) and only shifts the clock.
5. Whether a post-tape prelude with **deep** anchors can carry the
   threshold clause is not checked here; the zero-anchor Mersenne prelude
   of the entry theorem reduces the load that question carried, though the
   question itself remains open.

## Evidence

[evidence/main.py](evidence/main.py) runs three legs in exact integers, no
arguments, from its own directory, under a minute: (A) the whole-history
sweep bounded to odd `n < 20000`, reproducing the recorded census exactly
(best witnesses, full nonzero histograms at `V = 1, 2, 3, 5, 7`, emptiness
at `V = 10` in range, least seeds with `k ≥ 2`); (B) direct full-orbit
verification of the three named witnesses 1853211 (`V = 1, k = 13`),
655961 (`V = 10, k = 2`), 7429887 (`V = 12, k = 2`) with their depth,
clearance, clock and bitlength data; (C) Proposition Δ's exact histogram
at `N = 12` and `14` — the word-to-residue bijection onto the odd
residues, `#(Δ ≥ K) = 2^{N−1−K}` for every `K`, and the
conditioned-family reconciliation. The full 1,500,000-seed and
`4·10^7`-seed sweeps and the 28+9-word staircase table are reported above
at their rung (`Computational evidence`); the bounded legs re-derive the
census slice and the named witnesses this page's claims lean on.

## Relation to the existing entries

- [[research/spine_potential/g1_tower_kill_l527/leads/clearance_conditioned_wall/_index|clearance_conditioned_wall]]:
  this lead is the escape from that wall's block-support restriction; the
  wall's corollary carries the restriction until §6's repair lands.
- [[research/spine_potential/g1_tower_kill_l527/leads/post_tape_entry_theorem/_index|post_tape_entry_theorem]]:
  the escape route's entry, theorem-fed at every threshold, with the
  constructed `k = 2` witness at `V = 1` and the localization of the
  pivot.
- [[research/spine_potential/g1_tower_kill_l527/leads/post_tape_universality/_index|post_tape_universality]]
  / L600: the dictionary residue `R_N` and the bijection Proposition Δ
  rides are that row's; nothing is re-proved.
- The
  [[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]
  door: after the CG threshold collapse recorded there, the door's
  surviving target is finite-flavored — the whole-history demand's one
  open link — rather than "consume the eventually-always quantifier" in
  the abstract.
- The demand this page quantifies is certified and measured on
  [[research/spine_potential/g1_tower_kill_l527/leads/weld_deficit_certificate/_index|weld_deficit_certificate]]
  (THEOREM FC, the placement and density laws, the exhaustive frontier —
  Proposition Δ's marginal law is consumed there at tier 0) and carried
  to the constructed frontier through threshold 25 on
  [[research/spine_potential/g1_tower_kill_l527/leads/rooted_growth_certificate/_index|rooted_growth_certificate]].
