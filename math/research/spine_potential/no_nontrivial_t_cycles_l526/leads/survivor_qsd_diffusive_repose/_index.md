---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/survivor_qsd_diffusive_repose
desc: |
  Survivor conditioning IS quasi-stationarity: the tilt centers the
  log-multiplier at exactly zero, the conditioned mod-p walk mixes
  within `O(log p)` crossings on every computed prime (`10^2` to
  `10^6`), and the uniform-spectral-gap question is open. Open lemma
  re-posed as statement (R): cone-tilted equidistribution
  P_cone(p | N(U)) <= C/p at lags above a fixed multiple of `log2 p`,
  uniform outside an unconditionally Mertens-thin set, plus the
  centered-multiplier block-Doeblin lemma — a named bridge obligation,
  never a citation. Tier 0.
tags: []
sources: []
research_state: ready
review_status: reviewed
last_reviewed: 2026-10-03
created: 2026-08-05T12:00:00Z
updated: 2026-10-03T06:29:28Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/survivor_qsd_diffusive_repose

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/survivor_qsd_diffusive_repose/evidence/_index|evidence/]]: Evidence attached to the survivor_qsd_diffusive_repose lead: the lead
has no evidence programs, assets or outputs; this tree holds the
records of its first blind review, dated 2026-10-03, under verify/.

***

A re-posing of the
survivor-conditioned mixing half of the moving-conductor decay
obligation, delivering the refine that
[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/mcld_start_moment_stratification/_index|mcld_start_moment_stratification]]
licenses: survivor conditioning is quasi-stationarity; the diffusive
null and the retirement of the uniform-spectral-gap demand that this
paragraph once asserted are withdrawn (see the centering section as
corrected on 2026-10-03: the walk mixes within about `0.30 log2 p + 1`
crossings and the uniform-gap question is open). The decisive recorded
measurements are inlined below;
their generating probe was float sanity-only (kernel verified against
ord-folding, row sums, and the theta table) and is not carried — the
exact re-run is the posed first act.

## The centering identity and the QSD reading

Conditioning the mod-p walk on crossing survival is conditioning a
sub-Markov kernel on non-absorption — survivor conditioning IS
quasi-stationarity for the per-crossing kernel
`y -> 3^s 2^(-(s+d)) y + 1 - 2^(-d)` on `Z/p` in the coordinate
`y = x + 1` (equivalently `x -> (3^s (x + 1) - 2^s) / 2^(s+d)`), one
step per block `1^s 0^d`, killed at `y = 0`, under i.i.d. letters with
`P(one) = log_3 2`, and the machinery of that field applies whole. The
associated tilt centers the log-multiplier at exactly zero: the cycle
equation itself is the centering identity (verified to 8.9e-23 in the
recorded probe). For this kernel, exact iteration on every prime tried
from `10^2` to `10^6` gives total-variation mixing within about
`0.30 log2 p + 1` crossings (about `1.1 log2 p + 3` letters), the same
time for the conditioned law to reach its quasi-stationary
distribution, and a second eigenvalue modulus between 0.71 and 0.74 per
letter up to `p = 8191` and between 0.31 and 0.40 per crossing on every
prime in `[100, 1300]`; no `(log p)^2` scaling appears, and
Hildebrand's diffusive mechanism does not apply because the multiplier
group `<2, 3>` has rank two. Whether a spectral gap uniform in `p` holds
for all `p` is open. Separately, the Renyi-2 ceiling of 1.118 bits per
odd step means a gap could not carry the door's bits anyway. The demand
that survives is equidistribution of `N(U)` modulo `p` at lags of order
`log p`, uniform in `p` outside a thin set.

## Statement (R), the open lemma re-posed

Cone-tilted equidistribution: `P_cone(p | N(U)) <= C/p` for every block
of at least `c_0 log2 p` crossings, `c_0` an absolute constant (the N2
fence is `(log2 p - 1)/log2 3` letters, about `0.40 log2 p` ones; on
the window that starts there the bound fails with every uniform `C`:
`p P = 11.32` at `p = 5227`, lag 4; 8.57 at `p = 10211`, lag 5; 8.31 at
`p = 587`, lag 3; 7.42 at `p = 66499`, lag 4; 6.47 at `p = 467`, lag 3;
all but 10211 of full order `ord_p(2) = p - 1`), uniform outside an
UNCONDITIONALLY Mertens-thin set `E_delta`, the primes with
`ord_p(2) <= (log2 p)^(1+delta)`, a set of convergent reciprocal sum by
the divisor count of `2^d - 1` (Baker-free, by a divisor-count lemma).
The 1/p null is a theorem-shape of the QSD skew-product pose, not a
heuristic: the recorded probe found `p(1 - lambda_1) = 1.00` at 14 of
14 primes, which the page does not name, for the per-crossing kernel
killed at `y = 0`, by
the identity `lambda_1 = 1 - sum_{y != 0} alpha(y) P(y, 0)` with
`alpha` near uniform; the per-letter and per-odd-step kernels at the
same site have `P(0, 0) = log_3 2` and give
`p(1 - lambda_1) -> 1 - log_3 2`, and the lag-1 conditioned zeros
recorded on the sibling lead are predicted by it as the large-ord_p(2)
adjacent-collision channel. Bridge/local-limit pinning makes per-block
statements provable against tilted i.i.d. — factor `1 + O(10^-17)` at
middle-lag scales against `K ~ 2.06e20`.

## Posed sub-problem and the named bridge obligation

Prove (R) plus the centered-multiplier block-Doeblin lemma powering the
Champagnat-Villemonais (A1)/(A2) import
([[../library/champagnat_villemonais_2016/theorem_2_1|Theorem 2.1, (i) ⇒ (iv) with the explicit bound (2.3)]])
— uniform QSD convergence at horizon `C log p`, all p outside
`E_delta`. Landing delivers the stratified start-side law
`P_x(log2 L_r <= y r) <= 2^(-g(y) r)` modulo the smooth-moduli
multiplicity input (the sibling's named hole) and the divisor-sum
assembly. Citation verified at statement level against the held arXiv
v1 and v2: Champagnat–Villemonais, PTRF 164 (2016)
(`library/champagnat_villemonais_2016`). Not held and not verified: the
Champagnat–Villemonais EJP 28 (2023) paper and Eberhard–Varjú, PTRF 179
(2021); no Hildebrand paper is held. Cautions from the card: the labels
(A1)/(A2) and Theorems 1.1 and 2.1 are verified in arXiv v1 and v2
only, the PTRF print unverified (v1's Theorem 2.1 ends "if either (A) or
(A′)" where v2 keeps "(A′)"; v2 adds the exponential-uniform clause
after (1.1); display numbers (2.4)/(2.5) differ); the paper's process is
continuous-time (t ≥ 0) while the object here is a discrete-time chain,
with no discrete-time restatement in the pages read; and "EJP 28 (2023)"
is a different Champagnat–Villemonais paper, not carded. The bridge
obligation is named and
stated: block-Doeblin for random UNBOUNDED multipliers has no published
citation — it must be proved, never cited.

## First act: the exact triple probe, decision criteria stated

All exact arithmetic (exact on the index maps and the untilted law; the
tilted weights in certified high precision, `log_3 2` being
irrational), superseding the float-only recorded probe: (a)
tilted-vs-untilted mixing times at `p ~ 1e3..1e5`, both linear in
`log p` on the computed range (14, 17, 21 letters against 13, 16, 19;
5, 5, 6 crossings against 4, 5, 6); (b) exact-rational sub-Markov
eigendata at the sibling lead's twelve primes against the theta_p
formula and the ord-anatomy of the lag-1 zeros; (c) tilted-word
enumeration of `p * P_cone(p | N(U_n))` across the middle window at
`p <= 200`, with controls at primes whose pre-mixing excess is large
(`p = 5227`, `587`, `66499`); `p = 127` shows no excess (window maximum
1.116 at lag 3) and is not a control for (R).

## Where the landing aims (the merged bar's re-shape)

Under
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/mcld_program|mcld_program]]'s
bar, above `r_2` no inverse-lcm moment enters clause 2 at all —
emptiness, not smallness, is the demand — so the stratified start-side
law is NOT a bar clause. Its live consumers are: (a) the `r < r_2`
statewise fallback (the bar's paired zero-mode + signed nonzero-mode
partition — the QSD state machinery is a candidate `O(poly(r))`
partition), and (b) clause 2's demand `E_r = empty`, which a tail bound
uniform over `X_r` at the criterion's threshold closes outright by
counting: `|X_r| < 2^72` and `r_2 = 55775811604430667560` give
`#E_r <= 2^(72 - g(y) r_2) < 1` for every `g(y) > 72/r_2`, so the
stratified law, once proved at
`y = (2A - K)/r_2 - 1 - log2 3 = 5.4150...` (the
all-`s_nu = d_nu = 1` worst case), is a clause-2 discharge, as the
door's Frontier states. Any survey question posed from this lead aims
at those two consumers, never at the retired moment clause.

## Lens

Sign-site: `N(U)`, the image of -1 (the hole at x = -1 verbatim). Twin:
the algebra is symmetric at x - 1 — an estimation layer, licensed: the
assembly consumes T, and no exclusion is claimed by this flank alone.
Conditionality: none — nothing here rides the universal ladder.

## Current review

The page as it stood on 2026-10-03 was reviewed blind, from an
extraction of this page kept outside the repository, by an independent
reviewer charged with refutation and then by a distinct grader; this is
the lead's first review, and the records are
[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/survivor_qsd_diffusive_repose/evidence/verify/review|review]]
and
[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/survivor_qsd_diffusive_repose/evidence/verify/review_grade|review_grade]],
whose outcome is review status reviewed and research state ready.
Refutation-failed: the centering constant 8.9e-23, read as the corner
cell's `Delta/2^A`, the tilt's centering being exact by the definition
of `log_3 2`; the Renyi-2 ceiling of 1.118 bits per odd step; the 1/p
null for the Perron root of the per-crossing kernel killed at `y = 0`;
the lag-1 adjacent-collision channel; the reading of the bar's clause 2
(emptiness, not smallness, so the stratified start-side law is not a
bar clause); the citation reading of Theorem 2.1 and the cautions from
the card; and the Lens's sign-site and twin sentences.
Refuted-as-stated, for the walk of `N(U)` modulo `p`: the diffusive
Theta((log p)^2) mixing claim and the ruling that a gap uniform in `p`
is false-shaped, since exact iteration mixes within about
`0.30 log2 p + 1` crossings on every prime tried from `10^2` to `10^6`;
statement (R) with a constant uniform in `p` on its stated window,
together with the deterministic fence's units; the equidistribution
horizon `(log2 p)^2`; the first act's premise that the tilted law mixes
in `(log p)^2` against `log p`; the planted control at `p = 127`, which
shows no excess; two of the three citations said to be verified at
statement level, neither held in the tree; and the sentence that tail
bounds cannot deliver emptiness, refuted by counting against the bar's
certified `|X_r| < 2^72`. Proof absent, statement unresolved: the
sentence that landing delivers the stratified start-side law. Not
mathematical claims: the framework sentence that survivor conditioning
is quasi-stationarity, the inference from the Renyi-2 ceiling to the
bar's quantity, the thin set `E_delta` as the page left it undefined,
the bridge pinning, the posed problem, the literature absence for
block-Doeblin with unbounded multipliers, leg (b) of the first act, and
the `O(poly(r))` partition proposal. The grade found that the review's
per-crossing kernel dropped the halvings' action on the state,
recomputed every per-crossing figure on the corrected kernel
`y -> 3^s 2^(-(s+d)) y + 1 - 2^(-d)`, and found every verdict's
direction unchanged; the grade's figures supersede the review's where
the two differ. The nine required corrections are landed above in the
grade's exact text, and they are the places where the current text
differs from the reviewed text: the `desc`; the kernel named in the
first sentence of the centering section and that section's mixing and
horizon sentences; the window and the definition of `E_delta` in
statement (R) and its Perron-root sentence; the horizon and the
citation sentences of the posed sub-problem; the arithmetic
qualification, leg (a) and the controls of the first act; and sentence
(b) of the landing section. The suggested corrections are not landed.
Two integrator edits outside the grade's text were made on 2026-10-03 so
that the page does not contradict itself: the opening paragraph's
restatement of the diffusive null and the false-shaped ruling is
withdrawn with a pointer to the corrected section, and the Perron-root
sentence says that the fourteen primes are not named on the page, where
the review asked for them to be listed.
No tier is assigned and no claim's status changes by this review; a
lead carries no tier, and no theory page names this lead, so no claim
relies on any of its statements.
