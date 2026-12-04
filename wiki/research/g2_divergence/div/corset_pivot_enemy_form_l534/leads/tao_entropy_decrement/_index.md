---
name: research/g2_divergence/div/corset_pivot_enemy_form_l534/leads/tao_entropy_decrement
desc: |-
  Open lead: Tao's entropy decrement argument (Forum Math. Pi 2016)
  is a published non-counting cross-scale mechanism of exactly the
  type this claim's capacity-honesty leg demands -- persistent
  correlation priced as a telescoping mutual-information cost,
  forcing sparse scales of near-independence with no counting
  ceiling. The budget half of the argument transfers to one orbit,
  and L31 frames the single-orbit entropy ledger; the per-scale
  cost has no source in-tree: the return-gap pin (L341/L338)
  prices an entry in pinned 2-adic bits, which is not yet a cost
  in the ledger's currency. Tier-0 lead material.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-12-04T04:03:30Z
---

# research/g2_divergence/div/corset_pivot_enemy_form_l534/leads/tao_entropy_decrement

[[research/g2_divergence/div/corset_pivot_enemy_form_l534/leads/_index|..]]

***

**Status: open.** Recorded by its author; tier 0. A literature lead: the
published mechanism below enters as tier-0 context — it calibrates a
construction, it verifies nothing, and nothing on this page moves any
standing.

**Where it points.** This claim names the missing object exactly. Clause (a)
puts infinite actual run mass below every fixed slope `a in (0, 2/3)`; the
capacity fence shows counting cannot close it —
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330(b)'s up-entry
count ceiling `U_j <= 2^{j-1}/3 + 4`]], inserted at slope `1/3`, leaves the
divergent envelope `j/18 + O(1)` per block — and the roadmap's open item asks
for a non-counting cross-scale mechanism that forces entry sparsity, with no
packing-only continuation licensed. Tao's entropy decrement argument is a
published mechanism of precisely that type: it converts persistent
correlation between a sequence and its residue/shift data across scales into
a telescoping mutual-information cost that cannot be paid at every scale,
forcing a sparse set of scales of near-independence — no per-scale counting
ceiling anywhere in the argument. The sparsity is forced by an information
ledger *across* scales, which is exactly the shape the capacity-honesty leg
says any closure of the enemy form must take.

**The published mechanism.** T. Tao, *The logarithmically averaged Chowla
and Elliott conjectures for two-point correlations*, Forum of Mathematics,
Pi 4 (2016), e8 (arXiv:1509.05422) — Section 3, the entropy decrement
argument: if the studied sequence correlates with its conditioning data at
every scale of an increasing sequence of scales, each scale's correlation
costs a quantum of mutual information between window words and the
conditioning data; the quanta telescope, the total entropy budget is finite
per scale, and the divergence of the harmonic-type sum over scales makes the
bill unpayable — so scales of near-independence must recur. Its refinement,
T. Tao and J. Teräväinen, *The structure of logarithmically averaged
correlations of multiplicative functions, with applications to the Chowla
and Elliott conjectures*, Duke Mathematical Journal 168 (2019), sharpens the
same bookkeeping. Tier-0 context: a published mechanism shape, read here as
the design for a construction that does not yet exist in this tree.

**Release-manuscript note.** A second published-form mechanism,
this one reaching every scale: *Ordinary two-point correlations of
multiplicative functions*, OpenAI Math Release preprint, September 24, 2026,
at <https://github.com/openai/math> under
`preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026`
-- an unrefereed manuscript that the library holds, with its claims checked
and no proof verified
([[../library/openai_2026_ordinary_two_point_correlations_multiplicative_functions/_index|the card of the manuscript, which has a page for each of Theorem 1.1 and Theorem 1.2]]);
the statements below are on its pages 3-6, and those of the two theorems
agree with the card's pages. Its
Theorem 1.1 (page 3) claims an absolute `c > 0` such that for fixed integers
`a_1, a_2 >= 1` and `b_1, b_2 >= 0` with `a_1 b_2 - a_2 b_1 != 0`,
`|sum_{n <= X} lambda(a_1 n + b_1) lambda(a_2 n + b_2)| <= C X / (log X)^c`
for every real `X >= 3`, with `C` depending on the forms and, the paper says,
not necessarily effective: the ordinary (unweighted) two-point Chowla
statement with a power-of-logarithm saving at every cutoff, where the
log-averaged argument above, and its ordinary-average descendants as the
manuscript's own survey records them (page 5), give cancellation only
outside a set of scales of logarithmic density zero. Theorem 1.2 (page 4) is
the binary corrected Elliott statement for ordinary averages: for
multiplicative `f_1, f_2` into the closed unit disc with at least one
uniformly nonpretentious (its pretentious distance to every fixed
`chi(n) n^{it}`, `|t| <= N`, tends to infinity with `N`),
`(1/N) sum_{n <= N} f_1(n + h_1) f_2(n + h_2) -> 0` for fixed distinct
`h_1, h_2`; no rate is claimed. The mechanism is not an entropy ledger: both
arguments begin with multiplicative dilations, comparing the correlations at
`n, n + h` with those at `dn, d(n + h)` to build a graph on the integers with
edge displacement `hd`, and bound the resulting graph operator by
closed-walk (trace) estimates with arithmetic cancellation along prohibited
paths; the quantitative route also uses bounded independence for Boolean
circuits (Braverman's theorem) to replace the proof's residue tests by
independent residues (Section 1.2, pages 5-6). For this lead it is
literature context only, and it sharpens the fence below rather than
loosening it: the every-scale conclusion shows that sparse scales of
near-independence are not the ceiling of the published genre, but the input
it leans on -- the dilation `n -> dn`, which transports the correlation
between scales and makes the divisor graph -- is exactly the multiplicative
transport the fence says Collatz orbit data lacks. No import and no standing
change: the card checks the manuscript's claims and verifies none of its
proofs.

**What it rests on.** Two in-tree records bear on an adaptation:

- **Entries are expensive in pinned 2-adic bits.**
  [[theory/g2_divergence/div/L341_spray_window_census/_index|L341's census core:
  the pin `2^{E+1} > 3^g` and word rigidity — same-word exits congruent mod
  `2^E`, per-word count `<= 2^{max(j-E,0)} + 1`]], with its in-run
  sharpening
  [[theory/g2_divergence/div/L338_two_sided_cylinder_calculus/_index|L338(b): every
  dwell-`L` run's letter sum obeys the return-gap pin `2^{E+1} > 3^{L-1}`,
  hence `E >= E_dyn(L) >= floor((L-1) log2 3)`, with same-exact-word entries
  of `B_j` congruent mod `2^E` and at most one entry per word once
  `L >= L**(j) ~ log_3(2) j ~ 0.63 j`]], prices each dwell-`L` block entry
  at `E_dyn(L)` bits of pinned 2-adic data — reaching full block pinning at
  the unique-rep threshold. This prices an entry in 2-adic bits. It is not
  yet a cost in the ledger's own currency: see the fence below.
- **A frame in which the ledger can be posed.**
  [[theory/wall/foundations/L31_divergent_boundary_conditions/_index|L31's
  empirical-limit measures — the weak-* limit frame of a single divergent
  orbit, with odd-mass pinned to `[log 2/log 6, 1/2]`]] is the in-tree
  object against which the entropy of a divergent orbit's window words at
  scale `j` is a defined quantity, so a cross-scale mutual-information
  ledger for one orbit can be written down at all.

**Fence, carried.** A decrement argument has two halves, and only one of
them is missing here.

- **The budget half transfers to one orbit.** Let `t` be uniform on a long
  interval of times of one orbit, `W_L(t)` its next `L` parity letters, and
  `Q_j(t) = x_t mod m_j` for nested odd moduli `m_1 | m_2 | ...`. Modulo an
  odd `m`, `x_(t+1)` is `x_t / 2` or `(3 x_t + 1) / 2`, so `Q_j(t + a)` is a
  function of `Q_j(t)` and the letters between. Additivity of conditional
  entropy, and the near invariance of the law of `t` under shifts, then
  give, for dyadic lengths `L_j`, that the sum over `j` of
  `I(Q_j; W_(L_j) | Q_(j-1)) / L_j` is at most `log 2 + o(1)`. Nothing
  multiplicative is used: one deterministic sequence and a uniform time are
  enough. Residues modulo powers of 2 are not admissible data, since
  `x_(t+1) mod 2^k` needs `x_t mod 2^(k+1)`.
- **The cost half has no source.** A contradiction needs
  `I(Q_j; W_(L_j) | Q_(j-1)) >= c L_j / l_j` along scales with
  `sum 1/l_j` divergent. In the published argument multiplicativity
  supplies it: the dilation `n -> pn` turns a correlation at the scale `p`
  into information between the word and `n mod p`. No Collatz source is
  recorded in this tree. The return-gap pin is not one as it stands. The
  bound `2^(E+1) > 3^g` restricts which words occur, which lowers the
  entropy of the words and raises no conditional information. And "same
  word, exits congruent mod `2^E`" is the bijection between parity words
  and residues modulo powers of 2, which are the inadmissible data. The
  pin would have to be turned into information about a residue at an odd
  modulus. Only the class 0 modulo 3 is known to be avoided, and
  `x_t mod 3^k` is a function of the letters back to the `k`-th last odd
  step; so with powers of 3 the cost is a correlation between the past and
  the future of the parity word itself.

**One outside argument with the same split.** An unrefereed manuscript
of the OpenAI mathematics release, on walks with bounded steps through
the Gaussian primes, runs the budget half on one fixed deterministic
walk, with no law on the walk, a uniform offset in time and no
dilation, and takes its cost half from the walk's confinement to a
sieved set, where at many primes the walk must avoid the class 0. That
is the split stated above, and it supplies no cost here, since the
class 0 modulo 3 is the only class a Collatz orbit is known to avoid;
[[research/spine_potential/reaching_one_iff_kills_l315/outside_surveys_given_start_counts|a survey of that release, which read the manuscript in its main sections and checked no proof, has the comparison]].

This lead asserts the shape match, the frame of L31 and this narrowed
fence, and nothing more.

**What the record lacks.** The corpus's Tao mechanism-reconstruction
presence is the b2 Tao-grade cluster centered on
[[theory/g2_divergence/b2/L434_tao_consumption_map/_index|L434,
the object-by-object consumption map of the almost-all-orbits paper's
almost-bounded-values mechanism against L433's axioms]] (with L433's axioms
and the L435/L437 grade rows), plus
[[theory/wall/wallb/d4_d5/L302_tao_mechanism/_index|L302, which reconstructs the
same paper's decrease as the M1-M5 mechanism and classifies it]] (its row is
marked stale) — all a
different paper and a different mechanism (Fourier-analytic transport of
Syracuse phase laws, not an entropy ledger), and none of it cites the
decrement. On the shelves, [[../library/tao_2019_almost_all_orbits/_index|the collatz
analytic shelf records the almost-all-orbits paper]] but no
entropy-decrement card, and [[../library/number_theory|the number_theory
shelf — exponential sums only — has no home for it either]].

**Chains toward.** Any entry-sparsity output of shape
`R_j = O(2^j / (j (log2 j)^{2+eps}))` pays
[[theory/g2_divergence/div/L547_logarithmic_corset/_index|L547(e), the sharpened
closing cap, whose fence names `R_j` as the sole open residual]] and
delivers the reciprocal-sum floor on that orbit directly. The floor itself is
already supplied on every divergent orbit by
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683]] (proved, tier 0,
kernel-checked), so such a bound would give it a second route, not its last
open leg. The spray residual (S) is framed by
[[theory/g2_divergence/L565_ks_mass_closing_composite/_index|L565, kill(S)'s
closing shape -- refuted as stated and re-scoped in place to a conditional
cashing lemma under five named financing hypotheses, with no DIV-face
closure asserted]]; on the spine,
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528, the G2'
top-density kill (open), marks its KS-mass DIV-face door superseded, the DIV
face closing instead on L683 composed with L325(e)]]. Navigation only; every
cited row enters at the standing its own page carries.

**What would upgrade it.** Three steps, in order. (i) Acquire the paper
(and the Duke refinement) onto the shelf with a card read against this
claim's enemy form — either the decrement's correlation input has a
statable orbit analog or the obstruction is recorded here and the lead
graves citing it. (ii) A worked toy:
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30's golden-mean
conjugacy — the charter map on `Z_2` conjugate to the golden-mean subshift
via the parity itinerary]] supplies the frame for a first checkable rung, a
decrement ledger on golden-mean window words with a pin-shaped conditioning
cost; L30's own quarantine is carried — the shift-side Markov measure is
bookkeeping, and the toy calibrates the ledger's shape without certifying
anything pointwise. (iii) The real object: an in-tree lemma adapting the
decrement to the empirical window-word measures of a single divergent orbit
in L31's frame, with a per-scale cost at odd moduli, which the return-gap
pin does not yet supply, whose conclusion is an entry-sparsity bound of
the closing-cap shape. Any
such lemma files as its own claim; this lead only navigates to it.
