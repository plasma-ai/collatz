---
name: theory/g0_cycles/L575_corner_deviation_gap_fence
desc: |
  L575 -- repaired corner deviation-gap fence. The odd-orbit laws
  are unconditional. At a cell (K,A), the valuation translation
  v_2(n Delta - 3^K) = v_2(n+1) is asserted only when
  v_2(n+1) < A; the corner window satisfies the stronger size fence
  n+1 < 2^74 < 2^A. The resulting caps are s_1 <= 72,
  s_2 <= 114 when s_1 <= 26, s_2 <= 186 in general, and h <= 138
  for the sparse-comb candidate range. Map: shortcut T.
tags: []
sources: []
id: L575
statement: |
  Map convention: the shortcut map T(x) = x/2 (x even), (3x+1)/2
  (x odd); on odd x the odd Syracuse map x -> (3x+1)/2^{v_2(3x+1)}
  whose letters are the 2-adic exponents; for a cycle with minimum
  n, the min-rotation word w = (a_1..a_K) is the letter sequence of
  n's own orbit, and the deviation levels s_1 < s_2 < ... are the
  positions i with a_i >= 2. (i) THE ORBIT LAWS (unconditional for
  every odd orbit; the letter-level facts are L45's drop identity in
  word-position form): a_i = 1 iff x_i == 3 (mod 4); if
  v_2(x+1) = k then exactly k-1 letters equal to 1 follow before
  the next letter >= 2; hence s_1 = v_2(n+1), and
  s_{m+1} - s_m = v_2(x_{s_m + 1} + 1) for every m. The carry
  before the first deviation is exactly 3^t - 2^t (t = s_1), so
  x_{t+1} = (3^t (n+1) - 2^t) / 2^{t + d} with d >= 1; and after m
  deviations, rho <= 2^d (3^s - 2^s) with total excess d >= m gives
  the exact rational bound
  x_{s_m + 1} < 3^{s_m} (n + 2^m) / 2^{s_m + m}. Every gap is
  therefore capped: 2^{s_{m+1} - s_m} <= x_{s_m+1} + 1. THE CELL
  TRANSLATION (conditional): at any cell (K,A), with
  Delta = 2^A - 3^K, and for every positive odd n satisfying
  v_2(n+1) < A (equivalently 2^A does not divide n+1),
  v_2(n Delta - 3^K) = v_2(n+1), because
  n Delta - 3^K = n 2^A - (n+1)3^K. The readily checked size
  condition n+1 < 2^A is sufficient for this valuation fence, but is
  not asserted to be equivalent to it. (ii) THE CORNER CAPS: at the
  corner cell
  (K, A) = (205632218873398596256, 325919355854421968365), for any
  cycle whose minimum n satisfies t_0 < n <= X*, with
  t_0 = 11235001691093021257301 the certified corner floor and
  X* = 17233559145553948757361 (the corner window of L229/L230, as on
  L619; hence n+1 <= X*+1 < 2^74 < 2^A and the cell translation's
  valuation fence holds):
  s_1 <= 72, with equality only for
  n = 3*2^72 - 1 = 14167099448608935641087 (the window is a strict
  sub-octave, 2^73 < t_0 < X* < 2^74, so v_2(n+1) = 73 is uninhabited
  and v_2(n+1) = 72 forces u = 3); if s_1 <= 26 then s_2 <= 114 (the cap
  t + max{k : 2^{k+t+1} <= 3^t (X*+1) + 2^t}, maximized at t = 26);
  unconditionally s_2 <= 186 (the m = 1 gap inequality at s_1 = 72);
  and s_2 >= 150 forces s_1 >= 49. A
  sparse-comb word (L573's family) can be a candidate word (that is,
  the min-rotation word of a hypothetical corner cycle whose minimum
  lies in the window just stated) only
  with r <= 114 and comb spacing h <= 138 (the m = 2 gap cap at
  r = 114), i.e. for at most 2397 * 137 = 328389 of its parameter
  triples. (iii) THE DESIGN FENCE: a corner word family whose
  deviation levels violate s_1 <= 72 or, for some m, the exact necessary
  inequality
  2^{s_{m+1}+m} < 3^{s_m}(X*+2^m)+2^{s_m+m}
  (equivalently,
  s_{m+1}-s_m <
  log_2(3^{s_m}(X*+2^m)+2^{s_m+m})-s_m-m)
  contains NO candidate word --
  it is provably vacuous on the candidate set, however many words
  it contains. COMPOSITION: the orbit laws in (i) are unconditional;
  the cell translation has its displayed valuation hypothesis;
  (ii)-(iii) read the window ceiling from L229 and so ride its
  hypotheses verbatim
  -- conditional on, consumed as stated hypotheses: C2 (the
  verified floor X0 = 2^71 - 1; computational provenance), C7 (the
  SdW printed ceiling band), C8 (the 21'-certified ladder stall
  K >= q' -- L119), and Theorem 21' (L183); no input from SdW
  Lemma 7. [map: shortcut T]
status: proved
tier: 0
depends_on: [L2, L45, L229]
created: 2026-07-29T13:37:02Z
updated: 2026-10-07T20:26:45Z
---

# theory/g0_cycles/L575_corner_deviation_gap_fence

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L575_corner_deviation_gap_fence/_proof|_proof]]: Proof of L575: the letter and run laws from L45's drop identity,
the exact first-carry identity, the closed-form element bound
after m deviations, the corner caps by integer comparison, the
design fence, and the record of the superseded iterated bound.

[[theory/g0_cycles/L575_corner_deviation_gap_fence/_refutation|_refutation]]: Refutation of L575 as stated: the unconditional cell valuation
identity v_2(n Delta - 3^K) = v_2(n+1) is false at
(K, A, n) = (1, 3, 7); it requires the omitted hypothesis
v_2(n+1) < A. The orbit laws and corner caps survive under that
hypothesis.

[[theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/_index|evidence/]]: Three-leg machine-evidence aggregate for L575: the fence laws,
repaired cell translation, caps and vacuity verdicts; a separate
integer re-derivation of the caps and regression witness; and the
maintained first-deviation cap check. All three legs must pass.
The aggregate rejects optimized Python and removes PYTHONOPTIMIZE
from child environments so the first-deviation leg's assertions run.

***

**Significance.** The cheapest instrument on the corner ground: a
one-line, pre-design check that decides whether a proposed word
family can contain candidate words at all, BEFORE any certificate is
computed. It is exactly the "positional structure" consumption that
[[theory/g0_cycles/L5_real_relaxation_barrier/_index|L5]]'s row leaves open,
and it converts the corner window's word-side design space from open
terrain into a fenced strip: candidate words have their first two
deviation levels inside [1, 72] x [2, 186] (and inside
[1, 26] x [2, 114] when the base must be live). Its two standing
verdicts:
[[theory/g0_cycles/L574_corner_unit_interval_certificate/_index|L574]]'s
Theorem G is provably vacuous on the candidate set (exact (G2)
forces s_2 >= 139 > 114; its uniform sufficient staircase starts at
P_2 = 150; the depth-2 corollary's covered patterns include
fence-allowed ones -- at s_2 = 114, s_3 in [163, 252] clears both
the m = 2 gap cap and the staircase's first rung P_3 = 163 -- and
those sit off the candidate set only by the corollary's own
conclusion), and
[[theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/_index|L573]]'s
candidate-relevant content is carried 100% by the conductor prime
(the tail argument needs r >= 145 > 114), on at most 328389 words of
its family.

**Twin duty.** The laws (i) transport to the 3x-1 twin in the
mirrored coordinate, NOT verbatim: on the twin, a_i = 1 iff
x_i == 1 (mod 4), and the run law reads v_2(x-1) in place of
v_2(x+1) (witness that the verbatim transport is false: the twin
cycle 5 ->(a=1) 7 ->(a=2) 5 has a = 1 at 5 == 1 (mod 4), and its
first deviation is 2 while v_2(5+1) = 1). The fence constrains
POSITIONS, excludes nothing by
itself, and correctly leaves the twin's inhabited cells untouched;
sign enters only through which families a downstream instrument can
afford to kill. It is a design tool, not a closing argument, and
scores zero on
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/_index|the
corner_window door]]'s bar by construction.

**How to verify.** Walk [_proof.md](_proof.md) (five short steps).
From the repository root, run:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/main.py
```

The aggregate runs `util/gap_bound.py`, `util/independent_caps.py`, and
`first_deviation_cap/main.py`, and fails if any leg fails.

The first-deviation leg uses bare `assert`. The aggregate refuses an
optimized interpreter and removes `PYTHONOPTIMIZE` from each child's
environment so those assertions remain active. Run the standalone leg
with an unoptimized interpreter as well.

The first leg brute-forces the laws and certifies the caps and vacuity verdicts in exact
rational arithmetic. The second re-derives every cap in pure integer
arithmetic with no shared code and exhibits the witness against the
superseded iterated bound. The maintained first-deviation leg checks the
corner-window cap used in the repaired clauses. These checks retain their
stated scope and do not change the claim's standing.

**Standing.** Author-recorded repaired whole. The cell translation
states the hypothesis its valuation proof uses,
v_2(n+1) < A; the corner specialization verifies the stronger size
fence n+1 < 2^74 < 2^A. The predecessor's counterexample remains the
artifact of record in [_refutation.md](_refutation.md) and is an
executed regression fixture: it violates the new hypothesis rather
than the repaired conclusion. Independent adversarial audit of this
restated whole is the open act; no independent tier is asserted.

**Paths the records name.** The batch verification report
(`evidence/verify/report.md`) and the corner re-verification report
(`evidence/verify/corner_rescope_report.md`) list the paths they read at
their pins under the `math/` root that preceded the move of 2026-09-05.
Among them are evidence outputs that this repository treats as
regenerate-on-demand and never commits (`evidence/output/`, under
`docs/anatomy.md`, Claims), removed with no copy kept: L573's
`evidence/output/base_floors.tsv`, `classes.tsv`, `classes.tsv.summary`
and `probe.txt` (removed 2026-07-30), L574's
`evidence/output/depth2_summary.txt` (removed 2026-09-05), L618's
`evidence/output/_index.md` (removed 2026-08-05) and
`evidence/output/report.json` and `python_version.txt` (removed
2026-09-05), and L619's `evidence/output/result.json` (removed
2026-08-05); the records name them, and no retained file answers to
those paths. The re-verification report also names the mixed-rung door's
`evidence/mixed_rung/output_independent/` and `output_kill/` folders:
their `result.json` files are retained under the door's
`evidence/assets/mixed_rung/independent/` and `kill/`, where the report
points, while each folder's `_index.md` was dropped on 2026-08-05 and
its `SHA256SUMS.txt`, renamed into `output/independent/` and
`output/kill/` that day, on 2026-09-05, with no copy. It also names the
L618 size-law addendum's working tree
(`leads/size_law_addendum_package/`, with its `evidence/size_law_135/`),
which was never retained in this repository: the four basenames that
exist under L618's `evidence/size_law_135/` (`_index.md`, `pairs.tsv`,
`probe.py`, `result.json`) belong to the retained evidence and are not
comparable with the files the report read, and no `SHA256SUMS.txt`
exists there. Pages the records name that moved on 2026-09-05 are
re-pointed in the records at their current homes.

## Roadmap

- [x] Laws, caps, and design fence proved and certified two
  independent ways (author legs; the caps additionally re-derived by
  the independent refutation pass).
- [x] Vacuity verdicts on L573/L574 delivered (both rows were refuted
  as stated on their own consequence clauses and carry repaired
  statements, proved at tier 0; the fence's verdicts bind their
  repaired candidate-relevance clauses).
- [x] Independent adversarial audit returned: refuted-as-stated on
  the unconditional cell identity ([_refutation.md](_refutation.md)).
- [x] REPAIR: the cell identity is restated under
  v_2(n+1) < A; the stronger corner size fence is explicit, and the
  missing regression makes the documented 15-check leg contain
  exactly 15 exit-determining checks -- each falsifiable by
  perturbing the content it asserts, the tail-threshold comparison
  bound to L573's exact guard inequality rather than to two
  literals.
- [x] Clause (ii)'s first-deviation cap sharpened to s_1 <= 72 with
  the pinned extremal integer, the window floor made explicit in the
  hypothesis (load-bearing: without t_0 < n, n + 1 = 2^73 is
  admissible), and the unconditional s_2 ceiling moved 190 -> 186
  (`evidence/first_deviation_cap/`, exact integers, self-anchored on
  the filed 114/190 rows).
- [x] The batch fresh-context verification (report of record at
  `evidence/verify/report.md`): refuted-as-stated on the pinned
  necessity sentence (gap_bound.py:24, 150 stated as necessary; exact
  certified threshold 139, J = 2 attains) and the denominator-shifted
  guard (independent_caps.py:167); both repaired in place, evidence
  green at 28 PASS rows with the planted 4c regression. The
  mathematical core survived all attacks. Keeper harness:
  evidence/verify/ (the reviewer's frozen-pin instrument).
- [x] The later batch corner re-verification returned:
  REFUTED-AS-STATED (its L575 section,
  `evidence/verify/corner_rescope_report.md`) —
  "The repaired canonical frontmatter proposition survived every
  independent attack in this pass" but the page falsely said the
  plus-map orbit laws "hold verbatim" on the 3x-1 twin (witness: the
  twin cycle 5 -> 7 -> 5 refutes both the stated residue and
  v_2(x+1) laws; correct transport uses v_2(x-1) and residue
  1 mod 4), and the documentation advertised 15+12 checks where a
  fresh run prints 15+13 = 28. The repair corrects the twin-duty sentence
  to the mirrored transport with the report's witness and corrects the
  check counts — a successor tier-0 statement, not an upgrade; the
  frontmatter proposition itself was NOT refuted and is unchanged.
- [ ] The sweep-backed cap beyond size: the deep all-odd sweep
  (return_time_census_path `evidence/allodd_deep_sweep/`, two
  independent implementations, 340,978,513 integers, zero survivors)
  gives s_1 <= 43 and hence s_2 <= 141 at COMPUTATIONAL-EVIDENCE
  provenance -- consume it only at that provenance until an
  independent verification re-runs it; the statement
  clause carries the proved 72/186 caps, never these.
- [ ] Depth extension if a successor family needs it: caps on s_3 and
  beyond follow from the same element bound (the m = 2 instance
  already gives the h <= 138 comb cap); file as a sharpening of the
  repaired row, never a new claim.
- [ ] Precision debt on the depth-2 sentence: an exact measured
  footprint for Corollary G2's fence interaction exists (at most
  1402 of its 10395 outer-box pairs candidate-relevant — 8204 fail
  the m = 1 cap outright, 616 more admit no fence-compatible s_3 —
  and the fence provably excludes no window integer, needing
  v_2(x_{t+1}+1) >= 118 against ~2^71.3 window minima), derived on
  the corner-repairs verification chain but with no in-tree runnable
  evidence yet; the sentence upgrades only when the footprint
  computation lands under this row's evidence and re-runs green.

**Next:** independently audit the restated whole; then apply, do not
extend -- every future corner family design starts by checking (iii).
