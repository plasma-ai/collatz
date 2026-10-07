---
name: research/spine_potential/g1_tower_kill_l527/routes/afs_tape_dichotomy
desc: |
  The base-3/2 second-tape route (AFS): each odd step appends the
  digit 1 and tape length IS orbit height, voiding the height-arrival
  failure pattern. The one gate, the divide-by-two tape lemma, is open
  in proof grade: suffix-local edits refuted as probed, the reopening
  condition met at probe level by a five-state rational halving
  relation, the kill re-posed as carry-sustainability on one finite
  machine. Carries the Z-number calibration and state-conditioned
  push-out. Lead language throughout.
tags: []
sources: []
status: open
created: 2026-07-31T06:10:00Z
updated: 2026-10-07T20:30:39Z
---

# research/spine_potential/g1_tower_kill_l527/routes/afs_tape_dichotomy

[[research/spine_potential/g1_tower_kill_l527/routes/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/afs_tape_dichotomy/evidence/_index|evidence/]]: The div-by-2 probes behind the gate's state: the edit-profile probe
(base-3/2 words by the EVG25 convention, append-1 law verified on
odd controls; global edits, empty common suffixes) and the
five-state rational halving relation (carry closure {0,1,2},
transition tables, exact replay on the same corpus) that meets the
wall branch's reopening condition at probe level.

***

**Status: open. Tier 0 — a bridge with one decisive gate and its
obligations stated; nothing here is a claim of record.** Printed base:
Akiyama–Frougny–Sakarovitch, Israel J. Math. 168 (2008) 53–91 (the
3/2-number system: unique finite expansions of integers; the language
`L_{3/2}` is not context-free; no real's expansion is eventually
periodic) (carded at
[[../library/akiyama_frougny_sakarovitch_2008/_index|AFS (2008)]]:
[[../library/akiyama_frougny_sakarovitch_2008/theorem_1|Theorem 1]],
[[../library/akiyama_frougny_sakarovitch_2008/corollary_9|Corollary 9]] and
[[../library/akiyama_frougny_sakarovitch_2008/proposition_26|Proposition 26]],
the last excepting 0^ω); Frougny–Klouda, RAIRO-TIA 46 (2012) 87–106
(the p-adic side); Eliahou–Verger-Gaugry, C. R. Acad. Sci. 363 (2025)
329–336, arXiv:2504.13716 (carded at
[[../library/eliahou_verger_gaugry_2025_cras/_index|Eliahou–Verger-Gaugry (2025)]]);
Andrieu–Eliahou–Vivion, arXiv:2510.11723 (the normality program, with
the printed attestation that no implication between that web and
Collatz is known). Both cards are claims checked with no proof
verified. Caution on labels, from the EVG card: the Eliahou–Verger-Gaugry
labels cited below (Prop. 2.2, Prop. 2.6, Cor. 3.2) are the arXiv
version's, cited beside the journal reference; the version of record
renumbers them to
[[../library/eliahou_verger_gaugry_2025_cras/proposition_2|Prop. 2]],
[[../library/eliahou_verger_gaugry_2025_cras/proposition_6|Prop. 6]] and
[[../library/eliahou_verger_gaugry_2025_cras/corollary_8|Cor. 8]].

## The bridge facts (printed, cited)

- **The append-1 law** (Eliahou–Verger-Gaugry, Cor. 3.2 =
  [[../library/eliahou_verger_gaugry_2025_cras/corollary_8|Cor. 8 of the version of record]]):
  for odd `n`,
  `⟨T(n)⟩_{3/2} = ⟨n⟩_{3/2}·1`. An anchor run of depth `d` writes the
  literal block `1^d` onto the base-3/2 tape of the orbit value — the
  sign-site in this coordinate is the forced middle digit `a = 1` at
  odd nodes (the map's +1 verbatim).
- **Scale IS height**: `len⟨x⟩_{3/2} ≈ log_{3/2} x`, so scale-K
  statements on this tape are height-synchronized — the door's
  height-arrival diagnosis (every filed Ψ failure lost the race
  between a word-supplied exponent and the height) cannot fire here by
  construction. This is the only coordinate system on record with that
  property.
- **The tail-criterion twin** (Frougny–Klouda, Lemma 3.3 and
  Thm 3.26): on the integer slice, finite (3/2)-expansion ⟺
  nonnegative; negative rationals never terminate; eventually periodic
  ⟺ rational in `Q_r` — proved by CONTRACTION pigeonhole (the MD
  algorithm divides by 3/2). L601's tail criterion is the same
  classification shape on the other completion, where the dynamics
  EXPANDS — the entire difficulty of TIF* is the contraction/expansion
  asymmetry, and the numeration literature has banked the contracting
  half. (General-rational caveat: the finite class on Q is larger than
  N — their Prop. 3.17 governs; any consumer carries this.)
- **The pumping obstruction** (AFS
  [[../library/akiyama_frougny_sakarovitch_2008/lemma_8|Lemma 8]]):
  `uv^k ∈ L_{3/2}` forces
  `q^{(k−1)|v|}` to divide `π(uv) − π(u)` — a printed 2-adic valuation
  obstruction, the corpus's two-prime pinch in numeration clothes; it
  is the citation-grade killer for any claimed sequential realizer
  that would pump. Companion receipts: expansions are unique; no
  real's expansion is eventually periodic; the odometer is sequential;
  and AFS
  [[../library/akiyama_frougny_sakarovitch_2008/proposition_10|Proposition 10]]
  reads base-3 residues off the LSD end — the two ends of the tape are
  the two completions. On the card: the odometer is §3.2.3 (pp. 66–67,
  prose + Figure 3, no numbered statement), and the eventually-periodic
  receipt excepts 0^ω
  ([[../library/akiyama_frougny_sakarovitch_2008/proposition_26|Proposition 26]]).

## The gate: the ÷2 tape lemma

The even step `n ↦ n/2` has no printed edit characterization on
`L_{3/2}` (the printed transducers connect sibling p/q-systems, never
÷2). The route's whole fate is the locality profile of ÷2 edits on
`⟨n⟩_{3/2}`:

- **Suffix-local** (bounded or log-bounded lookback): the full
  T-dynamics becomes a bounded-lookahead tape process; the H1 grammar
  (unbounded written 1-blocks at pd anchors, `Q → ∞` by L577(E), tier
  1) transports into a world with genuine rigidity theorems
  (non-context-freeness, minimal/maximal-word machinery, subtree
  structure) — promote and re-pose the demand there. A positive answer
  would be surprising (base-2/base-3/2 transversality is the 2↔3
  rigidity wall in numeration clothes).
- **Edit-global with positive density** (expected): file the
  obstruction as a wall with the reopening condition "any transducer
  class realizing ÷2 on `L_{3/2}`", and the lane stays
  import-structure-only as currently fenced.

First probe (decisive, exact integers): edit-distance and common
prefix/suffix profiles of `⟨n⟩_{3/2}` vs `⟨n/2⟩_{3/2}` over ~10⁵ even
`n` across sizes, plus a T-orbit replay confirming the append-1 law
and recording even-step edit statistics conditioned on anchor
position.

**Probe outcome (a reduced instance of the probe above; exact
integers, convention verified against EVG25 Cor 3.2 on 20 odd
controls):** on 200 odd `m` across eight size bands (comparing
`⟨2m⟩` to `⟨m⟩`) plus 345 even positions among the first 250
shortcut-orbit positions of seeds 27, 703, 26623, the ÷2 edit region
is GLOBAL — for 64–128-bit `m` the median common-prefix proportion is
0.0181, the median edit-width proportion is 0.9816, and the common
suffix is empty in every size band
([evidence/util/div2_edit_profile.py](evidence/util/div2_edit_profile.py)).
The suffix-local branch is falsified as probed on this sample; the
route stands on the expected edit-global branch — the wall above with
its reopening condition ("any transducer class realizing ÷2 on
`L_{3/2}`"), and the lane stays import-structure-only as fenced. A
proof-grade closure of the dichotomy (not a sample) remains the gate's
open form.

**The reopening condition is met at probe level: an explicit
five-state rational relation realizes ÷2 on the probe corpus.**
Doubling on 3/2-expansions is a letter-to-letter carry machine
(digitwise `a ↦ 2a` composed with the digit-set conversion; the AFS
addition-transducer mechanism — Proposition 13 and Figure 4 (a),
digested on [[../library/akiyama_frougny_sakarovitch_2008/_index|the card]]):
with the residual invariant
`N′_k = 2N_k + c_k`, an input digit `a_k` emits `b_k = 2(a_k+c_k) mod 3`
with carry update `c_{k+1} = (2c_k + 2a_k − b_k)/3`, and the carry
closure from `c_0 = 0` is exactly `{0, 1, 2}`. Halving is the inverse
relation: from input `b_k`, emit `a_k = 2b_k − c_k mod 3` under the
same carry update, with the doubling remainder turned into a bounded
input/epsilon terminal gadget — five states in all (three carry
states, one auxiliary terminal, one accept). Exact replay: value-map
round trips on 1–40, exhaustive doubling-plus-inverse on 0–10000, and
the full probe corpus above (200 banded odd mantissas, 8–128 bits;
345 even orbit positions of seeds 27, 703, 26623) — on every input
the canonical output set is the singleton containing the canonical
expansion of the exact half
([evidence/util/halving_transducer.py](evidence/util/halving_transducer.py),
[evidence/util/transition_table.tsv](evidence/util/transition_table.tsv)).
This reconciles with the edit-global finding rather than contradicting
it: the relation is not suffix-local — its edits span the word — but
its STATE is bounded; edit-globality measures output differences,
not machine memory. The gate's open form is now the posed lemma pair:
(G1) prove the five-state relation computes ÷2 on all of `L_{3/2}`
(the probe corpus is green; the lemma is bounded), and (G2) the
bounded-offset right-sequentiality question for the inverse
(functional determinization along `N′ = 2N + c`). With (G1) the
shortcut dynamics is an ITERATED FINITE RATIONAL RELATION on the AFS
tape — the odd step appends the digit 1 (Cor. 3.2 above), the even
step is the five-state machine — and the kill re-poses as
carry-sustainability for one explicit finite machine along the H1
schedule, whose pd runs print `1^d` verbatim; the remaining gap is
(G3) a tail-coherent integrality theorem on a printed machine, recorded
as new mathematics. The tape is the whole orbit history, so this
instrument consumes construction data (never a DIV*∩H1-only
universal inequality).

**The reopening condition now has a candidate lemma-level
realization.** The lead
[[theory/spine_potential/L606_halving_realizer_correctness/derivation/_index|halving_realizer_correctness]]
(the derivation of L606, proved, tier 0) records at tier-0 candidate rung
that the filed five-state rational relation, with both tapes externally
restricted to canonical `L_{3/2}`, has graph `{(⟨2n⟩, ⟨n⟩) : n ≥ 0}`. The
carrier is the exact invariant `N′_k = 2N_k + c_k`; its terminal telescope makes every
accepting split satisfy `[input] = 2[output]`, and trimmedness makes
the `L`-output split unique. (G2) is answered in its strong form: the
restricted halving function is right-sequential in the strict sense — a
total 9-state deterministic transduction with **no final-output
function** — and its output delay is 2, which is optimal. The length
offset equals `len ⟨c_m⟩ ∈ {1,2}` for `n > 0`, `c_m` the doubling
run's terminal carry, and that exact form is what licenses the delay
bound. Five and nine states are realization counts, not minimality
claims, and the machine does not recognize the non-context-free
canonical language. Independent exact evidence rebuilds the filed
table, exhausts integers through 250000 (three independent
implementations; per-driver exhaustive bounds 50000, 200000, 250000,
with structured samples to 1024 bits), replays the filed band/orbit
corpus, and carries fifteen named mutation controls. This promotes only the reopening
witness from probe to candidate-lemma level; the suffix-local wall and
all of its recorded fences remain unchanged.

**(G3) frontier.** With (G1)–(G2) available at candidate rung, the wall
branch re-poses as carry-sustainability on this one finite machine
along H1's TENDING-only printed `1^d` schedule. The `+1` sign-site is
that forced digit 1 written at the LSD end before the next halving
run; the proposed instrument must consume carry/terminal state against
realized-orbit integrality and must say explicitly what its
ghost-opaque view sees. The composite is confirmed faithful on the tape
alone: the odd step writes 1 at the LSD end (`[1·w] = 1/2 + r[w]`, the
recorded EVG25 Cor. 3.2 convention), the even step is the sequential
machine above, and with the schedule supplied the two generate the
shortcut orbit with no integer arithmetic in the loop. This fixes the
shape of the (G3) demand: the schedule must be **printed**, never read
off the tape. Reading it off the tape would mean deciding evenness of
`[w]` for `w ∈ L`, which is exactly an `L`-membership test on the
halved word — the non-positional input the terminal-form law requires
this instrument to declare, consumed at the accept/terminal condition
and not available to the finite machine (`L_{3/2}` is not
context-free). In H1's TENDING form the `1^d` schedule is printed, so
the carry-sustainability question is well posed as a schedule-driven
question; a pose that silently reads parity off the tape has smuggled
in an integrality decision, and that failure mode is now named. No
factor-language-only or H2-overlap conclusion is licensed by the
present lemma.

**(G3) sharpened: the carry-sustainability restatement is filed, and the
mean-band half of the demand is closed.** The wall branch's reopening shape is
now restated exactly on the one finite machine (the lead
[[theory/spine_potential/L607_transducer_carry_sustainability/derivation/_index|transducer_carry_sustainability]],
the derivation of L607, proved, tier 0; tier-0 candidate rung throughout):
along any positive shortcut orbit,
`ell(x_t) = ell(x_0) + O_t - sum_i delta_i` with every even-pass offset
`delta_i = len ⟨c_i⟩ in {1,2}` exactly, and the two-sided bound
`log_r x - log_r 2 <= ell(x) <= log_r x + 1` makes kernel divergence *identical*
to the terminal-carry deficit tending to infinity. L527 is therefore equivalent
to: no positive integer orbit has both an H1-TENDING printed schedule (L577(E):
`Q_r -> inf` along pd anchors) and deficit `O_t - sum delta_i -> inf`. An
equivalence in the machine's own coordinate — it leaves L527 exactly as open as
it found it, and reduces nothing.

**The offset law has an exact length-class form.** The length function is the
index of the recursion `n_1 = 1`, `n_{k+1} = ceil(3 n_k / 2)`
(`1,2,3,5,8,12,18,27,41,...`): `ell(n) = k` iff `n_k <= n < n_{k+1}`. In that
coordinate the offset is a threshold test — for even `x` with `k = ell(x)`,
`delta = 1` iff `x >= 2 n_{k-1}`, else `delta = 2`. This makes the exact,
height-indexed window relation computable with no freed carry and no sampling
(interval preimages of `floor(2m/3)`, output windows enumerated by
monotonicity). Against that exact object the filed freed-carry abstraction is
confirmed sound with zero violations at every probed scale `k = 3..8`, and is
confirmed strictly ghost-admitting (edge surplus `2,2,4,6,10,14`). The exact
relation forbids strictly more — complete minimal forbidden factors through
length 12: `{11}` at `k = 3,4,5`; `{11, 121, 22222}` at `k = 6`;
`{11, 121, 22222, 222212222}` at `k = 7` (already the freed abstraction's full
`k = 8` strength on this horizon); `{11, 121, 2222}` at `k = 8` — a bound of
three consecutive offset-2 passes that the freed abstraction never sees. Stated
for the computed height range `ell <= 300` only: whether the relation
stabilizes for all heights is a statement about the `n_ell` mantissas, which is
this route's recorded Z-number calibration wall in its own coordinate (the
integer-part map of that problem is the same `ceil(3x/2)` recursion). Content
flows inward only, as fenced.

**The `11` ban, with its exact exception structure.** Two consecutive
offset-1 halvings require `x >= 2 n_{k-1}` and `x >= 4 n_{k-2}` with
`x < n_{k+1}`; from `n_{j+1} <= (3 n_j + 1)/2` one gets
`n_{k+1} <= (27/8) n_{k-2} + 19/8 < 4 n_{k-2}` once `n_{k-2} >= 5`, i.e.
`k >= 6`, and the finitely many smaller cases are checked directly. For
**consecutive halvings** the complete exception, over all positive orbits and
at every height, is the run `4 -> 2 -> 1`. Across intervening odd steps the
ban holds once the second output has length at least four (the odd step
prepends at the LSD end — `⟨(3x+1)/2⟩ = 1.⟨x⟩` — so it is a top-window no-op
at that length), and the height fence is necessary: the terminal cycle
realizes `2 -> 1`, odd, `2 -> 1` with offsets `1, 1` below length four. On a
divergent tail the cross-odd ban binds from some point on.

**Recorded dead: the mean-band line, at every window scale.** For every
**divergent** orbit, the mean offset satisfies `A_N -> log_r 2 = 1.709511...`,
from the exact growth identity, the two-sided length bound, and the `o(E)`
smallness on divergent orbits of the odd-step `+1` drift
`sum log_r(1 + 1/(3 x_j))` (per-run geometric decay; run starts tend to
infinity). The divergence hypothesis is necessary — the terminal cycle's tail
has `A_N -> 1` — and is all the wall needs, since the deficit demand concerns
divergent orbits only. Since realized divergent orbits are paths of any sound
over-approximation, every such abstraction's attainable mean-offset interval
must contain `log_r 2`; refining the window scale can shrink the interval but
never past that point. Hence **no mean-offset band can be driven to a
contradiction with the H1 deficit demand, at any window scale** — the filed
`[5/3, 7/4]` band at `k = 8` is consistent with this and strictly weaker than
it. The walling brick is the two composed candidate results above, not prose
judgment. Note also that this asymptotic content is the classical
odd-density/stopping-time accounting (Terras 1976; Everett 1977) in tape
coordinates, so nothing novel is claimed for it.

**The offset word is the Sturmian coding of one explicit rotation, and the
window hierarchy converges to it.** In the log coordinate the even pass is the
rotation by `alpha = 2 - log_r 2 = 0.290488...` and the offset is its wrap
indicator; odd steps fix the fractional part up to `O(1/x)`. The identification
is exact at the ideal class boundaries `M (3/2)^k`; the realized deviation is
the `ceil`-jitter `theta_k in [0,1)` of the same recursion — at most two even
sources per length class, density decaying like `(2/3)^k` — i.e. the route's
Z-number data in this coordinate. Every window-computed quantity (the forbidden
factors, the `{122, 1222}` block form, the density `0.5575...`, the mean, the
band endpoints `5/3, 7/4`) is the classical theory of that one rotation.
Computed through factor length 12 (heights `<= 300`): the exact relation's
minimal forbidden factors at scales `k = 13, 14` are **exactly the Sturmian
set** `{11, 121, 2222, 2221222, 1221221221}` — every rotation ban on this
horizon is window-forced, none needs integrality — and the realized census
agrees (20,002 orbits: every Sturmian-forbidden factor occurrence sits below
height 10). And since a Sturmian offset word has
`|sum delta_i - N log_r 2| <= 1` (the mechanical counting identity), a
factor-forcing program whose limit is the rotation coding **cannot alone
contradict the deficit demand**: if the computed convergence is the true limit
(a Z-wall-capped conjecture, not claimed), the factor line has a proven
ceiling, extending the mean-band brick from averages to all factor-level
structure.

**The short stratum is settled, and the factor channel is walled.** The
realized offset word's short-factor structure is now theorem rather than
census: every factor of length at most 12, on any segment whose even-pass
outputs all sit at height at least 14, is Sturmian (lead N10–N13; `2222`
and `2221222` are forbidden outright, at every height), and the fence is
uniform in the word — at output height `H` every factor up to an explicit
length `M(H) -> infinity` is Sturmian, e.g. all lengths `<= 12` at
`H = 17` and `<= 31` at `H = 24` (lead N14). All of it is Z-free: the
proofs consume `0 <= theta_k <= 1`, the exact orbit recurrence, and
rational inequalities, so nothing rests on the per-height stabilization
that caps the computed hierarchy. The consequence is a closure, not a
kill (lead N14.1): on a divergent orbit the offset word's shift-limit set
lies inside the Sturmian subshift, so — with the bounded-discrepancy
identity — **no forbidden-factor statement at any window scale, exact or
freed, can obstruct the H1-TENDING demand**; the conditional ceiling
recorded above is now unconditional on the realized side. The deviation
from the rotation is pinned exactly (lead N15): `0 < theta_k < 1` at
every scale (two exact 2-adic index laws on the boundary sequence), and
the realized threshold disagrees with the ideal one at exactly ONE even
source per length class, `x = 2 n_(k-1)` — the first two being the
terminal cycle's `2` and `4`. The coherence demand is thereby posed on an
explicit thin set: can a positive orbit hit `{2 n_(k-1) : k >= 2}`
infinitely often, or accumulate unbounded drift `sum d_i`?
The Borel-Cantelli exclusion needs realized-phase equidistribution (the
recorded Z-number wall); the deterministic exclusion needed an intercept
Diophantine property — now relaxed: the excursion exit pins the intercept
to an explicit point, so the deterministic half is an `|| M alpha ||`
question about the single explicit irrational `alpha` (lead N20), still
open. Neither exclusion is claimed; that pair — equidistribution, or an
upper bound on hit pass-gaps against `alpha`'s approximation ladder — is
the channel's exact surviving obligation.

**The live half, and the next frontier.** What survives is cross-time
coherence, now in closed coordinates: which sequences of `theta`-exceptional
sources — equivalently which arriving-carry/refill sequences at the window,
equivalently which intercept trajectories of the perturbed rotation — one
evolving canonical bottom can sustain under the forced writes `1^{h_j}`. The
(G3) obligation is unchanged in kind but sharper in target: a tail-coherence
theorem about the intercept/jitter channel, attacked against the **exact**
height-indexed relation rather than the freed one, with the factor and mean
layers now known to be kill-inert. The ghost declaration stands: the composite
tape process on finite canonical words is the integral orbit process exactly,
while any window-level relation is positional and cannot decide whether an
allowed infinite offset path comes from a single integral orbit. No
factor-language-only conclusion is promoted to a kill, and the suffix-local
wall and all of its recorded fences remain unchanged. The
intercept/jitter target is now in its sharpest recorded form
(lead N16–N21): on a divergent H1-TENDING orbit, EITHER the tail revisits
the explicit boundary sequence `B = {n_j}` infinitely often — equivalent
to infinitely many thin hits, with each return forced up the
continued-fraction denominator ladder of `alpha` once drift converges, and
iterated-exponentially sparse in pass count under any effective
irrationality measure if the orbit grows exponentially — OR the drift
diverges and the orbit is critically slow (`liminf (log x_t)/t = 0`),
paying a non-summable class-occupancy bill; the quiet remainder is a
rigid-rotation coding through a summable threshold perturbation.
H1-TENDING itself is exactly divergence (the deficit is the height gain)
and yields no rate. The two named instruments that would close the arms —
an upper bound on consecutive-hit pass-gaps, or an exclusion of
critically slow divergent orbits — are the frontier; neither is available
on this route today.

**(G3) narrowed: the drift arm is empty at candidate rung.** The lead's
N22–N24.1 package (candidate proof, tier 0, machine-certified with armed
mutations; filed as
[[theory/spine_potential/L608_occupancy_residue_pincer/_index|L608]] and
[[theory/spine_potential/L609_lifetime_occupancy_density/_index|L609]], both
proved, tier 0) closes N19's arm 3 outright: no divergent positive shortcut
orbit has non-summable `+1` drift — the occupancy–residue pincer counts
each length class both positionally (Terras–Everett coefficient count ×
L601 cylinder residues) and integrally (one injective orbit's lifetime
capacity below `n_k^(49/50)`), and the two counts pinch below N21's
occupancy bill for every `k >= 4000`. Uniformly: `sum_i d_i < 6001` and
`|D_N| < 6003` on every divergent orbit — the offset word of any
divergent orbit is a bounded-remainder sequence with absolute constants —
and on the boundary-hit arm `sum_l ||M_l alpha|| < 6033`,
unconditionally. The (G3) obligation is now the boundary-hit arm ALONE:
an upper bound on consecutive boundary-hit pass-gaps. The occupancy
route to that bound is closed by a named obstruction (lifetime budgets
place nothing in time; see the lead). Fences: all statements
divergence-conditioned; H1 consumed nowhere in the package (TENDING-form
ambient only); no equidistribution consumed; no `alpha` measure asserted;
the factor wall (N14.1) untouched — this is not a factor instrument.

**The 2-adic bridge twin is dead as a timing instrument; the size side
excludes ascent at every bounded pass-gap.** The natural second jaw on the
boundary-hit arm — time-anchored 2-adic congruences on the bridging segment,
the L604-shaped transport this route's reopening suggested — is now killed by
a theorem, not prose judgment (lead N25, candidate rung): the bridge does obey
an exact joint law (cylinder identity + N20 phase congruence + telescope
band), but the carry-only residue tree SATURATES every `(m, o)` timing shape
(exactly `binom(m+o-1, m-1)` residue leaves mod `2^{m+o+1}`, each with
infinitely many integer witnesses and vanishing segment drift), and the
endpoint filters that would prune it are verbatim the boundary-return
predicate itself — the same non-positional integrality channel this route
already fences. The finite machine alone places nothing in time. What the
bridge yields instead is exact and rational (lead N26): the whole bridge is
`F = K(m,D) u_b/u_a` with `K = 2^{m+1} r^{-(D+1)}`, every pass-gap has an
explicit finite ascent residual, and exhaustive replay of the maximized
residual proves **no ascending thin hit at any height for any pass-gap
`m <= 1000`** — orbit-free, subsuming the census's sampled descent on that
range. Fences: this is a lower bound on an ascending re-entry's pass-gap,
never the (G3) upper bound (N20.2 pushes divergent re-entry gaps up `alpha`'s
denominator ladder, out of any fixed range); the residual bounds degrade as
`(m+1) alpha` nears an integer and no effective irrationality measure is
asserted or consumed; saturation is carry-only with unrelated seeds, never
endpoint-specific; the exact boundary endpoint filter remains open. Arm 1
survives, walled at the Z-wall question; this arm-2 package does not close
(G3).

The size-shadow schedule relaxation — printed schedule, band
`m <= D <= 2m`, `o >= D+2`, `y_j >= 2^(h_j)-1`, and both jaws with `K > 1` —
provably admits near-`2^m` ghost data at every `theta < 2` (lead N27.1, a
candidate no-go theorem), so no polynomial or fixed-base sub-2 ascent
residual can come from those ingredients alone; the omitted inputs are the
per-pass accept congruences beyond their size shadow and N25.4's endpoint
accepts, and the lead's N27.2 records what the congruences alone do.

## The Z-number calibration and the push-out (carried walls and the residue)

Mahler's Z-number problem is the bridge's difficulty gauge, via the
printed carry dictionary (AFS §6: Mahler's Z-number expansion IS the
minimal word of the tree; the integer-part map is the `⌈3x/2⌉`
recursion): their kill needs ONE occurrence of the factor 11 per
minimal word and has stood open since 1968 — even the letter-occurrence
('4/3') question is open — while this shell's demand is
infinitely-often on a comparable carry word. The problems are
wall-complementary: their once-suffices demand would die on this
corpus's finite-window universality (L600, tier 0), and this shell's
tail demand has no analog wall on their side; the transportable
content is the counting method (already fenced into the finitization
lane) and the affine push-out computation. The lawful residue after
the walls take their cuts is the **state-conditioned push-out**: the
designed missing lemma "on any DIV*∧H1 word past the `Q > V` onset,
every window of length `f(V)` contains a lift bit `η = 1`" (`f`
explicit) — it escapes the descriptive wall (not a complexity demand)
and L600 (the conditioning is the unbounded tail quantifier), and it
is the Ψ-form's two clauses fused (every realizer `M ≥ 2^{N(V)}`;
`sup_V = ∞` from H1's TENDING form). It is a lawful rearrangement of
the target, not a reduction; its first probe is clearance-conditioned
lift-bit window statistics on the explicit cell words (extending the
door's unconditioned baseline).

Locator caution from
[[../library/akiyama_frougny_sakarovitch_2008/_index|the AFS card]]: the
`⌈3x/2⌉` integer-part recursion is printed in §4.4 (Remark 32, p. 77:
`G_{k+1} = ⌈(p/q)G_k⌉` for `p ≥ 2q−1`; Odlyzko–Wilf iterates
`f_{n+1} = ⌈α f_n⌉`), not in §6; §6 (p. 89) prints only
`z(3/2)^n = h_n + r_n` with the parity dichotomy for `h_n` and the
identification of Mahler's expansion with the minimal word `w(h_0)`. The
"minimal word" clause above matches §6.

## Ghost verdict and fences

- The tape reading is ghost-opaque: tree nodes are integers, and the
  tape accumulates the whole orbit history — exactly the input the
  L34 constant-itinerary ghost lacks. The normality/equidistribution
  web (Andrieu–Eliahou–Vivion Thm 1.7: minimal-word normality ⟺
  `⌈(3/2)·⌉`-orbit equidistribution mod `2^k`) lives on the ghost's
  own recursion — ghost-admitting supply, lawful only as calibration
  or wall, never a kill carrier.
- The tail-transfer dictionary (lift bits ⟺ an AFS-side tail property
  of the same integer data) is a two-completion digit dictionary —
  recognized as the problem itself, never consumed as a lemma.
- H1 enters ONLY in the TENDING form. The even-density equivalence of
  Eliahou–Verger-Gaugry (Prop. 2.6: Collatz ⟺ every Collatz word has
  even-density → 1/2) is whole-conjecture currency and carries the
  H2-OVERLAP flag if ever read as a horn statement.
- No export into the Z-number problem; content flows inward only.

## Assessment

The route stands as the only coordinate system on record where scale
is height, and its fate rides entirely on the ÷2 tape lemma; on that
gate the suffix-local branch is refuted-as-probed — edits to the second
tape are global — so the dichotomy's wall branch is the live one, filed
with its reopening condition ("any transducer class realizing ÷2 on
`L_{3/2}`") and the lane import-structure-only as fenced. The Z-number
calibration and the state-conditioned push-out ride as the lawful
residue. The wall-branch resolution stands as a wall record, consumed
per its stated scope only: the verdict is sample refutation on exact
integers, never a proof-grade closure of the dichotomy, which remains
the gate's open form.
