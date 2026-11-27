---
name: research/spine_potential/g1_tower_kill_l527/routes/tracking_dictionary_excess_census
desc: |
  The tracking dictionary (candidate lemma, three lines from L601's
  carry recursion): bit_N(nu(w)) = b_N XOR omega_N, b_N the
  carry-forecast bit from the strict past; finite support iff the
  word eventually tracks its own forecast, and the tracked
  continuation IS the least representative's orbit word. Census:
  the pd-record excess E(M) has exhaustive maximum +1 over all odd
  M < 2^24 (witnesses 27, 31), zero rent violations — H1 demands
  E = +infinity.
tags: []
sources: []
status: open
created: 2026-07-31T11:25:00Z
updated: 2026-10-24T17:30:20Z
---

# research/spine_potential/g1_tower_kill_l527/routes/tracking_dictionary_excess_census

[[research/spine_potential/g1_tower_kill_l527/routes/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/tracking_dictionary_excess_census/evidence/_index|evidence/]]: Exact-integer driver for the carry-seed alignment recurrence
section: main.py runs carry_seed_recurrence_laws.py — LEMMA Z
closed form, append recursion, carry identity, and sign law
checked exhaustively on short words; the nested hit identity on
forced-window pairs; boundary and nested transfer, positive-term
hit, and valuation laws on sampled pd sites; red-capable
window-cylinder and integer-wall checks — then requires six
named mutation controls to exit nonzero. Stdlib only.

***

**Status: open route (tier 0 throughout, author-recorded; the candidate
lemma has survived one fresh-context adversarial walk — every component
independently re-derived, no component refuted; exact-arithmetic checks:
all 16,382 words of length ≤ 13 at every position, 4,132 integer seeds to
300 bits with both N_0 off-by-ones refuted on every seed, 8,191 prefixes'
tracked continuations, six-way mutation controls all caught).**

Two paragraphs changed after the verification recorded under
`evidence/verify/`, which read the page as it stood on 2026-08-01. The
saturation-demand paragraph gained the pair-rigidity
route's author proof (tier 0) of the supply for the (6/5, 3/10, 3/20)
family at every d₀ ≥ 24, with its explicit inequalities, where the
earlier text named the demand as the one open input. The
design-fence sentence on the forecast automaton was changed from
established to asserted, and a source-scope paragraph was added saying
that Anashin's Theorem 4.2 alone does not establish the finite-state
restriction. Neither change was examined by that verification.

## The dictionary (candidate lemma)

Three lines from [[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]'s carry
recursion (tier read live at filing: proved 0): writing `b_N` for the
carry-forecast bit computed from the strict past alone,

> `bit_N(nu(w)) = b_N XOR omega_N`.

Consequences carried by the candidate: (i) finite binary support of `nu(w)`
⟺ the word EVENTUALLY TRACKS ITS OWN FORECAST, with the bit-exhaustion
index `N_0 = floor(log2 M) + 1`; (ii) the tracked continuation from ANY
prefix is unique and IS the parity/orbit word of the least nonnegative
representative `R_N` — collapsing the corrected in-window pivot count (0/1
per window; `2^h` only when `h` above-window slots vary), chain-lift
pruning, and the exit-law gap into ONE pointwise object. IDENTIFICATION
(load-bearing at mint): the bit streams of this dictionary and of
[[research/spine_potential/g1_tower_kill_l527/leads/tape_bit_dictionary/_index|tape_bit_dictionary]]
are provably the SAME stream — `eta_N ≡ bit_N(nu(w))`, and the two
past-functions are equal, `b_N = parity(T^N(R_N)) = bit_N(−S_N)` (the
forecast bit is a bit of the negated deposit sum; `nu(w) = −S_∞` in Z_2) —
one bit equality derived by two routes (carry-side vs orbit-side); the two
entries are one instrument, never to be counted twice. Further exact
structure: tracking freezes the least representative (`R_N = R_ℓ` along
any tracked stretch; `R` changes exactly at non-tracked letters, by
`+2^N`), the exactly-tracked continuation is unique while the
EVENTUALLY-tracking continuations of a length-`ℓ` prefix form exactly the
fiber `{orbit word of R_ℓ + t·2^ℓ : t ∈ Z_{≥0}}` — choosing a continuation
that eventually tracks is choosing the representative, every unit of `t`
paid in seed bits above the read prefix (gaining pd depth beyond the
representative's budget IS spending seed bits above the read prefix).

## The census (exhaustive, exact; machine-checked twice independently)

`E(M) := d_pd_max(M) − bitlen(M)`, the pd-record excess. Exhausting ALL odd
`3 <= M < 2^24` (8,388,607 seeds, 551,396,578 pd events, exact integer
arithmetic, an independent small-range implementation agreeing on every
seed below `2^15`):

- maximum excess `E = 1`; **no `E >= 2` seed exists in the range**;
- the only `E = 1` seeds are **27 and 31** (`M = 27`: bitlen 5, pd depth 6;
  `M = 31`: bitlen 5, pd depth 6; an earlier record naming 41 was a prose
  error — 41 has bitlen 6, pd depth 6, hence `E = 0`);
- the rent speed limit `k >= (d − log2 M)/(log2 3 − 1) − 2` holds at every
  pd event, zero violations; smallest margin 0.7548875... at
  `(M, k, d) = (3, 0, 2)`.

H1 demands `E = +infinity` along its schedule; realized data cap at `+1`
over the whole range. The census is the finite-scale shadow of the
realization-side principle: what separates realized orbits from H1's
demand is exactly what a tracking-form integrality statement must consume.

Two exact readings sharpen what the census is. (i) LAST-MAX-IS-PD: on any
orbit whose depth maximum is attained a last time (every convergent
orbit), the last global-max-depth time is pd — so
`d_pd_max(M) = max_k v2(x_k + 1)` and the census is the plain
orbit-depth-manufacture census: no odd seed below `2^24` ever visits `x`
with `2^{bitlen(M)+2} | x + 1` (machine-asserted on every seed at `2^18`
and `2^22` independently). (ii) NOT A UNIFORM CAP: the correct pricing of
a depth-`D` event on the convergent bulk is two-completion — residue
`2^{−D}` times martingale altitude `2^{−D}` (the harmonic exponent
`alpha = 1` is exact: `(3/2)^alpha + 2^{−alpha} = 2`) — giving `4^{−D}`
per event; the realized E-distribution corroborates this against the
one-completion `2^{−D}` heuristic by two orders, and it predicts `E >= 2`
seeds above `2^24` at a constant thin rate per bitlen band. Consumers must
not read `E <= 1` as a structural constant; and the altitude factor is not
consumable pointwise against a divergent enemy (a divergent orbit
pre-finances altitude — that is DIV*): the bridge from the census to H1's
demand must run through the bit-level alignment cost, never through size.

## Posed sub-problems

1. One-page fresh-context adversarial walk of the three-line derivation —
   EXECUTED once (status block above; walk survived whole, one repair: the
   identification note on this page; riders: `N_0` is the least
   TAIL-ONSET index, tracking non-monotone below it, witness `M = 2^k`;
   `M = 0` corner excluded from the formula).
   Evidence owed at mint: port the walk's checks to `evidence/main.py`
   grade with mutation controls.
2. The Strassmann companion: the exit-law single-block increment (the
   affine scalar channel is machine-confirmed — 8,176 parity/target cases
   for `D = 4..12`, scalar bound sharp, zero failures). The multi-slot
   reduction has a CANDIDATE answer: the system scalarizes exactly —
   per cell one fibered scalar Strassmann instance controls all
   collaborative zeroing (pivot forced into ONE class mod
   `2^{(L+D−a_1)−3}`, solubility decided by two cell constants,
   collaboration provably transparent: it relocates the root, never
   creates/destroys/splits the class or amortizes the bill; five-line
   proof from `v2(9^t − 9^s) = 3 + v2(t − s)` and the `1 + 8Z_2` subgroup
   image; machine face exhaustive over 534 target-cells including
   valuation ties and exact unit cancellation, zero violations). Scope
   fence, verbatim at any consumption: a per-window capacity bound cannot
   alone conclude the exit law — the adversary needs ONE hit per window,
   and counting does not exclude scheduled existence; the remaining body
   is the discrete hit recurrence (forced classes of index `2^{D−O(1)}`
   against grammar-legal supply linear in position, along H1's schedule),
   whose finite shadow is this route's own census.
3. Novelty check — DISCHARGED with attributions. The series is
   Bernstein 1994 eq. (2) / Bernstein–Lagarias 1996 (1.6); the abstract
   XOR/strict-past normal form holds for every solenoidal bijection
   (BL96 App. A; the invertible-T-function frame, Klimov–Shamir 2002;
   Anashin); the flip differential is printed inside Bernstein 1994
   Cor. 2's proof (Müller 1991). NEW as packaging only: the explicit digit
   LAW `bit_N(nu(w)) = b_N XOR omega_N` with `b_N = bit_N(−C_N 3^{−O_N})`
   named and used as an instrument, the tracking collapse statements, and
   the census statistic `E(M)` (data-grade; no matching published record
   genre). Cite-and-distinguish at mint: Maria Monks 2009 (a DIFFERENT
   published XOR conjugacy — the discrete derivative on word bits);
   Rozier 2019 Thm 1 (the printed `(x+1)`-clock conjugation — the
   depth/LOCK ledger's citation); López–Stoll 2009 (empirical digit
   reading of Phi-images, no law). Design fences recorded by the check:
   the forecast automaton is asserted to be infinite-state (exact prefix split
   `Φ(p + 2^N y) = Φ(p) + 2^N 3^{−O(p)} Φ(y)` + the van der Put
   [[../library/anashin_2011_van_der_put_automata/theorem_4_2|finiteness criterion
   (Anashin, Theorem 4.2)]]) — this finite-state exclusion requires the source-to-forecast application stated below;
   and orbit-bit prediction is NC¹-hard at horizon O(log x)
   (Stérin–Woods 2020) — "cheap local forecast" variants are dead.

   Source scope for this finite-state restriction: Theorem 4.2 is read in
   arXiv:1112.5089v1, manuscript/PDF page 7 (PDF index 6), with its statement
   and required definitions **claims checked**, not its proof verified.
   For a specified 1-Lipschitz map from Z_2 to Z_2, it characterizes the
   existence of a finite reachable initial transducer by two simultaneous
   requirements: the normalized van der Put coefficients form a finite subset
   of Q intersect Z_2, and their 2-kernel is finite. Its coefficient `b_m`
   is not the forecast bit `b_N` above; the source's prime base is 2 here,
   whereas `p` in the prefix split denotes a prefix. Applying the criterion
   requires identifying the forecast map and its digit encoding, establishing
   its 1-Lipschitz applicability, identifying the normalized coefficients and
   showing failure of one of the two requirements. Any transfer from the map
   `Φ` in the split to the forecast instrument also needs an argument.
   The source statement alone does not establish the finite-state restriction.

## Lens accounting

Completion pair literal: the two readings of one deposit sum `S_N` — Z2
bits must freeze (tracking) against the least representative must grow
(rent). Sign-site: the forecast stream IS the deposit sum (`b_N` trivial at
`c = 0`). Ghost: the [[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]]
ghost has no forecast (no cylinder identity feeds it). Creature: outside
the H1 antecedent. Twin: rides `x − 1`, divergence-side only.

## The carry-seed alignment recurrence (exact and total; 3.17)

**Tier 0 (author-recorded), composed at tier 0 on this front's own
chain; every rung inline — no clause is promoted by its author.** This
section makes sub-problem 2's "discrete hit recurrence" exact, and
records the wall its counting reading dies on. Coordinates are cited
from [[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]'s ledger row
(cylinder ledger `2^N x_N = 3^{O_N} n + C_N`, seed
`ν(w) = lim(−C_N 3^{−O_N})`); [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]]
(tier 1, read live) carries the H1 schedule in TENDING form; L379's
THEOREM U (tier 1, fenced to the hop identity) is quoted from L601's
card. For a finite word `u`: `o(u) = Σu_j`, odd carry
`K(u) = Σ_{j<|u|} u_j 2^j 3^{o(u_{>j})}` (so
`C_{t+h} = 3^{o(u)}C_t + 2^t K(u)`, `K(1^L) = 3^L − 2^L`).

**LEMMA Z (Candidate proof).** With the **zero carry**
`K₀(u) := Σ_{j<|u|} (1−u_j) 2^j 3^{o(u_{>j})}`:
`3^{o(u)} = K(u) + 2^{|u|} − K₀(u)`; equivalently the segment defect
`δ(u) := 3^{o(u)} − K(u) − 2^{|u|}` satisfies `δ(u) = −K₀(u)`, with
append recursion `δ(u0) = δ(u) − 2^{|u|}`, `δ(u1) = 3δ(u)`, `δ(∅) = 0`.
Hence `δ(u) ≤ 0` always, with equality **iff** `u = 1^q`. *Proof.* Put
`f(u) = 3^{o(u)} − K(u)`; `K(ua) = 3^a K(u) + a2^{|u|}` gives
`f(ua) = 3^a f(u) − a2^{|u|}`, so `δ(u0) = δ(u) − 2^{|u|}` and
`δ(u1) = 3δ(u)`; unrolling deposits `−2^j` at each zero position,
tripled once per subsequent one — exactly `−K₀(u)`. ∎

**The window law (Candidate proof).** For a forced all-odd window
`w_t…w_{t+L−1} = 1^L`, with target center
`A(t) = −(C_t + 2^t)3^{−O_t} ∈ Z₂`:
`ρ_{t+L} = A(t) + 2^{t+L}3^{−O_{t+L}}`, hence
`3^{O_t}ν(w) + C_t + 2^t ≡ 0 (mod 2^{t+L})`. The `+2^t` is
load-bearing: it cancels the `−2^L` inside `K(1^L)` — the `+1`'s
sign-site in this instrument. **Fence, load-bearing, do not delete:**
`A(t) ≡ ρ_{t+L} (mod 2^{t+L})`, so the window's "forced class" IS the
ordinary parity cylinder of the prefix through `t+L`; `ν ↔ w` is a
bijection, so this congruence holds for every word and **excludes
nothing** — any use of it as a cost must supply an independent
restriction on the class.

**The transfer law, total on the pd stream (Candidate proof).** A
forced window may have length zero (`1^0` is the empty word); this is
the exact-depth convention at a depth-zero pd time. For forced windows
`(t,L)`, `(t',L')` of one word, `L,L' ≥ 0` and `t < t'`:
(i) *boundary* (`t' = t+L+h`, `h ≥ 1`, gap word `v`):
`A(t') = A(t) − 2^{t+L}3^{−O_{t'}}K₀(v)`;
(ii) *nested* (`t < t' ≤ t+L`): `A(t') = A(t)` exactly. *Proof.* For
`u = w[t:t']`, `A(t') − A(t) = 2^t 3^{−O_{t'}} δ(u)`; in (i)
`δ(1^L v) = 2^L δ(v) = −2^L K₀(v)`; in (ii) `δ(1^{t'−t}) = 0` by
LEMMA Z's sign law. The same proof includes `L=0` or `L'=0`: a
depth-zero start is necessarily a boundary start, while `L'=0` can be
the co-terminal endpoint of a nested run. ∎ **Totalization corollary:**
`IsPd` (L527's statement module) is a predicate on every time and H1
quantifies over pd TIMES; along the full pd stream the center is
constant inside each odd run and moves only across run boundaries. A
law stated only on positive-depth anchors would not cover the horn's
quantifier.

**The hit recurrence, positive-term (Candidate proof).** With
`H = (y_t+1)/2^L`, `H' = (y_{t'}+1)/2^{L'}`:
(i) boundary: `2^{h+L'}H' = 3^{L+b}H + K₀(v)` — every term positive;
(ii) nested, putting `s=t'−t`:
`2^{s+L'}H' = 3^s2^L H`, equivalently over the dyadic rationals
`H' = 3^s2^{L−s−L'}H`. Here the `+1` sign-site is explicit:
`T^s(y_t)+1=3^s(y_t+1)/2^s`. Thus the former displayed subcase
`H'=3^sH` holds **iff** `L'=L−s`, equivalently the two chosen windows
are co-terminal; in particular it holds when both lengths are exact
depths. It is false for merely forced windows in general: seed `7` has
orbit prefix `7,11,17,26`; the nested forced windows `(t,L)=(0,2)` and
`(t',L')=(1,2)` give `H=2`, `H'=3`, whereas `3^{t'−t}H=6` (the corrected
cross-products are both `24`). The one-hop boundary case `v = 0^g` is
L379's THEOREM U verbatim (`K₀(0^g) = 2^g − 1`) — an identification,
not a new law. **Valuation form** (both windows at exact depth, including
depth zero, so `H, H'` odd):
`L' = v2(3^{L+b}H + K₀(v)) − h`; hence along the pd-anchor stream H1's
TENDING horn is exactly `v2(3^{L_i+b_i}H_i + K₀(v_i)) − h_i → ∞` — the
horn in a currency that does not freeze at tape exhaustion. This is an
**equivalent formulation, not a reduction**.

**Integer specialization and the wall (Candidate proof).** For
`ν(w) = m ≥ 1` and `N ≥ bit_length(m)` the least representative is `m`
itself: every refinement lift is 0 and the forced classes are the
nested cylinders of one integer (measured: 102,857 post-exhaustion
pd-anchor windows over seeds 1..8,191, 94,666 zero-refinement
transfers, no exceptions; the adaptive quotient keeps moving — seed
6375 has consecutive pd anchors `(t,L,H) = (27,11,1)`, `(42,6,519)`
with `(h,b,K,K₀) = (4,1,2,15)`, exact balance
`2^{10}·519 = 3^{12} + 15`). **The recurrence is an identity system
satisfied by every parity word; on an integer seed its class stream
freezes; it therefore excludes nothing on its own.** The reading "one
class of index `2^{L−O(1)}` per window, so cofinal hits are too costly"
is DEAD — this walls the raw counting bridge, not a future theorem
controlling the adaptive quotients. The sharpened demand and the
family-level pre-kill live on
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]'s
bar block.

**Evidence.** [evidence/main.py](evidence/main.py) — LEMMA Z
exhaustively on all 32,767 words of length ≤ 14; the corrected hit law
on all 652,732 positive forced nested-window pairs in the stated
seeds-1..4095 corpus; and boundary + nested transfer, positive-term hit,
and valuation laws at every pd site (depth zero included) in the
explicitly sampled terminating-orbit prefixes (72,630 boundary + 59,985
nested pairs; 35,510 depth-zero pd sites). The terminating `1↔2` tail is
classified exactly rather than by a truncated suffix. The
least-representative surfaces are exercised at 214,961 window
cylinders and 189,367 post-bit-length integer prefixes. Exact census
assertions and six named mutation controls must fire, including a
doubled-boundary-count mutation, a zero-least-representative mutation,
and omission of the corrected nested length factor. Verification state:
the pre-repair bytes carried attack chain 3.17 (two detached
fresh-context passes plus an attached audit whose record is not
retained in the repository — a rung confirmation, never a tier); that
chain did not catch the nested-subcase defect recorded above, so it
does **not** transfer. The isolated fresh-context pass retained under
`evidence/verify/`, which read the package as it stood on 2026-08-01,
filed refuted-as-stated on four evidence and scope surfaces (the nested
subcase among them) and re-derived the surviving identities; it moved no
tier. The repaired clause and the repaired evidence
surface are author-recorded (tier 0) pending a fresh non-author pass.

## The toll-transfer seed-lift law and its reach

**Tier 0 (author-recorded), composed at tier 0 on this front's own
chain; every rung labeled inline — no clause is promoted by its
author.** This section records the seed-lift upgrade of the hit
recurrence, the two-word family kill it powers, the parametric wedge at
its honest rung, and the deficit criterion that measures the
instrument's reach past both.

**The law ([[theory/g1_tower/L604_toll_transfer_seed_lift/_index|L604]], the
card of record; Candidate proof).** Let `M ≥ 1` realize a parity prefix
which at time `t` has an odd run of EXACT length `L`, then a boundary
word `v` of length `h ≥ 1` with `b` ones (so `v` starts with `0`), then
an odd run of depth `≥ L'`. With `A = h + L'`, `D = L + b`, the boundary
zero carry `K₀(v)` (LEMMA Z's coordinates above), and
`r = [−3^{−D}K₀(v)]_{2^A}` (least nonnegative residue; odd, so
`r ≥ 1`): writing `T^t(M) + 1 = 2^L H` (`H` odd), there is an integer
`k ≥ 0` with

    H = r + k·2^A ,    3^{O_t}M = 2^{t+L}(r + k·2^A) − C_t − 2^t   exactly,

hence every positive prefix realizer obeys
`M ≥ (2^{t+L}r − C_t − 2^t)/3^{O_t}`. In one line: this is the bridge's
THEOREM N1(1)
([[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/_index|digit_forcing_alignment_bridge]])
with the rent floor `H ≥ 1` upgraded to `H ≥ r` — the gain is `log₂r`
bits, `≥ g` on toll-active windows. The sign-site is
`K₀(0^g) = 2^g − 1`: the hop identity's `+1` enters this instrument
exactly there — the same `+1` the window law above spends as the
`+2^t`. Only `2^A | 3^D H + K₀(v)` is used, so depth `≥ L'` suffices —
the second run need not be exact; and N2's toll congruence and the
positive-term hit recurrence above are the SAME identity, not two. The
law passes
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]'s
PRE-KILL box by escape (i) — the archimedean-vs-2-adic rent floor
against the growth law, the same escape N1(1) uses — and consumes
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] at tier 1
only. The lift dichotomy (`H < 2^g` iff `r < 2^g` and `k = 0`; `k ≥ 1`
forces `H > 2^A`), the adjacent-gap lemma (double inactivity of
adjacent gap windows forces `3^d ≡ −1 (mod 2^{d'})`, impossible mod 8
for `d' ≥ 3` — so at least `⌊m/2⌋` of every `m` consecutive candidate
gaps are toll-active, a statement across alternative gap completions,
NOT along the windows of one orbit), and the primary evidence legs live
on L604's card.

**The family kill
([[theory/g1_tower/L605_toll_selected_subcritical_family/_index|L605]];
Candidate proof, family scope).** For `c ∈ {0, 2}` and every
`d₀ ≥ 24`: `d_{i+1} = ⌈4d_i/3⌉`, `G_i = ⌈d_i/4⌉ + c`, and `g_i = G_i`
if `r_{G_i} ≥ 2^{G_i}`, else `G_i + 1` (the adjacent-gap lemma makes
the fallback active). The word `w_c = 1^{d₀}0^{g₀}1^{d₁}…` has every
anchor pd with `Q_i = 3d_{i+1} − 2g_i → ∞` (L577(E)'s eventually-always
TENDING form — the repaired horn, never the weak unbounded form), DIV*,
sub-critical margin `⌊O_i log₂3⌋ − t_i − d_i → +∞`, toll-active density
exactly one, and `R_N → ∞` — **no nonnegative integer realizes `w_c`**.
Scope honesty, verbatim: a TWO-WORD kill, not a region — it does not
force toll activity on an arbitrary sub-critical H1 schedule and does
not clear the rank-1 door's universal bar. What earns the record: it is
the first instrument to beat the CLOSED archimedean channel inside the
sub-critical region — the family is provably not super-critical
(`limsup(−δ̂) ≤ 29` for ATS0, `≤ 55` for ATS2), so the bridge's THEOREM
R2 cannot kill it, and on the named instance (ATS0 at `i = 29`) the
archimedean floor N1(1) is `−469` bits — dead, exactly as N1(3)
predicts — while the toll floor is worth `≥ 25,742` bits (ATS2: `−411`
against `≥ 25,802` at the same index). The sub-critical margin is
genuinely tiny (`3log₂3 − 19/4 ≈ 0.00489` per unit `d_i`), the exact
inequality first bites at `i = 20` (ATS0) / `23` (ATS2), and `δ̂` is
not monotone early; the selector's `g+1` fallback is never taken in 30
checked blocks, so the adjacent-gap lemma's role in the family is
proof-only.

**The parametric wedge (Proof sketch with named gaps — DOWNGRADED from
Candidate proof; consume at no higher rung).** For rational `(R, β)`
with `α/(1+β) < R < α − β` (`α = log₂3`; the wedge is nonempty exactly
for `0 < β < α − 1`, and `R > 1` follows), the same construction is
designed to kill every schedule `d_{i+1} = ⌈Rd_i⌉`, `g_i` adjacent to
`⌈βd_i⌉`. The wedge algebra is correct and all five asymptotics
re-derive and hold: score increment `→ 3R − 5 − 2β < 0`;
`log₂(A_{i+1}/A_i)/d_i → 1 + β − α < 0`; `O_i/d_i → 1/(R−1)` and
`Σg_j/d_i → β/(R−1)`; margin `→ (α − R − β)/(R−1) > 0`;
`log₂(F_{i+1}/F_i)/d_i → R(1+β) − α > 0`; the point `(4/3, 1/4)` is
certified by `3^{12} > 2^{19}` and `2^5 > 3^3`. The rung is a
DOWNGRADE because two quantifiers are not discharged: (a) "for all
sufficiently large `d₀`" is never made effective — the ATS instance
needs `d₀ ≥ 24` precisely because two displays of the derivation need
`2g_i + 2 ≤ d_i`, no analog is stated for general `(R, β)`, and near
the wedge boundary the required `d₀` blows up unbounded; (b) DIV* is
asserted through an explicit constant (`2^{d_i+g_i}/3^{d_i} < 1/2`)
that holds for general `(R, β)` only eventually — the early blocks
where the gauge may rise are unhandled, which is exactly what the `d₀`
quantifier was meant to absorb. Neither gap looks fatal; both are
bookkeeping the ATS instance already demonstrates; closing them
upgrades this row, and nothing downstream of the ATS0/ATS2 instance
moves.

**The toll-corrected deficit criterion (Candidate proof).** For an
infinite word `w = 1^{d₀}0^{g₀}1^{d₁}…` put `Λ_i = 3^{O_i} + C_{t_i}`,
`δ_i = ⌊log₂Λ_i⌋ − t_i − d_i`, `δ̂_i = ⌊O_i log₂3⌋ − t_i − d_i`,
`r_i = [3^{−d_i}(1 − 2^{g_i})]_{2^{g_i+d_{i+1}}}`, `ρ_i = ⌊log₂r_i⌋`.

> If `δ̂_i ≥ 0` infinitely often and `ρ_i − δ_i → ∞` along those `i`,
> then `ν(w) ∉ Z_{≥0}`: no nonnegative integer realizes `w`, and
> `β(N) → ∞`.

*Proof (four lines, from the law).* The law gives
`3^{O_i}M + C_{t_i} + 2^{t_i} = 2^{t_i+d_i}H_i ≥ 2^{t_i+d_i}r_i` for
every positive realizer. `M ≥ 0` gives
`3^{O_i}M + C_{t_i} + 2^{t_i} ≤ (M+1)(3^{O_i} + C_{t_i} + 2^{t_i})`,
and `δ̂_i ≥ 0` gives `2^{t_i} ≤ 3^{O_i}`, so that bracket is `≤ 2Λ_i`.
Hence `log₂(M+1) ≥ ρ_i − δ_i − 2`. Unboundedness kills every fixed
`M`; applied to `M = R_{N_i}` (`R_{N+1} = R_N + ε_N2^N`) it gives
`R_N → ∞`. ∎ Placement: the SUB-CRITICAL-SIDE COMPANION of the
bridge's THEOREM R2 — R2 kills `limsup(−δ_i) = +∞` (the super-critical
wedge); this kills `limsup(ρ_i − δ_i) = +∞` where R2 is silent and
N1(3) makes the archimedean floor vacuous. It CONTAINS L605's
conclusion: the wedge condition `R(1+β) > α` is exactly "the
guaranteed `ρ_i ≥ g_i` beats `δ_i`". Pre-kill: escape (i), unchanged
from the law.

**Measured reach (Computational evidence; the probe below).** `ρ_i` is
essentially saturated at its modulus — `ρ_i/(g_i + d_{i+1})` on the
measured tails is `≥ 0.9995` on ATS0/ATS2 and in `[0.9955, 0.9990]` on
`w_R` — so the realized toll is `g_i + d_{i+1} − O(1)` bits, not
`g_i`. Consequences:

- **The criterion FIRES on `w_R`** — the corpus rent schedule
  ([[research/spine_potential/g1_tower_kill_l527/leads/w_r_rent_witness/_index|w_r_rent_witness]]'s
  literal rule): score `20 → 858` over `i = 0..24`, sub-critical
  (`δ̂_i ≥ 0`) from `i = 9` with the sub-critical scores climbing
  `69 → 858` strictly; `score/d_i` measured `1.117` against the
  predicted `(β + R) − (α − R − β)/(R − 1) = 1.075`. `w_R` is OUTSIDE
  the wedge (`R(1+β) = 1.56 < α`) and NOT super-critical, so neither
  L605 nor THEOREM R2 reaches it. **Rung: Computational evidence** — a
  proof needs `ρ_i` saturated at infinitely many `i`, which is
  measured (25 indices), not proved.
- **A real boundary exists:** the frontier schedule `(9/8, 1/10)` does
  NOT fire — scores `−220 → −602`, falling. The criterion is not a
  universal instrument in disguise.
- **Probe-verdict disclosure (load-bearing for any reader of the
  probe's output).** The probe's FIRES verdict requires at least four
  sub-critical data points. On its own 23-pair ATS0 build there are
  exactly three (scores `12,458 → 16,603 → 22,122`, rising and
  positive), so its section headed "calibration: the criterion must
  fire here" prints "does NOT fire (sub-critical scores
  bounded/negative here)" — the parenthetical is FALSE for that data —
  and the ATS2 build (zero sub-critical pairs in range) prints "no
  data". The analytic guarantee on ATS0/ATS2 is L605's
  (`g_i − δ_i → ∞`), independently verified; the `w_R` firing and the
  frontier verdicts are unaffected. The probe's verdict strings are
  data, never calibration passes.

The general open input is the **saturation demand**: prove
`ρ_i ≥ g_i+c·d_{i+1}` for a fixed `c>0` at infinitely many blocks of the
schedule being consumed (the adjacent-gap lemma is the `c=0` case).
For the saturation-first `(R,β,c)=(6/5,3/10,3/20)` family and every `d₀≥24`,
[[research/spine_potential/g1_tower_kill_l527/routes/pair_rigidity_saturation/_index|the pair-rigidity route records an author proof of this supply and its composed kill]]:
no two consecutive blocks are unsaturated from block 0, and saturated indices
`i≥11` have `δ̂_i≥0` and `ρ_i−δ_i≥(71/1450)d_i−2→∞`, including the carry.
This selector result is tier 0 and covers neither fixed-gap `w_R` nor `w*`.
[[theory/g1_tower/L1450_unequal_toll_pair_exclusion/_index|L1450 supplies an author-recorded saturation bound for fixed-gap `w_R`]]:
from depth 500, every adjacent pair has a residue at least its half-depth
threshold, and the carry-corrected seed bounds diverge on saturated indices.
Thus the finite `w_R` firing has an analytic supplier. The word `w*`, the
general demand and its instrument-class fences remain on
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|the door's saturation-demand record]].

**Provenance of the measured schedules (discharged — no hedge owed).**
The `w*` and `w_R` builders used in every measurement here are
bit-identical to the corpus rules: `w*` to the bridge evidence's
THEOREM-T rebuild (`dictionary_deficit_driver.py`'s window rule),
reproducing the published nine-anchor `δ` series
`−17, 1, 57, 192, 491, 1125, 2435, 5105, 10505` exactly at 7 and 9
blocks; `w_R` to the w_r_rent_witness lead's literal rule (`d₁ = 8`,
`d_{i+1} = ⌈6d_i/5⌉`, `g_i = ⌈3d_i/10⌉`) through 25 blocks.

**Evidence.**
[evidence/toll_deficit_criterion_probe.py](evidence/toll_deficit_criterion_probe.py)
— exact-integer measurement of `ρ_i − δ_i` on eight named schedules
(ATS0/ATS2, `w_R`, `w*`, four wedge-frontier probes); gates: `w_R`
fires with best sub-critical score 858, the `(9/8, 1/10)` frontier
does not, the tail saturation floors hold, and the disclosed
verdict-string behavior is pinned so it cannot silently change out
from under the disclosure above. Run
`python3 toll_deficit_criterion_probe.py`; expect
`RESULT GREEN toll_deficit_criterion_probe` (JSON under
`evidence/output/`). The law's own legs — the hit/residue/seed-lift
identities with mutation controls (the sign-site deletion included)
and the 40,077-pair real-orbit falsification sweep — ride L604's card;
the family theorem's legs ride L605's.
