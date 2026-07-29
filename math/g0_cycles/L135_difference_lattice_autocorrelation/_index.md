---
name: g0_cycles/L135_difference_lattice_autocorrelation
desc: |
  L135 (difference lattice autocorrelation): the 2-adic difference
  lattice of a T-cycle IS the parity-word rotation autocorrelation;
  run starts of runs of length >= k all lie in the single class
  -1 mod 2^k, giving exact separation bookkeeping (sharp on the -17
  cousin cycle) and a second, separation-route derivation of the
  m-log window ceiling shape. Proved; map: T.
tags: []
sources: []
id: L135
statement: |
  Shortcut map T (T(n) = (3n+1)/2 for odd n, n/2 for even n), both
  signs; the all-odd fixed point -1 is excluded from run-start
  statements as degenerate. (A) For distinct odd integers x, x',
  v_2(x - x') equals the length of the longest common prefix of the
  forward parity words of x and x' under T. For a T-cycle of period
  n: all n elements are pairwise distinct mod 2^n; for odd elements,
  v_2(y_i - y_j) equals the agreement length A_ij of the two
  rotations of the cyclic parity word starting at positions i and j;
  and every A_ij <= n - 1, by periodicity alone. (B) In any T-cycle
  with run starts z_1, ..., z_m of maximal odd-run lengths k_1, ...,
  k_m: v_2(z_i + 1) = k_i exactly, so the starts of all runs of
  length >= k lie in the single class -1 mod 2^k; hence
  v_2(z_i - z_j) >= min(k_i, k_j) for every pair and
  (m_k - 1)*2^k <= x_max - x_min, where m_k is the number of runs of
  length >= k. Bookkeeping: K = sum_k m_k <= m*k* + (k_max - k*)
  with k* the largest k with m_k >= 2 (k* = 0 if none). Sharp: the
  -17 cousin cycle attains the bookkeeping with equality
  (7 = 2*3 + 1). Sign-uniform; false over the real relaxation. (C)
  Under Simons--de Weger Lemma 12 at printed strength, every
  nontrivial positive T-cycle with least element x_min >= 3.3e4 --
  in particular any cycle above a published verification floor
  (SdW's X_0 = 5*2^60, Barina's 2^68/2^71) -- satisfies
  K <= m*(log_2 A + 14.3*log_2 K + c_3) + 1, with
  A = x_max/x_min the all-element spread and
  c_3 = 13.3*(0.46057/ln 2) - log_2 3, certified 7.25 < c_3 < 7.26.
  [map: T]
status: proved
tier: 1
depends_on: [L3, L5, L116, L118]
created: 2026-07-23T16:30:00Z
updated: 2026-07-29T00:18:33Z
---

# g0_cycles/L135_difference_lattice_autocorrelation

[[g0_cycles/_index|..]]

[[g0_cycles/L135_difference_lattice_autocorrelation/_proof|_proof]]: Proof of
L135: the prefix isometry and cycle autocorrelation dictionary (A) from the
cylinder bijection, the run-start congruence separation with exact bookkeeping
(B) from the run condition, and the separation-route window crossing (C) from
L3's minimum bound and Simons--de Weger Lemma 12.

[[g0_cycles/L135_difference_lattice_autocorrelation/doors/_index|doors/]]: Doors
on L135: the algebraic-conjugacy reframing (walled -- no functional-equation or
polynomial-dynamics structure with m-independent heights exists; three
implementations terminate in mapped blind layers) and ascent control (open --
the exact missing inequality both ceiling mechanisms saturate at).

[[g0_cycles/L135_difference_lattice_autocorrelation/evidence/_index|evidence/]]:
Machine evidence for L135: exhaustive and fixed-pair isometry checks, cycle
autocorrelation on the trivial and cousin cycles, run-start separation and
bookkeeping with the -17 sharpness witness, segment sign-uniformity, the
certified two-sided c_3 enclosure, the algebraic-conjugacy door witnesses, and
mutation falsifiability. Exact arithmetic; ~0.1 s.

[[g0_cycles/L135_difference_lattice_autocorrelation/leads/_index|leads/]]:
Leads of L135: two printed-source hunts for Part B's provenance
rider -- the Terras run-start source (the rider is the Terras 1976
parity-vector coding theorem at the all-ones word; the primary
text is held on the collatz shelf) and the Sinai structure source
(the ergodic line prints the single-AP realizer as Sinai's
Structure Theorem, restated in the held Kontorovich-Lagarias
paper). Either closing demotes Part B to a citation.

***

**Conventions.** A T-cycle traversal of period n has K odd elements
y_1, ..., y_K in cyclic order and parity word w (length n, K ones);
its maximal odd runs (the local minima structure) have starts z_1,
..., z_m and lengths k_1, ..., k_m with sum k_i = K;
m_k := #{i : k_i >= k}, k_max := max k_i, and k* := max{k : m_k >= 2}
(zero when there are fewer than two runs; with m >= 2 runs k* is the
second-largest run length, so k* >= 1). x_min and x_max are the
smallest and largest cycle elements and A := x_max/x_min is the
all-element spread; the minima spread R (largest/smallest odd local
minimum) satisfies R <= A. Lambda := n ln 2 - K ln 3 is the
natural-log margin.

**Significance.** Part A is an exact dictionary between the word side and the
difference-lattice side of a cycle: the 2-adic metric structure of the
cycle-element set -- equivalently of the root set of the cycle polynomial prod_j
(X - y_j) -- is precisely the rotation autocorrelation profile of the parity
word. The dictionary exists only because all K odd elements are rotations of ONE
closed word; it is the pairwise, closure-coupled form of the
address-vs-magnitude tension that L118, the joint local blindness claim, states
globally. Part B extracts the one non-vacuous exclusion shape the dictionary
offers: word-forced congruence agreement (equal-length runs start in one class
mod 2^k) pitted against window-allowed sizes, with exact bookkeeping that the
-17 cousin cycle saturates. Part C crosses that separation against the
Archimedean window and recovers the m-log-ceiling shape -- the same wall as the
minima-spread ceiling of L116, by a second, independent mechanism (congruence
separation instead of one-step-height chaining), with the all-element spread A
in place of the minima spread R. The triangulation is the content: two
mechanisms saturate at the same missing input, ascent control. The doors record
where the dictionary cannot be pushed further:
[[g0_cycles/L135_difference_lattice_autocorrelation/doors/algebraic_conjugacy/_index|algebraic_conjugacy]]
(walled: no conjugacy or functional-equation reframing with m-independent
heights exists) and
[[g0_cycles/L135_difference_lattice_autocorrelation/doors/ascent_control/_index|ascent_control]]
(open: the exact missing inequality).

**Honesty: what this claim does and does not exclude.** Parts A and B
are identities and congruences -- they exclude nothing by themselves.
Part C is a consistency variant, NOT a new exclusion mechanism: it
rederives the ceiling shape of L116 without the Simons--de Weger
Lemma 6/7 chaining, but since R <= A, the minima-spread ceiling
applied to any ascent bound is never weaker than Part C. Tower-shaped
words escape Part C exactly as they escape the minima-spread ceiling:
log_2 A is unbounded over admissible words (L118). Part B genuinely
spends integrality -- it is false over the real relaxation (L5, the
real relaxation barrier): real tower witnesses place run starts at
arbitrary real positions with no congruence separation.

**Statement provenance.** The registry statement (Parts A-C above) is the claim;
the source analysis also recorded a route-status verdict (the closure of the
algebraic-reframing door with three named obstructions), which is not a
mathematical proposition and lives here as the walled
[[g0_cycles/L135_difference_lattice_autocorrelation/doors/algebraic_conjugacy/_index|algebraic_conjugacy]]
door rather than as a statement part. An elementary provenance note carries over
with Part B: the run-start separation, elementary as it is, has no located
printed source in the Simons--de Weger or Hercher line (their chains bound
one-step heights via convergents, not congruence separations of run starts); if
a printed source is located, Part B demotes to a citation without content
change. The separation is the halo law's single-word instance:
[[wall/adelic/L219_halo_law/_index|L219's Theorem H at d = +1, V = (1) --
branch fixed point x_+((1)) = -1, the very point Part B excludes as
degenerate -- reads v_2(y + 1) as the agreement length of y's parity word
with 1^infinity, which at a maximal run start is exactly v_2(z_i + 1) = k_i
and the single class -1 mod 2^k]]. L219 credits the underlying isometry to
the printed Bernstein--Lagarias conjugacy
([[library/collatz/analytic/_index|the analytic shelf's held card]], read
here only through L219's attribution, never directly), so the rider's
printed-source hunt runs through that line rather than the cycle-bound
literature searched above.

**How to verify.** [_proof.md](_proof.md) proves all three parts; A and
B are self-contained given the cylinder bijection (L118, part A) and
the run condition (L116, part A); C additionally consumes
x_min < K/(3 Lambda) (L3) and Simons--de Weger Lemma 12 at printed
strength, under the explicit floor hypothesis x_min >= 3.3e4 that
admits it (the L116, part B discipline). `evidence/main.py`
machine-checks every checkable leg in
exact arithmetic: the isometry A(i) exhaustively on small odd pairs
of both signs plus fixed deterministic large pairs, A(ii) on the
trivial and all three cousin cycles, the run condition and Part B
separation/bookkeeping on the cousin cycles and on orbit segments of
both signs, the -17 equality witness, the two-sided c_3 enclosure by
an atanh-series method with explicit tail bounds (cross-checked
against the shared certified log2 enclosure), the door witnesses (the
3/2 difference-ratio obstruction and the K = 2 integral interpolant),
and mutation falsifiability of the harness.

**Dependency roles.**
[[g0_cycles/L118_joint_local_blindness/_index|L118 supplies the
parity-cylinder bijection]] behind Part A,
[[g0_cycles/L116_sdw_ceiling_anatomy/_index|L116 supplies the exact
run condition and ceiling-entry discipline]] behind Parts B and C,
[[g0_cycles/L3_cycle_product_identity/_index|L3 supplies the
minimum-versus-margin bound]] crossed in Part C, and
[[g0_cycles/L5_real_relaxation_barrier/_index|L5 supplies the real
tower witnesses]] showing Part B's integrality content. The
[[library/diophantine/linear_forms/_index|linear-forms shelf's held
Simons--de Weger card grounds the Lemma-12 input]] used at printed
strength in Part C.

**Area frame.** [[g0_cycles/_index|The g0_cycles chapter frames the
parity-word and Archimedean window lanes that L135's difference lattice
joins]].

**Standing.** Proved: the proofs re-derived on this page's terms
and the evidence green. Holding at tier 1: an independent
fresh-context refutation campaign -- a small-cycle census to
n = 16 via exact realizers confirming {1-2, -5, -17} with parts
A/B verified on each, the bookkeeping exhausted over all cyclic
words to n = 14, the isometry closed independently on mixed-sign
pairs, and an independent two-sided c_3 enclosure -- failed to
refute the claim; the part-C floor hypothesis is explicit in the
statement, and the dependency and convention lines above reflect
the campaign's findings. Part C's external input, Simons--de
Weger Lemma 12, is consumed at printed strength from the literature
and is not re-proved here; the claim's tier is capped by that
citation, as it is for the minima-spread ceiling family.

## Roadmap

The delivered parts and the walled algebraic-conjugacy route are
folded into Standing. Two live obligations remain:

- [ ]
  [[g0_cycles/L135_difference_lattice_autocorrelation/doors/ascent_control/_index|ascent_control]]
  -- the exact missing inequality both ceiling mechanisms saturate at: log_2
  A <= f(m, K) with f sublinear in K/m.
- [ ] Part B provenance rider: the run-start separation has no
  located printed source in the Simons--de Weger or Hercher line;
  if one is found, Part B demotes to a citation without content
  change. The separation is the halo law's single-word instance
  ([[wall/adelic/L219_halo_law/_index|L219's Theorem H at V = (1);
  the provenance paragraph above states the specialization]]), so
  the hunt runs through L219's Bernstein--Lagarias attribution
  line and
  [[g0_cycles/L135_difference_lattice_autocorrelation/leads/_index|the
  two filed printed-source leads]], not only the cycle-bound
  literature.

**Next:**

1. Ascent control -- provably closure-global (no local or word-side
   proof can exist), so any attack routes through the closure
   congruence; even granted, the route still needs floor growth or
   an m-aware margin bound.
2. Settle the Part B provenance rider: work the two filed leads --
   [[g0_cycles/L135_difference_lattice_autocorrelation/leads/terras_run_start_source/_index|the
   Terras run-start source, a primary-text read on the held Terras
   1976 scan]] and
   [[g0_cycles/L135_difference_lattice_autocorrelation/leads/sinai_structure_source/_index|the
   Sinai structure source, the single-AP realizer print in the held
   Kontorovich--Lagarias restatement]] -- with L219's
   Bernstein--Lagarias attribution line standing as the independent
   second path; either lead's endpoint closes the rider.
