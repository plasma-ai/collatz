---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path
desc: |
  Open route: the demand Delta | S(w) at every gcd(K,A) = 1 cell is
  exactly divisibility by the 2-sparse h = 3 - 2 alpha^(A-K) in
  Z[alpha], alpha = 2^(1/K), N(h) = -Delta. Its relation plan, a short
  relation between 2 and 3 modulo the original gcd, is walled: on an
  integral word it is a property of the cell, absent outside four
  small cells with Delta > 1 (on qualified L328 for A >= 2048). Its
  unit-defect and exponential-sum plans are not examined by the
  post-mortem. Lead language throughout.
tags: []
sources: []
status: open
created: 2026-07-30T13:25:00Z
updated: 2026-11-25T14:15:46Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/_index|ideal_relation/]]: An attempt to extract a short binomial from the complete carrier. On
an integral word the binomial is a property of the cell; with the
fixed margin no word of Omega has one (on qualified L328); the
relation targets are retired. Moment, cofactor, trace and polynomial
tests expose degree, transfer and height costs. Coordinate saturation
kills only zero values. Integral grids keep their conductor charge.
Ordered cuts repair ramified substitutions at full norm and height
cost. No supplier is held.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/_index|integral_lattice/]]: The positive-cell cycle matrix has a positive inverse and retains the
original denominator. Integer firing gives an exact energy decrease,
but superstability fails even for distinct odd subsolutions above
every cutoff. A fixed determinant margin has an explicit consumer,
but it is a test for single words, not a reduction: modulo the full
conductor it holds at four small cells only, on L328 from A = 2048,
so no primitive integral word supplies it.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/post_mortem|post_mortem]]: The route's relation plan was to extract from an integral word a
short relation between 2 and 3 modulo the original gcd. On an integral
word the ideal (h, beta_w) is (h), so the relation is a property of
the cell: it holds at four small cells with Delta > 1, none with a
primitive integral word, exactly below A = 2048 and on qualified L328
beyond. The extraction is retired as a link; the carrier stands. The
route's other plans for the same link are not examined.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/torsion_carrier/_index|torsion_carrier/]]: An exact finite free algebra for every exponent cell, including
gcd(K,A)>1. Its two-term element has norm -Delta, and the ideal
generated with the word element has index gcd(Delta,rho).
The algebra has rank K; no arithmetic bound follows yet.

***

**Status: open.** One plan for link 5 of the map below is walled:
extracting, from an integral word, a short relation between 2 and 3
modulo the original gcd, as developed on the three child pages. On an
integral word the ideal (h, beta_w) is (h), so that relation is a
property of the cell. It holds modulo Delta at four small cells with
Delta > 1 and at no cell that could hold a nontrivial cycle, by exact
arithmetic below A = 2048 and on qualified L328 beyond. The
[post-mortem](post_mortem.md) gives the proof and what stands. The
unit-defect invariant and the exponential-sum lane below are other
plans for link 5; the post-mortem does not examine them. The carrier,
the demand equivalence and the exact checks on this page stand; the
failure does not affect them.

The whole-word integrality demand, rehoused in a monogenic order where
omission becomes carry propagation. Tier-0 throughout: everything here is
a lead, however proved it looks; the carrier claim is UNMINTED (the posed
sub-problem below), and until it is minted and audited nothing on this
page supports anything.

Setting, fixed by
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]] (tier 1, read
live): cell (K, A), Delta = 2^A - 3^K, word = carry exponents
0 = c_0 < c_1 < ... < c_{K-1} <= A - 1, S(w) = sum_{j<K} 3^{K-1-j} 2^{c_j},
demand Delta | S(w), x = S/Delta. Corner cell
(K, A) = (205632218873398596256, 325919355854421968365), gcd(K, A) = 1.

## The carrier

**The cyclic master form.** At every cell with gcd(K, A) = 1, pick s, r
with sK + rA = 1 and set g := 2^s 3^r mod Delta. Because
2^A == 3^K (mod Delta): g^K == 2 and g^A == 3 (mod Delta), so <2,3> is
CYCLIC mod Delta with generator g, and the demand compresses to a
single-generator power sum: Delta | S(w) iff
sum_{j<K} g^{K c_j - A j} == 0 (mod Delta). The exponents m_j = K c_j - A j
run over ALL residues mod K exactly once, for every word (complete-residue
rigidity: the word only chooses the 2-power lifts). For the ceiling word
the sum telescopes to (g^K - 1)/(g - 1) = 1/(g - 1): a UNIT mod Delta --
the numerator 2 - 1 is the +1 of 3x+1, and this one line re-derives the C1
coprimality law ([[theory/g0_cycles/L375_c1_kernel/_index|L375]], tier 0;
[[theory/g0_cycles/L337_necklace_gcd_package/_index|L337]](N5), tier 0). Every
candidate cycle word must therefore move a unit to zero.

**The order form.** The ring Z[t]/(t^K - 2, t^A - 3) is exactly Z/Delta.
Lifting one relation, work in O = Z[alpha], alpha = 2^{1/K} (X^K - 2
irreducible at gcd(K, A) = 1), and set, with L = A - K < K:
h := 3 - 2 alpha^L. Since gcd(L, K) = 1, theta |-> theta^L permutes the
K-th roots of 2, so N(h) = 3^K - 2^A = -Delta -- one line, uniform in the
cell. Substituting 3 = 2 alpha^L into S(w) term-by-term gives the word
element beta_w = sum_i 2^{d_i} alpha^i (one 2-power coefficient per basis
vector; the exponent set is again a complete residue transversal), and

    Delta | S(w)   <==>   h | beta_w  in  Z[alpha].

**Corner principality.** h lies in the demand ideal I = (Delta, alpha - g)
and |N(h)| = N(I) = Delta. At the corner the conductor is clean:
K = 2^5 * 53 * 121245412071579361 and
A = 5 * 137 * 6899 * 8581 * 8037028991 (certified factorizations), and
gcd(Delta, rad K) = gcd(Delta, rad A) = 1 by modexp on every prime. Since
disc(X^K - 2) = +-K^K 2^{K-1} and Delta is odd, no prime of Delta meets
the conductor of Z[alpha]: at the corner the demand ideal is PRINCIPAL
with the 2-sparse generator h. No class-group obstruction; the whole
content moves to units and coefficients. The unit at the sign-site:
N(alpha - 1) = +-1 -- the +1 of 3x+1 is literally the norm of alpha - 1;
neighbors interpolate the Mersenne sequence N(alpha^j - 1) = +-(2^j - 1)
at j coprime to K, and only j = 1 is a unit.

**The witness is the orbit; the sign law.** h | beta_w has an explicit
witness gamma = beta/h, computable by a cyclic linear system whose matrix
M is 2-sparse with det M = N(h) = -Delta and adj(M) entrywise POSITIVE
(verified at (5,8) and (17,27)). Consequences, computed exactly: at the
twin cell (7,11) (Delta' = 139 > 0) on the real 3x-1 cycle word
(letters 1,1,1,2,1,1,4, x = 17), the witness coefficients are exactly
2-powers times the cycle's own odd elements {17, 25, 37, 55, 41, 61, 91},
all positive; at the plus cell (5,8) on a constructed h-divisible element,
the witness is minus 2-powers times the rotation values S(sigma^t w)/Delta
(including 2-adically fractional rotations -- rotation divisibility lives
in Z[1/2]), all negative. For ANY beta with positive coefficients, all
witness coordinates carry the sign of 3^K - 2^A: one identity family, and
the real-embedding sign of h decides WHICH map's orbit the witness
encodes. A mechanism built on this carrier cannot silently kill the twin.

## Evidence the entry stands on

All checks exact-integer or exact character-DP arithmetic, run to
completion; the decisive figures are restated here whole (probe code
homes under this entry's evidence/ when the carrier mints).

- Master form verified (g^K == 2, g^A == 3, master identity, unit
  identity, gcd(g - 1, Delta) = 1) at (5,8), (17,27), (29,46), (41,65)
  and twin cells (7,11), (5,7); at the corner prime p = 17218217 (the
  unique Delta-prime below 2e8): g mod p = 12705234, g^K == 2 and
  g^A == 3 mod p verified.
- Demand equivalence (h | beta_w iff Delta | S) verified exhaustively on
  all 35 words at (5,8), per-word; instance-verified at the twin (7,11)
  cycle word and on constructed divisible elements; the 5,311,735-word
  (17,27) exhaustive census is the S-side control.
- Corner conductor legs: both factorizations certified (Miller-Rabin
  certified factors); gcd(Delta, rad K) = gcd(Delta, rad A) = 1.
- **Necklace quantization + Poisson verdict** (the honest width of the
  omission gap): Delta | S is rotation-invariant and every word at a
  coprime cell is primitive, so hit counts on pointed words are multiples
  of K -- confirmed to the integer by exact per-prime character-sum DP
  counts (at (17,27): 1042899 = 17*61347 for p = 5, 72420 = 17*4260 for
  p = 71, 391 = 17*23 for p = 14303; at (19,31): 19 = 19*1 at
  p = 2254513; at (14,23): 28 = 14*2 at p = 45641). Exhaustive hit
  censuses at ten cells up to (29,46) (meet-in-the-middle; the
  (29,46) cell alone has 1,103,068,603,890 = C(45, 28) words): ZERO
  hits; necklace-corrected expectation ~0.89,
  P(zero) ~ 0.41. The word manifold mod Delta is Poisson-clean at the
  necklace level: no statistical or equidistribution lever exists, exactly
  as [[theory/g0_cycles/L5_real_relaxation_barrier/_index|L5]] (tier 0)
  predicts. Any bite must be exact algebra. Bookkeeping corollary:
  word-level hit counts at the corner carry a hidden factor K ~ 2^67.5;
  every counting instrument must count necklaces.
- Near-miss datum: at (17,27) the closest approach over all 5,311,735
  words is |S mod Delta| = 1, and the exhaustive spectrum probe (below)
  found the same unit-distance miss at (23,37) -- the manifold reaches
  the units adjacent to 0 while missing 0 at two of three probed plus
  cells (least defect 10 at (19,31)). The attainable "unit-defect
  spectrum" is a sharper object than hit counts; its first structured
  model is measured and dead (below).
- Norm-size pinch measured and dead (recorded so nobody re-measures it):
  |N(beta_w)| is astronomically LARGER than Delta at every cell (real
  place ~ x Delta, complex places ~ 3^{K-1}-scale, no cancellation); the
  route's content is the quotient structure, never bare size.

**Source note.** The meet-in-the-middle runs above are certified
exhaustions: exact zero-hit censuses and exact defect spectra, regenerated and
matched where stated.
[[../library/openai_2026_subset_sum_time_2_power_0_49n/_index|An unrefereed release preprint]]
claims a uniform randomized bounded-error word-RAM algorithm deciding
worst-case {0,1} Subset Sum in O(2^{0.49 n}) word operations on every
execution, on inputs of polynomial bit length (b <= n^c, with b the largest
bit length among the target and the n integers), on a word RAM with words of
about 4(n + b + log n) bits (claims checked, proofs not verified); if the
claim holds, the 2^{n/2} rate is not a lower bound for randomized subset-sum decision on
such inputs. It touches none of these runs, for two reasons that bind. A
zero-hit census is a certified negative over every word of the cell, which a
bounded-error procedure cannot supply, its negative answer certifying
nothing; and a defect spectrum lists the attained values of |S mod Delta|,
its least defect an optimum, which an exact-target yes/no decision neither
lists nor locates. Every count, verdict and wall recorded on this page is
unaffected.

## The posed sub-problem

(i) **Mint the carrier claim** on the g0_cycles ladder (id from the
parent's block): master form + norm identity + demand equivalence +
witness/sign law + corner principality, with the evidence pack above.
Risk is statement-surface, not mathematics. (ii) **Attack g1's
structural-omission sub-problem in carrier coordinates**: prove the
positive-2-power-coefficient manifold, cut by the candidate fences of
[[theory/g0_cycles/L575_corner_deviation_gap_fence/_index|L575]] (tier 0,
the repaired fence: the valuation translation holds only when
v_2(n+1) < A, which the corner window's size fence n+1 < 2^74 meets), misses the
ideal (h). Membership in (h) is a K-step carry recursion that closes only
at full period, so omission is a whole-word carry-propagation statement
-- past the prefix wall of
[[theory/g0_cycles/L619_corner_prefix_budget_exclusion/_index|L619]] (tier 0)
BY CONSTRUCTION. What is genuinely new to work with: (a) the sparse
principal generator; (b) complete-residue rigidity (only the 2-power
lifts are free); (c) the attainable unit-defect spectrum.

**First probe, run (exact, exhaustive; decisive numbers restated
whole).** The attainable defect spectrum
{S mod Delta balanced : |S mod Delta| <= 10^6} was computed by exact
meet-in-the-middle exhaustion at all three cells -- 5,311,735 words at
(17,27), 86,493,225 at (19,31), 3,796,297,200 at (23,37) -- attaining
1,317,059 / 169,773 / 168,517 distinct defects with least absolute
defects 1 / 10 / 1 and NO zero anywhere; the (17,27) spectrum was
independently regenerated by direct enumeration and matched
byte-for-byte. The twin control behaves exactly as the kill test
demands: the (7,11) exhaust (210 words) ATTAINS zero
(S = 5699 = 41 x 139). Verdict on the tested model: the explicit
low-complexity structured family {+-g^a (g-1)^b : b <= 8} union
{+-g^a +- g^b} is FALSIFIED as a container of the spectrum (it has
only 353 / 7 / 7 in-window values against the attained hundreds of
thousands). The version died, not the idea: what the falsification
sharpens is that the next omission invariant must separate
divisibility from the ATTAINED +-1 defects -- unit-distance misses
exist at two of the three plus cells -- rather than rely on
low-complexity g-expressions. The witness-carry-pattern leg (a
coefficient class mod small powers of 2 along the L-shift orbit of
near-miss witnesses) has been probed exactly and is DEAD AS
INSTANTIATED: over the (17,27) exhaustion, the 2,073 near-miss
witnesses within defect bound 1000 (1,304 distinct defects) yield
1,459 distinct mod-64 orbit-histogram signatures whose defects occupy
ALL 64 residue classes mod 64 (and every class at each smaller
2-power); the only universal law is the odd-numerator tautology,
which is sign-blind and restricts nothing since Delta is odd, and
non-attained integers carry no orbit at all, so histogram comparison
is undefined off the attained set. The twin's attained zero (seven
words) obeys the same trivial law -- the kill test behaved exactly as
demanded. What died is the local/orbit-histogram separator family;
any successor invariant must consume the K-step carry recursion that
closes only at full period -- local numerator classes along orbits
are exhausted ground.

## The map (candidate second map beside corner_integrality_path)

Genuinely distinct mechanism from
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/corner_integrality_path/_index|corner_integrality_path]]:
no residue sweep, no floor raise -- the kill lives in one algebraic
omission statement in a fixed order. The chain, in map grammar (held
tiers read live; the map asserts navigation, never standing):

1. HELD -- [[theory/g0_cycles/L1_cycle_bijection/_index|L1]] (tier 1). The
   T-side frame: positive T-cycles are the object, the corner pair is
   the frontier's normal form. Sanctions every T-side statement below.
2. HELD -- [[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]]
   (tier 1). The cycle equation and x = S/Delta: every object on this
   route is arithmetic on this row. What the link yields: the kill
   reduces to word-level integrality, the demand Delta | S(w).
3. HELD -- [[theory/g0_cycles/L119_hercher_ladder_stall/_index|L119]] /
   [[theory/g0_cycles/L183_hercher_thm21_repair/_index|L183]] with
   [[theory/g0_cycles/L227_w92_cor5_population/_index|L227]]--[[theory/g0_cycles/L230_w92_closing_price/_index|L230]]
   (tier 0, conditional as stated: C2/C7/C8 + Theorem 21'). The band
   frontier pinned to the m = 92 corner cell with its window and
   closing price -- the same pinning stack the map of record consumes;
   every conditional carried verbatim, none discharged here.
4. GAP -- mint the order carrier (owner: the L526 program). The
   designed lead: one claim carrying the master form, the norm identity
   N(3 - 2 alpha^L) = 3^K - 2^A, the demand equivalence, the
   witness/sign law, and corner principality. It delivers the demand as
   an ideal-lattice membership problem with a 2-sparse circulant basis,
   index Delta, plus the K - 1 further Archimedean embeddings of
   Q(2^{1/K}) (complex apart from -2^{1/K} at even K, such as the
   corner's) that the R x Z_2 x Z_3 lens does not see.
   First construction step: the statement page over the recorded
   evidence pack; the risk is statement-surface only.
5. GAP -- the omission theorem at the full modulus (owner: the
   corner_window door; g1's posed residue sub-problem restated on the
   carrier). What must exist: the positive-2-power manifold, cut by the
   L575-admissible candidate fences, misses (h). The necklace-Poisson
   verdict above is the honest width of this gap: no statistical route
   exists; the proof must consume (a) sparsity of h, (b) the
   complete-residue rigidity, (c) coefficient positivity. The gap's measured
   width is sharpened by the exhaustive spectrum probe (above): the first
   structured candidate family is falsified, so the invariant must
   separate divisibility from attained unit-distance defects. Three
   plans for this gap are on record. The relation plan of the child
   pages is walled (post-mortem below). The unit-defect invariant is
   recorded above: its witness-carry-pattern leg is dead as
   instantiated, and a successor has to consume the K-step carry
   recursion. The exponential-sum lane is described below. The
   post-mortem examines neither of these two.
6. GAP g3 -- uniformity in m (owner: the new_arithmetic door). The
   carrier is already uniform: g, h, N(h) = -Delta_j, the unit identity,
   and the sign law hold verbatim at every coprime cell (q_j, p_j). An
   omission argument at link 5 consuming only complete-residue rigidity,
   coefficient positivity, and Delta > 0 -- never corner-specific
   constants -- extends over j by the same one-line norm identity. This
   link matures only through link 5.

The composed warrant covers the held prefix only (links 1-3, minimum
tier 0, conditional as stated); the map entry itself is tier-0 and a
chain with open gaps warrants nothing about the target.

**Post-mortem.** One plan for link 5 fails as a reduction: the
relation plan. It sought, on an integral word, a relation
2^u 3^v == +-1 modulo gcd(Delta, S(w)) with 0 < |Av + Ku| <= 3AK/4,
whose consumer contradicts the L328 width bound. On an integral word
that gcd is Delta, and the relation does not mention the word: at
the coprime cell of an integral word its least determinant is the
order of alpha modulo h and +-1, which the cell fixes, and the bound
the plan needs is proved false there. A sharper determinant bound or
a proper divisor of Delta does not repair this; each is again a
relation of the cell. This is a proved obstruction to that plan, at
author-recorded standing and on qualified L328 for A >= 2048. It is
not an obstruction to the omission theorem, nor to the other plans
for link 5 recorded on this page, which the post-mortem does not
examine. The full account is the [post-mortem page](post_mortem.md).

## Fences

Answered by name; the wall and door grammar per the corpus law.

- [[theory/g0_cycles/L5_real_relaxation_barrier/_index|L5]] (tier 0): the
  route consumes divisibility at the full modulus, not counting; the
  Poisson verdict above is this fence honored, not evaded.
- [[theory/g0_cycles/L118_joint_local_blindness/_index|L118]] (tier 0): the
  modulus is Delta -- cell-growing, never a fixed-modulus local
  predicate; the predicate is the closure congruence itself.
- [[theory/g0_cycles/L167_marf_no_decrease_certificate/_index|L167]] (tier 0):
  no monotone certificate is proposed.
- Covariance/saturation: the candidate scaling x -> cx sends
  gamma -> c gamma; "gamma integral" at c* = Delta holds for every word
  -- saturation exact, the failure mode named (the deciding relation is
  divisibility, non-covariant).
- L575(iii) pre-design fence: no new corner word family is designed
  here; any future family-shaped sub-attack runs the fence first.
- The walled adelic-capacity entry: this carrier is the first filed
  shape meeting that door's stated reopening clause ("integrality
  filtering entering the deciding inequality itself") -- it does NOT
  reopen the door; meeting the full reopening condition remains to be shown.
- Fixed conductors stay fenced off (the corner_window door's F4c): the
  order carrier does not rescue them -- verified: the all-odd prefix sum
  collapses mod (h) to the same x-free degeneration the
  fixed_conductor_class_demands lead recorded.
- Not an S-unit finiteness closer (no subspace theorem, no ineffective
  input); the Christoffel-unit identity is C1 re-derived, cited to
  L375/L337, not a christoffel-extremality certificate.

## Lens

Sign-site: term positivity of beta's coefficients (+2^{d_i} -- the +1
enters as the positive coefficient in the componentwise witness
recursion 2^w |gamma_{i-L}| = 3 |gamma_i| + 2^{d_i} at plus cells) and
sign(N(h)) = sign(3^K - 2^A) -- Delta > 0 cell selection verbatim. Twin
answer VERIFIED: at twin cells the divisibility is realized -- the
(7,11) 3x-1 cycle exhibits it with the witness equal to 2-powers times
its own odd elements -- and the machinery reproduces it exactly; any
omission lemma must fail there, and that failure is the standing kill
test on every candidate invariant.

## What would upgrade this

The carrier mint (posed sub-problem (i)) with a non-author audit moves
links 4's ground into held territory and makes the omission question
(link 5) the posed sub-problem of record on this route. A positive
unit-defect invariant surviving the twin kill test at three cells is
the first omission candidate -- and every candidate runs the mod-P
cross kill-test FIRST: the fixed-conductor class demand is exactly
this carrier's reduction at a prime ideal P over p | Delta, and the
recorded 2^28 saturation family (all p = 17218217 classes attained,
12 zero-hits, on the
[[research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/fixed_conductor_class_demands/_index|fixed_conductor_class_demands]]
lead) kills any invariant that already separates at the mod-P level
alone -- a rank-one invariant cannot be an omission proof. A shelf-grade source check (Lagarias's
annotated bibliography, algebraic number theory entries) rides the
mint: each ingredient is elementary, but the organized carrier and its
corner instantiation appear unpublished after the recorded library
grep.

## The exponential-sum instrument lane (small-subgroup energy)

A second instrument shape for the omission demand, read at the cycle's
own rung rather than the corner cell. Mod D = |2^E - 3^r| the keyhole
congruence 2^E === 3^r collapses the two coefficient arms, and the
integrality demand D | rho reads as the vanishing mod D of an r-term
+/-free sum of DISTINCT elements of the multiplicative set
{3^i 2^e} inside <2,3> mod D, with monotone exponent structure
(0 <= e(1) < ... < e(r) < E). The demanded missing mathematics: a
NON-anchored upper bound N(E, r, D) on the number of monotone-exponent
words with rho === 0 (mod D), asymptotically below the realized word
count of the cell, through additive energy of <2> mod D --
small-subgroup exponential-sum territory, replacing anchored Baker-genre
counting entirely. The nearest shelf material works modulo a prime
only: Bourgain-Konyagin-Shparlinski 2012 counts small-height elements of
cosets of small subgroups mod p and treats neither composite moduli nor
additive energy, and Kowalski 2024 treats exponential sums over small
subgroups of prime fields; neither covers a composite D. The deposit-size window
(3^r - 2^r)/x_min <= D <= 3^r 2^{E-r}/x_min (both edges elementary from
the held identity pair, the floor from verification as context) pins
the classical cycle regime deep-lossy down the CF fan of log2(3), which
is exactly the small-subgroup arena; the window's lower edge is a
conductor floor no anchored engine supplies.

**Mandatory split form.** An all-r count claim is FALSE: the 11-step
twin cycle is a genuine vanishing witness at (E,r) = (11,7)
(rho = 2363 = 17*139 === 0 mod 139), and REPEATED cycle words give
D | rho at every shape (11m, 7m) -- likewise the trivial cycle at
(2m, m) -- so vanishing witnesses exist at arbitrarily large r.
Any omission statement on this lane is scoped to PRIMITIVE
(minimal-period) plus-oriented words in the asymptotic-r regime, with
the small-r regime closed by witnesses; the twin-transportability
pre-kill does not fire against the split form (the twin plausibly also
has no large primitive cycles), and the sign is consumed at the side
selection and the plus-side floor, where it must be.

**Census state (exact, both directions of the pre-registration).** Over
the deep-lossy fan cells (Q >= 6) with E <= 40 plus sampled cells to
E = 60, exact residue counts of monotone-exponent words show NO excess
vanishing -- the pre-registered killer of this energy lane did not fire
-- and no deficit either: the plus-oriented cells carry ZERO vanishing
words against a necklace-corrected expectation of about 1.04 (every hit
in the box is a rotation of the twin cycle's word or its double), i.e.
Poisson-clean null, consistent with the incumbent trillion-word census
above at the necklace-corrected expectation ~0.89. Random-residue
evidence cannot decide the omission; the lane's demand is an exact
theorem on primitive plus-oriented hit necklaces. One identity fence
rides with it: per-height congruence ladders on rho are identically raw
LOCK at every height (low === -2^m high mod D is equivalent to D | rho
whenever the high part is known, and unavailable otherwise) -- no
per-height or transducer-synchrony pruning can substitute for the count
bound.
