---
name: theory/g0_cycles/L367_rc0_statement/_proof
desc: |
  Theorem E (chart equivalence, proved four ways round), the RC-0
  clause statement in groups U/C/R with consumption records, the
  balanced/Christoffel exclusion chain (transport laws, coprimality
  consumption, D = +-1 closed elementarily, twin receipts), the
  slope envelope, the dead-test criterion with the R* certificate,
  and Theorem RC with the three-gate discharge mapping.
tags: []
sources: []
created: 2026-07-23T21:30:00Z
updated: 2026-10-18T10:04:43Z
---

# theory/g0_cycles/L367_rc0_statement/_proof

***

## 0. Conventions and cycle data

Map: the shortcut (Terras) map T(n) = n/2 (n even), (3n + 1)/2 (n
odd) on the positive integers; [[theory/g0_cycles/L1_cycle_bijection/_index|L1]]
fixes the map conventions and the cycle notion. A **residual cycle**
is any T-cycle other than the trivial cycle {1, 2}. Data of a
T-cycle C of period N:

- **N** = period in T-steps (= total halvings), **K** = number of
  odd elements, K >= 1.
- **w** in {0,1}^N = the parity word read along the orbit
  (w_i = x_i mod 2), a primitive cyclic word, based at the minimum
  unless stated otherwise.
- **a** = (a_1, ..., a_K), the halving word: a_i >= 1,
  sum a_i = N; w is the cyclic concatenation of the blocks
  1 0^(a_i - 1).
- **m** = number of maximal 1-blocks of w = the Steiner/Hercher
  m-cycle count (local minima count).
- **Delta** = 2^N - 3^K (the cycle denominator) and
  **rho(w)** = sum over i with w_i = 1 of
  3^(#{j > i : w_j = 1}) 2^i (the Bohm–Sontacchi numerator in
  T-normalization).
- **x_min** = minimum element; **Lambda** = N ln 2 - K ln 3.

The twin map is T'(n) = n/2 (n even), (3n - 1)/2 (n odd); its known
cycles are {1}, {5, 7, 10} and the 17-cycle of period 11 with 7 odd
steps. Sign receipts against T' are carried at every stage: an
argument that would also prove the (false) twin analog is
rejected.

## 1. Theorem E: the two charts are one class

**Theorem E (chart equivalence).** Fix N >= 1 and a word w in
{0,1}^N with K = |w|_1 >= 1; let Delta = 2^N - 3^K.

1. *(word to cycle)* If Delta >= 1 and Delta | rho(w), then
   x(w) = rho(w)/Delta is an integer >= 1 whose T-orbit realizes
   the parity word w exactly, with T^N(x(w)) = x(w).
2. *(cycle to word)* If C is a T-cycle of period N with base point
   x_0 and parity word w read from x_0, then K >= 1, Delta >= 1,
   Delta | rho(w), and x_0 = rho(w)/Delta.
3. *(bijection)* These maps are mutually inverse bijections between
   rotation classes of primitive words w with Delta >= 1,
   Delta | rho(w), and T-cycles of exact period N; rotation is
   base-point shift, so x_min = (min over i of rho(sigma^i w)) /
   Delta with sigma the cyclic shift.
4. *(non-primitive collapse)* x(u^d) = x(u): repeated words add no
   cycles, via the exact power identity
   rho(u^d) Delta(u) = rho(u) Delta(u^d).

**Proof.** Write S_0(x) = x/2, S_1(x) = (3x + 1)/2 and
F_w = S_(w_(N-1)) o ... o S_(w_0). By induction on |w|,
F_w(x) = (3^K x + rho(w)) / 2^N: appending letter 0 divides by 2
and adds no numerator term; appending letter 1 sends
(3^K x + rho)/2^N to (3^(K+1) x + 3 rho + 2^N)/2^(N+1) — every
existing term of rho gains one later odd step (factor 3) and the
new odd step at position N contributes 3^0 2^N — matching the
definition of rho(wb). The unique fixed point of F_w in the
rationals is x(w) = rho(w)/Delta (Delta nonzero).

(1) *Parity is automatic:* Delta is odd, and rho(w) is congruent to
w_0 mod 2, because the term 3^(#{j>i}) 2^i is odd exactly at i = 0;
hence an integral x(w) satisfies x(w) = w_0 mod 2. *Shift
conjugation:* S_(w_0) o F_w = F_(sigma w) o S_(w_0) — both sides
compose the letters w_0, w_1, ..., w_(N-1), w_0 in that order — so
S_(w_0)(x(w)) is the unique fixed point of F_(sigma w), that is,
x(sigma w) = rho(sigma w)/Delta. Since the parity matches,
S_(w_0)(x(w)) = T(x(w)). Induction around the cycle gives
T^i(x(w)) = x(sigma^i w), each an integer congruent to w_i mod 2,
and T^N(x(w)) = x(w). Positivity: K >= 1 gives
rho(sigma^i w) >= 3^(K-1) >= 1.

(2) Along a cycle each T-step at x_i is S_(w_i) by definition of w,
so F_w(x_0) = x_0, giving Delta x_0 = rho(w). An all-even cycle
would descend strictly forever, so K >= 1 and rho(w) > 0, forcing
Delta = rho(w)/x_0 > 0; Delta | rho(w) since x_0 is an integer.

(3) Exact period N forces w primitive (a word period n < N would
collapse the orbit period); distinct rotation classes give distinct
cycles; (1) and (2) invert each other.

(4) F_(u^d) = (F_u)^d, and the unique fixed point of an iterate of
an affine expanding map is the fixed point of the map; the power
identity follows by comparing the two expressions for the fixed
point. QED.

**Dictionary.** Under Theorem E: x = 3 (mod 4) at the base point =
word starts 1,1; m = maximal 1-block count = m-cycle count; the
halving word a over {1, 2} being 1-balanced = the Christoffel
necklace structure; the window x_min in [F, X* + 1] = the integer
interval Delta F <= rho_min <= Delta (X* + 1). The equivalence is
what makes the Archimedean and 2/3-adic ledgers below constraints
on the same integer pair.

## 2. RC-0: the clause statement

**RC-0 (residual cycle class, composition of record).** Let C be a
residual T-cycle with data (N, K, m, w, a, Delta, rho, x_min), w
based at the minimum. Then Delta >= 1 and Delta | rho(sigma^i w)
for every i (Theorem E), and every clause below holds. Group U is
unconditional; group C names its premise stack in-statement; group
R is root-state arithmetic at the minimum. Each clause carries its
source claim at recorded standing with riders named.

### Group U — unconditional

- **(U1) Pair arithmetic.** K >= 1; Delta >= 1 is odd and prime
  to 3; rho(w) is odd. [Elementary; proved in sec 1.]
- **(U2) Mod-4 pin.** x_min = 3 (mod 4); equivalently the
  minimum-based word starts 1,1. [One line: x = 1 (mod 4), x > 1
  gives T^2(x) = (3x + 1)/4 < x, contradicting minimality. Sign
  receipt: on T' the same argument forces minima = 1 (mod 4),
  realized by 1, 5, 17.]
- **(U3) Word-sum floor.** rho(sigma^i w) >= 3^K - 2^K for every
  rotation, with equality only at the circuit word 1^K 0^(N-K);
  hence x_min >= (3^K - 2^K)/Delta at every cell. [Proved
  in-corpus, cell-generic: the floor with its equality case is the
  two-word spectrum of [[theory/g0_cycles/L371_t_equals_f/_index|L371]]
  (ii), refined per block count by L371 (v); on the corner cell
  this is the F of L371. Disposition of L350's floor-plus-census
  content: the floor half is subsumed by that register; the residual
  two-charge census identity is not floor content and is the thin
  claim [[theory/g0_cycles/L350_two_charge_census/_index|L350]].]
- **(U4) Not a balanced necklace.** The halving word a is not a
  rotation of a primitive Christoffel word over {1, 2}
  (equivalently, not 1-balanced). [Theorem X below — the
  Christoffel end is dead, at every slope.]
- **(U5) K is not 2.** Base-pointed at an odd element,
  rho = 3 + 2^t with t <= N - 1, so for N >= 5,
  rho <= 3 + 2^(N-1) < 2^N - 9 = Delta, forcing x_min < 1; N <= 4
  is exhausted by machine. The r = 2 cells are also dead at the
  residue-class level where the order is even (the S2 family of
  [[theory/g0_cycles/L349_ccet_order_leverage/_index|L349]], consumed with
  its riders: the "no size argument" slogan is
  oversold — the archimedean input relocates into ord_d(2) >= E).
  Retained as the unconditional backstop and conductor-sieve seed
  although numerically subsumed by (C5).
- **(U6) Supercritical stretch cap.** Any supercritical p-periodic
  stretch of length lambda satisfying the A-condition obeys
  lambda <= o_n (log2 3 - 1) + o_u log2 3 + log2(x_min + 1) + 1.
  [L346 Proposition U; the A-condition rider must travel. Sign
  receipt: false on T' — witness 5, word (110) repeated.]
- **(U7) Conductor sieve law (instrument clause).** Every odd
  m' | Delta must divide rho at every rotation. For odd squarefree
  m' prime to 3 and K >= 3 the carry-class fiber counts obey the
  subset-lattice Gauss-sum bracket, and where its corollary
  criterion holds every residue class mod m' is populated — no
  per-conductor sieve kill exists there. [J-family of
  [[theory/g0_cycles/L349_ccet_order_leverage/_index|L349]], riders
  carried: squarefree and r >= 3 are load-bearing; this clause
  constrains future sieves, it kills nothing at K >= 3 by itself.
  Of the conductor ladder geometry, the cross-level divisor law
  gcd(D_i, D_j) | gcd(2^d - 1, 3^d - 1) is proved in-corpus
  ([[theory/g0_cycles/L375_c1_kernel/_index|L375]], appendix Lemma N6); the
  residue closed forms are proved in-corpus
  ([[theory/g0_cycles/L337_necklace_gcd_package/_index|L337]], N5 and
  N5-general — the ladder renormalization a conductor sieve
  transports with); see
  also [[theory/g0_cycles/L372_area1_shell/_index|L372]] for the shell theorem on
  the same objects.]
- **(U8) Realized-class congruences (scoped).** On realized chains,
  rho = c 2^E (mod 3^r) with the two signs' classes disjoint mod
  3^r (already mod 3) at fixed (r, E) [L186], and the mu-shift law
  holds at q = 3 for r <= 6 both directions [L224, L245]. Scope
  rider: these live on into-1 odd chains; application to cycle
  words is a face identification, not a kernel identity — a
  consumer must build the convention bridge first.

### Group C — conditional (premise stack in-statement)

- **(C1) External floor.** x_min > 2^71 - 1. [External premise: the
  published verification of convergence below 2^71
  ([[../library/barina_2025_improved_verification_limit/_index|Barina,
  J. Supercomput. 81 (2025), article 810, Section 6 and Table 10]],
  attained January 15, 2025), with the semantics pin — the machine
  certificate is falls-below-start, composing to converges-to-1
  below the floor.
  Every consumer says this class out loud.]
- **(C2) Hercher fence.** m >= 92. [L119: the ladder at floor 2^71
  stalls at m = 92 (m* = 91 an honest negative); conditional on
  (C1) plus L183, whose part C proves printed Theorem 21 and whose
  Theorem-21' repair re-runs the ladder exactly; 21' alone does not
  formally imply printed 21.
  Subsumption: (C2) kills every generalized-circuit class m <= 91,
  so the classical circuit exclusion is subsumed, not separately
  consumed.]
- **(C3) The m = 92 window.** If m = 92 the exponent pair is the
  single cell (K, N) = (205632218873398596256,
  325919355854421968365) — the continued-fraction convergent pair
  of log2(3) — and x_min lies in [F_cell, X* + 1], where F_cell is
  the (U3) floor at the cell (print 1.1235001691e22, certified on
  [[theory/g0_cycles/L371_t_equals_f/_index|L371]]) and
  X* = 17233559145553948757361 is the closing-price integer; the
  residual window is a factor 1.534 = 0.617 bits. [Cell confinement
  and upper end: L229/L230 with their inherited stack (the corpus
  pins and the Theorem-21' chain) named on-row; lower end: the
  (U3) floor, adding no conditionality beyond the confinement. The
  cell dies by any of: a verified floor >= 2^74 - 1, the recorded
  minimal missing inequality, or failure of the corner-reduction
  word-realization statement.]
- **(C4) Census shell.** If 92 <= m <= 105 the pair (K, N) lies in
  the recorded 20,665-cell census. [L237/L238 with the recorded
  census split; the "conditional on named graded inputs" rider
  travels verbatim.]
- **(C5) Length floors.** K >= 72,057,431,991, hence
  N >= 114,208,327,604 and charter length
  N + K >= 186,265,759,595. [L46 T7, conditional on (C1) — the
  in-corpus pinch-only bound. The stronger recorded charter-length
  floor 355,504,839,929 is a layered composite quoted at its
  recorded grade, not consumed as a clause.]
- **(C6) Weak-premise backstop (shelved, rides with its
  shelving).** If x_min >= 2^36 then K > 262143 or
  (N, K-count pair) = (301994, 190537) exactly — the exceptional
  pair is the 13th convergent of log2(3) and is strictly subsumed
  under the L46 T7 floor. [Consumed only as the backstop under
  partial failure of (C1).]

Redundancy structure, stated deliberately: under the full group-C
stack, (U5) and (C6) are numerically subsumed by (C5). They are
retained because RC-0's epistemic value is its stratified shell —
what survives if the external floor or the window stack is ever
weakened.

### Group R — root-state arithmetic at the minimum

- **(R1) Anti-merge ray dead.** At the minimum, the root state
  -(2^k + 1)/3 (k odd) dies at step one by minimality:
  3 y_0 + 1 = 2^k (3 x_min - 1) exactly, and (U2) gives
  y_1 <= (3 x_min - 1)/4 < x_min — no pinch, no floor, no
  transcendence. [theorem of
  [[theory/g0_cycles/L351_spine_hover_root_kills/_index|L351]];
  its root-box uniqueness rider is conditional on a root box no
  corpus page defines, as recorded there, and (R1) consumes only the
  unconditional kill. The twin mirror
  transports only for x_min > 1, failing exactly at the trivial
  twin cycle.]
- **(R2) Window-kill ledger (quoted at ledger grade, no row).** Six
  free full-window root kills are recorded, leaving one fundable
  residue job at m = 93; RC-0 quotes these at recorded grade and
  consumes none as clauses.
- **(R3) Twin-flow receipt (lens input).** The defect head mu_r of
  the pair orbit at the minimum obeys
  mu_(r+1) = (3 mu_r - 1)/2^(v_x(r)) — the twin map's affine form
  driven by the x-orbit's halving word. Scope: mu_r is a dyadic
  rational in a skew product, not the autonomous twin system.

**RC-0 in one sentence (parity-word form).** A residual T-cycle is
a primitive, non-1-balanced cyclic word with at least 92 maximal
odd blocks whose minimum rotation starts 1,1, whose supercritical
periodic stretches are log-capped by its own minimum, whose (K, N)
lies in the recorded census shell with the m = 92 cell pinched into
a 0.617-bit window above the word-sum floor, and whose minimum
survives every recorded root-state ray kill — all riders as tagged.

**RC-0 in one sentence (cycle-equation form).** A residual T-cycle
is an integer pair (rho, Delta), Delta = 2^N - 3^K >= 1, rho odd,
Delta | rho at every rotation, with x_min = rho_min/Delta >
2^71 - 1 [(C1)], rho_min >= 3^K - 2^K unconditionally,
rho_min = 3 Delta (mod 4 Delta), gcd-constrained against the
balanced-necklace coprimality law (forcing unbalanced word
structure), and — at m = 92 — rho_min confined to the integer
interval [Delta F_cell, Delta (X* + 1)] of the single convergent
cell.

Theorem E is the proof that these two sentences name the same
class. That the statement is *fund-once* means: every clause above
cites its source claim and riders in-statement, so no consumer ever
re-derives or re-prices the shell.

**Register of source standing (binding on any consumer).** The named
sources fall in two classes, and the fund-once guarantee differs
between them. *In-corpus:* Theorem E, (U1), (U2), and the machine
exhaustion of (U5)'s N <= 4 base are proved on this page; (U4) is
Theorem X below, consuming the
[[theory/g0_cycles/L375_c1_kernel/_index|L375]] coprimality law; (C2) rides
[[theory/g0_cycles/L119_hercher_ladder_stall/_index|L119]] and
[[theory/g0_cycles/L183_hercher_thm21_repair/_index|L183]]; (C3) rides
[[theory/g0_cycles/L229_w92_window/_index|L229]] and
[[theory/g0_cycles/L230_w92_closing_price/_index|L230]] with the floor
certified on [[theory/g0_cycles/L371_t_equals_f/_index|L371]]; (C5) rides
[[theory/g0_cycles/L46_records_are_rungs/_index|L46]]; the divisor law of
(U7) rides [[theory/g0_cycles/L375_c1_kernel/_index|L375]]. The stretch cap
(U6) rides [[theory/g2_divergence/z/L346_balanced_word_kill/_index|L346]]
Proposition U (tier 0) — the filed statement carries the A-condition
rider and the 3n-1 sign receipt verbatim, and this page consumes it
at the cycle-minimum instantiation (the orbit started at x_min, so
the filed log2(x_0 + 1) reads log2(x_min + 1) here). The
realized-class congruences (U8) ride
[[theory/wall/wallk/L186_realized_class_congruence/_index|L186]] (tier 0; parts I
and II are exactly the congruence and the mod-3^r disjointness, on
into-1 odd chains as the scope rider states) and
[[theory/wall/chains/L224_c2b_theorem_r6/_index|L224]] +
[[theory/wall/chains/L245_direction_b_closure_r5/_index|L245]] (both tier 0;
L224's assembly clause states the consumed law verbatim — C2'b at
q = 3 on every realized class with r <= 6, both directions,
uncapped). The census (C4) rides
[[theory/g2_divergence/cyc/L237_exact_firing_map/_index|L237]] (tier 0) and
[[theory/g0_cycles/L238_wedge_census_pin/_index|L238]] (tier 0; the 20,665-cell
list for m = 92..105 is the filed statement, conditional on the
wedge's graded inputs consumed as printed — the rider travels).
The closed-relation vocabulary of (G3) rides
[[theory/g2_divergence/c1/L153_offset_sum_telescope/_index|L153]] (tier 0,
kernel-backed: telescoping and the fertile-endpoint lattice
dichotomy are its clauses (a) and (b)). For all of these the
citation is re-priceable in this tree: the warrant lives on the cited
page; so do the (U7) residue closed forms
([[theory/g0_cycles/L337_necklace_gcd_package/_index|L337]], N5/N5-general,
at recorded grade on its page); and the (U3) floor lemma is
subsumed cell-generically by
[[theory/g0_cycles/L371_t_equals_f/_index|L371]] (ii)/(v) — L350's
floor-plus-census content splits: its floor half is retired by that
subsumption, recorded at the (U3) clause, while its two-charge
census identity is the thin claim
([[theory/g0_cycles/L350_two_charge_census/_index|L350]], tier 0,
self-contained — an instrument this statement does not consume);
the S2 and J conductor families of (U5) and (U7) ride
[[theory/g0_cycles/L349_ccet_order_leverage/_index|L349]] (tier 0; the
order-parity, squarefree, and r >= 3 riders travel); and the
root-ray theorem of (R1) rides
[[theory/g0_cycles/L351_spine_hover_root_kills/_index|L351]] (tier 0;
the kill only — its root-box uniqueness rider rests on a root box no
corpus page defines and is not consumed).
*Carried at recorded standing:* the census split of
(C4) and the silent-regime
shortlist completeness behind the R* certificate of sec 4 (the R*
window census and margin identity themselves are
re-priceable on
[[theory/g0_cycles/L188_ostrowski_anchor_dichotomy/_index|L188]]'s
evidence; what remains carried at recorded standing is completeness
over the full silent regime below the pipeline bars) name sources not
rebuilt in this tree.
For these clauses "recorded standing" is the standing recorded at
funding time, and this tree does not carry the pages that priced it:
a consumer of this tree alone cannot re-price them, and within this
tree they stand at author-recorded grade. The fund-once guarantee for
the clauses carried at recorded standing is the citation and rider
text itself, not an in-tree warrant; recovering their pricing basis
means rebuilding the named sources.

## 3. Theorem X: the Christoffel end is dead

**Theorem X (balanced-necklace exclusion).** No nontrivial positive
T-cycle has a 1-balanced halving necklace, at any slope.

**Proof.** Suppose the halving word a of a residual cycle is
1-balanced. By (U2) the minimum's first halving letter is
a_1 = 1, and a 1-balanced word containing the letter 1 lives on the
alphabet {1, 2} (equal-length factor sums differing by at most one
force letters in {c, c + 1}). A primitive 1-balanced word over
{1, 2} is a rotation of the Christoffel word of its slope
p/q in [1, 2] with gcd(p, q) = 1 (p = N halvings, q = K odd
steps) — the balanced-Christoffel equivalence, machine-checked
exhaustively in range and classical beyond it. Two independent
slope guards make "at any slope" honest: outside the envelope of
Lemma S below there are no positive cycles at all (vacuous), and
inside it the alphabet argument applies.

Now the forcing. The concatenation laws
rho(uv) = 3^(K_v) rho(u) + 2^|u| rho(v) and
Delta-analogs give the exact transport identity
2^|u| rho(vu) = 3^(K_u) rho(uv) + Delta(uv) rho(u), so for any
m' | Delta, gcd(rho, m') is rotation-invariant (2 and 3 are units
mod m'). The coprimality law for balanced necklaces
([[theory/g0_cycles/L375_c1_kernel/_index|L375]], proved in-corpus, consumed
here as the exclusion's one non-elementary input: for every primitive
Christoffel word of slope in [1, 2] and every rotation,
gcd(rho, 2^p - 3^q) = 1) then meets Theorem E, which forces
(2^p - 3^q) | rho with 2^p - 3^q >= 1. Hence 2^p - 3^q = 1.

**The D = 1 branch closes elementarily**, three independent ways,
with no Catalan/Mihailescu import on the positive side:

1. *Mod 8.* For p >= 3, 3^q = 2^p - 1 = 7 (mod 8), impossible
   since 3^q mod 8 lies in {1, 3}.
2. *Factorization.* For p = 2B even, (2^B - 1)(2^B + 1) = 3^q with
   coprime-up-to-3 halves forces B = 1.
3. *Two-adic.* v_2(3^q + 1) <= 2 (3^q + 1 is 4 mod 8 for q odd,
   2 mod 8 for q even), so 2^p = 3^q + 1 forces p <= 2.

The only solution with q >= 1 is (p, q) = (2, 1) — the trivial
cycle. QED.

**Twin receipts (sign discipline).** On the twin side the same
chain hits D = -1: 3^q - 2^p = 1 closes elementarily too (the
order of 3 mod 16 is 4: p >= 4 gives 4 | q, giving 5 | 2^p,
impossible), with solutions exactly (p, q) = (1, 1) and (3, 2) —
realized exactly by the twin cycles {1} and {5, 7, 10}, both
balanced. The twin 17-cycle sits at (p, q) = (11, 7) with
Delta = -139, rho = 2363 = 17 x 139, gcd = 139, necklace not
balanced. The argument therefore lands exactly on the realized
twin cycles and cannot prove the false twin statement: the D = -1
loophole is inhabited, and the composition is signed through rho.

**Lemma S (slope envelope).** For any nontrivial positive T-cycle,
theta < N/K < log2(10/3) < 2, where theta = log2 3. *Proof.* The
product identity of [[theory/g0_cycles/L3_cycle_product_identity/_index|L3]]
gives 2^N = 3^K prod(1 + 1/(3 x_i)) over the K odd elements. Every
element of a nontrivial cycle is >= 3 (an element 1 or 2 puts the
whole trivial orbit in the cycle), so each factor is at most 10/9
and 2^N <= 3^K (10/9)^K, giving N/K <= log2(10/3) after taking
logs; equality would need every odd element equal to 3, impossible
(T(3) = 5 and elements are distinct), so the bound is strict.
Delta >= 1 gives N/K > theta. QED.

Consequence: the residual word class is pinned between two dead
extremes — the Hercher end (all generalized circuits m <= 91, dead
under (C2)) and the Christoffel end (all balanced necklaces, dead
by Theorem X at every slope). The residual class is the unbalanced
middle.

## 4. The executed ROI: R* dead at 2^74 - 1

**Dead-test criterion.** For a residual cycle with all elements
> V, the product identity gives
2^N < 3^K (1 + 1/(3V))^K, that is, N - K theta < K eps_V with
eps_V = log2(1 + 1/(3V)). Since Delta >= 1 and theta is
irrational, N >= n_min(K) = ceil(K theta). So the odd count K is
**dead at floor V** — no cycle with K odd steps has all elements
above V — as soon as delta(K) = n_min(K) - K theta >= K eps_V.
The certified direction is safe: a rational enclosure with
margin_lo > K eps_hi proves death.

**The R* certificate.** R* = 72,057,431,991 = q_21 + q_22 in the
continued-fraction ladder of theta (denominators
q_19 = 397573379, q_20 = 6189245291, q_21 = 6586818670,
q_22 = 65470613321, q_23 = 137528045312 = R* + q_22; partial
quotient a_22 = 9). It is the sole certified-live silent-regime
odd count at floor 2^71 (the verified-floor completeness record,
consumed at recorded standing: the shortlist below the pipeline bar
is complete and R* is its unique live row; the completeness clause
is what remains carried at recorded standing). The R* arithmetic
itself is re-priceable in-tree:
[[theory/g0_cycles/L188_ostrowski_anchor_dichotomy/_index|L188]]'s
evidence certifies n_min(R*) = 114,208,327,604 with
delta(R*) = beta_22 + beta_23 — exactly the cap-23 anchor floor
F(21), R* being the floor witness q_23 - q_22 — below the 1e-9
bar, and censuses the window [R* - 10^6, R* + 10^6] to the
singleton {R*}. By exact rational enclosure:
n_min(R*) = 114,208,327,604, delta(R*) = 7.9505338e-12, and

- at V = 2^71: K eps_V = 1.4677e-11 > delta(R*) — live (ratio
  0.5417), consistent with the recorded standing;
- at V = 2^72 - 1: ratio delta/(K eps_V) = 1.0835 — dead;
- at V = 2^74 - 1: K eps_V = 1.8345e-12, ratio 4.3339 — **dead,
  kill ratio 4.33**.

All enclosures are taken on the safe side (lower margin against
upper threshold). Consequence (the purchase order): one verified
floor at 2^74 - 1 simultaneously retires the k-side singleton
{R*}, the m-side m = 92 clearing threshold, and the all-upper
subclass through m = 98 — see the
[[research/g0_cycles/rc0_statement_l367/doors/h_2e74_purchase/_index|purchase door]].

## 5. Theorem RC and the three-gate discharge mapping

The statement discharges three standing consumer interfaces; the
mapping is written here once.

**(G1) The clause-list interface.** RC-0 subsumes the earlier
eight-clause draft of the residual class: the external floor
became (C1); the fence became (C2) with its Theorem 21 conditionality
spelled out; the m = 92 window became (C3) with the lower end raised 3.0x
by the word-sum floor (2.2 bits to 0.617 bits); the census became
(C4); the length floors merged into (C5); the shelved odd-count
backstop became (C6); the circuit/Christoffel exclusions became
(C2-subsumed) and (U4) — upgraded from a literature ingestion to
the in-corpus Theorem X; and clauses (U1)-(U3), (U5)-(U8),
(R1)-(R3) are new shell material with no draft ancestor.

**(G2) Theorem RC (scoped implication).** *Given (a) the external
floor (C1), (b) the L183 Theorem-21' repair with its weakening
flag, (c) the corner-window corpus pins inherited by L229/L230,
and (d) the census's named graded inputs: every residual T-cycle
has m >= 92; if m = 92 it sits in the single convergent cell with
x_min in [F_cell, X* + 1]; and if 92 <= m <= 105 its (K, N) is one
of the 20,665 census cells.* This is exactly (C2) + (C3) + (C4),
min-over-premises by construction, never pure aggregation. The
k-side and m-side coordinates are composed by Theorem E: the
k-side floors (L46 T7, the R* singleton) and the m-side
census/window rows constrain the same (rho, Delta) object — the
two one-sentence forms of sec 2 are that composition.

**(G3) The closed-relation form.** In the vocabulary of the L153
claim (the offset-sum telescope on backward chains): a residual
cycle is a closed backward chain — the offset sum telescopes onto
the 2-3 lattice exactly because the endpoint is fertile and closed
— and RC-0 is the full recorded constraint set on which closed
relations remain possible: (U1)-(U8) arithmetic, (C1)-(C6) shell,
(R1)-(R3) root states. Convention bridge, binding: the L153 claim
lives on the accelerated odd map while RC-0 lives on T; the
parity-word/halving-word bijection of sec 0 is the bridge object,
and the identification is of face — no kernel identity is
asserted.

## 6. Fences (binding on any consumer)

1. **A target map, not a kill.** The cycle face does not close
   under RC-0: the unbalanced middle is nonempty as a word class;
   the census-cell mountain above m = 92 stands untouched.
2. **Context is never load-bearing.** The T = F identity package
   ([[theory/g0_cycles/L371_t_equals_f/_index|L371]]), the shell theorem
   ([[theory/g0_cycles/L372_area1_shell/_index|L372]]), and the locked-block
   exclusion ([[theory/g0_cycles/L368_locked_block_exclusion/_index|L368]]) are
   adjacent claims; RC-0 consumes only the clauses named above at
   their recorded standing.
3. **Inherited stacks stay loud.** Every (C3) figure inherits the
   corner-window pins and the Theorem-21' chain; the census rider
   rides (C4); the A-condition rides (U6); squarefree and r >= 3
   ride (U7); the into-1 scope rides (U8).
4. **Prior art is a citation, not a load-bearing import.** The
   classical high-cycles exclusion literature is pinned
   bibliographically; Theorem X consumes only the
   [[theory/g0_cycles/L375_c1_kernel/_index|L375]] coprimality law, the
   classical balanced-word/Christoffel equivalence (sec 3), and the
   elementary forcing of sec 3.
