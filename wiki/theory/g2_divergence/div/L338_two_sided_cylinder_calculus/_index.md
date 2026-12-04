---
name: theory/g2_divergence/div/L338_two_sided_cylinder_calculus
desc: |
  L338 (two-sided cylinder calculus at critical scale): Theorem F
  least-realizer bound for the Terras map (2^{5^s oddCount} <=
  (x+1)^{M s}, M s = (8^{s+1}-5^{s+1})/3); the corrected unique-rep
  hover threshold L**(j) ~ log_3(2) j via the in-run return-gap pin
  2^{E+1} > 3^{L-1}, sharpening L335's run-count law by E_dyn
  substitution (strict at L in {8,10} and all L >= 12); Lemma R:
  8(m+1)3^m <= 2^j forces dwell >= m+1 in B_j, so max dwell >=
  ~0.63 j. Proved; maps: Terras / Syracuse odd points.
tags: []
sources: []
id: L338
statement: |
  Maps. Part (a) is about the Terras map U(x) = x/2 (x even),
  U(x) = (3x+1)/2 (x odd) on positive integers; oddCount n x is the
  number of odd points among x, U(x), ..., U^{n-1}(x). Parts
  (b)-(c) use the Syracuse odd-point convention and the block
  vocabulary of L329/L335: j >= 2, B_j = [2^j, 2^{j+1}), runs,
  dwell_j, internal words with letters v in {1, 2}, letter sum E,
  E_min(L) = (L-1) + floor((L-1)/2), L*(j) = min{L : E_min(L) >=
  j+1}, and the run-count law N_j(L) <= 2^{j-E_min(L)} + L of
  L335(c), where N_j(L) = #{odd x in B_j : dwell_j(x) >= L}.
  Throughout, M s := (8^{s+1} - 5^{s+1})/3, so M 0 = 1 and
  M(s+1) = 8 M s + 5^{s+1} (the source display attaches the closed
  form to M(s+1) with an off-by-one exponent; repaired here --
  M 1 = 13, M 2 = 129).
  (a) THEOREM F (least-realizer bound): for every positive integer
  x and all integers n, s >= 0 with n <= oddCount n x + s,
  2^{5^s oddCount n x} <= (x+1)^{M s}. THRESHOLD COROLLARY: under
  the same hypothesis, 2^{5^s (n-s)} <= (x+1)^{M s}. At s = 1,
  as a real-arithmetic reading: D^{(1)}(n) >= 2^{5(n-1)/13} - 1,
  where D^{(1)}(n) is the least positive integer whose first n
  Terras points contain at most one even point.
  (b) CORRECTED UNIQUE-REP HOVER THRESHOLD: the letter sum E of
  every dwell-L in-block run obeys the return-gap pin 2^{E+1} >
  3^{L-1} (derived in-run, self-contained), hence E >= E_dyn(L) :=
  max(E_min(L), floor((L-1) log2 3)). Same-exact-word entries of
  B_j are congruent mod 2^E, so each exact internal word has at
  most one entry in B_j once 3^{L-1} >= 2^{j+1}: with L**(j) :=
  min{L : 3^{L-1} >= 2^{j+1}} ~ log_3(2) j, same-word repetition
  dies at L**(j), a linear gap (2/3 - log_3 2) j ~ 0.036 j below
  the combinatorial L*(j) of L329(e). Substituting E_dyn for E_min
  sharpens the law to N_j(L) <= 2^{j-E_dyn(L)} + L; the improvement
  is strict exactly at L in {8, 10} and all L >= 12 (first strict
  improvement at L = 8; unchanged at L = 9, 11), and the
  exponential term acquires the geometric envelope 2^{j-E_dyn(L)}
  <= 2^{j+1} 3^{-(L-1)}, per-dwell-step suppression ratio 1/3 (the
  source row records this sharpening by the figure "4/9", whose
  defining convention survives nowhere; repaired to the exact
  display above -- see standing prose).
  (c) LEMMA R (realization from below): if 8 (m+1) 3^m <= 2^j then
  some odd x in B_j has dwell_j(x) >= m+1; hence the per-block max
  dwell M_j satisfies M_j >= log_3(2) (j - log2 j) - O(1) --
  integer realizability cannot cap dwell below ~0.63 j.
status: proved
tier: 0
depends_on:
  - L329
  - L335
created: 2026-07-24T00:44:26Z
updated: 2026-12-04T02:10:50Z
---

# theory/g2_divergence/div/L338_two_sided_cylinder_calculus

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L338_two_sided_cylinder_calculus/_proof|_proof]]: Proof of L338: Theorem F by induction on the even-step budget
(split at the first even step; the exponent 8 is 3^5 < 2^8), the
in-run return-gap pin 2^{E+1} > 3^{L-1} from the run identity,
the unique-rep threshold L**(j) and the E_dyn-sharpened law with
the exact strictness set, and Lemma R by exact-word residue class
inside a pigeonholed itinerary arc.

[[theory/g2_divergence/div/L338_two_sided_cylinder_calculus/evidence/_index|evidence/]]: Machine evidence for L338: the repaired M closed form, Theorem F
exhaustively on small Terras orbits, the all-odd pinning, the
L**/L* tables, the E_dyn strictness set, the in-run pin +
uniqueness + sharpened law on exhaustive block censuses, Lemma
R's forcing per block, and the corrected census distribution's
internal arithmetic. Exact integers; exit 0 = green.

***

The claim controls divergence-relevant depth statistics from both
sides at the critical scale. From below the block scale: Theorem F
says an integer that stays nearly odd for n Terras steps must be
enormous (least-realizer bound), the run's first two-sidedly exact
cylinder bound in (x+1) coordinates. From inside the block: the
return-gap pin forces every dwell-L run to spend at least
(L-1) log2 3 halving bits, which kills same-word repetition a linear
gap EARLIER (L** vs L*) than the letter combinatorics of
[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index|L329]] alone
(supplier of the block vocabulary, the letter dichotomy, and the
Lemma T congruence consumed by part (b)'s uniqueness), and sharpens
the run-count law of
[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index|L335]]
(supplier of the law being sharpened in (b) and of the arc partition
that part (c)'s pigeonhole runs over). Lemma R is the matching lower
half: integer realizability cannot cap dwell below ~0.63 j, so the
dwell frontier of the DIV program is pinched between ~0.6309 j
(realized, part (c)) and L**(j) ~ 0.6309 j (unique-rep, part (b)) --
the two-sided calculus the title names.

## Standing

Proved; author-recorded (tier 0). The verification pass charged
to refute it is described in the standing addendum below; it
left only its reviewer harness (under evidence/verify/), not a
report or grade.
[[theory/g2_divergence/div/L338_two_sided_cylinder_calculus/_proof|_proof]]
re-derives all three
parts self-contained -- Theorem F by induction on the even-step
budget s with the split at the first even step (the exponent 8 is
exactly 3^5 < 2^8), the return-gap pin from the run identity (no
external waypoint is consumed: the pin's one-line proof is in
_proof.md sec 2.1 -- the absorbed content is the source lane's
unminted return-gap waypoint, the launch/exit-census pin
2^{E+1} > 3^g that the row of record consumed as a dependency;
this clause names that origin for provenance), and Lemma R by the
exact-word residue class
(mod 2^{E+1}) placed inside a pigeonholed arc of L335's itinerary
partition via the bracket 2^E < 4 3^m.

**Kernel provenance (caveat).** The source records Theorem F as
Lean-4 kernel-checked in pure-integer form (standalone project,
repo-pinned toolchain, axioms exactly [propext, Quot.sound], no
sorry/native_decide), with a bridge lemma to the frozen Terras map
in-file. That artifact lives in a workspace never ported into this
repository's lean/ tree; no lean field is filed here, and the claim
filed in this corpus is the paper theorem of _proof.md, standing on
this tree's verification alone. Porting the artifact is the
kernel_port door.

**Statement repairs (named).** Three source imprecisions are
repaired explicitly, none affecting substance:

1. The source row displays the closed form of the M-recurrence as
   "M(s+1) = 8 M s + 5^{s+1} = (8^{s+1}-5^{s+1})/3"; the closed
   form as attached is off by one (it would give M 1 = 1, but
   M 1 = 8 + 5 = 13). The correct alignment, filed in-statement,
   is M s = (8^{s+1} - 5^{s+1})/3 for all s >= 0 (integrality:
   8 == 5 == -1 mod 3). The s = 1 gloss 2^{5(n-1)/13} uses
   M 1 = 13 and is consistent with the repaired form only.
2. The source row records the (b) sharpening as "the suppression
   ratio to 4/9". No surviving source defines that figure's
   convention: it is not a ratio of the 2-power class counts (not
   a power of 2), and it matches neither the per-dwell-step ratio
   of the sharpened law (1/3 in the smooth envelope filed
   in-statement) nor the squared-ratio display convention of this
   lane (L329(d): 2/9; L335(e): 1/8; E_dyn form: 1/9, prefactor
   4). The statement here files the exact geometric envelope
   2^{j-E_dyn(L)} <= 2^{j+1} 3^{-(L-1)} instead and flags the
   figure.
3. The strictness set of the E_dyn improvement is stated with its
   exceptions ("unchanged at L = 9, 11") made explicit; the
   source's own verification recorded that "from L = 8 on"
   overstates. Also confirmed there: the return-gap pin's correct
   ratio direction is x_first/x_last > 1/2 (the source lane's
   one-line window-form proof printed the reciprocal; its
   statement was unaffected and the in-run derivation here uses
   the correct direction throughout).

**Recorded census data (earlier record, corrected numbers of
record; no row -- quotable constants only).** An exact per-block
max-dwell census over j = 2..1024 and j in {1536, 2048, 3072,
4096} was recorded and independently re-verified in the earlier
record, with its margin distribution corrected on re-verification
(a smoke-test file had been double-counted): 1027 blocks in the
census universe; margin M_j - L**(j) always in [-5, +3];
distribution {+3: 2, +2: 6, +1: 30, 0: 60, -1: 164, -2: 350,
-3: 332, -4: 82, -5: 1}; 98 blocks reach or pass L**; first
unique-rep exceedance attainment at j = 46 (x = 71106568281083);
largest-scale point j = 4096: M = 2585 vs L** = 2586 over ~10^1232
integers. Hovers at L*(j): zero everywhere in census range (max
M_j - L* = -1). These are recorded data about the finite census
range -- never a cap; the exceedance-tail question they calibrate
is the exceedance_tail_census door.

Consumers downstream: the run-count law with E_dyn is the form the
fully-kernel run-count cover
[[theory/g2_divergence/div/L348_run_count_law_kernel/_index|L348]]
(the all-windows kernel rebuild of the law; its balanced threshold
L3(j) is the same integer as L**(j) here for every j) supersedes
from that threshold on; below it the E_dyn form here remains the
smaller -- the minimum is always citable.

## Evidence

[[theory/g2_divergence/div/L338_two_sided_cylinder_calculus/evidence/_index|evidence/]]
re-checks every machine-checkable
display: the M-recurrence against the repaired closed form, Theorem
F exhaustively on small Terras orbits, the all-odd pinning, the
kernel constant 3^5 < 2^8, the L**/L* tables and gap, the E_dyn
strictness set, the pin + uniqueness + sharpened law on exhaustive
block censuses, Lemma R's forcing on every block in range, and the
corrected census distribution's internal arithmetic.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L338 as the critical-scale calculus of its floor lane: the return-gap
pin that kills same-word repetition a linear gap early, and the
realization lemma proving dwell cannot be capped below ~0.63 j]].

**Standing addendum (verification pass).** Author-recorded (tier 0): this card
describes a fresh-context refutation review -- the statement matched to the
row of record including both named repairs (the M closed-form alignment; the
unrecoverable "4/9" figure replaced by the exact envelope display), with the
known-false source fence wording confirmed absent from the filed pages by sweep;
the proof re-derived exactly (the pin telescoping, the uniqueness spacing, the
strictness arithmetic, Lemma R's carry bound and bracket with the 8 = 2x4 factor
split, and Theorem F's induction with lemmas F1-F4); both evidence modes green
with three mutation probes convicting red and fast, the census constants
honestly quoted-not-rerun; the doors honest (the kernel port claiming nothing
tier-wise until it lands, the exceedance tail labeled conjecture); and an
original attack with zero witnesses -- Theorem F on 144,936 instances in the
slip region including adversarial 2^a d - 1 forms and random 60-bit odds, Lemma
R re-run at mechanism level (the proof's own arc construction at j = 10..22,
sharper than the filed census), the Lemma T congruence on every non-trivial
same-word group, and the j = 46 first-exceedance witness independently confirmed
-- that failed to refute the claim. The review's two findings are folded as they
stand: the Theorem F Case-2 display chain in [_proof.md](_proof.md) carries
the exponent a M s throughout (the filed equality had dropped the M s factor;
the induction closes identically), and the absorbed waypoint's origin is named
in the Standing prose above. No report of that review (subject revision, paths,
scope, verdict, independence section) and no grade by a distinct grader is
retained, and no record names the revision it read, so the description confers
no tier. The review's harness is retained verbatim under
[[theory/g2_divergence/div/L338_two_sided_cylinder_calculus/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, not a report; the standing rests on the proof and evidence
named here and on that leg.

## Roadmap

- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject revision, paths, scope,
  verdict, independence section, parts (a)-(e)) and a distinct grader's grade
  retained under `evidence/verify/`; the retained reviewer harness there is a
  leg, not a report.
- [ ]
  [[research/g2_divergence/div/two_sided_cylinder_calculus_l338/doors/kernel_port/_index|kernel_port]]
  (open): relocate the recorded Theorem F Lean artifact into this repository's
  lean tree; until it lands, kernel standing is provenance prose only.
- [ ]
  [[research/g2_divergence/div/two_sided_cylinder_calculus_l338/doors/corridor_injectivity_plank/_index|corridor_injectivity_plank]]
  (open): Lemma U, checked sound twice in the earlier record, never proved out.
- [ ]
  [[research/g2_divergence/div/two_sided_cylinder_calculus_l338/doors/exceedance_tail_census/_index|exceedance_tail_census]]
  (open): extend the max-dwell census past j = 4096 and state the block-form
  coupling conjecture.
- [ ] The evidence page gives the rerun line as bare `python3 main.py` from
  the evidence folder. `main.py` imports the shared `tools` package, so that
  line runs only where the repository environment is active. Giving it as
  `uv run --no-sync python <path to main.py>` from the repository root, as
  L325's evidence page does, would close this.

**Next:**
1. Land
   [[research/g2_divergence/div/two_sided_cylinder_calculus_l338/doors/kernel_port/_index|kernel_port]]:
   a one-rewrite bridge plus audit-gate registration brings the recorded
   kernel check of part (a) into this repository's lean tree; it covers (a)
   only, so it would not by itself fill the lean field or change the tier.
2. Prove out
   [[research/g2_divergence/div/two_sided_cylinder_calculus_l338/doors/corridor_injectivity_plank/_index|corridor_injectivity_plank]]:
   with any certified occupancy exponent below 1 it drops the corridor channel
   from the spray residual list.
3. Run
   [[research/g2_divergence/div/two_sided_cylinder_calculus_l338/doors/exceedance_tail_census/_index|exceedance_tail_census]]
   to calibrate the ~3^{-k} exceedance tail and put the coupling conjecture (any
   g(j) << 2^{beta j}, beta < 1, closes hover via L335(f)) on the record as a
   target.

## Research

Approaches and exploratory work concerning L338 are collected in
[[research/g2_divergence/div/two_sided_cylinder_calculus_l338/_index|its research collection]].
