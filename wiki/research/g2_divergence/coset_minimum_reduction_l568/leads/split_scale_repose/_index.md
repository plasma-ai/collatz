---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/split_scale_repose
desc: |
  Split-scale re-pose of the k=2 fair-share obligation (candidate,
  tier 0): the exact factorization
  Ahat_2(g) = Lhat(g) * Ahat_1(g mod 2^S) makes the prefix sum a
  correlation of two k=1-type factors; the bottom factor is
  provably fair (Lemma W), the transfer half is a stated
  finite-spectral lemma (T1), and the ENTIRE open k=2 content
  collapses to one scalar top-factor correlation (Lemma D) gated by
  the dlog-profile law.  Measured at 46075: twisted prefix 1.044x
  fair vs untwisted 102.9x.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-08-01T01:00:00Z
updated: 2026-10-07T21:07:31Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/split_scale_repose

[[research/g2_divergence/coset_minimum_reduction_l568/leads/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/split_scale_repose/evidence/_index|evidence/]]: One driver plus a separate verifier for the split-scale re-pose at
the 46075 row: the exact unit identity, the dlog-profile law
(s mod 2^15 = 11 = Delta + r, decomposition reconstructed), Lemma W's
bijection premise, the factorization identity at twenty
direct-summation frequencies over all 2^22 A_2 words, and the
measured figures -- twisted fair-share ratio 1.044 vs untwisted
102.9, bottom mean 9.0556 vs lambda 9.0563, top mean 9.9593,
rho 0.949 -- at prefix H = 372,867.

***

**Status: open.  Tier 0 (author-recorded).**  A re-pose of the `k = 2`
fair-share obligation of
[[research/g2_divergence/coset_minimum_reduction_l568/leads/digit_fiber_count_estimate/_index|digit_fiber_count_estimate]]
(whose object, counting convention, and consumers bind here) into a
strictly smaller open surface, on
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]]'s ladder.
Everything below is candidate structure with elementary proofs or
measured data; nothing has a non-author audit.

**The factorization (exact algebra, the frame).**  `A_2 = A_1 + 2^S *
A_1` as word concatenation, hence EXACTLY

    Ahat_2(g) = Lhat(g) * Ahat_1(g mod 2^S),

where `Lhat(g) = sum_{a in A_1} e(g a / 2^{2S})` sees `g` at resolution
`2^{-S}` (the TOP `S` bits) and `Ahat_1` is a genuine `k = 1` transform
driven by the BOTTOM `S` bits.  The `k = 2` prefix sum is therefore a
CORRELATION of two `k = 1`-type objects, one per scale:

    T_pi(H) = sum_{h <= H} |Lhat(u h mod 2^{2S})| * |Ahat_1(u_1 h mod 2^S)|,
    u_1 = u mod 2^S.

**Lemma W (wrap fairness; provable now, one line).**  For `q < 2^S` and
prefix `H >= 2^S`, `h -> u_1 h mod 2^S` is a bijection on every
consecutive block of `2^S` integers (u_1 is odd), so the bottom-factor
prefix mean equals its full-modulus mean up to the partial last block --
pigeonhole, unit-arbitrary.  Measured: bottom mean 9.0556 against
`lambda_pi = 9.0563`, fair to four significant figures.

**Lemma T1 (the transfer half; stated, two finite obligations).**  The
full-modulus mass `lambda_pi` is computed by a position-dependent
transfer-matrix product along the corner grammar (the same instrument as
the Markov moment bound, Lemma 10.2 on printed page 34 of
[[../library/maynard_2016_primes_restricted_digits/_index|Maynard's
*Primes with restricted digits*]], in the subshift generality the
grammar needs); the two finite spectral obligations are (O1) primitivity
of the block product and (O2) a Birkhoff contraction bound with an
absolute constant, both checkable per pattern family.  T1 is
`+1`-blind by construction and declared so: it measures mass, not sign.

**Lemma D (the open kernel; the entire k=2 content).**  With W and T1 in
place, the displayed fair-share obligation reduces to ONE scalar
correlation: `sum_{h <= H} |Lhat(u h)| * |Ahat_1(u_1 h mod 2^S)| <= c(s)
* H * lambda_pi^2`, where `s` is the unit's 2-adic 3-dlog.  The
DLOG-PROFILE LAW pins the gate exactly: from `G q = 3^{Delta+r} -
2^S 3^r` alone, `u = -q mod 2^{2S}` decomposes as `epsilon * 3^s` in
`(Z/2^{2S})* = {+-1} x <3>` with

    s == Delta + r - dlog_3(G)   (mod 2^{S-2})

-- verified exactly at every one of the fourteen decided rows, with the
low residue NONZERO at every row (the hypothesis is never vacuous
there; 2-adic valuations 0..5); this fourteen-row check is
author-recorded, and the retained evidence checks the 46075 row
only.  The units `u = +-1` sit at `s = 0`;
any admissible `c(s)` shape must blow up as `s -> 0` and be small at
`s ~ Delta + r` -- a shape without `s`-dependence is excluded by the
supercritical witness arithmetic (at the same `A_2` the untwisted unit
violates fair share exponentially in `Delta`, and the measured 102.9x
at this small row is that violation's onset).

**The measured record (the row 46075, prefix H = floor(2^{2S}/q) =
372,867, one-sided).**  Twisted `T/(H lambda^2) = 1.044` -- fair share
holds within 4.4% at the true unit; untwisted `T0/(H lambda^2) =
102.9`; top-factor mean 9.9593 (10% above lambda); correlation `rho =
0.949` (mildly negative).  The open content of the row's fair share is
exactly the top factor's 10% excess times the correlation.  At `r = 0`,
`G = 1` the top-factor argument is `-(h + carry_S(3^Delta h)) mod 2^S`:
the 3-power enters the top factor ONLY through the carry word of
`3^Delta h` across the `2^S` boundary -- the exact seam where this
frame hands off to the carry-ledger genre.

**The anchored-sweep decider (measured; author-recorded, outside the
retained evidence).**
Exhaustive residue sweeps of the full `A_2` multiset at both enumerable
rows (4,194,304 and 16,777,216 words, every circular window of widths
`q` and `2q`): max/mean occupancy 2.31 and 2.00 at 46075, 16.03 and
13.74 at 7153 -- no exotic-anchor spike; the zero-anchor counts sit on-
or below-mean.  Anchor-uniformity is measured TRUE at both rows, so the
anchored/spatial-side alternative adds nothing beyond bookkeeping at
this family; the frequency-side frame above retains the open estimate.
No row-uniform anchored estimate is known to this corpus in print;
Esseen's inequality is the mechanical bridge from this frame's measured
quantity to the sup-over-anchors form, `+1`-blind and declared so.

**Lens.**  Completion pair R x Z_2 as the ladder poses it; the transfer
identity is the fair-share reduction of the fiber count (this page's
display).  The prefix-vs-full discrepancy carries ALL the `+1`: the
sign enters through the unit's dlog coordinate `s` (the gate of Lemma
D), the untwisted `s = 0` stratum is the measured 102.9x enemy, and
Lemmas W/T1 are `+1`-blind by construction -- declared loudly, and
classed as bookkeeping.

**What would sharpen this.**  Prove W and T1 (mintable now -- W is one
line, T1's two obligations are finite per-family computations); the
`c(s)` sweep (the analytic dependence of the constant on the dlog
coordinate is unmeasured); the split-scale table at the remaining
enumerable rows; the carry-ablation comparison (delete the carry word
from the top-factor argument and re-measure -- decides whether the
carry or the wrap does the spreading); and Lemma D itself, with its
dlog hypothesis explicit, as the missing estimate for
`digit_fiber_count_estimate`.

**What is not claimed.**  No proof of W, T1, or D (W and T1 are
mintable-now candidates; D is the open kernel); no `c(s)` bound at any
row; no anchored-uniformity statement beyond the two measured rows; no
statement over patterns beyond the fourteen-row family; no
supply/lower-bound content; no Collatz implication.
