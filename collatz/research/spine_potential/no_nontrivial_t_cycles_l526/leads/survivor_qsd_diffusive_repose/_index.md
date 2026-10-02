---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/survivor_qsd_diffusive_repose
desc: |
  Survivor conditioning IS quasi-stationarity: the tilt centers the
  log-multiplier at exactly zero, the conditioned mod-p walk is
  diffusive (Theta((log p)^2)), and the uniform-spectral-gap demand
  is false-shaped and unnecessary. Open lemma re-posed as
  statement (R): cone-tilted equidistribution
  P_cone(p | N(U)) <= C/p on middle-lag blocks, uniform outside an
  unconditionally Mertens-thin set, plus the centered-multiplier
  block-Doeblin lemma — a named bridge obligation, never a citation.
  Tier 0.
tags: []
sources: []
research_state: ready
review_status: unreviewed
created: 2026-08-05T12:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/survivor_qsd_diffusive_repose

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/_index|..]]

***

**Standing: author-recorded, tier 0.** A re-posing of the
survivor-conditioned mixing half of the moving-conductor decay
obligation, delivering the refine that
[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/mcld_start_moment_stratification/_index|mcld_start_moment_stratification]]
licenses: survivor conditioning is quasi-stationarity, the correct null
is diffusive, and the uniform-spectral-gap demand is retired as
false-shaped. The decisive recorded measurements are inlined below;
their generating probe was float sanity-only (kernel verified against
ord-folding, row sums, and the theta table) and is not carried — the
exact re-run is the posed first act, so every number here is
author-recorded until that act lands.

## The centering identity and the QSD reading

Conditioning the mod-p walk on crossing survival is conditioning a
sub-Markov kernel on non-absorption — survivor conditioning IS
quasi-stationarity, and the machinery of that field applies whole. The
associated tilt centers the log-multiplier at exactly zero: the cycle
equation itself is the centering identity (verified to 8.9e-23 in the
recorded probe). A centered multiplier walk mod p has no spectral gap
uniform in p — its mixing is diffusive, in Hildebrand's
Theta((log p)^2) class — so the sibling lead's recorded sharpener
"mixing constants uniform in p" is FALSE-SHAPED; and it is UNNECESSARY:
the Renyi-2 ceiling of 1.118 bits per odd step means a gap could not
carry the door's bits anyway. The demand that survives is
equidistribution at the diffusive horizon, not a gap.

## Statement (R), the open lemma re-posed

Cone-tilted equidistribution: `P_cone(p | N(U)) <= C/p` on middle-lag
blocks — between the N1/N2 deterministic fence (~0.63 log2 p ones) and
the diffusive horizon ((log2 p)^2) — uniform outside an UNCONDITIONALLY
Mertens-thin set `E_delta` (Baker-free, by a divisor-count lemma). The
1/p null is a theorem-shape of the QSD skew-product pose, not a
heuristic: the recorded probe found `p(1 - lambda_1) = 1.00` at 14 of
14 primes, and the lag-1 conditioned zeros recorded on the sibling lead
are predicted by it as the large-ord_p(2) adjacent-collision channel.
Bridge/local-limit pinning makes per-block statements provable against
tilted i.i.d. — factor `1 + O(10^-17)` at middle-lag scales against
`K ~ 2.06e20`.

## Posed sub-problem and the named bridge obligation

Prove (R) plus the centered-multiplier block-Doeblin lemma powering the
Champagnat-Villemonais (A1)/(A2) import
([[library/champagnat_villemonais_2016/theorem_2_1|Theorem 2.1, (i) ⇒ (iv) with the explicit bound (2.3)]])
— uniform QSD convergence at
horizon `C (log p)^2`, all p outside `E_delta`. Landing delivers the
stratified start-side law `P_x(log2 L_r <= y r) <= 2^(-g(y) r)` modulo
the smooth-moduli multiplicity input (the sibling's named hole) and the
divisor-sum assembly. Citations verified at statement level:
Champagnat-Villemonais, PTRF 164 (2016) and EJP 28 (2023);
Eberhard-Varju, PTRF 179 (2021). Cautions from the card: the labels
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

All exact arithmetic, superseding the float-only recorded probe: (a)
tilted-vs-untilted mixing scaling — `(log p)^2` against `log p` at
`p ~ 1e3..1e5`; (b) exact-rational sub-Markov eigendata at the sibling
lead's twelve primes against the theta_p formula and the ord-anatomy of
the lag-1 zeros; (c) tilted-word enumeration of
`p * P_cone(p | N(U_n))` across the middle window at `p <= 200`, with
the planted control `p = 127` where (R) must VISIBLY fail.

## Where the landing aims (the merged bar's re-shape)

Under
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/mcld_program|mcld_program]]'s
bar, above `r_2` no inverse-lcm moment enters clause 2 at all —
emptiness, not smallness, is the demand — so the stratified start-side
law is NOT a bar clause. Its live consumers are: (a) the `r < r_2`
statewise fallback (the bar's paired zero-mode + signed nonzero-mode
partition — the QSD state machinery is a candidate `O(poly(r))`
partition), and (b) clause 2's distribution question
(`log2 L'_r(x) + SUM d_nu + SUM s_nu log2 3` against `2A - K` at one
band), which this law ESTIMATES but cannot alone close: tail bounds do not
deliver emptiness. Any survey question posed from this lead aims at
those two consumers, never at the retired moment clause.

## Lens

Sign-site: `N(U)`, the image of -1 (the hole at x = -1 verbatim). Twin:
the algebra is symmetric at x - 1 — an estimation layer, licensed: the
assembly consumes T, and no exclusion is claimed by this flank alone.
Conditionality: none — nothing here rides the universal ladder.
