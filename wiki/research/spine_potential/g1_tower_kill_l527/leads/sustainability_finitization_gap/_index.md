---
name: research/spine_potential/g1_tower_kill_l527/leads/sustainability_finitization_gap
desc: |
  The demand-sustainability instrument: SUST_pd/SUST_T exact
  definitions, the conditional (S) ⟹ L527 at candidate proof, the
  zero-threshold obstruction SUST(B,0) = ∞, and the strength
  sandwich L529 ⟹ (S) ⟹ (S_tail) ⟺ L527 — everything (S) asserts
  beyond L527 is the finitization step, exhibited non-free by a
  dual H2-overlap witness. Carries the SUST_pd(B,1) ≤ B conjecture
  with its computational record and calibration, the R-A
  pd-sparsity law, and the FS-escape steer with its negative
  answer.
tags: []
sources: []
research_state: deferred
review_status: unreviewed
created: 2026-07-30T05:50:00Z
updated: 2026-12-05T03:44:34Z
---

# research/spine_potential/g1_tower_kill_l527/leads/sustainability_finitization_gap

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/sustainability_finitization_gap/evidence/_index|evidence/]]: The R-A pd-sparsity check (record ledger exact on 14,727 maximal
stretches, depth-supply cap, assembled sparsity law at V in
{1,2,4,8}, coefficient control firing everywhere), the independent
SUST recomputation (exact Δ identity, exhaustive pd/clock-horizon
table B = 1..16), and the FS-escape instrument battery (the
transfer-law probe of record, an independent audit, and two
re-derivations on disjoint bands), run by a thin exit-0 driver.

***

**Status: deferred (tier 0, author-recorded throughout; direct work on (S) is de-prioritized, with the reason on the record). Every item below
carries its own rung — candidate proof, conjecture, or computational
evidence, exactly as marked — and nothing here is a claim of record.
The instrument is SUFFICIENT for L527, never claimed equivalent: the
sandwich below places it exactly, and the finitization step is its
entire open content.**

## The instrument, exactly

Vocabulary: the positional gauge of the
[[research/spine_potential/g1_tower_kill_l527/leads/tape_infinitude_form/_index|tape_infinitude_form]]
lead and the anchor currency of
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]]. For a
positive integer seed `n` with parity word `w`, put

    Δ_n(k) := P_k(1 + S_k) = (3^{O_k} + C_k)/2^k

— the exact positional DIV\* gauge; no integer seed occurs in its
formula. Enumerate the pd anchors of the orbit `p_0 < p_1 < …` (they
recur beyond every index by L577(F)), and write `e(p_i) = p_i + d_i`
and `Q_i = Q_{p_i}` (the clearance of L577(B)).

For integers `B ≥ 1`, `V ≥ 0`, a pd-index interval `[i, j]` for an odd
seed `1 ≤ n < 2^B` is **`(B,V)`-sustainable** when `Q_ℓ > V` for
`i ≤ ℓ ≤ j` and `Δ_n(k) > V` for `p_i ≤ k ≤ e(p_j)`. Define the two
extended-natural invariants

    SUST_pd(B,V) := sup (j − i + 1),      SUST_T(B,V) := sup (e(p_j) − p_i),

over all such seeds and sustainable intervals, with `sup ∅ = 0` — the
demand horizon in pd anchors, and the clock horizon. `SUST(B,V)` means
the pair.

**Why the same `V` twice.** DIV\* asserts `Δ_n(k) → ∞`; H1 is
`Q_i → ∞` along pd anchors (L577(E)). The diagonal threshold retains
the linear-growth corner and leaves only two parameters. Replacing the
DIV gauge by `3^{O_k}/2^k`, or by `G > 0`, would be an unlawful
strengthening (the obstruction records on
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|the
rank-1 door]] carry both kills).

**The definition is global in exactly the allowed way.** Whether an
anchor is pd and its `Q` value use the future maximum, and sustainable
intervals may be taken arbitrarily far out. A finite computation can
evaluate it only when the orbit's future is certified (as for a seed
proved to enter the `1 ↔ 2` cycle).

**Monotonicity (candidate proof).** For `B' ≥ B` and `V' ≥ V`:
`SUST(B,V) ≤ SUST(B',V)` and `SUST(B,V') ≤ SUST(B,V)` — the first
enlarges the finite seed set, the second only deletes qualifying
intervals.

## The conditional (S) ⟹ L527 (candidate proof)

Assume

    (S)   for every B ≥ 1 there is V ≥ 1 with SUST_pd(B,V) < ∞.

Then no positive integer orbit is both divergent and H1 — i.e. L527.

*Proof.* (1) Remove the finite initial even segment of a hypothetical
divergent H1 orbit. The resulting odd seed `n` is still divergent, and
H1 is unchanged because it is an eventual tail assertion; the time
shift preserves pd because `B_k` shifts by a constant
(`B'_k = B_{k+s} + 2s`). (2) Choose `B` with `n < 2^B` — after the
odd-seed reduction, so the quantifier order is lawful — and take `V`
from (S). (3) DIV\* gives an onset after which `Δ_n(k) > V` at every
clock time: divergence is equivalent to DIV\* for a fixed integer seed
by the exact sandwich `Δ_n(k) ≤ x_k ≤ n·Δ_n(k)`. (4) H1 gives an onset
after which `Q_i > V` at every pd anchor (L577(E)), and pd anchors
recur beyond every index by **L577(F)** — the load-bearing citation:
the kernel fact `exists_isPd_iterate_ge` covers pd TIMES only, and a
pd time need not be an anchor, so clause (F) is what supplies the
selection step. (5) Beyond both onsets choose `SUST_pd(B,V) + 1`
consecutive pd anchors; their interval is `(B,V)`-sustainable,
exceeding the supremum — contradiction. ∎

**Branch consumption, named.** Branch (i) — the infinite tail —
supplies the two eventually-always onsets (DIV\* and H1); branch (ii)
— seed bitlength — selects the finite seed class `n < 2^B`. No
orbit-versus-own-seed archimedean comparison occurs.

## The zero-threshold obstruction (proved elementary)

    SUST(B, 0) = ∞   for every B ≥ 1.

The witness is `n = 1`: its exact shortcut orbit is `1, 2, 1, 2, …`;
every odd time is a pd anchor with `Q = 1 > 0`, and
`Δ_1(k) = x_k > 0`. So "SUST is finite for every `(B,V)`" is false
when the thresholds include zero; the necessary design repair is the
positive threshold `V ≥ 1` in (S), chosen per bitlength.

## The strength sandwich (candidate proof)

Define **(S_tail)**: for every `B ≥ 1` there is `V ≥ 1` such that no
odd `n < 2^B` has an **infinite** `V`-sustainable pd-anchor tail.
Then:

> (a) `(S_tail) ⟺ L527`; (b) `(S) ⟹ (S_tail)`, and the converse is
> open; (c) `L529 ⟹ (S)`. Consequently
> **`L529 ⟹ (S) ⟹ (S_tail) ⟺ L527`**, and everything (S) asserts
> beyond L527 is the **finitization step**: "no infinite sustainable
> tail ⟹ uniformly bounded finite sustainable horizons".

*Proof of (a).* (⟸, i.e. `¬(S_tail) ⟹ ¬L527`.) `¬(S_tail)` gives a `B`
such that for every `V ≥ 1` some odd `n < 2^B` has an infinite
`V`-sustainable tail. There are finitely many such seeds, so one seed
`n` works for infinitely many `V`; since `V' ≥ V` makes the condition
harder, that `n` works for **every** `V ≥ 1`. "For every `V`,
eventually every pd anchor has `Q > V`" is `Q → ∞` along pd anchors,
which is H1 by L577(E); "for every `V`, eventually `Δ_n(k) > V`" is
DIV\*, which is divergence by the exact sandwich. So `n`'s orbit is
divergent and H1 — `¬L527`. (⟹, i.e. `¬L527 ⟹ ¬(S_tail)`.) A divergent
H1 orbit, shifted to an odd seed `n < 2^B`, has for every `V` a DIV\*
onset and an H1 onset past which every pd anchor has `Q > V` and every
clock time has `Δ > V`; pd anchors recur beyond every index (L577(F)),
so the tail past both onsets is an infinite `V`-sustainable tail, for
every `V`. ∎

*Proof of (b).* `SUST_pd(B,V) < ∞` forbids arbitrarily long finite
sustainable intervals, so a fortiori an infinite one. The converse —
bounding the finite horizons uniformly given only that no infinite
tail exists — is not supplied by anything on this page, and the dual
witness below shows it is not free. ∎

*Proof of (c).* Assume L529: no positive orbit diverges. Then every
orbit is bounded, hence eventually periodic. On an eventually periodic
orbit `a_j` is bounded by some `A`, so for every `k`,
`D3(x_k) = max_{j≥k}[3a_j − 2(j−k)] ≤ 3A`; in particular every
clearance `Q_r ≤ 3A`. Fix `B`; take `V` past the finitely many seeds'
bounds `3A_n` over odd `n < 2^B`. Then no pd anchor of any such seed
has `Q > V`, so `SUST_pd(B,V) = 0 < ∞`. ∎

**Consequences.** (1) **(S) is not a reduction**: `(S_tail)` is L527
unpacked, so the only thing (S) gains is a finite handle, and it gains
it by assuming exactly the step nobody can prove. Every record of it
must say "sufficient condition, strictly stronger unless finitized" — never
"reduction". (2) **(S) is nevertheless a bona fide intermediate**: by
(c) it is no stronger than
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]], so it is not
a disguised restatement of the full no-divergence horn, and a proof of
(S) would be a genuine non-maximal result that yields L527. (3) **The
sharp next question**: not "can we bound `SUST_pd(B,1)`?" but — is
there any orbit-side reason a divergent orbit with infinitely many
low-clearance pd anchors cannot have arbitrarily long high-clearance
episodes? That is the finitization, and it is the whole gap.

## The dual H2-overlap witness (abstract)

An abstract sequence, **not asserted realizable as an orbit** — the
realizability question is a prose judgment and is marked so; the same
caveat the instrument record's own H2-overlap witness carries. Take
the clearance sequence along pd anchors to be `Q_i = 0` when `i` is a
power of two and `Q_i = V + 1` otherwise. Then `Q_i` does **not** tend
to infinity — H1 fails, so L527 says nothing is wrong — yet the runs
above `V` between consecutive powers of two have length `2^m − 1`,
unbounded, so `SUST_pd = ∞` and (S) fails. (Read off directly: in the
first 4,096 indices there are 12 low values and the longest run above
`V` is 2,047.)

This is the exact dual of the instrument record's own witness. That
one (isolated spikes: `Q_i = i` at powers of two, `0` elsewhere, max
run 1) shows H1 cannot be weakened to mere unboundedness — the
direction the conditional needs. This one (rare dips) shows the
finitization cannot be had for free — the direction the conditional's
*strength* turns on.

## The conjectural target SUST_pd(B,1) ≤ B (CONJECTURE)

The strongest simple bound surviving the executed search:

    SUST_pd(B, 1) ≤ B.        (C-SUST — conjecture, no argument known)

Computational record: an exhaustive pass through `B = 22` (2,097,152
odd seeds, every one certified to reach 1, maximum first-hit time 374
shortcut steps) found maximal pd horizons
`0, 0, 0, 0, 3, 3, 3, 3, 3, 4, 4` at `B = 1, …, 11`, then
`7, 7, 7, 10, 10, 11, 11, 12, 15, 16, 16` through `B = 22`; two
seeded exact-arithmetic stress
searches over 50,000 terminating odd seeds each of bitlengths 32 and
64 found largest horizons 17 (seed 2,305,394,699) and 20 (seed
14,651,082,543,165,623,203) — random samples, not exhaustive at those
bitlengths. "Only `B` input bits" is NOT a proof: deterministic
dynamics can generate an arbitrarily long low-complexity word, and
post-tape universality shows a local demand window need consume no
contemporaneous bit. A proof must exhibit a genuinely monotone global
prepayment quantity or another sign-bearing injection.

Two calibration notes of record, carried verbatim:

> 1. *The evidence cannot bear on (S) at all — and for a sharper
>    reason than the one first recorded.* Every seed that reaches 1
>    automatically has finite SUST (after entry the terminal pd
>    anchors have `Q = 1`, so no positive-threshold interval
>    survives). Since every enumerated seed reached 1, finiteness on
>    the search domain is a *triviality*, not a data point. The search
>    measures only the **shape** of `F(B)`, never its existence.
> 2. *The stated bound is not the shape the data suggests.* Observed
>    maxima are 16 at `B = 22`, 17 at 32 bits, 20 at 64 bits — the
>    slack in `≤ B` grows steadily, so the data support something far
>    smaller (plausibly logarithmic) and give the specific linear
>    bound no particular support. Only finiteness is load-bearing for
>    (S); `≤ B` is decoration.

## Instrument record (the vetting law's five-field form)

- **Would-deliver.** (S) would prove TIF\* for terminating tapes,
  hence the L527 kill via the tape-infinitude form's equivalence —
  never that anything is proven.
- **Reduction.** To L527 by the conditional above — a SUFFICIENT
  condition, not claimed equivalent and not yet proved; the sandwich
  places it between L529 and L527.
- **First increment.** The exact tape-bit dictionary (the
  [[research/spine_potential/g1_tower_kill_l527/leads/tape_bit_dictionary/_index|companion
  lead]]), the definition above, its closure lemma, and the
  small-`B` table.
- **Kill tests (all six executed; standing).**
  1. *Near-critical staircase — survives honestly.* The eight-hop
     `d_{i+1} = ⌈d_i·log₂3⌉`, `g_i = 1` word has 370 letters, a
     369-bit minimal lift, and 195 written bits; it may force a large
     finite SUST at that `B` — the design makes no local or
     `B`-uniform claim.
  2. *Saturated flat family — survives honestly.* All `1 ≤ d ≤ 80`
     exact [[theory/g1_tower/L597_saturated_flat_family/_index|L597]] hops
     pass the dictionary; an arbitrarily large local reset supplies at
     most one interval and says nothing about (S).
  3. *`g = 1` escape — engages rather than misfires.* The 1,708-letter
     finite template has a 1,704-bit lift and writes 872 bits; longer
     prefixes require growing `B`, exactly the permitted dependence.
  4. *Record-margin forward template — engages rather than misfires.*
     The 1,802-letter lift has 1,802 bits and writes 885 bits; the
     shallow all-anchor blocks do not matter — the invariant is
     indexed only by pd anchors and uses clearance.
  5. *THEOREM 2 / finite-window kill — passes.* Eight Mersenne
     witnesses realize four 8-letter words at `t = 0, 1`, all strictly
     after tape exhaustion with access exactly 0 while the exact
     DIV-gauge log-floors run 55–544. SUST infers no bit from any such
     window; it asks for the maximum horizon within a fixed `B`.
  6. *H2-overlap — breaks as required.* The abstract sequence
     `Q_i = i` at powers of two and `0` otherwise is unbounded, yet
     its maximum consecutive run above 1 has length one; replacing
     H1's eventually-always demand by mere unboundedness destroys the
     step that chooses `SUST_pd(B,V) + 1` consecutive qualifying pd
     anchors — the door's clause-2 discipline, verified on this
     design.
- **Sign story.** The `+1` enters the cylinder carry recursion
  `C_{N+1} = 3^{ω_N}C_N + ω_N·2^N`; the same sign is the `x + 1` depth
  shift defining the clearance demand.

## R-A: the pd-sparsity law (candidate proof + exact machine face)

**Statement.** On any stretch of `s + 1` consecutive pd anchors
`p_0 < … < p_s` (intervening non-pd anchors allowed — SUST's own
setting) with `Q_h > V ≥ 1` for `h < s`, writing `Δρ = ρ_s − ρ_0` for
the clock span and `d_h` for the depths:

    s·V < Σ_{h<s} Q_h = 5·Σ_{h≤s} d_h − 3d_0 − 2d_s − 2·Δρ
        ≤ 3·Δρ + 3d_s − 3d_0,

hence the mean consecutive-pd-anchor clock spacing exceeds
`V/3 − (d_s − d_0)/s`: **H1 thins the pd-anchor stream linearly in the
threshold** — a clock window of length `W` on a `V`-sustainable
stretch contains fewer than `3W/V + O(1)` pd anchors. Dual face of the
same identity: `5·Σd > s·V + 2·Δρ` — the pd blocks alone must supply
more than `2/5` of the window's clock in odd steps, plus `V/5` per
anchor (the sustainable regime's supply price).

*Proof.* (i) The record ledger: for consecutive pd anchors
`ρ_h < ρ_{h+1}` with `Q_h > 0`, the clearance is attained at the next
pd anchor — an intermediate anchor beating it would itself be pd by
L577(A), contradicting consecutiveness — so
`Q_h = 2d_h + 3d_{h+1} − 2(ρ_{h+1} − ρ_h)` (the positive face,
`Q > V ≥ 1 > 0`, holds at every `h < s`); telescoping over the stretch
gives the displayed equality. (ii) The depth-supply cap: the anchor
blocks `[ρ_h, ρ_h + d_h)` are disjoint and contained in
`[ρ_0, ρ_s + d_s]`, so `Σ_{h≤s} d_h ≤ Δρ + d_s`. Assemble. ∎

**Distinctness.** The rank-1 door's stretch-ledger corollary (mean
DEPTH exceeding roughly `V/3`) lives in the all-anchors-pd setting;
this is the mean-GAP law in the pd-interval setting, with intervening
non-pd anchors allowed, and no prior statement of it stands on the
door or the ladders.

**Machine face** (`evidence/pd_sparsity_check.py`, exact integers,
independent implementation): the record-ledger identity exact on all
14,727 maximal `Q > 1` stretches over odd seeds `≤ 20,000` (0 fails;
the coefficient-`5 → 4` mutation control fires on all 14,727), the
depth-supply cap 14,727 checks 0 fails, and the assembled sparsity law
0 fails at every `V ∈ {1, 2, 4, 8}` (stretch counts 14,727 / 12,068 /
7,993 / 263; max stretch `s = 8` at `V = 1`; minimum integer slack 7–8
across all `V`).

**What R-A does NOT do:** it bounds nothing about SUST itself — it
constrains the sustainable regime's geometry, not its horizon; no
divergence statement; twin-symmetric.

## The finitization gap is an H1/H2 seam

Per seed, the finitization step ((S_tail) ⟹ (S)) says: arbitrarily
long `V`-good windows recurring infinitely often — an H2/limsup shape
— must be upgraded to an eventually-always tail (H1 shape) or bounded.
The dual witness above shows the upgrade is FALSE at sequence level,
so the rank-1 door's clause-2 discipline (never weaken H1's TENDING
form to infinitely-often) applies to the finitization step ITSELF: any
proof of it must consume pd-anchor structure — the `Q`-recursion and
financing laws — not sequence combinatorics. This pins WHERE the
finitization proof must live.

## The FS-escape steer, and its answer

[[theory/wall/wallb/connector/L331_prepayment_ledger/_index|L331]]'s THEOREM
FS makes every fixed-integer-shift instrument — SUST's currency
included, since `Q` is the `s = 1` germ `D3` — residency-blind at the
(19,30) ladder; its COROLLARY TG names the escape: rational-shift
germs `v_2(4bx + a)` read remaining residency as a countdown,
minus-side. The instrument question the steer posed, stated exactly:
**re-denominate the sustainable-horizon invariant in the realized-core
rational-shift menu `{a_cell/(4·b_cell)}`** — does a rational-shift
SUST variant see what the fixed-shift one is blind to, and do L331's
fences survive the transfer to divergent-orbit anchors? Fences carried
verbatim: L331 is an **open, untiered** row in the wall chapter, under
a `q = 3` committed-domain fence and an `N ≤ 45` census fence; FS and
TG are machine-run at the (19,30) ladder only; the ladder is a
corridor/cycle-core object and transfer to divergent orbits needs its
own argument; consuming L331 requires its own verification.

**The steer is answered — negatively, and the answer is general.** The
countdown is a phase-return law (a full-period matched-phase law, never
a same-fixed-germ law at intermediate anchors), and the fixed menu is
dead by the resolution law — the rational-shift menu obstruction record
on
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|the
rank-1 door]] carries the law; the instrument record below carries the
full account.

## The FS-escape instrument record (the steer's answer; five-field form)

**The verdict (tier 0, author-recorded). The steer is answered
NEGATIVELY, and the answer is general.** The transfer laws and the
battery carry two independent same-chain machine passes (independent
implementations, disjoint bands) — not tier 1, the passes are
same-chain; rungs are marked per item.

*The instrument.* Re-denominate the sustainable-horizon read from the
integer germ `x + s` to the rational-shift germ `G_{a,b}(x) = 4bx + a`
carrying the realized-core menu `{a_cell/(4·b_cell)}` — the object
[[theory/wall/wallb/connector/L331_prepayment_ledger/_index|L331]]'s THEOREM CC
names as the only reader of residency. (L331's fences, listed verbatim
in the steer above, ride here unchanged.)

*Five-field record.*

- **Would-deliver.** A finite rational-core menu plus (i) an H1-to-menu
  coverage theorem forcing sustained deep reads and (ii) a
  per-seed-class finite-horizon theorem would supply the door's missing
  global anti-saturation input. Neither is proved.
- **Reduction.** None. Conditional only, through the recorded SUST
  implication; the germ construction does not establish its hypotheses.
- **First increment (rung `Candidate proof`; independently re-derived)
  — the transfer laws, and the repaired value ceiling.**
  The exact sign-site `2G(Tx) = 3G(x) + (4b − a)` (odd) and
  `2G(Tx) = G(x) + a` (even) — the map's `+1` enters as the odd carry
  `4b − a`, which vanishes exactly at the integer shift `s = 1`, so
  THEOREM FS's blindness and the clean `v2(T(x)+1) = v2(x+1) − 1`
  recursion are the same fact. The composed one-hop law on THEOREM U
  hops: `2^{d+g}·G(x′) = 3^d·G(x) + K` with the carry
  `K = 4b(3^d − 2^d) + a(2^{d+g} − 3^d)`, i.e.
  `K = 4b·2^d(2^g − 1) + (a − 4b)(2^{d+g} − 3^d)`, and a three-branch
  valuation law whose **equality branch is indispensable** — it is the
  generic branch here (43,750 of 50,000 hops; the minimum rule is wrong
  on every one of them). The phase-transport law: with
  `a→ = (3^d·a + 4b(2^d − 3^d))/2^{d+g}` the carry vanishes and
  `2^{d+g}·G_{a→,b}(x′) = 3^d·G_{a,b}(x)`; over a returning period of
  length `N` with `O` odd letters this is `2^N·G(T^N x) = 3^O·G(x)`.
  The exact inclusive block recursion `Q_r = max(R_r, Q_{r′} − 2(d′+g))`
  where `R_r` is the maximum over the whole gap-plus-run — **it does not
  reduce to L577(C)'s `max(0, 3d′ − 2g)`**, because the rational read is
  nonzero on even points; the missing local phase term is exactly this
  difference.
  The value ceiling, repaired (rung `Candidate proof`):
  `D₃^{(a,b)}(x) ≤ 3·log₂(4bx + a)`, exact integer form
  `2^{D₃^{(a,b)}(x)} ≤ (4bx + a)³` — **valid exactly under
  `a ≥ 4b > 0`, FALSE without it** (witnesses `(a,b,x) = (8,3,1)`:
  `G = 20`, `k = 1` score 13, `2¹³ = 8192 > 8000`; and `(4,3,3)`:
  score 16, `65536 > 64000`). The attainment of the defining max needs
  only `a, b > 0`, via `T^k(x) + 1 ≤ (3/2)^k(x+1)` and the certificate
  `3³ < 2⁵`. The committed `(19,30)` germ satisfies the repaired
  hypothesis. **The unhypothesized form must never be displayed** — it
  was the pose's own statement and it is wrong.
- **Kill tests (executed).** The six standing SUST fixtures, the affine
  covariance battery, and the constant-stride ghost. Outcomes: the
  near-critical staircase, `g = 1` escape, and record-margin fixtures
  are **silent** — every deep pd anchor reads the constant 3 while
  ordinary clearance reaches 409 / 217 / 241; the Mersenne post-tape
  windows realize the corridor word `10110110` twice strictly after
  tape exhaustion with access payment 0 and reads 10 and 12; the germ
  family is exactly affine-covariant (`T_c(cx) = c·T_1(x)`,
  `G_{ca,b}(cx) = c·G_{a,b}(x)` for odd `c`, so every 2-adic read is
  unchanged); the constant-stride ghost is passed, because the
  observable consumes an exact affine integer relation the ghost's fiat
  sizes lack (25 of 40 ghost transitions disagree with arithmetic `T`).
- **Sign story.** The `+1` enters at the odd carry `4b − a` and, on a
  hop, through `4b·2^d(2^g − 1)` — THEOREM U's own carry. In the
  phase-matched version it is absorbed into transport of the center.
  This does **not** make the observable sign-consuming: under `3x + c`
  both center and carries scale by `c` and the reads are untouched.

*The verdict.* The fixed `(19,30)` germ is a valid
**periodic-phase residency diagnostic** and is **not admitted** as the
rank-1 door's global sign-bearing prepayment instrument. The exact
breaking term is `q = a − 4b` with `v2(q) = 3`: at any anchor
`x = 2^d·m − 1`, `G(x) = 2^{d+2}·b·m + q`, so every anchor of depth
`≥ 2` reads exactly 3 and every even exit reads exactly 2 — and H1,
instantiated at depth bound `V = 1`, forces every sufficiently late pd
anchor into the depth-`≥ 2` class. TG's countdown survives only as the
full-period matched-phase law; it is not a same-fixed-germ law at
intermediate anchors.

*The general form (tier 0).* This is the `ρ = 1` case of the resolution
law: every fixed germ is **capped or trivial**, and the whole finite
realized-core menu is eventually constant along an H1 pd stream. See
the rational-shift menu obstruction record on
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|the
rank-1 door]] for the statement and its consequence for the bar.

*Corridor record kept (tier 0, computational).* The `(19,30)` ladder's
rungs, rebuilt from `(a, b)` alone, reproduce TG's recorded reads
61/31, 92/62/32, 121/91/61/31 exactly, and
`2³⁰·G(T³⁰x) = 3¹⁹·G(x)` holds across all six computed periods.
**Sharpened here:** the fixed `+7` read is the constant
`v2(28b − a) − 2 = 29` at **every** core of every rung once the
representative's 2-adic agreement exceeds 29 — FS's own precision
hypothesis — so the FS-vs-TG contrast is "constant 29 against a
30-per-period countdown", with no exceptions to hedge.

*Reopening condition.* A theorem that selects centers along the actual
positive pd-anchor stream with resolution tracking the anchors' own
depths, converts ordinary H1 clearance in its TENDING form (never
merely-unbounded) into sustained reads, and is not a finite-window
periodic-word condition (the post-tape witnesses kill that shape).
Breaking odd-affine covariance is **not** the binding constraint —
resolution is.

## Evidence

`evidence/main.py` runs every check below and exits 0 —
`pd_sparsity_check.py` (R-A's machine face; counts pinned above) and
`indep_sust.py`, the independent SUST recomputation written from
L577's card definitions with the periodic tail handled analytically:
5,640 exact Δ-identity checks (`Δ_n(k) = (3^{O_k} + C_k)/2^k` and
`Δ_n(k) ≤ x_k ≤ n·Δ_n(k)` on seeds 1–199), and the exhaustive
pd/clock-horizon table over all odd seeds below `2^16`, reproducing
the record's first sixteen entries
`0, 0, 0, 0, 3, 3, 3, 3, 3, 4, 4, 7, 7, 7, 10, 10` exactly. One
defect, of record and carried honestly: the recomputation's
tail-seeding reports `Q = 0` rather than `1` at the terminal anchor of
the `1 ↔ 2` tail (a seeding-index slip in the preserved check); it
does not affect the horizon table — `0` and `1` both fail `Q > 1` —
and `SUST(B,0) = ∞` is carried by the elementary proof above, never by
that figure.

The FS-escape instrument battery rides the same driver:
`rational_germ_probe.py`, the probe of record (the one-step/one-hop
transfer laws with the three-branch valuation law — equality branch
generic on 43,750 of 50,000 hops — the repaired ceiling with its two
exact counterexamples, the (19,30) collapse and ladder reads, the
Mersenne post-tape words, and the kill-test fixtures; its JSON is
written to a temporary directory); `transfer_law_audit.py`, an
independent audit of the same laws on its own coefficient grid;
`independent_check.py`, a fresh re-derivation on deliberately disjoint
bands (`10⁶`-scale plus a Mersenne-scale band); and
`resolve_independent_verification.py`, the independent verification
battery on its own bands (`7·10⁶`-scale) — the trichotomy, the
qualified capped-or-trivial bound with the constructed knife-edge
witnesses, the collapse laws, and the corridor ladder rebuilt from
`(a, b)` alone with the FS-vs-TG sharpening; eleven registered
mutations, every one firing.

## Consumed rows and fences

Tier 0, author-recorded. Depends on
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] (tier 0):
clause (E) for `H1 ⟺ Q → ∞` along pd anchors, clause (F) for pd-anchor
recurrence, clause (B) for the clearance — and, as L577 cites it, the
kernel-held attained-max fact of L527's statement module. L529 and L527 are
consumed as the sandwich's endpoints;
[[theory/wall/wallb/connector/L331_prepayment_ledger/_index|L331]] is read
for the steer only (open, untiered — nothing in it is cited as
established). This lead BOUNDS NOTHING: it is a strength calibration
and an instrument record, not a step toward L527; the witness is an
abstract sequence with no claimed integral realization.

## Where effort on (S) should go

**Direct work on (S) is de-prioritized, with the reason on the
record.** The finitization-gap analysis and the burst-cooldown
witness `w*`
([[research/spine_potential/g1_tower_kill_l527/leads/rdx_finitization_splitting/_index|rdx_finitization_splitting]])
locate the whole difficulty of (S) in its finitization step and prove
that step is not positionally closable; independently, the supply
lane's route-(i) corollary (a witness word carries `DIV* ∧ H1` outright
with no low bank) shows "consume the infinite tail" is insufficient by
itself for bank-level conclusions. Effort on (S) routes through the
RDX/integrality face or through the counting face (the residue-floor
lead), never through sequence-level (S) manipulation.
