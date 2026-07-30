---
name: g0_cycles/L371_t_equals_f
desc: |
  L371 (T = F identity package): the cell threshold T = 3^K/Delta
  and the floor F = T(1 - (2/3)^K) are never equal (gap 2^K/Delta);
  two-word spectrum below 3^K; the strip [F, T] closed at the
  integer level three ways with exceptions exactly classified;
  corner slice (T, T + 2^29.96] killed by three modexp residues at
  17218217 (+ 9343 at q45); m-graded floor E*(m, K) with unique
  minimizer, the m >= 2 seal, and the floor-motion no-go. Proved;
  map: Syr.
tags: []
sources: []
id: L371
statement: |
  At every cycle cell (K, A), K >= 1, A > K, of the Syracuse map
  Syr(x) = (3x+1)/2^{v2(3x+1)} on odd integers -- and of its 3n-1
  twin, with Delta = 2^A - 3^K resp. Delta' = 3^K - 2^A positive --
  with T := 1/(2^{delta} - 1) (delta = A - K log2 3) and
  F := (3^K - 2^K)/Delta: (i) T = 3^K/Delta exactly,
  F = T(1 - (2/3)^K) exactly, and T - F = 2^K/Delta > 0 -- T and F
  are never equal, the gap being the tail of the infinite geometric
  carry. (ii) Two-word spectrum: the cycle-word carry sums S(w) that
  are <= 3^K are exactly S0 = 3^K - 2^K and S1 = 3^K - 2^{K-1}, each
  from a unique word; S = 3^K is never attained (x = T is impossible
  outright); the next value is 3^K + 2^{K-2}. (iii) The strip [F, T]
  is closed at the integer (cycle-element) level three independent
  ways -- size/congruence kill, the m >= 2 seal, ledger-prime
  certificates -- with the inhabited exceptions exactly classified:
  forward (1,2) and (2,4) with x = 1; twin (1,1), (K,K) all K with
  x = 1, and (2,3) with x = 5 = F' and x = 7; complete for K <= 10^5
  both signs by sweep and for all K via the L328 irrationality
  measure (crossover K* = 99). (iv) Corner certificate kill: at the
  corner cell (K, A) = (205632218873398596256, 325919355854421968365)
  no cycle element lies in [F, T + H*], H* = T((2/3)^{74} -
  2(2/3)^K) ~ 2^{29.96}, by three modexp residues at the determinant
  prime 17218217 (10992628, 17032249, 13945886); the same closure
  holds at spine cells j <= 8 and, via the banked determinant prime
  9343 (residues 4702, 3547, 7704), at the q45 cell. (v) m-graded
  floor: min-rotation words with exactly m >= 2 blocks exist iff
  K >= 2m and A >= K + m, and min S = 3^K - 2^K + E*(m, K) with
  E*(m, K) = 3^{2m} 2^{K-2m+2} - 5*2^{K+m} + 2^K and a unique
  minimizer; in particular the m >= 2 seal S >= 3^K + 2^{K-2}, tight.
  (vi) Floor-motion no-go: T < 1/Lambda <= X* for every width-lemma
  ceiling X* = C/(Lambda - ws), C >= 1, so Lemma-F-shape floor
  motion never closes a cell. The core (i)-(vi) consumes no
  conditional claim; the all-K tail of (iii) consumes L328.
  [map: Syr]
status: proved
tier: 1
depends_on: [L2, L328]
created: 2026-07-23T18:00:00Z
updated: 2026-07-30T13:26:40Z
---

# g0_cycles/L371_t_equals_f

[[g0_cycles/_index|..]]

[[g0_cycles/L371_t_equals_f/_proof|_proof]]: The complete elementary proofs of
L371: the exact identity, the two-word spectrum, the m >= 2 seal, the m-graded
floor with unique minimizer, the strip classification with its all-K tail, the
certificate lemma with corner/spine/q45 instantiation, the closed slice, and the
floor-motion no-go.

[[g0_cycles/L371_t_equals_f/doors/_index|doors/]]: Doors of L371: extending the
per-cell determinant-prime certificates to new cells (open), and the
depth-forces-low-m converse as a joint constraint for bottom-of-window attacks
(dormant).

[[g0_cycles/L371_t_equals_f/evidence/_index|evidence/]]: Machine evidence for
L371, exact arithmetic throughout: the identity grid both signs, exhaustive
spectrum/seal/graded-floor enumerations, realized-cycle gates, the strip
classification (enumeration, A-audit, reduced sweep, exact L328 crossover), the
corner/spine/q45 ledger certificates from scratch, window parameters and corner
constants by exact rational log enclosures, and the closed-slice mechanism at
small cells.

[[g0_cycles/L371_t_equals_f/leads/_index|leads/]]: Leads of L371: the schedule-deviation form of the corner budget
functional -- the exact reformulation B_k = sum (2/3)^{d_j} with the
ballot floor and the (3/2)^{c-1} = 2 cancellation that puts the
budget/window pair exactly on the boundary of deductive power.

[[g0_cycles/L371_t_equals_f/routes/_index|routes/]]: Routes of L371: researched, actionable approaches built on the T = F
strip machinery -- currently the Beatty-ballot rigidity substrate,
the exact lattice form of the cycle-minimum schedule constraint at
convergent cells.

***

**Significance.** Two constants govern the bottom of every cycle cell: the
threshold T = 1/(2^delta - 1) that prices the Archimedean margin (the fixed
point of the cell's affine cycle map with virtual carry 3^K -- the +1
entering once, as the unit in 2^A T = 3^K(T + 1)), and the floor
F = (3^K - 2^K)/Delta proved by the extremal all-ones word (the +1 entering
K times, as the carry ledger). At the corner cell they agree to
floor(K log10(3/2)) = 36,210,036,323,830,177,782 decimal digits, which is
why they were long printed as one number; this claim is the exact statement
of what is true instead: T and F are never equal, their gap 2^K/Delta is
exactly the tail of the geometric carry the word does not live long enough
to make (T is the carry sum of the infinite all-ones word, F of its K-step
truncation), and the strip [F, T] between them -- which no prior statement
covered -- is cycle-free at every cell outside an exactly classified trivial
family. The classification's scope boundary is the realized universe itself:
the exceptional cells are precisely where the known cycles of the two signs
live, and the twin 5-cycle realizes the Lemma-F extremal word at F' exactly,
so no instrument built on this claim can pretend to exclude what the twin
realizes.

The package seals window edges downstream: any window statement whose floor
has the Lemma-F shape at threshold T (rather than the strictly smaller
proved floor F) is justified by the m >= 2 seal with strict headroom
2^{K-2}/Delta -- see [[g0_cycles/L229_w92_window/_index|L229]] and the W92*
crown for the windows this touches. The m-graded floor turns the per-m
restricted-minimum question into a closed form with a uniqueness clause, and
transfers 2-adically: v2(x_min + 1) <= K - 2m + 2 -- the Archimedean
m-grading and the 2-adic depth ceiling at the pin -1 are the same grading.
The no-go (vi) is the repricing fact: since e^Lambda - 1 > Lambda, the
threshold T sits strictly below every width-lemma ceiling of the
L183-lineage shape, so fused windows are nonempty in the reals at every cell
and every rung -- closure can never come from floor-side sharpening,
including the entire m-grading of this claim; it must come from the ceiling
side or from non-width instruments.

**The determinant prime 17218217.** Here it is a kill instrument: it divides
the corner Delta, so each of the three candidate numerators in [F, T + H*]
dies by one modular exponentiation (the certificate lemma in
[_proof.md](_proof.md), order form: for p | Delta, p | 3^K - 2^{K-g} iff
ord_p(2) | A - K + g). The same number is the first known prime of the
fence-cell conductor D_43 -- that framing, and the number's second role,
live on [[g0_cycles/L372_area1_shell/_index|L372]]. One number, three
claims in this tree, one canonical statement of each role; the third,
ledger-instrument role in deficit pricing lives on
[[g0_cycles/L531_deficit_ledger_trichotomy/_index|L531]], the fresh
mint of the surviving arithmetic after the L373 deficit row was
refuted as worded.

**Scope and honesty.** The core (i)-(vi) is elementary, self-contained
integer mathematics: it consumes no conditional claim, no window stack, no
block-count closure. The single consumption is the all-K tail of the
classification (iii), which uses the L328 effective irrationality measure
for log2 3 (|log2 3 - p/q| > 1/(360 q^{14.3})): a strip candidate beyond the
sweep forces ||K log2 3|| < ~2^{2-K}, and the measure integerizes this to
2^{10(K-2)} <= 360^{10} K^{133}, whose failure set is exactly K <= 98 --
crossover K* = 99, covered by the K <= 10^5 sweep with three orders of
margin. The certificate kill (iv) is not residue-only: the reduction of
[F, T + H*] to three candidate numerators is theorem work (the spectrum
quantization plus the slice argument in [_proof.md](_proof.md)); the residues
finish it. Compositions beyond this claim's statement -- notably the corner
bound x_min > T + 2^56 obtained by composing with a recorded-only slice
exclusion -- are deliberately excluded: they consume claims at weaker
standing, and this page asserts nothing on their account.

**Dependency roles.**
[[g0_cycles/L2_cycle_equation_admissibility/_index|L2 supplies the
exact cycle equation whose carry sums define F and T]], while
[[g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the
effective irrationality measure]] used only to close the all-K tail
of the strip classification. The
[[library/diophantine/linear_forms/_index|linear-forms shelf holds
the Wu, Waldschmidt, and Simons--de Weger source chain grounding
L328's imported measure]].

**Area frame.** [[g0_cycles/_index|The g0_cycles chapter frames the
cycle-cell floor, strip, and determinant-certificate lane that L371
unifies]].

**How to verify.** [_proof.md](_proof.md) is self-contained and elementary
throughout (the deepest inputs are geometric series and one convexity
inequality). `evidence/main.py` re-verifies every clause in exact integer
and rational arithmetic: the identity on a cell grid both signs; the
spectrum, seal, graded floor, and minimizer uniqueness by exhaustive word
enumeration; the strip classification by full enumeration plus orbit
simulation at small cells, the A-reductions across all A, the reduced sweep,
and the exact integerized L328 crossover; the corner, spine, and q45
certificates from scratch (primality, divisibility, orders, all ten
residues); and the realized-cycle gates. The window parameters b1 and the
corner constants (T's print, the digit count) are certified by exact
rational log enclosures rather than floating-point evaluation, so no clause
carries a numerics rider. Runtime: seconds in `--quick`, a few minutes in
the default full run (the K <= 10^5 sweep and K <= 60 all-A reduction audit).

**Standing.** Proved by the self-contained arguments in
[_proof.md](_proof.md) and re-verified green here. The strip closure is
triply redundant by design -- a size argument, a word-geometry seal, and
portable per-cell integer certificates. Holding at tier 1: an
independent fresh-context refutation campaign -- the T/F identities
re-derived exactly with the strict gap, the two-word spectrum exhausted
on small cells, the clause-(iii) exceptions shown inhabited and complete
in both signs, E*(m, K) brute-forced, the L328 split checked honest
(K* = 99, the K <= 1e5 sweep certified), all nine corner/spine/q_45
residues with ord = 40609 and the b1 ladder reproduced exactly, and all
three 17218217 modexp residues recomputed to a match, with both evidence
modes exit 0 -- failed to refute the claim.

**Estate note.** The old corpus's registry row L360 (the N5 modexp
bridge at block granularity) is absorbed by this page's content, as is
the old corpus's thread_am_sub_remint roadmap item; the old ids are
retired, not refiled.

## Roadmap

The delivered package and floor-motion no-go are folded into
Standing. Two compositional moves remain:

- [ ] Extend the determinant-prime certificates to further cells --
  translate cells, the doubled-corner descent sector, future slice
  endpoints:
  [[g0_cycles/L371_t_equals_f/doors/ledger_extension/_index|ledger_extension]].
- [ ] The depth/block-count pinch as a joint constraint (dormant, awaiting a
  bottom-of-window instrument to compose with):
  [[g0_cycles/L371_t_equals_f/doors/depth_block_pinch/_index|depth_block_pinch]].

**Next:**

1. Ledger extension is the live move and needs only target selection:
   one small-prime sweep per cell, three modexps per kill; certificates
   compose with enumeration-based slice exclusions (enumeration kills
   the interior, the residue kills the endpoint).
2. Revisit depth_block_pinch when a depth-stratified bottom-of-window
   attack exists -- its bite is at small-K cells or inside
   enumeration-shaped attacks, not at the corner.
