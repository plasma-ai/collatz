---
name: theory/g2_divergence/div/L169_index_fixed_record_identity
desc: |
  L169 (index-fixed record identity): for the odd-step map with
  q = p an odd prime (3x+1, 3n-1: p = 3; 5x+1: p = 5), the record
  R_{k,j} = (q n_k + d) mod p^j is a function of ONLY the last j-1
  letters before k, via an explicit window sum, and obeys the O(1)
  cocycle recursion R_{k+1} = d + q 2^{-a_k} R_k mod p^j with seed
  dependence dying after j steps. Ten-line modular induction;
  proved; p-generic across all three drivers.
tags: []
sources: []
id: L169
statement: |
  Fix an odd prime p and a driver (q, d) with q = p and d in
  {+1, -1} (drivers in scope: 3x+1 = (3, +1), 3n-1 = (3, -1),
  5x+1 = (5, +1); in each case q n + d is even for odd n, so the
  map is well defined). The odd-step map on odd positive integers
  is n_{k+1} = (q n_k + d) / 2^{a_k} with letter
  a_k = v_2(q n_k + d) >= 1 and prefix sums
  A_k = a_0 + ... + a_{k-1} (A_0 = 0). The record at depth j >= 1
  is R_{k,j} := (q n_k + d) mod p^j, an element of the accessible
  coset {x mod p^j : x == d (mod p)} of size p^{j-1}; 2 is
  invertible mod p^j and 2^{-1} denotes its inverse.
  (a) INDEX-FIXED WINDOW IDENTITY: for every k >= j - 1,
  R_{k,j} = d sum_{m=0}^{j-1} q^m 2^{-(A_k - A_{k-m})} (mod p^j).
  Since A_k - A_{k-m} = a_{k-m} + ... + a_{k-1}, the right side
  depends on exactly the window of the last j-1 letters BEFORE
  index k, namely a_{k-j+1}, ..., a_{k-1} (the m = 0 term is the
  constant d; the letter a_k itself does NOT enter).
  (b) COCYCLE RECURSION (O(1) per step, valid for every k >= 0):
  R_{k+1,j} = d + q 2^{-a_k} R_{k,j} (mod p^j).
  (c) SEED WASHOUT: two solutions of the recursion with different
  seeds differ at step k by q^k 2^{-A_k} (seed difference), and
  q^k == 0 (mod p^j) for k >= j, so any seed agrees with the
  orbit-true record from index j on; in particular records of
  ABSTRACT letter words (no integers behind them) are well defined
  by the recursion with seed R_0 = d, valid from index j.
  [map: the odd-step map n -> (q n + d)/2^{v_2(q n + d)} on odd
  positive integers, q = p an odd prime, d = +-1]
status: proved
tier: 0
lean: Collatz.L169.claim
depends_on: []
created: 2026-07-24T01:45:00Z
updated: 2026-12-04T02:10:50Z
---

# theory/g2_divergence/div/L169_index_fixed_record_identity

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L169_index_fixed_record_identity/_proof|_proof]]: Proof of L169: the telescoped orbit identity 2^{A_k} n_k =
q^k n_0 + d sum q^{k-1-i} 2^{A_i} by induction, reduction mod
p^j (seed and high q-powers vanish), division by the unit
2^{A_k}; the recursion as the one-step case; washout as the
homogeneous solution q^k 2^{-A_k}. Plus the excluded-atom
remark: records at k >= 1 never hit d mod p^2.

[[theory/g2_divergence/div/L169_index_fixed_record_identity/evidence/_index|evidence/]]: Machine evidence for L169: the window identity, cocycle
recursion, and seed washout re-run fresh at every position and
depth on all three drivers (3x+1 from 27, 3n-1 from 17, 5x+1
from 7), the order table for 2 mod p^j, window exactness via
equal-window record agreement, and the excluded depth-2 atom.
Exact integer arithmetic; exit 0 = green.

***

**Significance.** The kernel identity of the odd-step record
calculus: it pins the exact window dependence of the depth-j record
stream, turning per-position residue measurements into a cocycle
over the letter process. Everything downstream consumes one of its
three faces: (a) makes record laws functions of bounded letter
windows (so their statistics are letter-word statistics), (b) makes
them computable in O(1) per step at any depth, and (c) makes records
of abstract control words well defined -- the calibration lanes
(iid and structured control words with no integers behind them) are
meaningful only because seed dependence provably dies after j steps.
The frame is deliberately p-generic: the same identity holds
verbatim for 3x+1, 3n-1, and 5x+1, which is what lets the 5x+1
column serve as a negative control for the confinement claim
[[theory/g2_divergence/div/L170_size_forced_concentration/_index|L170]]
(the size-forced concentration lemma, stated in this frame). The
claim is pure modular arithmetic; it proves nothing about any
orbit's fate.

**Measured context (quoted as recorded; not consumed by the
claim).** The identity was machine-validated at every orbit position
of committed runs on all three drivers (0 mismatches), and it is the
kernel the surrounding instrument's landscape was certified through.
The recorded landscape at n <= 2^32 (all 2^31 odd Syracuse seeds,
161,058,697,093 odd steps, against a matched-length iid control lane
at the exact length multiset): NO generic cocycle-degeneracy
collapse at the accessible depths -- bulk orbits (77.7% of words at
lengths 48-127) track the matched iid band within 1-2 quartile bins,
and whole-sweep record TV-to-Haar medians read orbit 28 vs iid 29
(j = 3) and 32 vs 33 (j = 4), the orbit lane marginally CLOSER to
Haar. The 0.76% long-orbit tail's excess concentration is
drift-induced entropy conditioning (letter entropy and window-sum
concentration move together along the length-conditioned family,
tracking the drift model bin-for-bin), NOT a coboundary signature:
the alarm cell -- orbit words at iid-typical letter collision with
elevated window-sum concentration -- holds 48 of 16,300,388 tail
words (~3 per million). Deep-scan columns (words of 10^4 to
2.5 x 10^4 letters on all three drivers, depths to 40) confirm, and
measure the depth-length frontier: absolute degeneracy readings are
meter-valid only for N >> M_j^2, M_j = ord(2 mod p^j) =
(p-1) p^{j-1}. All of this is recorded measurement whose
exact-rational certificates are not retained in this repository; none
of it is claim content.

**Statement notes (fidelity).** The statement is the source page's
exact form, re-derived; no repairs. One precision point the source
carries and this filing keeps loud: informal paraphrases of the
window as "the last letters up to a_k" are wrong -- the letter a_k
itself does not enter R_{k,j} (it is determined by q n_k + d a
posteriori, not consumed by the identity); the window is
a_{k-j+1}, ..., a_{k-1} exactly. [_proof.md](_proof.md) additionally
records a one-line corollary the earlier record states with proof
sketch: for k >= 1 the record avoids the atom d mod p^2 (records
from index 1 on live on p - 1 of the p accessible depth-2 atoms) --
consumers of record laws at k >= 1 must read supports on the
accessible coset minus that atom.

**Proof shape.** [_proof.md](_proof.md) is self-contained: the
telescoped orbit identity 2^{A_k} n_k = q^k n_0 +
d sum_{i<k} q^{k-1-i} 2^{A_i} by induction, reduction mod p^j
(the seed term and all summands with q-exponent >= j vanish), and
division by the unit 2^{A_k}; the recursion is the one-step case
and the washout is the recursion's homogeneous solution. Elementary
modular arithmetic throughout; the machine leg in
[evidence/](evidence/) re-runs the identity, recursion, washout,
and the excluded-atom corollary fresh on all three drivers.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L169 as the kernel identity of its record calculus: the exact window
dependence that turns per-position residue measurements into a cocycle
over the letter process, p-generically across three drivers]].

**Standing addendum (verification pass).** The claim is recorded by its author
(tier 0). The declaration named in the `lean:` field, `Collatz.L169.claim`,
exists in the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide); no `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained (no
report, grade or decision record naming its subject date, paths, scope and
verdict), so the tier stays as recorded. This card describes a fresh-context refutation review that verified
the statement against the row of record; re-derived the proof by hand BEFORE
reading the filed pages (the telescoped identity induction, the mod-p^j
truncation, the unit division, the recursion as reduced defining relation, the
washout as homogeneous solution, and the excluded atom by exact p-valuation),
finding the filed _proof.md to be that derivation exactly, with depends_on
honestly empty; found both evidence modes green with sharp can-fail legs
(washout non-convergence before index j, in-group a_k variation, 1-letter
insufficiency, the excluded atom hit by a negative control) and three mutation
probes convicting red and fast; found the thin door set consistent with the row
and the measured-context block scrupulously fenced; and mounted an original
fresh-implementation attack sharing no code with the evidence -- 200-bit random
seeds across all three drivers, engineered giant letters with v_2 up to 40
stressing the 2^{-gap} inverses far beyond natural sizes, and abstract letter
words with no integers behind them confirming the clause-(c) well-definedness
reading -- that failed to refute the claim, with zero precision findings. The
review's harness is retained verbatim under
[[theory/g2_divergence/div/L169_index_fixed_record_identity/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade, so it confers no tier.

## Roadmap

- [ ] Tier 1 needs a retained record under `evidence/verify/` of an
  independent fresh-context refutation review (subject date, paths,
  verdict) graded by a separate grader; the retained reviewer harness under
  `evidence/verify/` is a leg, not a report.
- [x]
  [[research/g2_divergence/div/index_fixed_record_identity_l169/doors/lean_port/_index|lean_port]]
  (complete): `Collatz.L169.claim` states and proves the record identity and
  passes the axiom audit; L170's port can reuse the scaffolding, though its
  support count and TV bound need their own proofs.
- [ ]
  [[research/g2_divergence/div/index_fixed_record_identity_l169/doors/tail_kappa2_refinement/_index|tail_kappa2_refinement]]
  (dormant) and
  [[research/g2_divergence/div/index_fixed_record_identity_l169/doors/driver_mass_columns/_index|driver_mass_columns]]
  (dormant): instrument extensions.
- [ ] The evidence page gives the rerun line as bare `python3 main.py` from
  the evidence folder. `main.py` imports the shared `tools` package, so that
  line runs only where the repository environment is active. Giving it as
  `uv run --no-sync python <path to main.py>` from the repository root, as
  L325's evidence page does, would close this.

**Next:**
1. Commission the independent whole-statement fidelity audit of
   `Collatz.L169.claim`, the step a tier-2 grade needs; L170's port can reuse
   the same scaffolding (its support count and TV bound still need their own
   formal proofs).
2. [[research/g2_divergence/div/index_fixed_record_identity_l169/doors/tail_kappa2_refinement/_index|tail_kappa2_refinement]]:
   the (pair-collision x window-sum) matrix that would test the
   block-length >= 2 correlation mechanism behind the recorded ~0.30 conditional
   concentration gap.
3. [[research/g2_divergence/div/index_fixed_record_identity_l169/doors/driver_mass_columns/_index|driver_mass_columns]]:
   only once 3n-1 stop-set/cycle semantics and an independent crosscheck lane
   exist -- deliberately not rushed.

## Research

Approaches and exploratory work concerning L169 are collected in
[[research/g2_divergence/div/index_fixed_record_identity_l169/_index|its research collection]].
