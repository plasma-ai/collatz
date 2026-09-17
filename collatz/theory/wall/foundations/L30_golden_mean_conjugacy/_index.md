---
name: theory/wall/foundations/L30_golden_mean_conjugacy
desc: |
  L30 (golden-mean conjugacy): the charter map C on Z_2 is
  topologically conjugate to the golden-mean subshift via the
  parity itinerary pi = psi o Q (psi the block substitution 0 -> 0,
  1 -> 10 on the shortcut map's full-shift conjugacy Q); preimage
  counts match. The C-invariant Markov measure with odd-mass 1/3 is
  quarantined shift-side bookkeeping: Z+ is null, and no pointwise
  integer claim may cite it. Proved; map: C on Z_2.
tags: []
sources: []
id: L30
statement: |
  C is the charter map and T the shortcut map (both send even n to
  n/2; C sends odd n to 3n + 1, T to (3n + 1)/2), extended to the
  2-adic integers Z_2 by the same residue-branch formulas; both are
  continuous. Sigma_GM := {s in {0,1}^N : no index k has
  s_k = s_{k+1} = 1} is the golden-mean subshift, sigma the shift.
  pi(x)_k := C^k(x) mod 2 is the C-parity itinerary and
  Q(x)_i := T^i(x) mod 2 the T-parity itinerary. (i) BRANCH
  STRUCTURE: C is continuous and surjective on Z_2; an even point y
  has exactly two C-preimages, 2y and the odd point (y - 1)/3; an
  odd point y has exactly one, 2y. (ii) FULL-SHIFT CONJUGACY
  (classical; proved on-page): for every k the map
  (residue mod 2^k) -> (first k T-parities) is a bijection onto
  {0,1}^k, the first k T-parities of x depend only on x mod 2^k,
  and consequently Q is a homeomorphism Z_2 -> {0,1}^N with
  Q o T = sigma o Q, pushing Haar measure to the uniform
  Bernoulli(1/2, 1/2) measure. (iii) GOLDEN-MEAN CONJUGACY: the
  block substitution psi : {0,1}^N -> Sigma_GM sending the symbol 0
  to the word 0 and the symbol 1 to the word 10 is a homeomorphism,
  and pi = psi o Q; hence pi is a homeomorphism Z_2 -> Sigma_GM
  with pi o C = sigma o pi. (iv) COUNT MATCH: under pi the
  sigma-preimage counts on Sigma_GM (a sequence s has the two
  preimages 0s and 1s in Sigma_GM when s_0 = 0, and only 0s when
  s_0 = 1) match the branch counts of (i): two over evens, one over
  odds. (v) QUARANTINED MEASURE BOOKKEEPING (shift-side only, never
  pointwise): the stationary Markov measure mu_M on Sigma_GM with
  stationary vector (2/3, 1/3) on symbols (0, 1) and transition
  probabilities P(0->0) = P(0->1) = 1/2, P(1->0) = 1 is
  sigma-invariant, so nu := (pi^{-1})_* mu_M is a C-invariant Borel
  probability on Z_2 with nu(odds) = 1/3. nu is nonatomic and Z+ is
  nu-null; Haar measure is T-invariant but NOT C-invariant (the
  defect is 3/2 on even balls inside 2Z_2 and 1/2 on odd balls), so
  nu is the natural C-reference measure and the natural odd-step
  frequency for C is 1/3, not 1/2. No pointwise claim about
  integers follows from (v), by design [map: C on Z_2; shortcut T
  named in the conjugacy factorization]
status: proved
tier: 0
depends_on: []
created: 2026-07-23T20:30:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/foundations/L30_golden_mean_conjugacy

[[theory/wall/foundations/_index|..]]

[[theory/wall/foundations/L30_golden_mean_conjugacy/_proof|_proof]]: Proof of L30 (golden-mean conjugacy): (i) by the two affine
branches on their clopen classes, (ii) by induction on the level
(the Terras bijection) and the inverse-limit passage to a
homeomorphism, (iii) by unique block parsing for psi and the
C-time gluing induction for pi = psi o Q, (iv) by inspection,
(v) by exact cylinder arithmetic, with nonatomicity from the
geometric cylinder-mass bound.

[[theory/wall/foundations/L30_golden_mean_conjugacy/evidence/_index|evidence/]]: Machine evidence for L30: the level-k Terras bijection
(exhaustive through k = 14), the substitution round trip and
golden-mean parsing counted against Fibonacci, the itinerary
identity pi = psi o Q with the no-11 certificate, the
preimage-count shadow mod 2^k, the exact-Fraction Markov ledger
with the nonatomicity bound, and the Haar defect counts.

***

**Significance.** The symbolic chart of the charter map: C on Z_2 is,
up to homeomorphism, exactly the golden-mean subshift — the space of
0-1 sequences with no adjacent 1s — with the parity itinerary as the
chart. The factorization pi = psi o Q locates all the content in one
combinatorial move: the shortcut map's itinerary is the full shift
(every 0-1 sequence occurs), and passing from T to C inserts the
forced even step after every odd step, which is precisely the block
substitution 1 -> 10. The count match (iv) is the consistency
certificate that the chart respects the branch structure of
[[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]]'s map. Clause (v) fixes
the reference statistics the family measures against — the natural
odd-step frequency for C is 1/3, not the 1/2 a Haar-minded reader
would guess, because Haar is not C-invariant — and simultaneously
builds the wall that keeps those statistics honest.

**Conventions.** C and T are the charter and shortcut maps; the shared
`tools` package fixes the definitions (`collatz_c`, `collatz_t`) and
embodies the level-k Terras bijection of (ii) (`class_word`,
`parity_word`). {0,1}^N carries the product topology. The classical
input — the full-shift conjugacy for T, standard in the 3x+1
literature — is re-proved on-page from the level-k bijection rather
than cited, so the claim is self-contained.

**Scope and wall discipline.** Clauses (i)-(iv) are pointwise
topology; (v) is the only measure statement, and it is quarantined by
construction: Z+ is nu-null (countable, and nu is nonatomic — along
any golden-mean sequence at least one of every two consecutive
transitions leaves state 0 and carries probability 1/2, so cylinder
masses decay geometrically). True-for-the-shift is not
true-for-the-integers: the measure clause may never support a
pointwise integer claim, here or downstream. What (v) legitimately
supplies is the reference frequency 1/3 that pointwise claims are
measured against — never a proof that any orbit attains it.

**Cross-area alias.** Clause (ii)'s level-k bijection is an object
other areas hold under their own names:
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118's class-to-word
bijection, whose joint local system of a circuit pattern is exactly
one parity cylinder]] and, refined by an endpoint congruence mod 2^d,
[[theory/wall/wallb/d2_d3/L199_depth_budget_law/_index|L199's window
bijection (class mod 2^(k+d) = length-k parity word plus endpoint
class, bijectively)]] — the refined form being the 2-adic mixing
recorded as the route on
[[research/wall/wallb/d2_d3/s3_confrontation_l203/doors/general_km_connectivity/_index|L203's
general_km_connectivity door]] for extending its pure-gamma closure
past the committed digraph grid.

**Area frame.** [[theory/wall/_index|The wall chapter frames this claim as
the symbolic chart behind its shift-side grading: the golden-mean
conjugacy is the substrate the chapter's instance-supported
shift-side face reasons in, and the quarantined measure clause is
itself a small wall — the discipline that no shift-side statistic
may leak into a pointwise integer claim]].

**Standing.** Proved (see
[[theory/wall/foundations/L30_golden_mean_conjugacy/_proof|_proof]]); self-contained —
no dependencies (the classical full-shift input is proved on-page).
Machine evidence green in quick and full modes: the level-k Terras
bijection exhaustively through k = 14, the substitution round trip
exhaustively (all inputs through length 14; all golden-mean words
through length 22, counted against Fibonacci), the itinerary identity
pi = psi o Q on exhaustive and large starters, the preimage-count
shadow mod 2^k, the exact Markov-measure ledger (stationarity, total
mass, shift invariance, odd mass 1/3, the nonatomicity bound), and
the Haar defect counts, all in exact integer and Fraction arithmetic.
Recorded by its author (tier 0). This card describes a fresh-context
refutation review that re-ran the evidence green with both evidence
mutants caught and pressed five attack legs without refutation — an
independent implementation of the Terras bijection to depth 20; brute
preimage counts mod 2^17 against the three-evens/one-odd shadow; the
itinerary identity pi = psi o Q extended beyond the page's scope to
negative integers and rational 2-adics in exact Fraction arithmetic; a
full measure-ledger audit with the sharp maximal cylinder mass
(2/3)(1/2)^floor(m/2) and the Haar defect verified on every ball class
(including 2 mod 4) by two independent methods; and an original
determinacy-modulus attack establishing c_k = k + #odd(T) sharp at every
residue depth k <= 14, with every admissible word of length <= 18
pulling back to exactly one 2-adic ball. No record of that review
(revision, scope, verdict, grade) is retained under `evidence/verify/`,
so it confers no tier.

## Roadmap

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The review
  described in Standing has none.
- [x] Machine evidence green in quick and full modes, exact integer and
  Fraction arithmetic throughout; self-contained — the classical
  full-shift input is proved on-page.
- [x] The measure clause (v) is quarantined by construction —
  shift-side bookkeeping that may never support a pointwise integer
  claim, here or downstream.

Nothing mathematical is open; the chart and its quarantine are
complete, and no door is filed.

## Research

Approaches and exploratory work concerning L30 are collected in
[[research/wall/foundations/golden_mean_conjugacy_l30/_index|its research collection]].
