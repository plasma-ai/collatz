---
name: g0_cycles/L575_corner_deviation_gap_fence
desc: |
  L575 -- REFUTED AS STATED: the statement's unconditional cell
  identity "v_2(n Delta - 3^K) = v_2(n+1) for every odd n at any
  cell" is false (counterexample (K, A, n) = (1, 3, 7):
  v_2(32) = 5 != 3 = v_2(8)); it needs the omitted hypothesis
  v_2(n+1) < A. The orbit laws and the corner caps survive as a
  strictly narrower fragment (at the corner cell n + 1 < 2^74 << 2^A,
  so every corner application satisfies the missing hypothesis):
  s_1 = v_2(n+1), gap law, element bound; s_1 <= 74; s_2 <= 114 when
  s_1 <= 26; s_2 <= 190. Repair = restate under v_2(n+1) < A.
  Map: shortcut T.
tags: []
sources: []
id: L575
statement: |
  Map convention: the shortcut map T(x) = x/2 (x even), (3x+1)/2
  (x odd); on odd x the odd Syracuse map x -> (3x+1)/2^{v_2(3x+1)}
  whose letters are the 2-adic exponents; for a cycle with minimum
  n, the min-rotation word w = (a_1..a_K) is the letter sequence of
  n's own orbit, and the deviation levels s_1 < s_2 < ... are the
  positions i with a_i >= 2. (i) THE LAWS (unconditional, every odd
  orbit, every cell; the letter-level facts are L45's drop identity
  in word-position form): a_i = 1 iff x_i == 3 (mod 4); if
  v_2(x+1) = k then exactly k-1 letters equal to 1 follow before
  the next letter >= 2; hence s_1 = v_2(n+1) -- equivalently, at
  any cell (K, A) with Delta = 2^A - 3^K,
  v_2(n Delta - 3^K) = v_2(n+1) for every odd n, since
  n Delta - 3^K = n 2^A - (n+1) 3^K -- and
  s_{m+1} - s_m = v_2(x_{s_m + 1} + 1) for every m. The carry
  before the first deviation is exactly 3^t - 2^t (t = s_1), so
  x_{t+1} = (3^t (n+1) - 2^t) / 2^{t + d} with d >= 1; and after m
  deviations, rho <= 2^d (3^s - 2^s) with total excess d >= m gives
  the exact rational bound
  x_{s_m + 1} < 3^{s_m} (n + 2^m) / 2^{s_m + m}. Every gap is
  therefore capped: 2^{s_{m+1} - s_m} <= x_{s_m+1} + 1. (ii) THE
  CORNER CAPS: at the corner cell
  (K, A) = (205632218873398596256, 325919355854421968365), for any
  cycle whose minimum n satisfies n <= X* = 17233559145553948757361
  < 2^74 (the window of L229; the caps consume only n < 2^74):
  s_1 <= 74 (indeed <= 73); if s_1 <= 26 then s_2 <= 114 (the cap
  t + max{k : 2^{k+t+1} <= 3^t (X*+1) + 2^t}, maximised at t = 26);
  unconditionally s_2 <= 190; and s_2 >= 150 forces s_1 >= 49. A
  sparse-comb word (L573's family) can be a candidate word only
  with r <= 114 and comb spacing h <= 138 (the m = 2 gap cap at
  r = 114), i.e. for at most 2397 * 137 = 328389 of its parameter
  triples. (iii) THE DESIGN FENCE: a corner word family whose
  deviation levels violate s_1 <= 74 or
  s_{m+1} - s_m <= log_2(X*) + s_m log_2(3/2) - m (the readable
  form of the exact caps in (i)-(ii)) contains NO candidate word --
  it is provably vacuous on the candidate set, however many words
  it contains. COMPOSITION: (i) is unconditional; (ii)-(iii) read
  the window ceiling from L229 and so ride its hypotheses verbatim
  -- conditional on, consumed as stated hypotheses: C2 (the
  verified floor X0 = 2^71 - 1; computational provenance), C7 (the
  SdW printed ceiling band), C8 (the 21'-certified ladder stall
  K >= q' -- L119), and Theorem 21' (L183); no input from SdW
  Lemma 7. [map: shortcut T]
status: refuted
tier: 0
depends_on: [L2, L45, L229]
created: 2026-07-29T13:37:02Z
updated: 2026-07-29T19:48:53Z
---

# g0_cycles/L575_corner_deviation_gap_fence

[[g0_cycles/_index|..]]

[[g0_cycles/L575_corner_deviation_gap_fence/_proof|_proof]]: Proof of L575: the letter and run laws from L45's drop identity,
the exact first-carry identity, the closed-form element bound
after m deviations, the corner caps by integer comparison, the
design fence, and the record of the superseded iterated bound.

[[g0_cycles/L575_corner_deviation_gap_fence/_refutation|_refutation]]: Refutation of L575 as stated: the unconditional cell valuation
identity v_2(n Delta - 3^K) = v_2(n+1) is false at
(K, A, n) = (1, 3, 7); it requires the omitted hypothesis
v_2(n+1) < A. The orbit laws and corner caps survive under that
hypothesis.

[[g0_cycles/L575_corner_deviation_gap_fence/evidence/_index|evidence/]]: Machine evidence for L575, two independently written legs: the
fence (letter/run laws brute-forced, the closed-form caps
s_2 <= 114 / 190, the s_1 >= 49 band condition, the h <= 138 comb
cap, and the vacuity verdicts on L573/L574; 15 checks), and a
no-shared-code re-derivation of every cap in pure integer
arithmetic including the witness that the superseded iterated
bound is not an element upper bound (12 checks).

***

**Significance.** The cheapest instrument on the corner ground: a
one-line, pre-design check that decides whether a proposed word
family can contain candidate words at all, BEFORE any certificate is
computed. It is exactly the "positional structure" consumption that
[[g0_cycles/L5_real_relaxation_barrier/_index|L5]]'s row leaves open,
and it converts the corner window's word-side design space from open
terrain into a fenced strip: candidate words have their first two
deviation levels inside [1, 74] x [2, 190] (and inside
[1, 26] x [2, 114] when the base must be live). Its two standing
verdicts:
[[g0_cycles/L574_corner_unit_interval_certificate/_index|L574]]'s
Theorem G is provably vacuous on the candidate set (needs
s_2 >= 150 > 114; the depth-2 corollary's covered patterns stay
fence-allowed -- s_3 in [163, 252] clears P_3 = 163 -- and sit off
the candidate set only by the corollary's own conclusion), and
[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/_index|L573]]'s
candidate-relevant content is carried 100% by the conductor prime
(the tail argument needs r >= 145 > 114), on at most 328389 words of
its family.

**Twin duty.** The laws (i) are sign-blind and hold verbatim on the
3x-1 twin -- the fence constrains POSITIONS, excludes nothing by
itself, and correctly leaves the twin's inhabited cells untouched;
sign enters only through which families a downstream instrument can
afford to kill. It is a design tool, not a closing argument, and
scores zero on
[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/_index|the
corner_window door]]'s bar by construction.

**How to verify.** Walk [_proof.md](_proof.md) (five short steps).
Then run `python3 evidence/main.py` (~1 min, standard library only):
leg 1 brute-forces the laws and certifies the caps and vacuity
verdicts in exact rational arithmetic; leg 2 re-derives every cap in
pure integer arithmetic with no shared code and exhibits the witness
against the superseded iterated bound.

**Standing.** Refuted as stated: the independent verify pass (docket
#1, pinned commit 92e35f0) refuted the statement's unconditional cell
identity, and the refutation was re-verified by the commissioning
front in its own arithmetic before this label moved
([_refutation.md](_refutation.md)). The orbit laws, the corner caps,
and the design fence survive as a strictly narrower fragment under
the missing hypothesis v_2(n+1) < A — every corner application
satisfies it (n + 1 <= 2^74 << 2^A) — and the caps were re-derived by
the independent pass through a route different from both author legs.
Fragment survival is recorded, not promoted: the verify channel
re-proving the restated whole is what lifts anything. The steward
report's formal grading and the root countersign of the commissioning
are pending; no tier is asserted.

## Roadmap

- [x] Laws, caps, and design fence proved and certified two
  independent ways (author legs; the caps additionally re-derived by
  the independent refutation pass).
- [x] Vacuity verdicts on L573/L574 delivered (both rows now refuted
  as stated on their own consequence clauses; the fence's verdicts
  bind their surviving fragments unchanged).
- [x] Independent adversarial audit returned: refuted-as-stated on
  the unconditional cell identity ([_refutation.md](_refutation.md)).
- [ ] REPAIR (the successor statement): restate (i)'s cell identity
  under the explicit hypothesis v_2(n+1) < A (equivalently
  n + 1 < 2^A) and re-enter the verify channel as the restated
  whole; the 15-vs-14 check-count defect in the evidence
  documentation is repaired in the same pass.
- [ ] Depth extension if a successor family needs it: caps on s_3 and
  beyond follow from the same element bound (the m = 2 instance
  already gives the h <= 138 comb cap); file as a sharpening of the
  repaired row, never a new claim.

**Next:** the repair above, then apply, don't extend -- every future
corner family design starts by checking (iii).
