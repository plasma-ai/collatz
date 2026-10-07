---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/all_odd_archimedean_budget
desc: |
  Lead (Tier 0, author-recorded): an all-odd corner tail and the
  Archimedean supercriticality condition make incompatible demands on
  the depth-2 letter density. The parity carrier is EXACTLY critical
  and EXACTLY depth-symmetric (finite exhaustion); supercriticality
  forces density > p* = 0.70951 asymptotically (elementary). Measured
  all-odd ceiling ~0.50-0.53. Replaces the door's renewal-law target with a
  density inequality carrying 0.18 of slack.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T22:00:59Z
updated: 2026-10-07T20:30:13Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/all_odd_archimedean_budget

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/all_odd_archimedean_budget/evidence/_index|evidence/]]: One stdlib exact-integer gate: (M1)'s 32-cell exhaustion (exact
criticality and depth-symmetry), the pinned onset's exact integer
margin, extinction of the full unbeamed all-odd supercritical tree
at depth exactly 465, the realized density's headroom above (M2)'s
floor, and the contrapositive length bound; exit 0 = green.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/all_odd_archimedean_budget/verification_record|verification_record]]: Non-author adversarial disposition for the all-odd Archimedean
budget from an isolated fresh-context pass: (M1)
REFUTED-AS-STATED on its consequence sentences with the finite
census surviving whole; (M2) REFUTATION-FAILED — shifted ledger,
margin accounting, p* formula and decimal, strict inequality,
and contrapositive all survived. No tier is asserted; the lead
remains tier 0.

***

**Tier 0 (author-recorded).** Rungs are stated per clause below and
differ; nothing here is asserted above the rung its evidence supports.
(M1) and (M2) had one non-author adversarial pass, recorded on 2026-08-05
in the verification_record: (M1)'s census survived and its consequence
sentences were refuted as stated (fenced below); (M2) was not refuted. No
tier is asserted.

Notation and the parity law are the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/parity_transfer_law/_index|parity_transfer_law]]
lead's. Write `p` for the density of depth-2
letters in a window of `n` hops and

    m_0 = floor(log2 3^{D_{N_0}}) - H_{N_0}

for the exact **integer** Archimedean margin at the window's anchor
(`3^{D} > 2^{H}` iff the margin is `≥ 0`; computed by bit-length, no
floating point anywhere).

## (M1) The parity carrier is exactly critical and exactly depth-symmetric

**Ladder rung: candidate proof awaiting adversarial audit** (finite
exhaustion of 32 cells).

Exhausting the carrier cells `(d_N, D_{N+1} mod 2, b_N` odd `mod 16)`
and classifying each by which of `d_{N+1} ∈ {1,2}` keeps the next
canonical representative odd:

| `d_N` | `D_{N+1} mod 2` | both | only `d'=1` | only `d'=2` | dead |
|---:|---:|---|---|---|---|
| 1 | 0 | 1, 11 | 3, 9 | 7, 13 | 5, 15 |
| 1 | 1 | 7, 9 | 1, 15 | 11, 13 | 3, 5 |
| 2 | 0 | 9, 11 | 1, 3 | 13, 15 | 5, 7 |
| 2 | 1 | 3, 13 | 5, 11 | 9, 15 | 1, 7 |

The split is `[2,2,2,2]` in **every** block. (For odd `b` the mod-4
conductor phase collapses to its parity; both representatives are
checked and agree, which is what licenses stating the table on
`D_{N+1} mod 2`.) Hence, exactly:

- **(M1a)** the carrier's offspring counts are `(0,1,2)` with weights
  `(8,16,8)/32`, so the **mean offspring is exactly 1** under uniform
  weighting of source cells — the all-odd continuation problem is
  *critical* at the carrier.
- **(M1b)** `d'=1` is admissible in exactly 16 cells and `d'=2` in
  exactly 16 — the parity constraint is **exactly unbiased in the depth
  letter** across the carrier's cells.

**Refuted dynamical readings (record; do not re-assert).** The census
records one-hop admission sets only — no destination cells, hence no
transition or occupation law. Three consequence sentences over it are
refuted as stated: that criticality is why no bounded-horizon forcing
lemma can exist; that it is why survival is not sustainable (with the
450-hop certificate and its extinction read as the same fact seen
twice); and that depth symmetry means the parity constraint cannot
supply the deep-letter bias the Archimedean budget demands. Two
transition completions respecting every admission set — hence with
identical `[2,2,2,2]` blocks, `(8,16,8)` offspring histogram, mean
exactly 1, and `16/16` letter counts — have opposite survival and
letter-density behavior: one closes a two-cycle of "both" cells
sustaining the infinite pure-depth-2 word, the other sends every
admitted edge to a dead cell and admits no path of length two. Any
dynamical conclusion from this census requires an additional exact
transition or occupation theorem, which this page does not carry.

## (M2) Supercriticality forces depth-2 density above p*

**Ladder rung: candidate proof awaiting adversarial audit**
(elementary; exact integer arithmetic).

With `S` the sum of the `n` driving depths,
`D_{end} = D_{N_0} + S` and
`H_{end} = H_{N_0} + n + (S - d_{start} + d_{end})`. Endpoint
supercriticality plus `d_{end} - d_{start} ≥ -1` and
`D_{N_0}log_2 3 - H_{N_0} < m_0 + 1` give
`S(log_2 3 - 1) > n - m_0 - 2`, hence with `p = S/n - 1`:

    p  >  p* - (m_0 + 2)/((log_2 3 - 1) n),
          p* = (2 - log_2 3)/(log_2 3 - 1) = 0.7095112913514...

Contrapositive, the working form: **a run whose realized depth-2
density never exceeds `p* - ε` cannot exceed**

    n  <=  (m_0 + 2) / ((log_2 3 - 1) · ε)   hops.

The margin is a finite budget: it buys hops at a fixed exchange rate
set by the density deficit.

The same constant reappears on the 2-adic side: with
`theta = Delta/S = (1+p)/(2+p)`, the density `p = p*` gives exactly
`theta = 1/log_2 3`, the lower endpoint of the conductor-tail exponent
range `theta ∈ (1/log_2 3, 2/3]` that
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/general_orbit_cardinality_criterion/_index|general_orbit_cardinality_criterion]]
carries for every supercritical pattern — the endpoint is approached
as `p` decreases to `p*` and is attained by no supercritical pattern.

## (H) The measured all-odd density ceiling

**Ladder rung: computational evidence**, scope stated exactly.

Measured by exhausting the full all-odd tree with the Archimedean
constraint **removed** (so the parity constraint alone binds; all-odd
*and* supercritical paths are a subset, so the measured maximum bounds
them). No beam.

- Pinned onset (`N=1287`, `m_0=51`): tree extinct at depth **2683**,
  peak frontier 551. Exhaustive max depth-2 density over 27 horizons
  from 25 to 2600: range **[0.4912, 0.5300]**.
- 112 onsets over 8 prefix seeds: all extinct within 800 hops (longest
  all-odd lifetime 676). Max density over all onsets by horizon —
  0.6800 (h=50), 0.6100 (h=100), 0.5650 (h=200), 0.4975 (h=400),
  0.5050 (h=600). **No onset reaches `p*` at any horizon.**

The ceiling is strongly horizon-dependent: a uniform "≤ 0.53 at all
horizons" claim is FALSE (0.68 is attained at horizon 50). The honest
statement is asymptotic, which is also the only form (M2) needs.

## The extinction law, and its measured sharpness

**Ladder rung: computational evidence.**

At the pinned onset the exact integer margin runs
51, 43, 39, 33, 27, 20, 15, 9, 2, 2 at hops 0, 50, …, 450 along the
filed 450-hop all-odd certificate — drift `-49/450 = -0.1088...` per hop,
so the certificate ends with **2 of its 51 margin bits left**. The
same unbeamed tree is **extinct at depth 465**. At extinction the
deepest surviving path has realized depth-2 density `242/464 = 0.521551...`
against (M2)'s required floor `0.51424` — **headroom under +0.0074**.
(M2)'s length bound at that density is `n ≤ 482`; observed 464. The
theorem binds and is tight to 3.7%.

**Cause of death, stated precisely** (it is not simply "the margin runs
out"): over all depths the tree loses 41,791 children to the parity
constraint and 355 to lost margin; past depth 400, 1,242 versus 98; the
extinction event itself is a parity cut with the margin range `[0,0]`.
The Archimedean constraint's role is to **strip the frontier of
redundancy** — same onset and same parity rule, the tree lives 465 hops
with the constraint and 2683 without it, a 5.8x shortening — after
which critical parity branching (M1a) finishes it immediately. Neither
constraint alone suffices; the mechanism is the conjunction.

## What this replaces

The
[[research/spine_potential/g2_prime_top_density_kill_l528/doors/stabilization_bridge/_index|stabilization_bridge]]
door's Frontier item 3 asks for `b_N` even infinitely often. The
standing statement of the missing object is a *renewal* law: every
infinite adaptive NT∧H2 corner word hits a dead all-odd cylinder or a
lower lift infinitely often. (M2) replaces that with a **density
inequality**:

> **(H) An all-odd low-lift tail cannot sustain depth-2 density
> `p* = 0.70951…`.**

Strictly weaker, and better-conditioned in three ways: measured slack
is ~0.18 (ceiling 0.50-0.53 against a 0.7095 threshold), so a proof may
be lossy by a wide margin and still close; (M1b) is an exact finite
theorem in the relevant coordinates (exact depth symmetry at the
carrier — per (M1)'s record it does not by itself decide whether the
required bias can be supplied); and no recurrence statement is needed.

**Conditional consequence.** (M2) + (H) ⟹ every all-odd, exactly
supercritical, low-lift tail is finite ⟹ `b_N` even infinitely often on
that class ⟹
([[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/_index|band_to_digit_transfer]]
clause (E′), an author-recorded
proved statement) no positive-integer realization. **Ladder rung of the
composite: conditional result**, conditional on (H) and on (E′)'s
tier-0 standing. Not a proof of L528: the class is the gap-one
depth-`{1,2}` corner on the low-lift branch, narrower than L528's pd
class.

## Fences

- **L545(d)** (no aggregate/Weyl/equidistribution for pointwise
  minima): (M1) is finite exhaustion and (M2) is exact integer
  arithmetic on one word — both clean. **(H) is where the fence
  bites**: the natural route from (M1b) to (H) ("the carrier is
  unbiased, so the density is ~1/2") is an equidistribution step and is
  fenced. Recorded as a **heuristic** only, for the shape a fence-legal
  proof would need: steering `n` hops demands `≈ (2+p)n` bits of 2-adic
  precision while the word supplies `H_N ≈ (2+p)n` — the steering
  problem is *information-critical* as well as branching-critical.
- **Twin**: (M2) consumes the plus orbit's `D,H` and pairs with a
  plus-lane all-odd condition; plus-odd is twin-even, so nothing
  transports and L683 has no twin counterpart.
- **Ghost L34**: fails before (M2) is reachable — no integral carry,
  hence no `b_N` at all (`2·6 ≠ 3·4+1`).
- **L260/L261**: (M1) is uniform over the carrier, (M2) is per-word,
  (H) is measured over adaptive full trees. No periodic-core step.
- **Sign-site**: the `+1` enters through `A = 3^{d_N}b_N + 1`, which
  fixes the carrier table; deleting it changes (M1). (M2)'s displayed
  clock derivation is itself sign-blind: the sign-specific inputs are
  (M1)'s carrier, canonical oddness, and the positive telescope, and
  no current theorem spends them to make (M2) strict.
- **The greedy brick** is not re-walked; noted only as consistent —
  the greedy word reaches high depth-2 density precisely by abandoning
  parity (`b_N = 3^{D_N} - 1`, even at every hop), which is the trade
  (M2)+(H) formalize.

## Not established

(H) itself. `b_N` even i.o. L528. Any infinite counterexample, or its
refutation. Divergence in either direction — per L582 every finite
word has a convergent completion. The extinction data are finitely
many onsets on one grammar.

## Evidence

`evidence/main.py`: (M1)'s exhaustion, the pinned onset's exact
integer margin, extinction at depth 465, the realized density and its
headroom above (M2)'s floor, and the length bound. Exit 0 with every
figure printed. Standard library, integers only. The wider
measurements quoted above — the 2683-depth constraint-free tree, the
112-onset horizon sweep, the 450-hop certificate's margin trace — are
author-recorded computations not reproduced by the in-tree evidence.

## Failed approaches to (H), with bricks (do not re-attempt)

**1. The mod-`2^k` relaxed automaton.** Build an automaton on
`(d_N, D_N mod 2^{k-2}, b_N mod 2^k)`, tracking the conductor phase
modulo `ord_{2^k}(3)` so `3^D mod 2^k` is exact; then `b_{N+1} mod 2^{k-e}`
is exact (so admissibility is never relaxed) and only the top `e` bits
branch. Any upper bound on path density here bounds (H)'s quantity,
since every all-odd word projects to a path. **Measured bound: exactly
`1.000000` at `k = 5,6,7,8`, with no improvement in `k`.** Brick (a
theorem): the true constant-depth-two word has the filed closed form
`b_N = 3^{D_N} - 1`, even at every hop — so the bound of 1 is entirely
a relaxation artifact. The freed bits are exactly the information whose
loss lets the adversary re-enter an admissible deep-letter cell, and
exactly the information that kills the real word; refining `k` cannot
help, because each `d'=2` step frees the 3 bits the next step's
admissibility would have consumed. **Any relaxation that gives the
representative free bits is dead for this purpose, at every modulus.**
By-product: the automaton's dead-state count is exactly one quarter of
its state space at all four moduli — an independent confirmation of
(M1a)'s exact `2/8` dead fraction from a code path written for another
purpose.

**2. A consecutive-depth-2 run cap.** A run of `d'=2` letters is
deterministic, so a run of `L` hops consumes `3L` bits and is decidable
at precision `2^{3L+1}`; a cap `L_max` would give density
`≤ L_max/(L_max+1)`, and `L_max ≤ 2` would prove (H) via
`2/3 = 0.666... < p*`. **Dead: no finite cap exists.** Residue-class
exhaustion finds, at every precision, classes whose run equals the
precision limit (2 at `k=7`, 3 at `k=10`, 4 at `k=13`), and the
extremal witnesses are the base-8 repunits `73, 585, 4681`, i.e.
`(8^m - 1)/7` — the truncations of the 2-adic number `-1/7`.

> **The repunit run law (computational evidence, seven values of `m`).**
> `b = (8^m - 1)/7` sustains a pure-depth-2 all-odd run of **exactly
> `m - 1` hops**, then dies on a genuine even representative — verified
> at `m = 3,4,5,8,12,20,40` (runs 2,3,4,7,11,19,39). A conductor-phase
> sweep at precision `2^{121}` gives run 39 for initial phases 0–3 and
> runs 1–3 for phases 4–15.

This makes the corpus's qualitative precision-growth obstruction
**exact and tight**: one pure-depth-2 hop costs exactly 3 bits of `b`,
and this family attains that rate, run length `= (precision - 1)/3`.
The obstruction is not an artifact of a lossy analysis — it is
attained, by a family with a closed form. (`A = 9·(-1/7) + 1 = -2/7`
has `v_2 = 1` exactly, which is visibly what sets the rate; a proof
looks accessible and is not attempted here.)

Consequence for (H): real words from the pinned onset realize
consecutive-2 runs of length **18** (identically with and without the
Archimedean constraint) while their density stays near 0.50. **(H) is
genuinely a density statement and does not reduce to any local run
constraint** — a future attempt at this door should not go into
local combinatorics of the depth word.

**3. The entropy-cap x parity-budget two-sided pinch at the shared
constant.** Dead as a source of new kill content. The
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/band_escape_entropy_pinch/_index|band_escape_entropy_pinch]]
route's `gamma = (2 - log_2 3)/(log_2 3 - 1)` is exactly this page's
`p*` — the normalization dictionary is exact — but the two
instruments face the same way. Brick (theorem-grade):
`h(q) = H_2(q)/(2+q)` is strictly decreasing on `[p*, 1)`
(`h'(q) = log_2((1-q)^3/q^2)/(2+q)^2 < 0` for `q ≥ 1/2`, and
`p* > 1/2 ⟺ 2^5 > 27 = 3^3`); band locking already pins `q = p*` on
the common scope, so the entropy route's chain (I) alone already
excludes every fixed `1 < c < c_*`, while (M2) gives only
`p ≥ p* − o(1)` — compatible, not opposed. The cap controls factor
complexity only under the band route's uniform-window balance;
outside that scope a global all-odd density does not imply the
binomial factor cap. The exact normalization survives; no new
inequality does. Reopen only with an all-odd-specific uniform-window
complexity cap (a pointwise all-odd language bound) or the
critical-band prefactor statement `p_w(N) = o(2^{h_0 N})` at
`c = c_*`.
