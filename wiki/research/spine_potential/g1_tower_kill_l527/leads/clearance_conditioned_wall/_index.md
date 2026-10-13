---
name: research/spine_potential/g1_tower_kill_l527/leads/clearance_conditioned_wall
desc: |
  The clearance-conditioned post-tape wall (candidate proof; tier 0):
  for every threshold V, gauge W, block length L, lateness A, a
  terminating seed carries L+3 consecutive late pd anchors meeting every
  finite CG(V) clause, gauge > W, all tape digits zero — no finite
  sub-demand of DIV* ∧ CG supported on ONE late consecutive pd-anchor
  block forces an unread bit. Block support is load-bearing; the
  surviving non-finitary input is H1's tail. Fills the hole L600's
  COROLLARY names.
tags: []
sources: []
research_state: candidate
review_status: reviewed
created: 2026-07-30T19:00:00Z
updated: 2026-10-07T20:30:51Z
---

# research/spine_potential/g1_tower_kill_l527/leads/clearance_conditioned_wall

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/clearance_conditioned_wall/evidence/_index|evidence/]]: Two argument-free stdlib legs, every verdict exact integers: main.py,
the independent end-to-end reconstruction of the wall construction
(two parameter sets, all CG clauses, suffix invariance, tape-zero bit
by bit, the prelude census, mutation controls that must fire); and
bank_clause.py, the BANK-clause sample -- one exact terminating
completion of 1^4 0 1^5 0 with plus-lane replay, pd/clearance/bank
checks and a minus-carry mutation (13 checks, 0 failures). Exit 0 =
green.

[[research/spine_potential/g1_tower_kill_l527/leads/clearance_conditioned_wall/verification_record|verification_record]]: Non-author adversarial disposition for this lead —
refuted-as-stated on the mandatory dependency leg alone: the page
expressly consumes the live author-only L600 and L601 rows. The
restricted theorem, its two lemmas, the block-support limitation, and
the BANK note survived independent mathematical attacks and fresh
evidence reruns. Verdict accepted; no tier is asserted; the lead
remains tier 0.

***

**Status: open; tier 0 throughout — author-recorded. Rung:
candidate proof.** Nothing on this page asserts a tier the tree cannot
warrant. [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]]
(tier 1) and
[[theory/g1_tower/L578_clearance_financing_cap/_index|L578]],
[[theory/g1_tower/L600_post_tape_universality/_index|L600]] and
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]] (tier 0) are
consumed at their ledger standing, read live; every statement depending on
the tier-0 rows carries that conditionality. (Corrected 2026-10-07: this
paragraph formerly read all four rows as tier 0.) The non-author
[[research/spine_potential/g1_tower_kill_l527/leads/clearance_conditioned_wall/verification_record|verification record]]
returned refuted-as-stated on the dependency leg alone, for this
consumption of the tier-0 L600 and L601 rows; the theorem, both lemmas, the
block-support limitation and the BANK note survived its attacks.

## Why this is worth the record

[[theory/g1_tower/L600_post_tape_universality/_index|L600]]'s COROLLARY names its
own hole out loud: pd flags and clearance thresholds are NOT in its
conditioning class (the CLEARANCE FENCE) — conditioning on them is outside
that corollary's reach, neither excluded nor licensed by it. The theorem
below fills exactly that hole, and adds a finite DIV-gauge slice on top:
clearance-and-gauge conditioning on one late consecutive pd-anchor block
forces no unread tape bit either.

## Setting

L577's anchor vocabulary, carried verbatim: positive shortcut-T orbit,
depths `a_k = v_2(x_k+1)`, anchors as maximal-odd-run starts with even exit
`e`, clearances `Q_r = D3(x_e)`, pd as the anchor-only record. L600's
inverse-cylinder dictionary: `2^N x_N = 3^{O_N} n + C_N`, with `η_N` the
`N`-th binary digit of the seed `n`. The positional DIV gauge is L601's
`Γ_k = P_k(1+S_k) = (3^{O_k}+C_k)/2^k`. `CG(V)` is the clearance-grammar
normal form (threshold `Q_n > V`, depth floor `δ_n ≥ ⌈Q_n/5⌉`,
canonical-next-pd identity `Q_n = 3δ_{n+1} − 2τ_n`, L577(C)'s inclusive
carry/reset recursion, the R-A telescope with its pd-sparsity cap) — by the
threshold collapse recorded on the
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]
door, every clause of `CG(V)` other than the threshold is an unconditional
theorem of every positive orbit.

## The two lemmas

> **LEMMA 1 (one coprime backward block; candidate proof).** For odd `z`
> with `3 ∤ z` there is `e ∈ {2,…,7}` with `z⁻ = (2^e z − 1)/3` a positive
> odd 3-adic unit and `T^e(z⁻) = z`, the step into `z` being from the even
> value `2z`. The admissible exponents partition by the unit class mod 9 —
> exactly two per class: `{1: [2,4], 2: [3,7], 4: [2,6], 5: [3,5],
> 7: [4,6], 8: [5,7]}` (on `{2,4,6}`, `2^e mod 9` runs over the index-2
> subgroup `{1,4,7}` and `z·{1,4,7}` is a coset inside it, so exactly one
> even `e` gives `2^e z ≡ 1 (mod 9)` — the excluded branch, which forces
> `3 | z⁻` — and the other two are admissible; same for `{3,5,7}` with the
> coset `{2,5,8}`). Moreover `v_2(z⁻ + 1) = 1` **exactly**:
> `z⁻ + 1 = 2·(2^{e−1}z + 1)/3` with the second factor an odd integer
> (`2^{e−1}z ≡ 2 mod 3`) — **every backward block contributes exactly one
> anchor, of depth exactly 1.** The depth-exactly-1 fact is load-bearing
> below: by L578(a), a pd anchor of depth 1 has `Q ≤ 5`.

> **LEMMA 2 (post-tape suffix transplantation; candidate proof).** For odd
> `y` with `3 ∤ y` and every `J ≥ 1`, iterating Lemma 1 gives `n_J` and
> `s_J = e_1 + ⋯ + e_J` with `T^{s_J}(n_J) = y` and `n_J < 2^{s_J} y / 3^J`.
> Once `3^J > y`, `bitlength(n_J) ≤ s_J`, so `η_k(n_J) = 0` for all
> `k ≥ s_J` — the tape is exhausted before the target. Every suffix-defined
> datum of `y`'s future — depths, pd flags, clearances, carry/reset branch,
> R-A data — is unchanged by the transplant, because pd compares only later
> anchors and `Q` is rebased at the block's own even exit, so a uniform time
> shift cancels. `s_J` and `y`'s anchor index grow without bound with `J`.

The `3^J > y` cutoff as a device for pushing a prescribed suffix past the
seed's binary bitlength is the reusable instrument here; backward extension
along odd 3-adic units is otherwise standard Collatz-tree technique, and no
literature novelty is claimed.

## The wall

> **THEOREM (the clearance-conditioned wall; candidate proof).** For every
> clearance threshold `V ≥ 1`, DIV-gauge threshold `W ≥ 1`, block length
> `L ≥ 1` and lateness bound `A`, there are a positive integer seed `n`, a
> time `s ≥ bitlength(n)`, and `L+3` consecutive **pd** anchors
> `p_0 < ⋯ < p_{L+2}` whose first clock index and first anchor index exceed
> `A`, such that
>
> - the threshold, depth-floor and canonical-next-pd clauses hold at
>   `p_0,…,p_{L+1}`, the inclusive carry/reset recursion at `p_0,…,p_L`,
>   and every R-A instance with endpoints among `p_0,…,p_{L+2}`;
> - `Γ_k > W` at every clock time from `p_0` through the even exit of
>   `p_{L+1}`;
> - `η_k(n) = 0` for every `k ≥ s := p_0` — every tape digit across the
>   whole block is zero.
>
> Construction: the near-critical staircase `w = 1^{d_0} 0 1^{d_1} 0 ⋯`,
> with `d_{i+1}` least such that `3^{d_i} ≤ 2^{d_{i+1}}`, completed to a
> terminating orbit; strictly decreasing scheduled scores
> `S_i = 3d_i − 2r_i` (difference `3d_{i+1} − 5d_i − 2 < 1 − (5 −
> 3·log_2 3)d_i < 0` for `d_i ≥ 5`, certificate `3^5 = 243 < 256 = 2^8`)
> certify every scheduled anchor globally pd and force the reset face of
> the recursion; the second scheduled anchor `y = (3^{d_0} m_0 − 1)/2 ≡ 1
> (mod 3)` is transplanted by Lemma 2; one warm-up window lifts the gauge
> above `W` (`H_d(u) = 3^d (u+1)/2^{d+1} − 1/2 > u` for `d ≥ 2`, so the
> gauge's minimum on any later block is that block's own anchor).

**Tight parameter note.** Since `d_{i+1} ≥ d_i`, every scheduled clearance
is `Q_i = 3d_{i+1} − 2 ≥ 3d_0 − 2`, so the tight condition for the
threshold clause is `3d_0 − 2 > V`; the condition `d_0 ≥ max(5, V+2)` is
sufficient but far from necessary (both executed witnesses — `d_0 = 5,
V = 4` and `d_0 = 12, V = 30` — satisfy the tight form and violate the
loose one). The loose form makes the theorem read as needing a much larger
staircase than it does.

## The obstruction class — stated with its true scope

> **COROLLARY (block-supported cofinality; candidate proof).** No
> implication
>
> > (a finite sub-demand of `DIV* ∧ CG` **supported on one late
> > consecutive block of pd anchors**) ⟹ (some unread digit in that block
> > equals 1)
>
> is true.

**The block-support restriction is load-bearing and must be carried
verbatim.** The unrestricted form — cofinality in *all* finite sub-demands,
where a finite sub-demand may name any finite set of pd-anchor indices — is
**false for this family**, witnessed by the witnesses' own preludes: every
transplantation-prelude anchor has depth exactly 1 (Lemma 1), so every pd
one has `Q ≤ 5` by L578(a) and violates the threshold clause for every
`V ≥ 5`. Measured (the prelude census leg of the evidence): in the
`d_0 = 5, V = 4` witness, **87 of 89 prelude anchors are pd, all of depth
1, all with `Q ≤ 4`, all violating `CG(4)`'s threshold clause** — the very
first anchor of the orbit is pd with `d = 1, Q = 1`. So a finite demand
naming those indices too is NOT realized by this family. A demand spanning
the whole history, or demanding the grammar on a pd-anchor set of positive
density, is outside this corollary — the witnesses' CG-density (core
anchors over all anchors to the core's end) falls `4/94 → 5/151 → 6/239` as
the schedule lengthens, because the core grows like `L` while the prelude
grows like `log_3 y`, i.e. like the word length.

**Standing of the unrestricted conclusion.** Whole-history demands appear
to force no unread bit either, but by a *different* family: explicit
whole-history post-tape compliant witnesses exist among ordinary integers —
13 pd anchors at threshold 1 (seed 1853211), 2 at threshold 10 (seed
655961) — with the least witness growing at ≈ 1.5–1.6 bits of seed per unit
threshold; see
[[research/spine_potential/g1_tower_kill_l527/leads/whole_history_weld_escape/_index|whole_history_weld_escape]].
So the unrestricted cofinality claim is a conjecture with computational
support, and the repair it needs is claim-sized (stated verbatim on that
lead): for every `V ≥ 1` there is a positive integer with at least two
post-tape compliant pd anchors at threshold `V`. Until that lands, the
corollary carries the block-support restriction. The entry link of that
repair is theorem-fed at every threshold by
[[research/spine_potential/g1_tower_kill_l527/leads/post_tape_entry_theorem/_index|post_tape_entry_theorem]].

## Fences, carried verbatim

1. **This proves nothing about L527** and turns no finite high-gauge block
   into divergence. Every witness terminates; that is the obstruction.
2. **The cofinality is block-supported only** (the corollary's own clause).
   Any filing that drops that clause overstates the result.
3. **The surviving non-finitary input is ONE tail, not two.** By L601's
   natural-realizer card note "H1 IMPLIES DIV\*" (tier 0; cited, not
   re-proved), the DIV-gauge tail is implied by H1's; a candidate gains
   nothing from a separate divergence premise. The finite DIV slice above
   strengthens the *antecedent* — making the wall harder to satisfy and
   therefore stronger — and is retained for that reason only.
4. **Parameter condition:** the tight form `3d_0 − 2 > V`, per the note
   above.
5. TENDING horn only; never the weak unbounded form.

## Evidence

[evidence/main.py](evidence/main.py) re-runs the construction end to end,
in exact integer arithmetic, importing nothing from any other driver and
using the *largest* admissible backward exponent (so its witnesses are
different integers from any smallest-exponent run whenever two exponents
are admissible), at two parameter sets — `d_0 = 5, V = 4, W = 4` and
`d_0 = 12, V = 30, W = 1000` — and reports 0 failures: schedule realized
and all-pd against the executed complete orbit, all CG clauses, 25
suffix-invariance equalities per instance, the whole core tape-zero bit by
bit, the inverse-cylinder identity at every core clock time (670 / 1614
checks), the gauge above `W` at every core clock time (126 / 297 checks,
minimum integer floors 12 and 1689), Lemma 1's mod-9 partition exhaustively
plus 1332 replays with the depth-exactly-1 fact, the completion lemma on
three words, and the Mersenne `W_r` embedding executed at `q = 397, 6157`.
Mutation controls that must fire and do: one-block-short, wrong `τ`
constant, `4` in place of `5` in the depth floor, even `q` in the `W_r`
control. The prelude census leg confirms the obstruction: on all five
census instances every prelude anchor has depth exactly 1, every pd one has
`Q ≤ 5`, and all of them violate the threshold clause. Runs from its own
directory with no arguments; a few seconds.

**Evidence honesty note.** The drivers that first executed this
construction carried six named evidence defects — a tautological assert in
place of the Mersenne embedding, hardcoded `True` fields in the results,
collision-prone field labels, an executed witness built by cylinder lift
rather than as an instance of the stated completion lemma, executed
instances outside the stated (loose) `d_0` hypothesis, and a quantifier
control that is a sequence rather than an orbit. **They were not retained as
evidence.** The evidence directory beside this page is an independent
reconstruction from the card statements; the Mersenne embedding is executed
here, the census is computed, and no field is asserted without its
computation.

## Relation to the existing entries

- [[research/spine_potential/g1_tower_kill_l527/leads/post_tape_universality/_index|post_tape_universality]]
  / L600: the theorem lands exactly in the COROLLARY's named hole; it uses
  L600's dictionary and touches none of THEOREM 2's asymptotic-stability
  content.
- [[research/spine_potential/g1_tower_kill_l527/leads/tape_weld_dichotomy/_index|tape_weld_dichotomy]]:
  the wall is the anchor-data branch's finite-weld obstruction — grammar
  conditioning supported on one late block forces no tape bit.
- The
  [[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]
  door consumes the corollary through the CG threshold collapse recorded
  there: the grammar's only leverage is its quantifier, and this wall
  prices the quantifier's block-supported finite slices at zero.

## What would sharpen this

- The claim-sized repair named above (the `whole_history_weld_escape`
  lead's proposed claim): it would extend the corollary from block-supported
  to whole-history finite demands.
- A post-tape prelude with **deep** anchors carrying the threshold clause.
  A depth-`d` backward extension exists for every `d` (solve
  `m' 2^{d'+g} ≡ 2^g − 1 mod 3^d` for `g`; `2` is a primitive root mod
  `3^d`), but its clearance is then `0`, the next anchor being `≈ 3^d`
  steps away — sketch only, no witness executed; partially superseded by
  the zero-anchor Mersenne prelude of
  [[research/spine_potential/g1_tower_kill_l527/leads/post_tape_entry_theorem/_index|post_tape_entry_theorem]].

## Note — the BANK clause, and the cheap completion device with its limitation

The wall's currency table extends by an explicit BANK clause. On the
`g = 1` scheduled words with `d_{i+1} = d_i + 1`, THEOREM U reads
`m_{i+1}·2^{d_i+2} = 3^{d_i}·m_i + 1`, and `3^d > 2^{d+2}` for `d ≥ 4`
(certificate `3^4 = 81 > 64 = 2^6`), so the bank strictly rises along the
schedule — `m_{i+1} > m_i` at every hop, and `m_{i+1} > m_i > B` is
achievable for any bound `B` (take the completion large enough). A bank
floor added to the finite conditioning is therefore satisfiable by
terminating witnesses too: the bank column gives the demand no new
leverage.

And a cheaper completion device exists: `2` is primitive mod `3^O`
(`v_3(2^{2·3^k} − 1) = 1 + k`), so arbitrarily large `E` solve
`2^{N+E} ≡ C_w (mod 3^O)`, giving a terminating integer
`n_E = (2^{N+E} − C_w)/3^O` with `T^N(n_E) = 2^E`. **Limitation, stated
in the same breath:** `bitlength(n_E) ≈ N + E ≫ N`, so the whole
prescribed window sits INSIDE the seed's tape — pre-tape. The device
does not touch post-tape or late demands and supports nothing beyond the
wall this page already states; Lemma 2's transplantation remains the
post-tape instrument here.

[evidence/bank_clause.py](evidence/bank_clause.py) runs one exact
terminating completion of `1^4 0 1^5 0` end to end (baby-step/giant-step
discrete log in `(Z/3^O Z)^*`, plus-lane replay, pd/clearance/bank
checks, a minus-carry sign mutation): 13 checks, 0 failures, with
`E = 8828` and the bank rise `m0_bits = 8821 < m1_bits = 8822` printed.
Argument-free, stdlib only, a few seconds.
