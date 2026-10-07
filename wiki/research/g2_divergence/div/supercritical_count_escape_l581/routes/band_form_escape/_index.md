---
name: research/g2_divergence/div/supercritical_count_escape_l581/routes/band_form_escape
desc: |
  Open route (lead): the band form of the count escape — on every
  divergent tail with T_W infinite, the increment set T_{W+1}\T_W is
  infinite and along it, in FULL LIMIT, nu(N) >= |J ∩ [0,N)| → ∞ and
  S(N) > nu(N)/3 for all sufficiently late band times, at the same
  single value consumption (L326(iii)
  once). One case, no case analysis; the width increment's role is
  the unjumpable one-halving landing band. An independent
  fresh-context pass found no refuting defect; posed sub-problem: the
  mint, checked against the current statement.
tags: []
sources: []
status: open
created: 2026-07-29T20:12:00Z
updated: 2026-10-07T22:32:42Z
---

# research/g2_divergence/div/supercritical_count_escape_l581/routes/band_form_escape

[[research/g2_divergence/div/supercritical_count_escape_l581/routes/_index|..]]

[[research/g2_divergence/div/supercritical_count_escape_l581/routes/band_form_escape/evidence/_index|evidence/]]: Exhaustive exact-word harness for the band form (probe.py over all
length-14 parity words; both load-bearing mutation controls fire),
the four-step derivation (proof_audit.md), and the adversarial
re-derivation (adversarial_audit.md); runner RERUN.sh reproduces
the exact checks.

***

**Status: open (lead; tier-0 — a candidate strengthening, not a result of
record). An independent fresh-context pass on the exact statement
(`evidence/verify/README.md`) found no refuting defect beyond the
sufficiently-late qualifier stated below; it mints nothing, so no consumer
treats the route above tier 0 until it is minted as a claim.**

**Statement (candidate).** With the tail-window frame of
[[theory/g2_divergence/div/L581_supercritical_count_escape/_index|L581]] (A(N), T_W, nu, S; tier read live): on every positive shortcut-T
orbit tail that is not eventually periodic and has T_W infinite, the
increment set `T_{W+1} \ T_W` is infinite, and along it — in full limit,
not limsup —

```
nu(N) >= |J ∩ [0, N)| → ∞ ,
S(N) > nu(N)/3 for all sufficiently late N ∈ B_W (B_W = T_{W+1} \ T_W),
J = { j : w_j = 1, A(j) <= 2^W } (infinite by the word-only counting lemma).
```

The sufficiently-late qualifier was pinned by an independent fresh-context
verification pass over the route:
an early band time with nu(N) = 0 has S(N) = 0, so the strict clause holds
exactly from the first positive prefix count on.

**Mechanism.** L326(iii) (tier read live) forces `limsup A = ∞` through the
L325(c) bridge already inside L581's proof; cofinal W-tameness supplies
returns below `2^W`; every downward high-to-low passage lands in the band
`(2^W, 2^{W+1}]` because an even step moves `log2 A` by exactly −1 — a
factor-two band cannot be jumped; and at a band time every J-point in the
past is strictly supercritical with term > 1/3. No convergence-case
analysis of the tame multipliers is needed — the case split of L581's
proof collapses to one case at the same value consumption.

**What its landing yields.** (i) The sharper escape row: full-limit on the
increment band with the multiplier pinned two-sidedly — the degenerate
corner `A(N) → 0` cannot occur there, so cap obligations may be read on
the band alone. (ii) The reassessment it forces: with the band form
held, the H2-side cap obligation (the SC_HIRC shape) is equivalent to the
DIV-face kill itself — S escapes on every qualifying germ with the H2
input idle, so no true cap statement about face inhabitants exists short
of emptiness; consumers should treat clause-(iii) attacks as attacks on
the face itself, never as a partial step. (iii) The residual in these coordinates: no
divergent orbit carries both the forced band renewal (values, depths, and
mantissas poly/log-capped at band times) and the bounded-clearance pd cone
— an incompatibility to be found at integer realizability.

**Posed sub-problem.** Mint as a claim beside L581 with the two probe legs
as evidence. The four-step derivation (`evidence/proof_audit.md`, re-derived
adversarially in `evidence/adversarial_audit.md`, both author-side) was
audited by the independent fresh-context pass in `evidence/verify/`, which
found no refuting defect; its harness `verify_band_form.py` read the route
as it then stood and is declared historical, so the mint checks the current
statement, with its sufficiently-late qualifier, against that audit.

**Evidence (exact integers; runner `evidence/RERUN.sh`).** Exhaustive over
all length-14 parity words: zero failures of the subset, nu-bound,
strict-S, and factor-two-crossing checks. Both load-bearing controls fire:
a half-bit band is jumpable (witness `A: 3/2 ↦ 3/4`); the periodic word
`(10)^∞` has T_0 cofinite but only two band times — the
divergent/distinct-value input cannot be dropped.

**Lens.** Completion pair at the band (R-growth meets 2-adic shallowness
where the multiplier is pinned); transfer frame: A(N), T_W per L581; the
+1 enters through S as the strict sub-sum of the carry channel (L146 P3 in
tail coordinates). Ghost: consumes L326(iii)'s integer factorization — A,
nu, S are undefined on the ghost ray. Twin: the CT cell empties (funding
product below 1); out of scope by construction, as on L581's card.
