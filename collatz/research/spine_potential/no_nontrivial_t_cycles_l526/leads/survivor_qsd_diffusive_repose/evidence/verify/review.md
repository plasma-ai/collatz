---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/survivor_qsd_diffusive_repose/evidence/verify/review
title: Review record for the survivor_qsd_diffusive_repose lead
desc: |
  First independent refutation-charge review of the lead, from a blind
  extraction frozen on 2026-10-03. For the per-crossing walk of N(U)
  modulo p the diffusive Theta((log p)^2) mixing claim, the "no spectral
  gap uniform in p" reading, the planted control at p = 127 and the
  sentence "tail bounds do not deliver emptiness" are refuted-as-stated;
  the centering constant 8.9e-23, the Renyi-2 ceiling 1.1176... bits and
  the 1/p null for the Perron root reproduce; statement (R) fails with any
  uniform constant on its stated window and survives only above a
  multiple of the logarithmic mixing time.
tags: []
sources: []
created: 2026-10-03T05:40:30Z
updated: 2026-10-03T05:40:30Z
---

# Review record for the survivor_qsd_diffusive_repose lead

***

## Subject and independence

- **Reviewer.** Independent reviewer in a fresh context (model: Claude
  Fable 5.1), given only this assignment under the refutation charge; not
  an author, collaborator or consumer of the lead or of its sibling leads.
- **Paths and date.** The tree as it stood on 2026-10-03 (UTC), examined
  on 2026-10-03. The subject is a blind extraction kept outside the
  repository and frozen on 2026-10-03: the lead page
  `collatz/research/spine_potential/no_nontrivial_t_cycles_l526/leads/survivor_qsd_diffusive_repose/_index.md`
  with its review-status fields, review-reporting sections and
  review-report sentences removed. No evidence-index extraction exists
  because the lead folder holds no `evidence/` programs, assets or
  outputs on that date; every number on the page is quoted from a probe
  the page itself says is not carried, so nothing could be rerun from the
  tree. The live lead page was not opened.
- **Read set and depth (tree of 2026-10-03).** The extraction, in full.
  The MCLD door page `collatz/research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/mcld_program.md`, the Object through the Evidence section (the mathematics; the frontmatter status field, the per-result rung lines, the verification-debt section and the roadmap were skipped).
  The crossing-collision door page `collatz/research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/universal_crossing_collision.md`, the Setting, N1 through N9 and the Evidence section (rung lines filtered; the verification-debt and literature sections not opened beyond a name search that returned one line on N7(iii)).
  The door index `collatz/research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/_index.md`, in full apart from the frontmatter status field.
  The collection index `collatz/research/spine_potential/no_nontrivial_t_cycles_l526/_index.md`, the body prose, and the lead's own generated row in the leads index `collatz/research/spine_potential/no_nontrivial_t_cycles_l526/leads/_index.md`.
  The target card `collatz/theory/spine_potential/L526_no_nontrivial_t_cycles/_index.md`, the statement field and the body before the roadmap, with the status, tier and Lean fields filtered.
  The library page `collatz/library/champagnat_villemonais_2016/theorem_2_1.md` in full, the source card `collatz/library/champagnat_villemonais_2016/_index.md` at lines 67–153 (the digest and version notes), and the two held conversions `collatz/library/champagnat_villemonais_2016/champagnat_villemonais_2016_arxiv_v1.md` and `collatz/library/champagnat_villemonais_2016/champagnat_villemonais_2016_arxiv_v2.md` at the closing sentence of Theorem 2.1 and at the lines a search for the time parameter and the words "discrete" and "continuous" returned.
  The frontiers map `collatz/research/frontiers.md` at lines 204–212 (the moving-conductor horn).
  The library listing, searched for cards on Hildebrand, Chung, Diaconis, Graham, Eberhard and Varjú: none is held (the Varjú cards are `bourgain_varju_2010_expansion_sld`, `salehi_golsefidy_varju_2012_expansion_perfect_groups` and `varju_2016_bernoulli_convolutions`).
  The model record `collatz/research/g2_divergence/coset_minimum_reduction_l568/leads/ladder_step_closure/evidence/verify/report.md` at lines 1–40 and its heading list, for the shape of this record only.
  The sibling lead `mcld_start_moment_stratification` was not opened: it lies outside the commissioned read set, so the lead's quotations of it are not checked for fidelity here, only for their mathematics.
- **Exposures (standing or verdict text met and skipped).** (1) The
  extraction's `desc` ends in "Tier 0." and its body opens with a
  "Standing: author-recorded, tier 0" paragraph; the standing words were
  skipped, and only that paragraph's statement that the generating probe
  is not carried was used, a fact the folder listing confirms. (2) The
  MCLD door page carries a frontmatter `status: open`, a "Tier: 0
  (author-recorded)" line and a rung line per result. (3) The
  crossing-collision door page carries the same tier line and rung lines.
  (4) The corner_window index carries `status: open`, a "Status: open"
  paragraph recounting a verification report of 2026-07-31, a
  refuted-as-stated depth-91 bound and a refutation-failed review of its
  relative_phase_wall page, generated rows reading "Tier 0, rungs per
  result", and amendment text with standing words for other pages. (5)
  The L526 card's "Standing. Open" paragraph. (6) The frontiers page: a
  search listing showed the phrase "at claims-checked standing" and link
  names of two L620 assessments. (7) The model record's bold-line listing
  showed the fragment "Three attacks succeeded" from its own Subject B.
  (8) The two library pages carry source read-status lines and a hook
  paragraph that describes this lead's citation practice. None of these
  concerns this lead's mathematics; the attacks below were set by the
  lead's text and the door pages' definitions, and nothing in this record
  derives from the skipped text.
- **History.** This record is from a blind extraction of the lead page
  frozen on 2026-10-03 and kept outside the repository; this is the
  lead's first independent review, and no earlier review record of it was
  read.
- **Scope.** A focused review of a research lead: no claim tier is at
  stake and no ledger row is consumed as a premise. The verdict words are
  those of the verification law, written in full. The lead names its
  kernel nowhere; the reviewer's model of it is stated next and every
  computational verdict is relative to that model.

## The walk the review uses

The crossing-collision page's N1 writes `N(U) = S(U) + 2^n - 3^f` for the
block word `U` (length `n`, `f` ones) between two odd endpoints and
identifies `N(U)/2^n` with the image of `-1` under the block map. In the
coordinate `y = x + 1`, started at `y = 0`, a one-letter acts as
`y -> 3y/2` and a zero-letter as `y -> (y + 1)/2` on `Z/p`, and
`p | N(U)` iff `y_n = 0`. A block `1^s 0^d` (one maximal run of `s` ones
followed by `d` zeros) therefore acts as

    y  ->  (3/2)^s y + (1 - 2^(-d))        (mod p),

and the walk observed once per crossing is the per-crossing kernel. Under
i.i.d. letters with `P(one) = rho`, the run lengths are independent with
`P(s) = rho^(s-1)(1 - rho)` and `P(d) = (1 - rho)^(d-1) rho`; the cone
tilt is `rho* = log_3 2 = 0.63092...`, the untilted law `rho = 1/2`. The
state `y = 0` is fixed by a one-letter (N2's degenerate word `1^f` has
`N(U) = 0`), so the per-letter and per-odd-step kernels have self-loop
probability `rho*` at the absorbing state, while the per-crossing kernel
leaves `0` unless `ord_p(2) | d`. The lead's recorded figure
`p(1 - lambda_1) = 1.00` is consistent only with the per-crossing kernel
(S7), which is the one used below.

## Statements and verdicts

**S1 — "Conditioning the mod-p walk on crossing survival is conditioning
a sub-Markov kernel on non-absorption — survivor conditioning IS
quasi-stationarity" (section "The centering identity and the QSD
reading").** Verdict: not a mathematical claim. It names a framework. Two
precisions the page omits: the law conditioned on survival to a finite
horizon is not the quasi-stationary distribution but converges to it (the
Yaglom limit), and for the per-crossing kernel killed at `y = 0` that
limit exists and is unique by Perron–Frobenius on the nonzero states (the
power iteration of Notes converged at every prime tried). The page never
defines the kernel it conditions; see Required corrections.

**S2 — "The associated tilt centers the log-multiplier at exactly zero:
the cycle equation itself is the centering identity (verified to 8.9e-23
in the recorded probe)" (same section).** Verdict: refutation-failed,
with a precision caveat. At `rho* = log_3 2` the per-letter mean
log-multiplier `rho ln 3 - ln 2` vanishes identically, so "exactly zero"
holds for the tilt by definition. For the corner cell
(`K = 205632218873398596256`, `A = 325919355854421968365`) the letter
frequency `K/A` differs from `rho*` by `-2.48...e-43`, and the total
log-multiplier of the cell word is `ln(3^K/2^A) = ln(1 - Delta/2^A)` with
`Delta/2^A = 1 - 3^K/2^A = 8.9007...e-23`. The recorded 8.9e-23 is
therefore exactly `Delta/2^A`, reproduced in 60-digit arithmetic; it is
not a floating-point residual, and the cell's centering is to that
amount, not to zero.

**S3 — "A centered multiplier walk mod p has no spectral gap uniform in
p — its mixing is diffusive, in Hildebrand's Theta((log p)^2) class"
(same section; also the `desc`: "the conditioned mod-p walk is diffusive
(Theta((log p)^2))").** Verdict: refuted-as-stated for the walk of
`N(U)` modulo `p`. Exact kernel iteration under the tilt gives
total-variation mixing times (distance 1/4 from uniform, start `y = 1/2`
per letter or `y = 0` per crossing) of 10, 14, 17, 21 and 25 letters at
`p = 101, 1009, 10007, 100003, 1000003`, against `(log2 p)^2 = 44.3,
99.6, 176.6, 275.9, 397.3`; per crossing 4, 6, 6, 7, 8 against a
diffusive horizon of 11, 24, 42, 65, 93 crossings. The growth is linear
in `log2 p` (about 1.1 letters, or 0.30 crossings, per bit) and the ratio
to `log2 p` falls with `p`. The survival-conditioned law reaches the
quasi-stationary distribution at the same time as the unconditioned law
reaches uniform (equal at every prime where both were computed, letters
to `p = 3011`, crossings to `p = 131071`). The second eigenvalue modulus
of the per-letter kernel is 0.7143, 0.7367, 0.7224, 0.7377, 0.7238,
0.7216 and 0.7337 at `p = 127, 199, 397, 1009, 2003, 4001, 8191`, with no
trend toward 1; the per-crossing kernel's is at most 0.6697 (at 1009) and
about 0.25 elsewhere. The Mersenne primes 127, 8191, 131071 and 524287
mix in the same time as their neighbors. The mechanism the lead borrows
does not apply: Hildebrand-type diffusive lower bounds arise when the
lift of the walk has sub-exponential height (a rank-one multiplier group
whose exponent walk is centered), so that the support modulo `p` has
size `exp(O(sqrt n))`; here the multipliers generate the rank-two group
`<2, 3>`, the block lift `3^f/2^n` has height `2^(n(1 + o(1)))`, and the
support obstruction is the entropy bound `n >= log2 p / 0.9499...`
letters, linear in `log p`. A finite computation cannot settle the
uniform-gap statement as `p -> infinity`; the point is that the lead
asserts it by analogy, the analogy's hypothesis fails, and the data to
`10^6` show its opposite. No Hildebrand paper is held in the library.

**S4 — "the sibling lead's recorded sharpener 'mixing constants uniform
in p' is FALSE-SHAPED; and it is UNNECESSARY: the Renyi-2 ceiling of
1.118 bits per odd step means a gap could not carry the door's bits
anyway" (same section).** Verdicts: the "FALSE-SHAPED" ruling is
refuted-as-stated by S3 (mixing constants uniform in `p` are what the
computation displays on every prime tried; the sibling page itself was
outside the read set, so the quotation is unchecked). The number is
refutation-failed: the collision entropy of the odd-step law
`P(a) = rho*(1 - rho*)^(a-1)` is `-log2(rho*/(2 - rho*)) = 1.1176...`
bits per odd step (0.9043... bits per letter). The inference is not a
mathematical claim as written: the ceiling is the standard lower bound on
the L2 mixing time (at least `log2 p / 1.1176...` odd steps), it is
compatible with a spectral gap uniform in `p` (which gives mixing in
`O(log p)` steps), and the page nowhere connects a modulo-`p` mixing rate
to the bar's quantity (clause 3's `N_r/|R_r| <= C Theta^r`,
`Theta < 1/46`).

**S5 — "The demand that survives is equidistribution at the diffusive
horizon, not a gap" (same section).** Verdict: refuted-as-stated in its
horizon. Equidistribution of `N(U)` modulo `p` within total variation 1/4
arrives at about `0.30 log2 p + 2` crossings; the diffusive horizon
`(log2 p)^2` letters is later by a factor that grows with `p`, from
about 2.8 (per crossing, `p` near 100) to about 16 (per letter, `p` near
`10^6`) across the computed range. The demand that survives is equidistribution at lags of order
`log p`, uniform in `p` (S6).

**S6 — Statement (R): "P_cone(p | N(U)) <= C/p on middle-lag blocks —
between the N1/N2 deterministic fence (~0.63 log2 p ones) and the
diffusive horizon ((log2 p)^2) — uniform outside an UNCONDITIONALLY
Mertens-thin set E_delta (Baker-free, by a divisor-count lemma)"
(section "Statement (R), the open lemma re-posed").** Three verdicts.
(i) The fence's units: refuted-as-stated. N2 gives `N(U) < 2^(n-f) 3^f +
2^n <= 2^(1.585 n + 1)`, so the deterministic fence is
`n > (log2 p - 1)/log2 3` letters, about `0.63 log2 p` letters and about
`0.40 log2 p` ones; `0.63 log2 p` ones (about `log2 p` letters) is the
typical-cone fence, where a cone word's `N(U)` is about `2^n` times a
polynomial factor, and it is not deterministic (ones packed at the top
beat it). (ii) (R) on the stated window with a constant `C` uniform in
`p`: refuted-as-stated for the per-crossing kernel under the i.i.d.
tilt. From `y_0 = 0`, `p * P(y_l = 0)` at lag `l` in the lead's window
reaches 16.66 at `p = 1009` (lag 3), 17.84 at `p = 1117` (lag 3), 14.40
at `p = 1279`, 13.94 at `p = 10009` (lag 5), 9.82 at `p = 383`, 8.85 at
`p = 347`, 7.47 at `p = 211` and 7.25 at `p = 97`; among the 43 primes in
`[1000, 1300)` six exceed 5 and three exceed 10, and among the 33 primes
in `[10000, 10300)` one exceeds 10. These primes have large
`ord_p(2)` (504, 1116, 639, 1668, 191, 346, 210, 48) and, for 347, 383,
1117 and 10007, large orders of 3 and of 3/2 as well, so no exceptional
set defined through multiplicative orders removes them. The excess is
confined to the part of the window before mixing: from one crossing past
the mixing time to the horizon the maximum of `p * P(y_l = 0)` is at most
2.168 over all 76 primes in the two ranges, and from `ceil(0.5 log2 p)`
crossings on it is at most 4.762 (at 1009) and otherwise at most 2.168.
(R) is therefore plausible with a small uniform `C` on lags above a fixed
multiple of `log2 p` and false, as stated, from the fence. (iii)
`E_delta`, "Mertens-thin" and the "divisor-count lemma": not a
mathematical claim as written, because `E_delta` is not defined on the
page. The natural candidate, the primes with `ord_p(2) <= p^delta`, is
sparse by the count of prime divisors of the product of `2^d - 1` over
`d <= p^delta` and needs no Baker-type input, as the lead says; but by
(ii) it is not the set on which (R) fails.

**S7 — "The 1/p null is a theorem-shape of the QSD skew-product pose,
not a heuristic: the recorded probe found p(1 - lambda_1) = 1.00 at 14 of
14 primes" (same section).** Verdict: refutation-failed for the
per-crossing kernel; the primes are unnamed. Dense eigenvalues and the
FFT iteration agree to twelve digits at `p = 127` (`lambda_1 =
0.992055267996`, `p(1 - lambda_1) = 1.0090`) and `p = 199` (1.0142);
further values are 0.9843 at 1009, 1.0005 at 8191, 0.9999 at 10007 and
1.0000 at 100003. The identity behind the null is elementary: for the
doubly stochastic kernel `P` killed at `0`, the quasi-stationary
distribution `alpha` on the nonzero states satisfies
`lambda_1 = 1 - sum_{y != 0} alpha(y) P(y, 0)`, so
`p(1 - lambda_1)` is `(1 - P(0, 0)) p/(p - 1)` when `alpha` is uniform,
with `P(0, 0) = P(ord_p(2) | d)` (0.0905 at `p = 7`, 0.0016 at 127, zero
to five places once `ord_p(2) >= 20`); the deviations of a few percent
are `alpha`'s departure from uniform near the entrance states. The
figure pins the kernel: the per-letter and per-odd-step walks at the same
site have `P(0, 0) = rho*` and give `p(1 - lambda_1) -> 1 - rho* =
0.36907...` (computed 0.3738 at 127, 0.3691 at 1000003).

**S8 — "the lag-1 conditioned zeros recorded on the sibling lead are
predicted by it as the large-ord_p(2) adjacent-collision channel" (same
section).** Verdict: refutation-failed as mathematics. The lag-1 return of
the per-crossing walk from `0` is N1's adjacent specialization
`N(1^s 0^d) = 2^s (2^d - 1)`, so `p | N` iff `ord_p(2) | d`, with
probability `rho*(1 - rho*)^(ord - 1)/(1 - (1 - rho*)^ord)`, zero to
five decimals once `ord_p(2) >= 20`. What the sibling recorded was not
read.

**S9 — "Bridge/local-limit pinning makes per-block statements provable
against tilted i.i.d. — factor 1 + O(10^-17) at middle-lag scales
against K ~ 2.06e20" (same section).** Verdict: not a mathematical claim
as written (a plan). The magnitude is consistent: a block of
`m <= (log2 p)^2 <= 276` letters at `p <= 10^5` against
`K = 205632218873398596256` gives `m/K` about `1.3e-18` and `m^2/K` about
`4e-16`; a bridge-to-i.i.d. ratio of `1 + O(m/K)` for typical blocks is
the expected shape, but no local limit theorem with an explicit error
term is on the page, and the ratio for the atypical blocks that
`p | N(U)` selects is not addressed.

**S10 — "Prove (R) plus the centered-multiplier block-Doeblin lemma
powering the Champagnat-Villemonais (A1)/(A2) import (Theorem 2.1, (i) ⇒
(iv) with the explicit bound (2.3)) — uniform QSD convergence at horizon
C (log p)^2, all p outside E_delta" (section "Posed sub-problem and the
named bridge obligation").** Verdict: not a mathematical claim (a posed
problem), with two findings. The citation reading is refutation-failed
against the held card: Theorem 2.1 lists (i) Assumption (A) and (iv)
uniform exponential total-variation convergence among six equivalent
conditions; the explicit bound (2.3), `2(1 - c_1 c_2)^floor(t/t_0)`, is
stated under (A′) in arXiv v2 ("if Assumption (A′) is satisfied") and
under "either Assumption (A) or Assumption (A′)" in v1, both confirmed on
the held conversions, and under (A) alone the same form is Theorem 1.1's
(1.2). The horizon is the wrong scale by S3 and S5: for a fixed `p` the
finite irreducible killed chain satisfies (A1) and (A2) trivially with
`p`-dependent constants, the content is uniformity of `t_0`, `c_1`, `c_2`
in `p`, and the computed mixing supports a Doeblin time `t_0 = O(log p)`,
not `C (log p)^2`.

**S11 — "Landing delivers the stratified start-side law
P_x(log2 L_r <= y r) <= 2^(-g(y) r) modulo the smooth-moduli multiplicity
input (the sibling's named hole) and the divisor-sum assembly" (same
section).** Verdict: proof absent, statement unresolved. No derivation
from (R) and the Doeblin lemma to the tail law is on the page, `g(y)` is
undefined, and two further inputs are named as holes; the sentence is a
conditional sketch.

**S12 — "Citations verified at statement level: Champagnat-Villemonais,
PTRF 164 (2016) and EJP 28 (2023); Eberhard-Varju, PTRF 179 (2021)" and
the "Cautions from the card" (same section).** Verdicts: the first
sentence is refuted-as-stated for two of its three citations. The tree
holds a card for Champagnat–Villemonais (2016) through arXiv v1 and v2
only (the print is unverified on the card); it holds no card for the EJP
28 (2023) paper, which the lead itself calls "not carded", nor for
Eberhard–Varjú, so neither can have been verified at statement level
against anything a reader of the repository can open. The cautions are
refutation-failed: the v1 and v2 closing sentences of Theorem 2.1, the
continuous-time setting (`t >= 0` throughout, discrete state spaces only
in continuous time in Section 4) and the identification of EJP 28 (2023)
as a different paper match the card and the conversions.

**S13 — "block-Doeblin for random UNBOUNDED multipliers has no published
citation — it must be proved, never cited" (same section).** Verdict: not
a mathematical claim (a literature absence not checkable from the tree).
The multipliers `(3/2)^s` are indeed unbounded in `s`.

**S14 — The first act (section "First act: the exact triple probe,
decision criteria stated").** (a) "tilted-vs-untilted mixing scaling —
(log p)^2 against log p at p ~ 1e3..1e5": the premise is
refuted-as-stated; both laws mix in time linear in `log p` (14, 17 and
21 letters tilted against 13, 16 and 19 untilted at `p` near `10^3`,
`10^4`, `10^5`; per crossing 5–6, 6 and 7 against 5, 6 and 7). (b) the
eigendata "at the sibling lead's twelve primes against the theta_p
formula": not a mathematical claim; neither the primes nor `theta_p` is
defined on the page. (c) "the planted control p = 127 where (R) must
VISIBLY fail": refuted-as-stated. At `p = 127` (`ord_127(2) = 7`) the
window maximum of `p * P(y_l = 0)` is 1.858 (lag 3), exceeded by at
least fourteen of the 76 primes from 5 to 397 (97: 7.253; 211: 7.467; 347:
8.849; 383: 9.820; 151: 4.519; 19: 3.587; 13: 3.320; 53: 3.014); the
other small-order primes show no excess either (1103: 1.118; 8191:
1.088; 131071: 1.596; 524287: 2.691). A control planted at 127 would not
detect the failure mode (R) actually has, which sits at ordinary primes
before mixing (S6).

**S15 — Section "Where the landing aims (the merged bar's re-shape)".**
The reading "above r_2 no inverse-lcm moment enters clause 2 at all —
emptiness, not smallness, is the demand — so the stratified start-side
law is NOT a bar clause" is refutation-failed against the bar's text.
The sentence "(b) clause 2's distribution question (...) which this law
ESTIMATES but cannot alone close: tail bounds do not deliver emptiness"
is refuted-as-stated by counting. The bar certifies `|X_r| < 2^72` and
`r_2 = 55775811604430667560`; the criterion
`L'_r(x) 2^(sum d_nu) 3^(sum s_nu) >= 2^(2A - K)` holds whenever
`log2 L'_r(x) >= y_crit r` with `y_crit = (2A - K)/r_2 - 1 - log2 3 =
5.4150...` at `r = r_2` (every `s_nu, d_nu >= 1`). A tail bound
`P(log2 L'_r <= y_crit r) <= 2^(-g r)` over the start population gives
`#E_r <= 2^(72 - g r_2) < 1`, hence `E_r = empty`, for every
`g > 72/r_2` (below `1.3e-18`); read for a fixed `x` the probability is 0
or 1 and the bound forces 0 directly. Either way a uniform stratified
tail at the criterion's threshold is a clause-2 discharge, which is what
the door's Frontier states ("A lawful route to `E_r = empty` must instead
prove a survivor-conditioned, uniform stratified tail"). The bar's
"emptiness, not smallness" rules out inverse-lcm moments, not uniform
tails. The proposal in (a) that "the QSD state machinery is a candidate
`O(poly(r))` partition" is not a mathematical claim.

**S16 — Section "Lens".** "Sign-site: N(U), the image of -1" and "the
algebra is symmetric at x - 1" are refutation-failed (N1 and its twin
remark). "Conditionality: none — nothing here rides the universal ladder"
is refutation-failed in its literal sense (no ladder is cited) and
misleading as a summary: the route rests on (R), the block-Doeblin lemma,
the smooth-moduli multiplicity input and the divisor-sum assembly, all
unproved (see Route standing in Notes).

## Required corrections

1. Section "The centering identity and the QSD reading", first sentence:
   after "survivor conditioning IS quasi-stationarity" insert "for the
   per-crossing kernel `y -> (3/2)^s y + 1 - 2^(-d)` on `Z/p` in the
   coordinate `y = x + 1`, one step per block `1^s 0^d`, killed at
   `y = 0`, under i.i.d. letters with `P(one) = log_3 2`".
2. Same section, replace "A centered multiplier walk mod p has no
   spectral gap uniform in p — its mixing is diffusive, in Hildebrand's
   Theta((log p)^2) class — so the sibling lead's recorded sharpener
   "mixing constants uniform in p" is FALSE-SHAPED; and it is
   UNNECESSARY:" with "For this kernel, exact iteration on every prime
   tried from `10^2` to `10^6` gives total-variation mixing within about
   `0.30 log2 p + 2` crossings, the same time for the conditioned law to
   reach its quasi-stationary distribution, and a second eigenvalue
   modulus between 0.71 and 0.74 per letter up to `p = 8191`; no
   `(log p)^2` scaling appears, and Hildebrand's diffusive mechanism does
   not apply because the multiplier group `<2, 3>` has rank two. Whether
   a spectral gap uniform in `p` holds for all `p` is open. Separately,".
3. Same section, replace "The demand that survives is equidistribution at
   the diffusive horizon, not a gap." with "The demand that survives is
   equidistribution of `N(U)` modulo `p` at lags of order `log p`,
   uniform in `p` outside a thin set."
4. The `desc`: replace "the conditioned mod-p walk is diffusive
   (Theta((log p)^2)), and the uniform-spectral-gap demand is
   false-shaped and unnecessary" with "the conditioned mod-p walk mixes
   within `O(log p)` crossings on every computed prime (`10^2` to `10^6`),
   and the uniform-spectral-gap question is open"; replace "on middle-lag
   blocks" with "at lags above a fixed multiple of `log2 p`".
5. Section "Statement (R), the open lemma re-posed", first sentence:
   replace "on middle-lag blocks — between the N1/N2 deterministic fence
   (~0.63 log2 p ones) and the diffusive horizon ((log2 p)^2) —" with
   "for every block of at least `c_0 log2 p` crossings, `c_0` an absolute
   constant (the N2 fence is `(log2 p - 1)/log2 3` letters, about
   `0.40 log2 p` ones; on the window that starts there the bound fails
   with every uniform `C`: `p P = 16.66` at `p = 1009`, lag 3; 17.84 at
   `p = 1117`; 13.94 at `p = 10009`, lag 5, all of large `ord_p(2)`),";
   and after "`E_delta`" insert its definition (the candidate is the
   primes with `ord_p(2) <= p^delta`).
6. Same section, replace "the recorded probe found `p(1 - lambda_1) =
   1.00` at 14 of 14 primes" with "the recorded probe found
   `p(1 - lambda_1) = 1.00` at 14 of 14 primes (list them) for the
   per-crossing kernel killed at `y = 0`, by the identity `lambda_1 = 1 -
   sum_{y != 0} alpha(y) P(y, 0)` with `alpha` near uniform; the
   per-letter and per-odd-step kernels at the same site have
   `P(0, 0) = log_3 2` and give `p(1 - lambda_1) -> 1 - log_3 2`".
7. Section "Posed sub-problem and the named bridge obligation", replace
   "uniform QSD convergence at horizon `C (log p)^2`" with "uniform QSD
   convergence at horizon `C log p`"; replace "Citations verified at
   statement level: Champagnat-Villemonais, PTRF 164 (2016) and EJP 28
   (2023); Eberhard-Varju, PTRF 179 (2021)." with "Citation verified at
   statement level against the held arXiv v1 and v2:
   Champagnat–Villemonais, PTRF 164 (2016)
   (`library/champagnat_villemonais_2016`). Not held and not verified:
   the Champagnat–Villemonais EJP 28 (2023) paper and Eberhard–Varjú,
   PTRF 179 (2021); no Hildebrand paper is held."
8. Section "First act", replace "(a) tilted-vs-untilted mixing scaling —
   `(log p)^2` against `log p` at `p ~ 1e3..1e5`" with "(a)
   tilted-vs-untilted mixing times at `p ~ 1e3..1e5`, both linear in
   `log p` on the computed range (14, 17, 21 letters against 13, 16, 19)";
   replace "with the planted control `p = 127` where (R) must VISIBLY
   fail" with "with controls at primes whose pre-mixing excess is large
   (`p = 1009`, `1117`, `10009`); `p = 127` shows no excess (window
   maximum 1.858 at lag 3) and is not a control for (R)".
9. Section "Where the landing aims", replace "(b) clause 2's distribution
   question (`log2 L'_r(x) + SUM d_nu + SUM s_nu log2 3` against
   `2A - K` at one band), which this law ESTIMATES but cannot alone
   close: tail bounds do not deliver emptiness." with "(b) clause 2's
   demand `E_r = empty`, which a tail bound uniform over `X_r` at the
   criterion's threshold closes outright by counting: `|X_r| < 2^72` and
   `r_2 = 55775811604430667560` give `#E_r <= 2^(72 - g(y) r_2) < 1` for
   every `g(y) > 72/r_2`, so the stratified law, once proved at
   `y = (2A - K)/r_2 - 1 - log2 3 = 5.4150...` (the
   all-`s_nu = d_nu = 1` worst case), is a clause-2 discharge, as the
   door's Frontier states."

## Suggested corrections

- Section "Lens", replace "Conditionality: none — nothing here rides the
  universal ladder." with "Conditionality: (R), the block-Doeblin lemma,
  the smooth-moduli multiplicity input and the divisor-sum assembly are
  all unproved; nothing here rides the universal ladder."
- Section "The centering identity and the QSD reading", replace "centers
  the log-multiplier at exactly zero: the cycle equation itself is the
  centering identity (verified to 8.9e-23 in the recorded probe)" with
  "centers the per-letter log-multiplier at zero for `P(one) = log_3 2`;
  the corner cell's own frequency `K/A` differs from it by `2.5e-43`, and
  its total log-multiplier is `ln(1 - Delta/2^A) = ln(1 - 8.9e-23)`, the
  recorded 8.9e-23 being `Delta/2^A`".
- Same section, after the Rényi-2 figure add "(the collision entropy of
  the odd-step law, `-log2(rho*/(2 - rho*)) = 1.1176...` bits; it bounds
  the L2 mixing time from below by `log2 p / 1.1176...` odd steps and is
  compatible with a spectral gap uniform in `p`)".
- Retain an exact probe under `evidence/`: the per-letter kernel is two
  permutations of `Z/p` and the per-crossing kernel two cyclic
  convolutions, so exact-rational iteration for `p <= 400` runs in
  seconds and would make every quoted number reproducible from the tree.
- Section "Statement (R)": name the fourteen primes of the Perron-root
  measurement and the sibling's twelve primes on this page, and define
  `theta_p`.
- If the Hildebrand attribution is kept in any form, cite the paper by
  journal and year and hold it.

## Notes

**Route standing.** Every premise the route rests on is unproved: (R)
itself, the centered-multiplier block-Doeblin lemma, the smooth-moduli
multiplicity input and the divisor-sum assembly. The route as written
does not stand on them, because its organizing claim — that the
conditioned walk is diffusive and a uniform gap is false-shaped — is
refuted for the natural kernel, and because its account of the bar
inverts the consumer: a uniform stratified tail would close clause 2 by
counting rather than merely estimate it. The lead's sound parts are the
framework (survivor conditioning as quasi-stationarity for a finite
killed kernel), the centering constant, the Rényi-2 ceiling, the `1/p`
null for the Perron root and the lag-1 channel; its live mathematical
question is (R) at a logarithmic horizon with an explicit uniform
constant, which is a Chung–Diaconis–Graham-type equidistribution
statement for a two-multiplier affine walk and remains open. No theory
claim card consumes any refuted statement here: the lead cites no claim
as a premise, L526 is its target only, and the two door pages it reads
are research pages whose standing is outside this read set; so nothing
refuted here is tier-bearing.

**Computations.** All in double precision on exact integer index maps;
the quantities compared are of order 1 or larger and no conclusion rests
on the last digits. Per-letter kernel: `dist <- rho dist[inv_1] + (1 -
rho) dist[inv_0]` with the inverse permutations of `y -> 3y/2` and
`y -> (y + 1)/2`. Per-crossing kernel: the multiplicative stage is a
cyclic convolution on the discrete-logarithm cycle `Z/(p - 1)` (base a
primitive root; `0` fixed) with the law of `s` folded along multiples of
`log(3/2)`, the additive stage a cyclic convolution on `Z/p` with the law
of `1 - 2^(-d)`; both by FFT; run lengths truncated at 400 (tail mass
below `1e-70`). Cross-check: the dense `p x p` per-crossing matrix built
from the same truncated laws has Perron root of its killed block equal to
the FFT power iteration's to twelve digits at `p = 127` and `p = 199`.
Quasi-stationary distributions by power iteration of the killed kernel
to `1e-13` in L1. Mixing times: first lag with total variation to uniform
at most 1/4 (also recorded at 0.01 and in chi-square); conditioned
convergence: first lag with total variation between the normalized killed
law and the QSD at most 1/4. Window: the lead's `[log2 p, (log2 p)^2]`
letters, converted to crossings by the mean block length
`1/(1 - rho*) + 1/rho* = 4.294...`. Second eigenvalue moduli by dense
eigenvalues of the `p x p` kernels. Constants in 60-digit arithmetic.
The scripts were temporary and are not retained, as the commission
required that nothing but this record be written to the tree; the
descriptions above suffice to reimplement each check, and the
recomputation requirement of the verification law is therefore met only
by description here, which this record discloses as its limit.

**Dependency reading.** Not applicable in the whole-claim sense: no
ledger row is consumed by the lead as a premise, and the lead's targets
(L526) and the door pages are read for their mathematics only.
