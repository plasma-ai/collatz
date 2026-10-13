---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/digit_fiber_count_estimate
desc: |
  Open lead: the periodic core's one remaining opening is a
  CONSTANT-FACTOR upper bound on a digit-restricted fiber count,
  |V_2(q)| <= C*q*2^{-2L}, not an order lower bound. Three-door
  convergence: L393's two-band residual and L565's up-window tail
  want the hard lower-bound half of the same Maynard-template
  instrument, this lead the easy upper-bound half. The folding
  fence |F_2 mod ord_q(2)| = 2L is mandatory beyond the conductor
  family. Claim-sized: one estimate, three consumers.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T09:04:08Z
updated: 2026-10-07T20:30:51Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/digit_fiber_count_estimate

[[research/g2_divergence/coset_minimum_reduction_l568/leads/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/digit_fiber_count_estimate/evidence/_index|evidence/]]: One driver plus a separate verifier for the folding fence: the two
artificial-modulus fold exhibits (V_1 = V_2 = 2047 = 2^Delta - 1 at
q = 2^17 - 1; V_1 = V_2 = 16383 at q = 2^22 - 1 with factor-local
condition counts 2, 6, 6, 8 at local orders 2, 11, 11, 22), the
exhaustive census of all 75 primitive supercritical {1,2}-patterns
of length <= 8 with M > 1 (zero full-fold reduced conductors), and
the fold audit |F_2 mod ord_q(2)| = 2L at all fourteen decided rows
with order certificates.

***

**Status: open. Tier 0 (author-recorded).** A gap statement — the
estimate below is missing mathematics, an open obligation, never a
result. It is claim-sized: one self-contained estimate, three
consumers on tracked pages; any attack on it should name the door it
serves before the work starts.

**The object.** For a primitive supercritical period
`π = (d_0, …, d_{L-1}) ∈ {1,2}^L` put `Δ = Σ d_i`, `S = L + Δ`,
`B = 2^S`, `s_i = Σ_{j<i} (1 + d_j)`, and let `q = M_π·3^r` (odd)
range over the reduced conductors, with their finite `3`-power tails,
of the
[[research/g2_divergence/coset_minimum_reduction_l568/leads/periodic_conductor_order_import/_index|periodic_conductor_order_import]]
lead on this ladder. `Q_π ⊂ [0, B)` is the digit-word set of the
gap-one depth-{1,2} corner grammar — the integers whose `L` forced
separator bits vanish, equivalently the sumset
`J_0 + J_1 + … + J_{L-1}` of `L` scaled intervals
`J_i = 2^{s_i}·[0, 2^{d_i})` of lengths `2^{d_i} ∈ {2,4}` — and
`A_k ⊂ [0, B^k)` its `k`-block analog, the words with all `L·k`
forced separator bits zero (`A_1 = Q_π`). The object is the fiber
count at `k ≤ 2`:

    |V_k(q)| = #{ a ∈ A_k : u·a mod 2^{kS} ∈ (0, q) },
    u = −q mod 2^{kS}, a fixed odd unit —

**the number of digit-restricted integers whose image under
multiplication by a fixed unit lands in a short interval modulo a
power of the digit base.** This is not an order-theoretic quantity:
no multiplicative-order lower bound computes it, and the
order-bound literature is the wrong shelf for it.

**The Fourier shape (first formulation).** The indicator of `A_k`
factorizes over the forced bit positions `f_i`,

    1_{A_k}(a) = Π_i (1 + (−1)^{bit_{f_i}(a)}) / 2,

so its transform `Â_k` is a product of `L·k` cosine factors and

    |V_k(q)| = |A_k|·q/B^k + O( Σ_{h≠0} |Â_k(q·h)|·|Î(h)| ),

`I` the interval of length `q` — the classical
restricted-digits-in-progressions setting, whose known difficulty is
the resonant `h` where the cosine product fails to be small. At
`k = 1` the shape is sharper on both sides. The count is a digit set
intersected with a Bohr set,

    |V_1(q)| = #{ a ∈ Q_π : {q·a/B} > 1 − q/B },

of heuristic size `2^Δ·q/B`; and because `Q_π` is a sumset of scaled
intervals, `|Â_1|` is a product of `L` Dirichlet kernels — with
`D_d(x) = sin(π·2^d·x)/sin(π·x)`,

    |Â_1(h)| = Π_{i<L} |D_{d_i}(h·2^{s_i}/B)|.

So the analytic target, in its cleanest shape, is the kernel-product
sum `Σ_{h≠0} |Π_{i<L} D_{d_i}(h·2^{s_i}/B)| · min(q, 1/‖h/B‖)`,
evaluated along the orbit `h ↦ q·h mod B`, at the forced-separator
spacings (gaps 2 and 3) of the corner grammar.

**The Beatty-digit dual (second formulation).** The same count has an
exact dual form,

    |V_k(q)| = #{ m ≥ 1 : ⌊m·2^{kS}/q⌋ ∈ A_k },

at `k = 1` the Beatty statement

    |V_1(q)| = #( Beatty(α) ∩ Q_π ∩ [0, 2^{S−1}) ),   α = 2^S/q > 1 —

the count of Beatty values `⌊m·α⌋` whose bits vanish at the `L`
forced positions. The dual hands the estimate a second, independent
tool set — three-distance/Ostrowski expansions of `α` against the
Fourier/Dirichlet-kernel products above — a second literature home
(digits of Beatty sequences, distinct from the missing-digit circle
below), and it poses the count at `q > 2^S` as well.

**What it must deliver.** Constant-factor, not sharp — no power
saving, no equidistribution, no asymptotic:

    |V_2(q)| ≤ C · q · 2^{−2L}    for an absolute constant C

(the naive digit density: `|A_k|·q/B^k = q·2^{−kL}`). Against the
exact order data this discharges the periodic core's
count-versus-order obligation on the decided hard classes. Measured
exactly at fourteen rows of the decided hard-class landscape (the
criterion-failing reduced-conductor classes recorded on the import
lead, less the two with `q > 2^S`, plus a period-20 residual row at
`r = 0` and `r = 1`): the exact `|V_2(q)|` sits below `ord_q(2^S)` at
all fourteen, margins from 43× (reduced conductor 588665) up to
10^8×, while the coarse count bound `2^{kΔ}·⌈q/B^k⌉` — which discards
a factor `B^k/q` — clears only three of the fourteen and the exact
`|V_1|` clears twelve. The naive density is not merely a heuristic
ceiling but the observed value: `q·2^{−kL}` matches the exact counts
to about 0.5% per row at `k = 1` (96,071,931 exact against 96,072,382
predicted at the period-20 row) and to 0.6–0.7% in aggregate at
`k = 2` (4830 exact against 4801.2 predicted, summed over the
fourteen rows) — no gross resonance in this family. Stated plainly:
`C ≤ 43` is what these rows need, no constant is claimed proved, and
the fourteen rows are the decided hard-class set, not all patterns.

**The three-door convergence.** Three obligations of the g2 program
want one analytic instrument — the Maynard restricted-digits template
cataloged at
[[../library/number_theory_exponential_sums|the exponential-sums
shelf]].
[[research/g2_divergence/exact_factorization_l393/doors/two_band_residual/_index|L393's
two-band-residual door]] (obstruction O1: a far-band supply theorem
at any exponent `c < 1`) and
[[research/g2_divergence/ks_mass_closing_composite_l565/doors/up_window_tail/_index|L565's
up-window-tail door]] (which records that those two doors want the
same theorem) want a LOWER bound — supply, many digit-constrained
survivors — the hard direction, the one the full circle method
exists for. This lead wants an UPPER bound — few digit-restricted
words land in the fiber — the major-arc/easy half of the same
decomposition. One estimate, obtained once, used three times; the
statement is self-contained and independent of every Collatz fence.

**The literature home.** Identification by titles and abstracts only
— none of the papers below is consumed, and none is held; the Maynard entry and, since its filing, the Erdos–Mauduit–Sarkozy paper are carded:
Erdos–Mauduit–Sarkozy, *On arithmetic properties of integers with
missing digits I: distribution in residue classes* (1998), carded on
[[../library/erdos_mauduit_sarkozy_1998_missing_digits_residue_classes/_index|its
card]] (publisher's open-archive PDF, claims checked there for Theorems
1–5; Theorem 1 on page 102) — the foundational missing-digit equidistribution result;
*Arithmetic progressions with restricted digits* (arXiv:1809.02430);
*Distribution of integers with digit restrictions via Markov chains*
(arXiv:2411.07418) — Markov-chain rather than Fourier conditions,
covering all missing-digit sets; and Maynard, *Primes with restricted
digits* (2016), held at
[[../library/number_theory_exponential_sums|the exponential-sums
shelf]]. **The degeneracy caveat.** The modulus `2^{kS}` is a power
of the digit base, so the residue-class version of the question is
degenerate: reduction mod `2^j` sees only the low `j` bits, and a
forced-zero-bit set is perfectly structured there, not
equidistributed. The content is therefore the short-interval /
unit-multiplication form displayed above — the multiplicative
distortion of a digit set, the same core mechanism as Maynard's
restricted-digit primes — not the Erdos–Mauduit–Sarkozy
residue-class theorem.

**The literature home, read at theorem level (tier 0; survey
reading — statements checked at source, none consumed).** None of
the four named sources states a theorem whose hypotheses contain the
fiber count; two failures recur — modulus-coprime-to-base, and
unit-uniformity. Per source: EMS 1998's Theorem 1 requires
`gcd(m, g(g−1)) = 1` on the modulus `m` (dead at base-power moduli), a
global restricted alphabet in a base `g ≥ 3` with
`gcd(d_2, …, d_t) = 1` (base 2, where one symbol would be left, is
outside the theorem), and a digits→∞ error term; its Lemma 6
(pages 115–116), a one-class upper bound with no coprimality
hypothesis, still assumes `g ≥ 3`, so base 2 stays outside it too. The
restricted-digit AP paper (arXiv:1809.02430) proves an extremal
AP-run length, not a count; its digit-deletion descent and its
`λΔ = μb^{k+1}` resonance wall are the toy forms of this lead's
kernel self-similarity and resonance condition. The Markov-chain
paper (arXiv:2411.07418) carries `gcd(g, a) = 1` in every
distribution theorem and its regularity hypothesis fails on the
corner cover (mixed out-degrees), but two pieces transfer: its
dimension dichotomy holds at arbitrary base including `2^j` — making
the degeneracy caveat above a theorem rather than an observation —
and its residue-by-follower-set transfer-matrix construction is the
same instrument as Maynard's Lemma 10.2 in exactly the subshift
generality the corner grammar needs (running it at the Bohr
coordinate instead of a coprime residue is new mathematics, not a
citation). Maynard 2016's ℓ¹/moment/level-set kit (Lemmas
10.2–10.4) transfers with position-dependent matrices along the
gap-2/3 pattern at the cost of re-proving two block-matrix spectral
bounds (absolute constants); it yields the full-modulus moment sums,
which are unit-invariant — and unit-invariant pieces provably cannot
finish: at the same `A_2`, the unit `u = +1` admits `2^Δ − 1` fiber
members against the budget `C·2^{Δ−L}`, while `u = −1` admits
exactly `0`. Any proof of the displayed bound must consume the
3-power structure of `u = −q mod 2^{kS}` — the carry is where the
`+1` enters this estimate.

**The repulsion form (tier 0; the sharpest known restatement).**
After the transferable moment kit, the sole remaining obstruction to
the `k = 2` bound is bounded-height relations
`3^{Δ+r}·(a − a') ≡ G·ν (mod 2^{2S−t})` over corner-word pairs
`a, a' ∈ A_2` and small `ν` — near-periods of the u-twisted corner
lattice. Their existence or absence at each of the fourteen decided
hard rows is decidable by exact SVP/LLL on an explicit
`(2L+1)`-dimensional lattice (the rows' exact data already sit on
the sibling order-import lead): absence at the threshold the naive
density permits pins the height threshold `t(π, r)` the general
statement needs and gives the measured 43×–10⁸× margins structure; a
short vector is an exact integer near-period to reconcile against
the 0.5–0.7% naive-density match — either outcome sharpens this
lead. Two softenings of the full exclusion may suffice for the
displayed constant: a depth-graded near-resonance count (few
solutions per depth `t`, geometric in `t`), or a quantifier per
conductor sequence of the same shape as the order-import lead's
reachable Corvaja–Zannier substatement. The transfer-matrix kit
itself (position-dependent matrices for the corner grammar, absolute
constants, uniform over `π`) is provable now and is independent of
the exclusion.

**Counting convention (binds any evidence filed on this lead).**
V-counts are unfiltered: the fiber interval is all of `(0, q)`, with
no coprimality or reachability filter on the residue
`u·a mod 2^{kS}`. The periodic core's projection criterion — which
compares the image `P_{π,r}(D,k)` of `V_k(q)` in `Z/D` at a divisor
`D | q` against `ord_D(2^S)` — stays sound under this convention,
because the orbit it constrains lies in the classes coprime to `q` and
unfiltered counting only enlarges `P`: a criterion fired against the
unfiltered count is fired a fortiori against the true orbit.

**Consumer wiring.** The periodic core's obligation consumes this
lead's CONCLUSION as a named dependency, never its method. The
importable statement lives on this ladder as
[[research/g2_divergence/coset_minimum_reduction_l568/leads/periodic_conductor_order_import/_index|periodic_conductor_order_import]];
its candidate-proof carrier — the reduction, the criterion, and the
exact decisions — is the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/general_orbit_cardinality_criterion/_index|general_orbit_cardinality_criterion]]
lead on L528's ladder, and that page's pointwise-only fence stays as
written: no equidistribution, Weyl, density, or averaging device is
ever built there. The estimate lives — and would be proved — here;
the consuming pages name its conclusion, the displayed
constant-factor bound, as an external input, the way a classical
order fact is cited.

**Scope.** A periodic-core boundary instrument. Even proved in full
it does not touch L260/L261's aperiodic bulk, is no progress on
L528's top-density kill, and supplies nothing toward L393/L565's
lower-bound half — the convergence shares the instrument, not the
conclusion.

**What would sharpen this.** What must exist: the displayed
constant-factor bound at `k ≤ 2`, uniform over primitive
supercritical `π`, in either formulation. First construction step:
bound the Dirichlet-kernel product sum at the forced-separator
spacings (gaps 2 and 3), or work the Ostrowski/three-distance
structure of `α = 2^S/q` against the forced positions — and
calibrate against the decided hard classes, whose exact `|V_1|`,
`|V_2|`, and orders are exact data.

**The elementary dual bound (measured; the k = 1 half settled at
constant factor).** In the m-dual, `A_k` is a disjoint union of
`2^{kΔ−d_0}` integer intervals of length `2^{d_0}` (rotation-pinned;
the count's rotation-dependence is O(1) and any evidence must keep the
rotation pinned), and the dual Beatty points form an AP of spacing
`2^{kS}/q > 1`, so

    |V_k(q)| ≤ 2^{kΔ−d_0}·(⌊2^{d_0}·q/2^{kS}⌋ + 1) ≤ q·2^{−kL} + 2^{kΔ−d_0}

— one line, unconditional, uniform over π, sign-blind (both twins).
Loss factor against the naive density: exactly `1 + 2^{kS−d_0}/q`. At
k = 1 this is CONSTANT-FACTOR whenever `q ≳ 2^{S−d_0}` (measured 1.42×
at the tightest decided row); at k = 2 it is structurally dead — the
loss is ≈ 2^{2S−d_0}/q ≈ 2^S (measured 15087× on a fully-enumerable
toy row): almost no component interval is hit and the truth is carried
by cancellation across mostly-empty intervals. The k = 2 ask is
genuinely not a rounding problem.

**The fair-share reduction and the probed obstruction (the k = 2
state of the art on this lead).** The full-modulus ℓ1 mass is
unit-free (`Σ_h |Â_k(uh)| = N·λ_π^k` identically, with `λ_π` the
per-block transfer-matrix pressure); after the transferable
moment/kernel kit, the open content of the displayed bound is exactly
the factor-q fair share of the unit-orbit prefix
`Σ_{0<|h|≤N/q} |Â_2(uh)|` — measured clearing all fifteen calibration
rows (exact at the tightest: 13.6 against the criterion budget 64.01;
model `2λ_π²4^L/q` within 7%; the two period-8 rows tight at 489/538
and 70/77 are the sharpness calibrators). The unit-falsity witness
above is its failure at extreme units. The repulsion form's naive-box
short-vector ABSENCE instantiation is falsified with exact
certificates, and the surviving obstruction is location/anchoring —
the executed probe, its certificates, and the location-aware successor
statement live on
[[research/g2_divergence/coset_minimum_reduction_l568/routes/fiber_lattice_repulsion_svp/_index|routes/fiber_lattice_repulsion_svp]],
which develops this lead's upper-bound approach.

**The folding fence (measured; an ord-gated hypothesis is mandatory
for any statement beyond the conductor family).**  The displayed k = 2
ask, posed over arbitrary odd `q`, is FALSE without an order
hypothesis: at `pi = 122222` with the artificial modulus
`q = 2^17 − 1` (where `ord_q(2) = 17 = S`), the second block of forced
conditions collapses onto the first and exactly
`|V_1| = |V_2| = 2047 = 2^Δ − 1` — the count exceeds the budget
`C·q·2^{−2L}` by an unbounded factor.  A second exhibit,
`pi = 12122222` at `q = 2^22 − 1 = 3·23·89·683`, folds globally at
`ord_q(2) = 22` with `|V_1| = |V_2| = 16383 = 2^Δ − 1` while its prime
factors carry DISTINCT local condition counts 2, 6, 6, 8 at local
orders 2, 11, 11, 22 — the enemy is graded factor-locally by folded
pairs, not all-or-nothing.  The mandatory fence is
`|F_2 mod ord_q(2)| = 2L` (no two forced positions congruent modulo
the order).  Measured standing of the fence: it holds at all fourteen
decided rows with order certificates (power check plus prime-divisor
minimality), and an exhaustive census of all 75 primitive
supercritical patterns of length ≤ 8 with `M_π > 1` finds ZERO
full-fold reduced conductors (neither `M_π | gcd(2^S − 1, 3^Δ − 1)`
nor `ord_{M_π}(2) | S` ever holds) — the conductor family itself shows
no fold at these lengths.  No all-length exclusion is claimed: partial
folds and longer-pattern full folds remain live enemies, and any
statement over odd `q` beyond the conductor family carries the fence
as a hypothesis.  The `u = ±1` unit-falsity calibration transports to
the modulus side here: at `q = 2^S − 1`, `−q ≡ 1 (mod 2^S)` — the
sign degeneracy and the folding degeneracy are the same `g ≡ 1`
stratum.  The 3-tail, where present, supplies the fence wholesale:
`ord_{3^r}(2) = 2·3^{r−1}` kills all folding once `2·3^{r−1} > 2S`.

**The Ostrowski mis-aim datum (fences the dual's literature home).**
At every measured row the continued-fraction-convergent frequencies
carry ≤ 1.6% of the honest Fourier error: the three-distance/Ostrowski
shelf addresses the Archimedean axis while the mass here is 2-adic — the
joint object is the repulsion lattice already displayed above, not a
new one. Beatty-dual literature rows, assessed: Bourgain
prescribed-binary-digits (per-position restrictions at small density;
statement via Maynard's survey arXiv:1910.13402 Thm 2.2;
primary UNVERIFIED-AT-SOURCE); Swaenepoel PLMS 2020 (explicit
all-bases per-position; UNVERIFIED-AT-SOURCE); Chow–Varjú–Yu
arXiv:2402.18395 (missing-digit Fourier ℓ1 dimension,
averaged-over-conductor — not per-row); the Spiegelhofer and
Drmota–Müllner–Spiegelhofer Beatty-digit line (single-functional
equidistribution direction — no constant-factor uppers; CF-hypothesis
uniformity failure at this family). Source-visible degeneracy note:
Maynard's [[../library/maynard_2016_primes_restricted_digits/lemma_10_1|Lemma 10.1]] hypothesis (`q_1 > 1`, `(q_1, 10) = 1`) is empty
at base-power moduli. The four verdicts above stand untouched.

The linked extraction covers the held v2 statement and its immediate definitions
(printed p. 33; definitions pp. 1, 5–6), with claims checked and proof unread.
It does not assess the exclusion recorded here.
