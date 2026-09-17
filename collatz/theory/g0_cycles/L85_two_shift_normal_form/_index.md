---
name: theory/g0_cycles/L85_two_shift_normal_form
desc: |
  L85 (two-shift normal form): the staircase coefficients of the
  cycle-equation congruence frame factor through the cyclic joint
  group H = <2,3> with two shift parameters and coordinatewise
  mod-T value rigidity; spike counts reduce exactly to a finite box
  S_k(p) with tiling formulas; the k = 2 avoider criterion
  collapses to one congruence and then to the (d,T)-parity
  dichotomy (admission impossible for d > 2); ray primes have
  d | K. Map-free, sign-indifferent. Proved.
tags: []
sources: []
id: L85
statement: |
  For a prime p not in {2, 3}, let H = <2, 3> <= F_p^* (cyclic),
  M = |H|, h a generator, 2 = h^alpha, 3 = h^beta,
  d = gcd(alpha, M) = [H : <2>], T = ord_p(2) = M/d; staircase
  coefficients c(g) = sum_j t 3^{k-j} 2^{G_j} over gap vectors g as
  in L84. (i) Two-shift normal form: c(g) = t h^{beta k} sum_j
  h^{alpha G_j - beta j}, a walk with increments alpha g_j - beta;
  c is coordinatewise mod-T VALUE rigid. (ii) Finite-box reduction:
  with S_k(p) = {s in [1,T]^{k-1} : c(s) = 0}, the spike counts at
  every window length n are exact tiling sums: N_0^pinned =
  sum_{s in S_k(p)} #Lambda(s,n), N_0^unpinned = sum_s sum_{g in
  Lambda(s,n)} (n - |g|), Lambda(s,n) the simplex slice of the
  residue class of s. (iii) k = 2 criterion: 2^g = -3 (mod p)
  solvable iff M even and d | beta + M/2; solutions one AP of
  period T; this unifies the two branches of L84's two-sided
  criterion, and collapses to the (d,T)-parity dichotomy: solvable
  iff (d = 1 and T even) or (d = 2 and T odd) -- admission
  impossible for all d > 2; M odd implies all-window avoidance
  (witnesses 23, 47, 71, 167, 191). (iv) Coset itinerary: the
  t-free summand classes in H/<2> are beta(k-j) mod d,
  gap-independent. Ray primes p | 2^N - 3^K have d | K (class of 3
  generates H/<2>). Sign-indifferent, map-free; excludes nothing by
  itself. [map: cycle-equation side (map-free); no orbit dynamics
  enter]
status: proved
tier: 1
depends_on: [L84]
created: 2026-07-23T17:20:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L85_two_shift_normal_form

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L85_two_shift_normal_form/_proof|_proof]]: Proof of L85: the joint-group two-shift normal form of the
staircase coefficients, coordinatewise mod-T value rigidity, the
finite-box reduction of spike counts, the one-congruence k = 2
criterion with its (d,T)-parity dichotomy, and the deterministic
coset itinerary.

[[theory/g0_cycles/L85_two_shift_normal_form/evidence/_index|evidence/]]: Machine evidence for L85: the normal form and mod-T rigidity on
gap sweeps crossing T (battery includes the proper-subgroup
stratum p = 73), finite-box tiling formulas vs enumeration past
2T, the k = 2 criterion and AP period, the odd-M scan to 4000 plus
the sporadic witness p = 2,177,087,039 and the (d,T)-parity
dichotomy against direct search on every prime below 1000, the
coset itinerary by membership tests, and d | K on
the reference ray primes. Exit 0 = green; ~0.2 s quick, ~0.3 s
full.

***

**Significance.** This is the deepest structural layer of the
map-free counting infrastructure: it moves the spike analysis of
[[theory/g0_cycles/L84_shift_twisted_symmetrization_identities/_index|L84]]
from the doubling orbit <2> to the joint group H = <2, 3>, where the
staircase coefficient becomes a two-parameter exponent walk. Three
consequences. First, mod-T rigidity makes spike counting a FINITE
problem: the single box S_k(p) inside [1, T]^{k-1} determines
N_0 at every window length by exact simplex tiling — bounds on
|S_k(p)| convert to bounds at every n mechanically, and the window
length never needs to be revisited. Second, the k = 2 avoider
question collapses completely: one congruence, then pure parity data
— the (d,T)-parity dichotomy — with admission impossible for every
d > 2; the two branches of L84's two-sided criterion become the two
failure modes of one statement, and M-odd primes (23, 47, 71, 167,
191) avoid at every window length outright. Third, the coset
itinerary is new structure invisible to the single-group frame: for
233-type primes (3 not in <2>) every candidate vanishing sum is
forced through the prescribed coset sequence beta(k-1), ..., 0
mod d, and any future cancellation argument can condition on it for
free. On ray primes, d | K holds mechanically, biasing ray feeds
toward the small-d cells that the dichotomy alone permits.

**Where the wall sits (sharpest form).** Membership s in S_k(p) is a
COMPLETE-sum object — a k-term vanishing sum over H with prescribed
coset pattern, where Gauss/Jacobi/Weil technology controls the
full-box count. But tight window rungs have n - 1 < 2k, generically
far below T, so the simplex meets only an O((n/T)^{k-1}) corner of
the box: the exclusion question is corner-vs-box equidistribution
BELOW the period scale — the same incomplete-sum regime L84
localizes. This claim does not break that wall; it proves the wall
is the ONLY obstruction (everything else is exact combinatorics) and
gives it its cleanest coordinates: bound |S_k(p) intersect corner|
below the trivial bound, or find non-analytic structure in the
coset-patterned walk.

**Scope honesty.** Map-free and sign-indifferent throughout: the
group facts are self-contained (every subgroup of F_p^* is cyclic),
no orbit dynamics enter, and the claim excludes nothing by itself.
The criterion also locates exactly where the machinery stops
carrying weight: among the six known avoider primes of L84's
witness table, the k = 2 object splits three ways — order-blocked
(M odd: 47, 7727), criterion-blocked (233, where d = 8 fails the
congruence for every generator choice), and hit-admitting (5, 13,
83, with first hits g = 1, 10, 31) — so for the last three,
own-rung avoidance is carried ENTIRELY by window geometry, not by
the algebra of this claim.
The rung-coupled refinement — whether window-rung structure (which
ties n alpha == k beta mod M on coprime rungs, per L78, the coprime
hit lattice) forces (d, T mod 2) into an admitting cell at a rate
different from size-matched primes — is open; the trivial core
(d | K) is proved here. By
[[theory/g0_cycles/L46_records_are_rungs/_index|L46]] no nontrivial positive
cycle has odd-step count below R* = 72,057,431,991, so all small-p
structure here is calibration of the machinery.

**How to verify.** Run `evidence/main.py` (fractions of a second in
both modes). It rebuilds H, h, alpha, beta, d, T from scratch per
prime, checks the normal form and rigidity on gap sweeps crossing T
over the battery {5, 7, 11, 13, 17, 73, 101, 233} (p = 73 exercises
the proper-subgroup stratum, where t need not lie in H), compares
the tiling formulas with brute-force enumeration at window lengths
past 2T (k = 3 box comparisons capped at T <= 40, disclosed), checks
the criterion, its AP period, the odd-M all-window avoiders to 4000
plus the large sporadic odd-M witness p = 2,177,087,039 (certified
directly: deterministic Miller-Rabin primality, orders via the
factored p - 1 — ord(2) = ord(3) = (p-1)/2 odd, so the M-odd
corollary applies at a prime six orders of magnitude past the scan),
the parity dichotomy against direct search on every prime below
1000, the coset itinerary by explicit membership tests, and d | k on
the reference rung-prime pairs of
[[theory/g0_cycles/L59_unipotent_transfer_matrix_identity/_index|L59]].

**Standing.** Proved; the proofs are elementary cyclic-group
arithmetic on top of L84's gap decomposition. The named open
question downstream is the rung coupling above; the analytic wall is
the corner-vs-box regime, recorded here and on L84.
Holding at tier 1: an independent fresh-context refutation review --
the dichotomy re-derived by hand, generator-independence proved
separately, direct search over every generator for all p < 2000 with
odd-M universal avoidance to 4000, the closed-form tiling matched
against brute force, and the degree-(k-1) erratum verified exactly --
failed to refute the claim. No record of that verification (revision,
scope, verdict) is retained in this repository; the tier rests on this
card's assertion until a record is filed under `evidence/verify/` or
the tier is revised.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim in the rung-and-counting stratum: the congruence frame's two-shift
normal form with finite spike boxes, where the short-window analytic gap
takes its cleanest shape]].

## Roadmap

- [x] Proved: elementary cyclic-group arithmetic on L84's gap
  decomposition; machine evidence green (the proper-subgroup stratum
  p = 73, the sporadic odd-M witness p = 2,177,087,039, the dichotomy
  against direct search below 1000).
- [x] Holding at tier 1: an independent fresh-context refutation
  review (generator-independence proved separately, every generator
  searched for all p < 2000, odd-M avoidance to 4000) failed to
  refute.
- [x] The k = 2 avoider question fully collapsed: one congruence, then
  the (d,T)-parity dichotomy, admission impossible for every d > 2.
- [ ] The rung-coupled refinement: whether window-rung structure (which
  ties n alpha == k beta mod M on coprime rungs, per L78) forces
  (d, T mod 2) into an admitting cell at a rate different from
  size-matched primes; the trivial core (d | K) is proved here.
- [ ] The analytic wall in its cleanest coordinates: bound
  |S_k(p) intersect corner| below the trivial bound, or find
  non-analytic structure in the coset-patterned walk.

**Next:**

1. The rung coupling: d | K already biases ray feeds toward the small-d
   cells the dichotomy permits, and the question is exactly posed.
2. Corner-vs-box equidistribution below the period scale — the one
   obstruction left; condition any cancellation attempt on the free
   coset itinerary of (iv).
