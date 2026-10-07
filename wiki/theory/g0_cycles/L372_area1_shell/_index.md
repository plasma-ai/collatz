---
name: theory/g0_cycles/L372_area1_shell
desc: |
  L372 (area-1 shell theorem): at every CF-convergent level j >= 3
  of log2 3, no single +-1 height defect of any rotation of s_j
  (seam/wrap included, both signs) satisfies D_j | rho, so no
  integer 3x+-1 cycle of either sign has a parity word in the
  area-1 shell; all-j via the L328 irrationality measure; per-prime
  obstruction retired; overshoot theorems U/K/S/CG/M + saturation
  law; 17218217 | D_43, first known prime of the fence-cell
  conductor. Proved; map: exact (3x+-1)/2^e steps.
tags: []
sources: []
id: L372
statement: |
  Words are finite sequences w = (e_0, ..., e_{k-1}) of positive
  integers, the 2-adic step exponents of the exact dynamics
  x -> (3x + c)/2^e, c = +-1, on nonzero integers of either sign;
  heights E_0 = 0, E_i = e_0 + ... + e_{i-1}, E = E_k;
  rho(w) = SUM_{i<k} 3^{k-1-i} 2^{E_i}; D(w) = 2^E - 3^k. For
  alpha = log2 3 with continued-fraction convergents p_j/q_j, write
  D_j = 2^{p_j} - 3^{q_j} (the level-j conductor) and s_j for the
  standard word at (q_j, p_j) (s_0 = (1), s_1 = (2),
  s_j = s_{j-1}^{a_j} s_{j-2}). (i) SHELL THEOREM: for every
  convergent level j >= 3, no word in the area-1 shell of the
  balanced necklace at (q_j, p_j) -- any single +-1 interior height
  defect of any rotation of s_j, seam/wrap defects included, both
  defect signs, letter validity not required -- satisfies
  D_j | rho(w'); hence no integer cycle of x -> (3x + c)/2^e,
  c = +-1, either sign of integers, has a parity word in the area-1
  shell at any convergent level. The proof is inverse-free and
  consults no prime of D_j; levels j in {3, 4, 6} close by exact
  finite scan, all other j <= 13 are certified per-position, and all
  j >= 14 follow from the master inequality Cond+(j), which the L328
  effective irrationality measure proves at once. (ii) The per-prime
  obstruction previously attached to this stratum ("exclusion needs
  one prime of D_j avoiding all sweep points") is retired; the
  mechanism's true boundary is the two-defect corner/straddle
  family (a three-monomial integer, five signed 2-3-monomials with
  the unit conductor expanded). (iii) Overshoot bank: Theorem U
  (two distinct area-1 hits at a corridor cell force
  |D| < 81 * 3^{k/2});
  Theorem K (at every level with q_j even and j odd, quadratic
  reciprocity kills the raise side: 491 certified levels to CF depth
  2997, first kills j = 7, 15, 21, 23, 31, 33, 37, 43); Theorem S
  (every area-<= m hit at a cell is realized as an integer 3x+-1
  cycle with elements in an explicit window of size ~ q_j q_{j+1} --
  the sign input at the area-4 wall, where the 3n-1 twin is admitted
  exactly); Theorem CG (the old-prime radical of D_j carries at most
  8 sqrt(alpha q_j) + j bits, unconditionally; the unique nontrivial
  cross-level gcd through j = 16 is gcd(D_4, D_11) = 23);
  Theorem M (exchange law: for every word w' at (k, E),
  area(w', b) >= (E - k) - m(w'), m(w') the number of letters >= 2,
  rotation-invariant and sharp, so the area-<= A shell lies entirely
  in the top m-band [E - k - A, E - k]); and the certificate
  saturation law (a certificate prime ell | D_j leaves
  ~ (stratum size)/T_ell survivors, T_ell the order of <2, 3>
  mod ell, so a level-uniform certificate route needs primes with
  T_ell on the order of q_j). (iv) 17218217 divides D_43: the first
  known prime of the fence-cell conductor, with rho(s_43) != 0
  mod 17218217 verified at the cell through the necklace ladder.
  Clause (i)'s all-j closure and Theorem U's tail consume L328;
  everything else is self-contained. [map: exact (3x+c)/2^e steps,
  letters = 2-adic exponents]
status: proved
tier: 0
depends_on: [L328]
created: 2026-07-23T18:20:00Z
updated: 2026-10-07T22:50:25Z
---

# theory/g0_cycles/L372_area1_shell

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L372_area1_shell/_proof|_proof]]: The complete proof of L372: the unit reduction through the
Wronskian ladder identity, the three-regime exclusion (head /
tail / window) for the base word, the rotation and wrap closure,
the Cond+ master inequality and its L328 closure for all j >= 14,
the cycle corollary, the overshoot theorems U/K/S/CG/M, the
certificate saturation law, and the fence-cell prime.

[[theory/g0_cycles/L372_area1_shell/evidence/_index|evidence/]]: Machine evidence for L372, exact arithmetic throughout: the
certified convergent table with sign alternation, the exact
Wronskian ladder, exhaustive shell scans at j <= 8 (superset,
zero hits), certified reduced sweeps at j = 9..13, subgroup
certificates at levels 13/15/18/19 with enclosure-certified
conductor signs, the Cond+ table and both EIM closure chains,
the overshoot theorems' machine legs (U/K/S/CG/M), the
saturation-law instance, and the fence-cell prime at D_43.

***

## Significance

The balanced necklace at a convergent cell (q_j, p_j) is the unique
area-0 word class; its exclusion (no cycle word is exactly balanced)
was already known through the Wronskian rigidity package (the
[[theory/g0_cycles/L337_necklace_gcd_package/_index|L337]]
lineage: the bilinear concatenation identity, rotation transport,
and the ladder closed form
rho_j D_{j-1} - rho_{j-1} D_j = (-1)^j 2^{p_j + p_{j-1} - 2}, all
re-derived in [[theory/g0_cycles/L372_area1_shell/_proof|_proof]] so this
page stands alone). This claim pushes the exclusion one full shell
out, uniformly in j: every single-defect neighbor of every rotation
dies too, at every convergent level, with no per-prime information
about D_j consulted anywhere. That retirement is the conceptual
point -- the stratum's named obstruction had been "find a prime of
D_j avoiding all sweep points; none suffices as-is", and the proof
shows the sweep points never needed prime-by-prime avoidance: after
multiplying by the unit D_{j-1} and collapsing through the Wronskian
identity, every defect becomes an exact 2-or-3-term integer that is
either Archimedean-small against |D_j| or pinned and killed
2-adically or 3-adically. The step from "every level checked" to
"every level j >= 14" is the one place the shell leaves elementary
ground: the master inequality Cond+(j) closes there against
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective
irrationality measure for log2 3]], consumed at its stated strength.

The overshoot bank maps what lies beyond the shell. Theorem M's
exchange law locates every bounded-area shell inside the top m-band
of the fence's block-count coordinate -- a bounded-radius shell
theorem can never reach low m, which is where the m = 92 fence cell
(the 43rd convergent, cross-referenced at
[[theory/g0_cycles/L371_t_equals_f/_index|L371's cell-threshold
package]]) does its accounting. Theorem S
names the sign input: at area 4 the 3n-1 twin cycle is realized, so
any push past area 4 that is uniform in the sign c is false as
stated -- the wall is real, not an artifact (convention flag: the
twin word's prefix-height area is 4 under the fixed representative
and 3 minimized over rotations of both necklaces, so the wall's
location is stated only up to that unpinned convention -- recorded
on the two_defect_frontier door, which consumes no "area 4 exactly"
fence). Theorem U kills
multiplicity at area 1 for all cell sizes; Theorem K removes entire
defect sides at 491 levels by quadratic reciprocity alone;
Theorem CG bounds how much old-prime mass any conductor can carry,
Baker-free. The saturation law prices the alternative certificate
route: a prime ell | D_j cuts survivors by only its 2-3
multiplicative rank T_ell, so closing a level by certificates alone
needs T_ell comparable to q_j -- a Stewart-grade input. The prime
17218217 | D_43 is the first known prime of the fence-cell
conductor, and it has full rank; the same number acts as a kill
instrument for the strip slice on L371 and as a deficit-ledger
instrument on L531 (one number, three roles).

## How to verify

Read [[theory/g0_cycles/L372_area1_shell/_proof|_proof]] top to bottom: the
reduction and the three regimes are a page of elementary size and
valuation arguments; the rotation/wrap closure is bookkeeping over
one identity; the EIM closure is three lines of arithmetic. Then run
[[theory/g0_cycles/L372_area1_shell/evidence/_index|evidence]]: it
re-derives the convergent table with an exact sign-alternation
certificate, scans the full necklace shell exhaustively at
j = 3..8 (superset, zero hits), validates the reduced base and wrap
forms against direct divisibility, sweeps the reduced families with
certified exponent arithmetic at j = 9..13, certifies levels 13, 15,
18, 19 by small-prime subgroup certificates independent of every
scan, re-checks the Cond+ table (failures exactly {3, 4, 6}) and
both EIM closure chains, re-proves the overshoot theorems' machine
legs (U's corridor census and exact size leg, K's Jacobi table and
level counts, CG's full gcd table, M's exhaustive small-cell
exchange checks, the j = 13 joint-certificate saturation instance),
and re-finds 17218217 | D_43 with the ladder value of rho(s_43)
mod 17218217 from scratch.

## Standing

Proved. Statement scope worth keeping exact: the shell theorem starts at
j = 3 because levels j <= 2 are the |D| = 1 loophole cells (1,1), (1,2),
(2,3) hosting the three classical cycles; the (7,11) twin 17-cycle lives
at a non-convergent cell and its word sits at area 4 (under the fixed
representative; 3 minimized over rotations, as flagged above), so both known
non-loophole phenomena are consistent with -- and explained by -- the
theorem's boundary. The EIM enters only to make "every j" a theorem: any
finite range of j is EIM-free arithmetic on three consecutive convergent
denominators. The default-mode evidence run covers all deep legs and the
CG table to j = 16. One display constant in a source derivation chain
(an intermediate bound of the closure arithmetic, 76.79 as printed)
rounds the true value 76.791 down; the corrected constant leaves the
final closure inequality intact with margin ~28,000 at the q_12
threshold, and the evidence here checks the corrected chain. The
two-defect corner/straddle family past the shell (the statement's clause
(ii) named it "4-term S-unit" -- a historical misnomer: the collapsed
object is three monomials, five with the unit conductor expanded; the
exact object and the repair record are on
[[research/g0_cycles/area1_shell_l372/doors/two_defect_frontier/_index|the
two-defect frontier door]]) is attacked whole, for every convergent
level j >= 4 and letter-valid words at j = 3, by
[[theory/g0_cycles/L576_uniform_area2_exclusion/_index|L576]]'s
staircase-normalization dossier, open on the ledger: its first uniform
bridge (Lemma SZ) was refuted by an independent audit, and the repaired
dossier is a candidate proof whose one independent audit (refutation
failed) is filed and ungraded; the previously recorded
"92.8/76.0 percent single-unit closure at j = 7/8" carried no runnable
derivation and is repaired as unsupported on the door (the
reconstructions give 94.5/96.7 whole-cyclic, rising not falling). A
companion antipode-law generalization (every conductor m | 2^p - 3^q)
exists in the earlier record as its Theorem W; it is not credited by
this claim and is recorded here only as lineage. Author-recorded
(tier 0): no independent verification record (revision, scope, verdict) is
retained under `evidence/verify/`; the standing rests on the proof and
evidence named here. On 2026-09-17 the proof's section 8 was reworded to
strike a predecessor identifier from its reference to the earlier
deficit ledger; the mathematics is unchanged. On 2026-10-07 the proof's
section 6 was corrected to cite L576 as open on the ledger (it read
"tier 0 pending independent audit") and section 8 to put the rank
shortfall of 17218217 alone at some thirteen orders of magnitude (it
gave the pair rank's seven); no step of the proof changed. On 2026-10-07
the proof's section 1 Wronskian recursion was corrected from
W_j = -2^{p_{j-1} + p_{j-2}} W_{j-1} to W_j = -2^{p_j - p_{j-2}} W_{j-1}
(= -2^{a_j p_{j-1}} W_{j-1}), the recursion the closed form (4) requires
(W_1 = -2, W_2 = 8, W_3 = -512); (4) and every later step are unchanged.
On 2026-10-07 the statement's clause (ii) was corrected from "the
two-defect corner/straddle 4-term S-unit family" to "the two-defect
corner/straddle family (a three-monomial integer, five signed
2-3-monomials with the unit conductor expanded)", the object the
proof's section 6 and L576's Lemma C1 derive.

**Literature.** The proof path consumes no shelf source (the one
external input is L328's in-tree measure). Prospective, and labeled
so: [[../library/diophantine_s_unit|the s-unit shelf holds the
moving-target gcd bounds (Bugeaud-Corvaja-Zannier, Corvaja-Zannier),
the ESS nondegeneracy theorem, and Stewart's rank supply that this
claim's three door programs would consume]] -- frontier reading, not
grounding of anything proved here.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim in the exclusion front: the shell theorem that retired the
per-prime obstruction and renamed the frontier as the two-defect
corner/straddle family]].

## Roadmap

- [x] Shell theorem proved uniformly in j, inverse-free, consulting no
  prime of D_j; the stratum's per-prime obstruction retired.
- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject revision, paths,
  verdict) and a distinct grader's grade retained under
  `evidence/verify/`.
- [x] Overshoot bank proved (Theorems U/K/S/CG/M) with the certificate
  saturation law; 17218217 | D_43, the first known prime of the
  fence-cell conductor, verified with full rank.
- [x] Disclosed repair: the source chain's display constant 76.79
  corrected to 76.791; the closure inequality stands with margin
  ~28,000 and the evidence checks the corrected chain.
- [x] Disclosed repair: the warrant record's gcd-table count read
  "88 of 91 pairs trivial" beside the unique nontrivial pair -- an
  internal impossibility (one nontrivial of 91 forces 90); corrected
  to 90 of 91, matching the recomputation and the claim's own
  passing CG leg.
- [x] Disclosed repair: the recorded "92.8/76.0 percent single-unit closure
  of the area-2 strata at j = 7/8" had no runnable derivation and is not
  reconstructible under any census convention tried; repaired as
  unsupported, with the reconstructions recorded on the two_defect_frontier
  door.
- [x] Disclosed repair: the "4-term S-unit" naming of the two-defect
  frontier (statement clause (ii) and body prose) is a misnomer -- the
  collapsed object is three monomials, five with the unit conductor
  expanded, a moving quotient as an equality; the exact object is on the
  door and in L576's dossier. The statement's clause (ii) was corrected
  on 2026-10-07 to name that object; the mathematics it points at is
  unchanged.
- [ ] Extend the exclusion to area 2 -- the two-unit-defect component
  holds a candidate proof at every convergent level j >= 4 (letter-valid
  words at j = 3),
  [[theory/g0_cycles/L576_uniform_area2_exclusion/_index|L576]] (open on the
  ledger; one independent audit of the repaired dossier filed, ungraded),
  and the magnitude-2 single-defect component holds a candidate proof at
  every j >= 4 (letter-valid words at j = 3) as
  [[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/_index|L587]]
  (open on the ledger, its audit owed):
  [[research/g0_cycles/area1_shell_l372/doors/two_defect_frontier/_index|two_defect_frontier]].
- [ ] The subspace-theorem gcd upper bound on
  [[../library/bohm_sontacchi_1978_cycles_given_length/proposition_5|Bohm-Sontacchi pairs (card claims checked)]] -- finiteness
  of both twins' nontrivial cycles:
  [[research/g0_cycles/area1_shell_l372/doors/bcz_gcd_upper_bound/_index|bcz_gcd_upper_bound]].
- [ ] Level-uniform certificate primes (dormant; priced out by the saturation
  law pending a Stewart-grade rank supply):
  [[research/g0_cycles/area1_shell_l372/doors/level_uniform_certificates/_index|level_uniform_certificates]].

**Next:**

1. The two-defect frontier: the two-unit-defect component has a
   candidate proof in L576's repaired staircase dossier and the
   magnitude-2 single-defect component one in L587, both open on the
   ledger -- the open acts are grading L576's filed audit and L587's
   owed audit, with the fence-posts unchanged (Theorem M's m-band
   confinement; Theorem S's sign wall at area 4, twin-area convention
   flagged on the door).
2. The BCZ/subspace road: months-scale theory, unwalked; sampled
   gcd decay is already BCZ-shaped, and success closes both twins'
   cycle finiteness with the verified floor finishing below threshold.

## Research

Approaches and exploratory work concerning L372 are collected in
[[research/g0_cycles/area1_shell_l372/_index|its research collection]].
