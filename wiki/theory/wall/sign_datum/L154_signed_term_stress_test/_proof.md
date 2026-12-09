---
name: theory/wall/sign_datum/L154_signed_term_stress_test/_proof
title: Proof of L154 (stress-test verdict)
desc: |
  Proof of L154 (stress-test verdict): the covariance invariant
  and closure sign law; the three unreadability legs (cylinder
  collapse eps-uniform, congruence conservativity, window-lattice
  floor-tracking); the absorption theorem at the cycle-exclusion
  family (margin identity, sign, integrality crossover, closure
  self-vacuity) -- the refuting instance; the assembled verdict
  (missing input TYPE, not datum); the certified calibration.
tags: []
sources: []
created: 2026-07-23T21:07:18Z
updated: 2026-12-09T08:21:53Z
---

# Proof of L154 (stress-test verdict)

***

The candidate under stress: "the signed additive term is the
+1-consuming input every certificate family is missing." The
verdict has two halves. The refutation half is one absorption
theorem: the family whose blocking question lives at closure
already reads every channel of the term and stays blocked, so the
candidate cannot work in the universal reading -- a datum a family
already consumes cannot be what that family is missing. The
survival half is three unreadability theorems: every sub-closure
formalism erases the term even when handed it, so the term IS
genuinely new input there -- but only as one bit, read at closure,
and a selector bit is not an engine.

Throughout: T_eps(x) = (3x + eps)/2 (x odd), x/2 (x even),
eps in {+1, -1}; cycles have n steps, k >= 1 odd members;
Lambda = n ln 2 - k ln 3; D = 2^n - 3^k. Instance formalisms are
other areas' rows, cited as bare ids.

## 0. The invariant (what "reading the term" means)

**Covariance.** Along any T_eps-orbit, 2^j x_j = 3^{a_j} x_0 +
eps rho_j for all j >= 0, with a_j the odd-step count and rho_j the
word function rho_0 = 0, rho_{j+1} = 3 rho_j + 2^j at odd steps,
rho_{j+1} = rho_j at even steps -- the same a_j, rho_j for both
signs.

*Proof.* Induction on j. Even step: 2^{j+1} x_{j+1} = 2^j x_j,
nothing changes. Odd step: 2^{j+1} x_{j+1} = 2^j (3 x_j + eps) =
3 (2^j x_j) + eps 2^j, so the numerator gains eps 2^j and the
recursion for rho absorbs it with the factor 3 applied to the
standing sum. The word functions never see eps. Per maximal
circuit (k odd steps then e even steps, run start z, next run
start z'): summing the run geometrically gives 2^{k+e} z' =
3^k z + eps (3^k - 2^k). QED

**Closure.** Imposing x_n = x_0 gives x_0 (2^n - 3^k) = eps rho_n,
and rho_n > 0 whenever k >= 1 (it is a sum of positive terms). Two
consequences: the closure sign law sign(x_0) sign(2^n - 3^k) = eps
(positive cycles live on the 2^n > 3^k side iff eps = +1), and the
pricing form x_0 = eps rho_n / D. So the term's exact content is
one global unit eps multiplying a word-entailed magnitude, first
readable at closure. The machine leg verifies the covariance on
sampled orbits and the closure law on the full cycle inventory
|x_0| <= 200000 for both signs of both orientations (inventory:
positive 3n + 1 cycles {1}; negative {-1, -5, -17}; the mirror
symmetry T_{-eps}(-x) = -T_eps(x) swaps the lists).

## 1. Leg W1 (parity-word cylinders): the term is invisible

**Claim.** (a) For every N and both signs, the first N parities of
x_0 depend only on x_0 mod 2^N and the induced map
Z/2^N -> {0,1}^N is a bijection; the joint local system of a word
is exactly its parity cylinder, one class mod 2^{n(w)}. (b) The
value recursion is eps-covariant with shared rho (section 0).
(c) Hence the term is not a function of word data (the word layer
takes equal values at eps = +1 and eps = -1: same word sets, same
partition structure, same realizable profile shapes), and it is
not new local input (the local relations carry the +-1 explicitly
and still collapse to the bare cylinder). Its first reading
constraint is closure coupled to the size window.

*Proof of (a).* Two-step induction, sign-audited. If the first N
parities of x_0 and x_0' = x_0 + 2^{N+1} t agree, covariance gives
x_N' - x_N = 3^{a_N} (x_0' - x_0)/2^N = 2 * 3^{a_N} t -- even, so
parity N agrees too: the additive term cancels in the difference
and the step is eps-free. Surjectivity: the two lifts of a class
mod 2^N differ at x_N by the odd number 3^{a_N}, so both parity
continuations are realized. Base: both parities occur mod 2. (In the (3, +1) shortcut case, this parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) The
run/gap dictionary at eps = -1 mirrors the eps = +1 one under
x -> -x (for odd x, T_{-1}(x) - 1 = 3(x - 1)/2, so runs read
v_2(z - 1) and gaps v_2(3^k u + 1)). QED

The instant-kill condition -- the term word-entailed as new local
input -- is therefore refuted, and refuted in the strongest form:
the formalism cannot express eps at all. SURVIVES, with the
consumption localized at closure/positivity.

## 2. Leg W2 (mod-p congruence frames): conservativity

**Claim.** Adjoining the term to the two-shift congruence frame
(L85 context) as an explicit input changes no mod-p entailment:
(a) the mirror map's k = 2 closure numerator is eps (3 + 2^g) --
internal staircase signs unflipped, only the global unit carries
eps -- so the spike condition at every prime is the SAME congruence
2^g == -3 (mod p); (b) the adjunction acts as the unit substitution
t -> eps t, an internal symmetry of the frame's own unit
quantifier, hence conservative; (c) the naive flipped criterion
2^g == +3 (mod p) is genuinely different: separators exist in both
directions, and the +3-only separator primes below 200 are exactly
23, 47, 71, 167, 191.

*Proof.* (a) For the k = 2 word with odd steps at positions 0 and
g, the rho recursion gives rho = 3 + 2^g regardless of eps
(section 0), so the closure numerator is eps (3 + 2^g); p divides
it iff p | 3 + 2^g. (b) The frame's spike objects are stated for
every unit t (or divide the unit out); replacing t by eps t
permutes the quantifier's range. Every mod-p statement derivable
with the term was derivable without it, and the parity dichotomy
holds verbatim with the same proof for both signs. (c) At p = 7,
-3 is a power of 2 (2^2 = 4 == -3) and +3 is not; at p = 23, +3 is
(2^8 = 256 == 3) and -3 is not. The machine leg re-derives the
dichotomy against direct solvability on every prime 5 <= p < 5000
and pins the separator lists. QED

SURVIVES: no entailment-class change; the frame erases eps even
when handed it. The term's content again sits at closure, which
congruence data cannot express (side-of-line and positivity are
not mod-p facts).

## 3. Leg W3 (the cycle-exclusion family): full absorption -- the refuting instance

The family (L116 context) excludes cycles through a chain whose
inputs are named: the correction-product upper bound (L3), the
positivity/side datum (L2), the realizability window, and
transcendence-grade margin floors; its residual window needs
either an m-growing count floor or an m-aware margin lower bound
Lambda > eta^{-K/m} (K the odd count, m the run count). The
question: does the term feed that need? Channel by channel, no --
because the family already carries every channel of the term.

**(W3.1) The Archimedean channel IS the correction product.**
Multiplying the per-step ratios around a cycle (odd:
(3y + eps)/(2y) = (3/2)(1 + eps/(3y)); even: 1/2) gives 1 exactly,
so 2^n PROD_i (3 y_i) = 3^k PROD_i (3 y_i + eps), equivalently
Lambda = SUM_i ln(1 + eps/(3 y_i)). Every margin bound "derived
from the term" is a one-sided reading of this single identity. The
upper face is the family's own step verbatim: Lambda < K/(3 x_min).
The best lower face the formalism admits is Lambda >=
K ln(1 + 1/(3Y)) with Y the largest odd member; to threaten the
family's ceiling one needs Y small, but the smallest Y the
formalism permits is x_min at the family's own floor, where the
lower face becomes <= K/(3 x_min) -- the same expression as the
upper face. A bound on a quantity cannot contradict another bound
on the same quantity from the same side of the same identity: the
term alone can never cross the family's step. A genuine margin
floor must bound Lambda from below INDEPENDENTLY of the correction
product -- transcendence-shaped input the term does not supply.

**(W3.2) The sign channel is rho-positivity.** Lambda > 0 iff
every factor 1 + eps/(3 y_i) exceeds 1 iff eps = +1 on positive
cycles -- the closure sign law again, already a named consumed
input of the chain. Its only profile-side content is the
realizability window (odd density k/n < 1/log2 3), also consumed.
Nothing here is m-aware.

**(W3.3) The integrality channel is strictly below the standing
floor.** The term's one unconditional margin floor is D >= 1:
Lambda = ln(1 + D/3^k) >= ln(1 + 3^{-K}) (K = k). Certified by
exact enclosures: against the printed transcendence floor
C K^{-13.3} with C = e^{-13.3 * 0.46057}, the trivial floor still
exceeds it at K = 53 and is strictly below from K = 54 on -- for
every K >= 54, via ln(1 + u) < u, the reduction to
K^{133} <= 3^{10(K - 6)} for K >= 55 (ratio anchor
(56/55)^{133} < 3^{10}, ratio decreasing) combined with
e^{13.3 * 0.46057} < 3^6, plus direct integer certificates near
the crossover; and the K = 53 side by a two-sided rational
enclosure of C. Moreover the trivial floor is VACUOUS against the
family's flat crossing at every (K >= 1, m >= 1, R >= 1):
ln(1 + 3^{-K}) < 3^{-K} <= (2K/3) 2^{-K/m}, since 2^{K/m} <= 2^K
and (2/3)^K <= 2/3 <= 2K/3. It excludes no parameter triple at
all. The K < 54 range where the trivial floor wins is void against
the m-free cycle floors (K > 7.2e10 printed; L4 context) -- a
fortiori inside the residual window's regime.

**(W3.4) The closure-integrality channel is self-absorbing.**
Composing x_min = rho/D with the family's own size window: rho >=
3^k - 2^k and x_min < K/(3 Lambda) give D > 3 Lambda (3^k - 2^k)/K,
hence Lambda = ln(1 + D/3^k) > ln(1 + 3 Lambda (1 - (2/3)^k)/K) --
which is true for every Lambda > 0 once K >= 3 (ln(1 + u) < u).
The channel reproduces the window it consumed; zero new content.

**(W3.5) No back door.** Tower-realizability entry is blocked for
the term by leg W1: profile blindness is sign-uniform, so
term-only input constrains no profile beyond the consumed window.
Count floors: the term is margin-side data and supplies no lower
bound on K; the verified floor is a separate input family (consumed
at recorded standing, with L119 context), not this candidate.

**Verdict at this instance: REFUTED-for-family, by absorption.**
The family's own consumption inventory already lists every channel
of the term -- correction product, rho-positivity, window -- its
one unlisted unconditional contribution (W3.3) is strictly below
the standing floor everywhere relevant and excludes nothing, and
the family remains blocked. This family is not missing the term:
it reads it in full. What it misses is an m-aware margin floor,
which the term cannot supply through any admissible channel. This
cannot work -- the candidate names a datum, and the block is the
absence of an input TYPE.

## 4. Leg W4 (window-lattice hunts): the term-conditioned prediction, confirmed

**Prediction.** In the delta-lattice hunt formalism (L125
context), the objective |rho(u) mod D| / D reads only the shared
word function rho(u) = rho_0 + sum_t u_t M_t. Two structural facts:
eps does not vary over the hunt box (one global bit -- the mirror
map's lattice and certified optima are literally identical), and
the magnitude channel is already a lattice coordinate. So
consuming the term re-weights nothing in-window: window optima
must TRACK the information floor 3^{-|T|} (normalized), with only
best-of-W extreme-value dips, and no persistent concentration.
Both counterfactuals were kills: term-as-mod-D-datum with
floor-tracking data = buys nothing where it should; certified
super-floor concentration = a channel the term provably cannot
carry.

**Data.** On the committed exact window data at rungs
(k, n) = (971, 1539) and (15601, 24727) -- pinned in this claim's
evidence assets -- all 42 MITM window optima have closeness_den =
2^n - 3^k exactly (D bit lengths 1530 and 24712), the exact-hit
stratum is empty (closeness_num != 0 and no integer cycle flag on
every row), and the ratio-to-floor closeness * 3^{|T|} lies in
[2.0e-3, 1.16] across the four (rung, |T|) groups -- inside the
[1e-3, 1e2] band, sub-floor extremes of best-of-W size only
(stated qualitatively; the machine check asserts the band, never
significance). The confirming quadrant occurred. SURVIVES;
consumption localizes for the third time to the exact-hit stratum,
where the closure sign law fixes the side (D > 0 and rho_n > 0
force eps = +1) and the verified floor prices the hit.

## 5. The verdict assembled

Universal reading, REFUTED: the four legs jointly cover the
committed word-data surfaces (cylinders, congruences, residual
windows, window lattices). On the one surface where the term is
readable (closure), the resident family absorbs it entirely and
stays blocked (leg W3); on every sub-closure surface the term is
inexpressible even when adjoined (legs W1, W2, W4). A candidate
"missing input" that is either already-consumed or unreadable,
family by family, is not the missing input. This cannot work, and
the reason is typed: the block at the readable surface is the
absence of m-aware margin FLOORS -- lower-bound-type input of
transcendence grade, independent of the correction product by
W3.1's identity -- and no signed-term bookkeeping, nor any word /
congruence / window / lattice refinement, supplies an input of
that type.

Family-typed reading, SURVIVES: the term is the closure SELECTOR
-- one bit eps, read exactly once, deciding which side of
2^n = 3^k an argument must price, priced by the verified floor.
Sub-closure formalisms genuinely cannot express it, so any
argument claiming to consume "+1" below closure is reading zero
(the reusable audit); and any future missing-input candidate must
pass the correction-product non-identity test: exhibit a channel
whose Archimedean content is not a function of 2^n/3^k, else W3's
absorption applies verbatim.

## 6. Calibration

What consuming the term buys in the counting format, certified by
integer-power inequalities only. With r_hi = 1307500/10^6 =
523/400 the one-step ceiling constant and r_lo = 1307498/10^6 =
653749/500000 the engine floor constant (L103 context):
0.3868 < log2(523/400) < 0.3869 and 0.3868 < log2(653749/500000)
< 0.3869 (floor and ceiling agree to all four digits), each side
certified by comparisons of the form a^{10000} vs 2^p b^{10000}.
Hence the in-format delta 7/16 - log2(1307500/10^6) lies in
(0.0506, 0.0507) (7/16 = 4375/10^4), with the same bracket against
the floor constant. Grade separations: 1307500^{64} < 2^{27}
10^{384} and 1307500^{16} < 2^7 10^{96}, i.e. r_hi < 2^{27/64} <
2^{28/64} = 2^{7/16} -- the windowed grade clears exactly the
grade the one-step format cannot certify. The once-announced
"~0.17" does not reproduce from these endpoints (gap factor ~3.4)
because it is a different quantity: the additive-budget price
(B) = gamma(C1=0) - gamma_w, the gap between the C1 = 0 windowed
control grade (additive channel switched off, L160) and the
windowed engine grade, certified as the two-sided bracket
[0.1597, 0.1708] on L175's leg (the windowed engine is L130). Both
baselines are certified; the numbers reconcile without
discrepancy.
