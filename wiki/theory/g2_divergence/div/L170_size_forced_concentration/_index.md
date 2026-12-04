---
name: theory/g2_divergence/div/L170_size_forced_concentration
desc: |
  L170 (size-forced concentration): in the L169 record frame, if
  0 < q n_k + d < p^j the depth-j record IS the integer q n_k + d;
  on any window with values <= B and p^j > qB + d the empirical
  record law sits on <= B+1 of the p^{j-1} accessible atoms,
  forcing TV distance from Haar >= 1 - (B+1)/p^{j-1}; wedge
  corollary with explicit constants for geometrically-bounded
  windows. Proved; deliberately p-generic and sign-blind
  (transports verbatim to 5x+1 / Z_5).
tags: []
sources: []
id: L170
statement: |
  Frame of L169: odd prime p, driver (q, d) with q = p and d in
  {+1, -1} (3x+1, 3n-1, 5x+1), odd-step map
  n_{k+1} = (q n_k + d)/2^{a_k}, records
  R_{k,j} = (q n_k + d) mod p^j on the accessible coset
  {x mod p^j : x == d (mod p)} of size p^{j-1}.
  (a) POINTWISE: if 0 < q n_k + d < p^j then R_{k,j} = q n_k + d
  (equality of integers, not just residues).
  (b) WINDOW CONCENTRATION (budget phrasing): let K be any
  nonempty finite set of orbit indices with n_k <= B for all
  k in K, and let j satisfy p^j > qB + d. Then the empirical
  record law mu_K at depth j (mass 1/|K| at each R_{k,j}, k in K)
  is supported on {q n + d : n odd, 0 < n <= B}, a subset of the
  accessible coset of exactly ceil(B/2) <= B + 1 atoms (odd n in
  (0, B], for integer B; the weaker B + 1 is the display form).
  Haar on the coset gives such a set mass <= (B+1)/p^{j-1}; hence
  TV(mu_K, Haar_coset) >= 1 - (B+1)/p^{j-1}. This is a BUDGET
  statement: mass that Haar spreads over p^{j-1} atoms is confined
  to at most B+1 of them; nothing is claimed about WHICH atoms,
  and nothing is claimed beyond the window K.
  (c) WEDGE COROLLARY (explicit constants): if along a window the
  values grow at most geometrically, n_k <= C 2^{sigma k} for
  k in K with C >= 1 and sigma > 0, and
  j >= (sigma k_max + log2(2 q C)) / log2(p) with k_max = max K,
  then p^j > q n_k + d for ALL k in K, so (b) applies with
  B = C 2^{sigma k_max}: depths beyond the linear-in-k threshold
  are fully size-confined, maximally non-Haar as soon as
  (B+1)/p^{j-1} is small. The threshold slope in k is
  sigma/log2(p); for 5x+1 at its heuristic drift (letter mean 2,
  sigma = log2 5 - 2) this is sigma/log2 5 = 1 - log_5 4
  (~0.1386). The lemma is p-GENERIC and sign-blind: it transports
  verbatim to 5x+1 / Z_5.
  [map: the odd-step map n -> (q n + d)/2^{v_2(q n + d)} on odd
  positive integers, q = p an odd prime, d = +-1, as in L169]
status: proved
tier: 0
depends_on:
  - L169
created: 2026-07-24T01:45:00Z
updated: 2026-12-04T02:10:50Z
---

# theory/g2_divergence/div/L170_size_forced_concentration

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L170_size_forced_concentration/_proof|_proof]]: Proof of L170: reduction mod p^j is the identity on
[1, p^j - 1] (a); support counting -- ceil(B/2) odd values,
injective image in the accessible coset -- plus
TV >= mu(E) - Haar(E) at E = the support (b); the constant
chase q n_k + d <= 2qC 2^{sigma k_max} <= p^j with parity
strictness (even vs odd) for the wedge corollary (c).

[[theory/g2_divergence/div/L170_size_forced_concentration/evidence/_index|evidence/]]: Machine evidence for L170: the orbit-of-27 demo certificate
reproduced fresh (confinement mass 1 at j = 12, exact TV floor),
window concentration on a fresh 5x+1 window, the wedge threshold
arithmetic end-to-end in exact integers, and integer-power
brackets for the displayed constants theta* = 1 - log_5 4 and
sigma = log2 5 - 2. Exact arithmetic; exit 0 = green.

***

**Significance.** The CONFINEMENT direction of the record dialectic: size bounds
force records onto an initial segment of the accessible coset -- maximally
non-Haar at super-threshold depths -- with explicit, window-local constants. The
frame is the record calculus of
[[theory/g2_divergence/div/L169_index_fixed_record_identity/_index|L169]] (consumed as
the definition of records and the accessible coset); the content is a counting
argument, deliberately p-generic and sign-blind. That genericity is the point:
the lemma transports verbatim to 5x+1 / Z_5, so it makes the 5x+1 column a
theorem-grade NEGATIVE CONTROL for rigidity mechanisms. A 5x+1 word is (by the
recorded measurements below) letter-non-degenerate at iid level while its
records are provably 100% size-confined above the wedge line -- non-degeneracy
of the letter process alone cannot certify escape from record confinement.
Consequently any proposed mechanism of the shape "letter-level non-degeneracy
forces record equidistribution at linear depth" that transports verbatim to Z_5
is refuted by this lemma against the 5x+1 growth picture: a genuine rigidity
mechanism's premises must distinguish the drivers, because letter-level
non-degeneracy provably does not. The sign/arithmetic content of any rigidity
program therefore lives entirely in the OPPOSITE direction -- realizability:
which letter words, with which entropy/degeneracy statistics, are realized by
integer orbits (the
[[research/g2_divergence/div/size_forced_concentration_l170/doors/realizability_direction/_index|realizability_direction]]
door).

**Measured witnesses (quoted as recorded; not consumed by the
claim).** Demo scale: the 41-odd-step Syracuse orbit of 27 at
j = 12 has confinement mass 1 (peak odd value 3077,
3 * 3077 + 1 = 9232 < 3^12) and TV >= 1 - 42/3^11 (support at most
the 42 sampled points; (b) at B = 3077 gives 1 - 3078/3^11) --
reproduced fresh in [evidence/](evidence/). At scale, the recorded
Z_5 wedge grid: 256 5x+1 orbits x 2048 odd steps (21 entered cycles
-- basins of {1,3}, {13,33,83}, {17,43,27} -- kept and labeled), all
depths j <= 40, exact per-cell confinement masses saturating at 1.00
above the certified line theta* = sigma/log2 5 = 1 - log_5 4 (display
0.138647; the source certificate, not retained in this repository,
carries exact rational enclosure ends), with measured per-orbit drift
enclosures sigma-hat in [0.2725, 0.3765] bracketing log2 5 - 2
(~0.321928). Below the line the confinement mass is 0.00 while the
record support spreads toward the accessible coset (support
fraction 4/5 of the depth-2 atoms -- the excluded-atom remark on
L169's _proof.md). The small-j
wedge cells retain the seed-size offset log_p(q n_0 + d), which
washes out as k grows; the asymptotic line is theta*.

**Recorded bench constant (with its consumption riders).** An
earlier record, not retained in this repository, certifies the
"near-climb band" edge for confinement depth vs letter entropy:
with h_max(s) = s log2 s -
(s-1) log2(s-1) (the maximal letter entropy of a mean-s law on
{1, 2, ...}) and needed(s) = log2 3 - s (the equidistribution
demand at this lemma's confinement-depth slope for the 3-frame,
theta*(s) log2 3 with theta*(s) = (log2 3 - s)/log2 3), the unique
crossing of h_max with needed is certified at s* in
[1476851457/1342177280, 73842573/67108864] ~
[1.1003400810, 1.1003400833] (bracket width < 2.3e-9; uniqueness
by monotonicity of the difference). Drifts s in (1, s*) cannot
meet the demand even at maximal letter entropy. Two riders travel
with ANY consumption of this constant, per the source's recorded
terms: (1) a divergence-conditional drift interval must be quoted
as the CLOSED interval [1, log2 3] -- a half-open form smuggles an
unproved endpoint exclusion; (2) ensemble statistics inherited
from orbit sweeps must treat one seed as one word and never pool
per-position claims across merged orbit tails.

**Statement notes (fidelity).** The statement is the source page's
exact form, re-derived; no repairs. Two points made explicit in
[_proof.md](_proof.md) that the source displays silently: the strict
inequality p^j > q n_k + d in (c) follows from the displayed
non-strict chain because q n_k + d is even and p^j is odd (parity
rules out equality); and the exact-atom-count parenthetical in (b)
reads ceil(B/2) for integer B (the values n_k are integers, so
integer B is no loss). Neither changes the claim.

**Proof shape.** [_proof.md](_proof.md) is three short steps:
reduction mod p^j is the identity on [1, p^j - 1] (part a); the
support count plus the TV lower bound TV >= mu(E) - Haar(E) at E =
the support (part b); and the constant-chase
q n_k + d <= 2 q C 2^{sigma k_max} = 2^{sigma k_max + log2(2qC)}
<= p^j with the parity strictness (part c). The machine leg in
[evidence/](evidence/) re-runs the demo certificate, checks (b) on
a fresh 5x+1 window, verifies the (c) threshold arithmetic with
exact rational exponent comparisons, and certifies the displayed
theta* bracket 1 - log_5 4 by integer power comparison.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L170 as the confinement half of its record dialectic: size bounds
force records maximally non-Haar above the wedge line, making the
5x+1 column a theorem-grade negative control for rigidity
mechanisms]].

**Standing addendum (verification pass).** The claim is recorded by its author
(tier 0). This card describes a fresh-context refutation review that verified
the statement against the row of record; re-derived all three parts by hand
(the reduction identity, the support count with its injective coset map and
the TV/Haar bridge, and the constant chase with the parity-strict edge), with
depends_on [L169] only and no circularity; found both evidence modes green
with the demo TV floor verified EXACTLY attained (a sharp check) and three
mutation probes convicting red and fast including the tighter-than-true floor
control; reproduced the realizability door's sign-carrying honesty and the
bench constant's two consumption riders; and mounted an original attack
computing exact full-distribution TV with independent code on random windows
of all three drivers at the parity-strict minimal depth and beyond, pointwise
identity and support membership checked arithmetically at B up to ~4e17,
degenerate B = 1 windows, a fresh 3n-1 wedge window, and the 5x+1 transport
with its L169 excluded-atom tie-in -- that failed to refute the claim, with
zero precision findings. The review's harness is retained verbatim under
[[theory/g2_divergence/div/L170_size_forced_concentration/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade, so it confers no tier. The
premise
[[theory/g2_divergence/div/L169_index_fixed_record_identity/_index|L169]] is
consumed at the standing on its own card: it reads tier 0 for want of a
retained record of its own.

## Roadmap

- [ ] Tier 1 needs a retained record under `evidence/verify/` of an
  independent fresh-context refutation review (subject date, paths,
  verdict) graded by a separate grader; the retained reviewer harness under
  `evidence/verify/` is a leg, not a report.
- [ ]
  [[research/g2_divergence/div/size_forced_concentration_l170/doors/realizability_direction/_index|realizability_direction]]
  (open): the sign-carrying half of the record dialectic -- which letter words
  are realized by integer orbits of a given driver.
- [ ] The evidence page gives the rerun line as bare `python3 main.py` from
  the evidence folder. `main.py` imports the shared `tools` package, so that
  line runs only where the repository environment is active. Giving it as
  `uv run --no-sync python <path to main.py>` from the repository root, as
  L325's evidence page does, would close this.

**Next:**
1. Push
   [[research/g2_divergence/div/size_forced_concentration_l170/doors/realizability_direction/_index|realizability_direction]]:
   the card's own verdict is that all sign/arithmetic content of any rigidity
   program lives there -- driver-distinguishing premises, not letter-level
   non-degeneracy.
2. Formalize L170 on the scaffolding of L169's Lean proof
   (`Collatz.L169.claim`): the source assesses one ZMod (p^j)
   induction as covering both claims' kernel legs.
3. Any consumption of the bench constant s* must carry its two
   recorded riders (closed drift interval [1, log2 3]; one seed =
   one word) -- enforce at the consumer, not here.

## Research

Approaches and exploratory work concerning L170 are collected in
[[research/g2_divergence/div/size_forced_concentration_l170/_index|its research collection]].
