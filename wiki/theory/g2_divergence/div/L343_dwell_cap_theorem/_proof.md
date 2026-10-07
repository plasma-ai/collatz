---
name: theory/g2_divergence/div/L343_dwell_cap_theorem/_proof
desc: |
  The dwell-cap theorem proved by suffix composition: seven short
  self-contained lemmas re-derive the run-count law in pointwise
  form (infinite-dwell points included), and the theorem composes
  the law with orbit determinism. Corollaries A-D cash the cap into
  the (H) closure (K1 = 1385/98 < 15, K2 = 787/98 < 9, exact) and
  the single-residual reduction; a final section proves the carry
  negation-conjugacy behind the mechanism kill.
tags: []
sources: []
created: 2026-07-24T11:39:02Z
updated: 2026-10-07T20:20:47Z
---

# theory/g2_divergence/div/L343_dwell_cap_theorem/_proof

[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|..]]

***

Setting: T(x) = (3x+1)/2 for odd x, x/2 for even x; odd points in
Syracuse form with step x -> (3x+1)/2^v, v = v_2(3x+1); j >= 2,
B_j = [2^j, 2^{j+1}), gamma_j = (2^{j+2} - 1)/3,
E_min(L) = (L-1) + floor((L-1)/2), L*(j) = min{L : E_min(L) >= j+1}.
For odd x in B_j, dwell_j(x) is the number of odd points (x
included) the T-orbit of x produces in B_j before first leaving it
(possibly infinite). The lemmas re-derive the
[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index|L335]]
(c)/(d) chain self-contained, in the exact pointwise form the
composition needs -- in particular the counting law below counts ALL
odd block points of dwell >= L, infinite-dwell points included,
which is what the theorem's contradiction consumes.

## The lemmas

**Lemma 1 (letter dichotomy).** Let x be odd in B_j. A v=1 step
lands at (3x+1)/2 >= (3 2^j + 1)/2 > 2^j, and stays in B_j iff
x < gamma_j (3x + 1 < 2^{j+2}); a v=2 step lands at
(3x+1)/4 < 2^{j+1}, and stays in B_j iff x > gamma_j; a v >= 3 step
lands below (3 2^{j+1} + 1)/8 < 2^j and exits down. If gamma_j is an
integer (iff j is even) then 3 gamma_j + 1 = 2^{j+2} gives
v(gamma_j) = j + 2 >= 4, so gamma_j itself exits. Hence while a run
continues, the emitted letter (the step's v) is in {1, 2} and equals
the REGION letter: 1 on [2^j, gamma_j), 2 on (gamma_j, 2^{j+1}).

**Lemma 2 (no-11 forces E_min).** After an in-block v=1 step the
landing is >= (3 2^j + 1)/2 > gamma_j (exactly:
9 2^{j-1} > 8 2^{j-1} - 1), so letter 1 is never followed in-block
by letter 1. A run's internal word w of length m therefore has
#2s >= floor(m/2), and its v-sum obeys
E_w = m + #2s >= m + floor(m/2) = E_min(m+1).

**Lemma 3 (circle pinning).** On the circle C_j (= B_j with 2^{j+1}
identified to 2^j), the region-forced map f(u) = (3u+1)/2 on
[2^j, gamma_j), (3u+1)/4 on [gamma_j, 2^{j+1}) is injective: the
branch images [(3 2^j + 1)/2, 2^{j+1}) and [2^j, (3 2^{j+1} + 1)/4)
are disjoint. It glues exactly at the seam
((3 gamma_j + 1)/2 = 2^{j+1}, (3 gamma_j + 1)/4 = 2^j), and
f^{-1}(seam) = {gamma_j}. The level-m cut set
S_m = {seam} union {f^{-k}(gamma_j) : 0 <= k <= m-1} has <= m + 1
points (injectivity: at most one preimage per level), and on each of
the <= m + 1 arcs of C_j \ S_m the length-m letter itinerary of f is
constant (every itinerary boundary -- a region crossing or a
discontinuity of some f^k, k < m -- pulls back into S_m, using
f^{-1}(seam) = {gamma_j}).

**Lemma 4 (integer runs realize arc words).** If odd x in B_j has
dwell_j(x) >= L, its first L-1 odd steps stay in B_j and follow f
(Lemma 1: intrinsic v = region letter, and T composed to the next
odd point agrees with f on the matching region), and x avoids
S_{L-1}: x is an odd integer while the seam is the even point 2^j
identified with 2^{j+1}, and if f^k(x) = gamma_j for some
k <= L - 2 the run would end at step k + 1 <= L - 1 (Lemma 1:
gamma_j exits). So x lies in one arc of level L-1 and its first
L-1 letters are that arc's word. This needs no finiteness of
dwell_j(x): a point of infinite dwell realizes an arc word at every
level L - 1.

**Lemma 5 (Terras pinning).** For N >= 1 the map
x mod 2^N -> (parity of T^i(x))_{i < N} is a bijection
Z/2^N -> {0,1}^N (induction on N: T contracts the modulus by
exactly one factor of 2, and the two lifts of a class mod 2^N have
T-images differing by 2^{N-1} or 3 2^{N-1}, hence distinct parity
continuations). A run word w of length m determines the parity
vector of the first E_w T-steps
(1 0^{w_0 - 1} 1 0^{w_1 - 1} ... 1 0^{w_{m-1} - 1}), so ALL odd x
with dwell >= m + 1 realizing w lie in ONE residue class mod 2^{E_w}.

**Lemma 6 (the counting law, pointwise).** For j >= 2 and L >= 2,

N_j(L) := #{odd x in B_j : dwell_j(x) >= L} <= 2^{j - E_min(L)} + L.

*Proof.* By Lemma 4 every counted x (finite or infinite dwell) lies
in one of <= L arcs of level L-1 and realizes that arc's word w; by
Lemma 5 the x of one arc lie in one residue class mod 2^{E_w}, with
E_w >= E_min(L) by Lemma 2. A residue class mod 2^E meets a
half-open interval of length ell in <= ell/2^E + 1 points, and the
arc lengths sum to |B_j| = 2^j. Summing over arcs gives
2^j/2^{E_min(L)} + L. QED

**Lemma 7 (hover linearization).** At L = L*(j),
E_min(L*(j)) >= j + 1, so N_j(L*(j)) <= 1/2 + L*(j), hence by
integrality N_j(L*(j)) <= L*(j).

## The theorem

**Theorem (dwell cap by suffix composition).** For every j >= 2 and
every odd x in B_j:

dwell_j(x) <= 2 L*(j) - 1, or dwell_j(x) = infinity,

and the infinite branch occurs iff no odd point of the T-orbit of x
leaves B_j, equivalently iff the orbit reaches a cycle whose odd
points all lie in B_j (an in-block cycle) before any odd point
leaves B_j. (Leaving is read on odd points, as in dwell_j: the even
point (3y+1)/2 after an odd y > gamma_j lies in B_{j+1}.)

*Proof.* Suppose m = dwell_j(x) is finite with m >= 2 L*(j); write
L* = L*(j) and let x_0 = x, x_1, ..., x_{m-1} be the run's odd
points in B_j (the m-th odd point leaves B_j). If x_a = x_b for
a < b <= m - 1, the orbit from x_a is purely periodic inside B_j
and never leaves, contradicting m finite; so the run's points are
pairwise distinct. For each 0 <= i <= m - L*, the tail of the run
from x_i exits exactly when the run does (orbit determinism: the
suffix-exit identity dwell_j(x_i) = m - i), so
dwell_j(x_i) = m - i >= L*. That exhibits m - L* + 1 >= L* + 1
distinct odd points of B_j with dwell >= L* -- every suffix of a
long run is itself a hover candidate at the same block -- i.e.
N_j(L*) >= L* + 1, contradicting Lemma 7. Conversely, if
dwell_j(x) = infinity the orbit's odd points stay forever inside the
finite set of odd points of B_j, hence repeat a point, hence the
orbit enters an in-block cycle; and an orbit that reaches an
in-block cycle before any odd point leaves B_j never has one leave,
so its dwell is infinite. (An orbit that exits B_j and only later
falls into an in-block cycle has finite dwell_j; that is why the
equivalence is stated for orbits that never leave.) QED

The composition spends no new arithmetic: Lemma 6 composed with
itself through orbit determinism. For the charter map on positive
integers an inhabited infinite branch would be a nontrivial T-cycle
confined to one dyadic block -- a G0-shaped event; orbits with
pairwise distinct values (all divergent orbits) never meet it.

## Corollaries

**Corollary A (per-run cap, distinct-values orbits).** Every j-run
(j >= 2) of a positive T-orbit with pairwise distinct values -- in
particular of any divergent orbit -- has dwell
<= 2 L*(j) - 1 <= (4/3)(j + 1) + 4. (Distinct values exclude the
cycle branch; the run's dwell equals dwell_j of its entry.) This is
D_j = O(j): polynomially-in-j small, below every display of
[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index|L335]](f).

**Corollary B (per-block hover ledger).** For a distinct-values
orbit and j >= 2, let its hover runs in B_j (dwell >= L* = L*(j))
have dwells m_1, ..., m_R. The first m_k - L* + 1 points of run k
all have dwell >= L*, and all points of all runs are globally
distinct, so sum_k (m_k - L* + 1) <= N_j(L*) <= L* and R <= L*,
giving sum_k m_k <= L* + (L* - 1) R <= L*(j)^2.

**Corollary C (the (H) closure: hover mass finite,
unconditionally).** For every positive T-orbit with pairwise
distinct values,

sum_{hover runs} dwell 2^{-j(run)} <= sum_{j>=2} L*(j)^2 2^{-j}
= K2 = 787/98 < 9,

and equivalently the L335(f) criterion fires with
D_j = 2 L*(j) - 1:

sum_{j>=2} L*(j) (2 L*(j) - 1) 2^{-j} = K1 = 1385/98 < 15.

*Exact evaluation.* E_min(L) >= j+1 unwinds to the closed form
L*(j) = ceil(2(j+1)/3) + 1, whose increments over consecutive j
cycle 1, 1, 0 with period 3; explicitly, for k >= 0:
L*(3k+2) = 2k + 3, L*(3k+3) = 2k + 4, L*(3k+4) = 2k + 5 (base
values L*(2) = 3, L*(3) = 4, L*(4) = 5, and both sides advance by 2
per k-step). Splitting each sum by j mod 3 and applying the
geometric identities sum_{k>=0} 8^{-k} = 8/7,
sum_{k>=0} k 8^{-k} = 8/49, sum_{k>=0} k^2 8^{-k} = 72/343:

K2 = sum_{k>=0} 8^{-k} [(2k+3)^2/4 + (2k+4)^2/8 + (2k+5)^2/16]
= 787/98 = 8.0306... < 9,

K1 = sum_{k>=0} 8^{-k} [(2k+3)(4k+5)/4 + (2k+4)(4k+7)/8 +
(2k+5)(4k+9)/16] = 1385/98 = 14.1326... < 15.

The evidence leg independently certifies both caps without the
closed form (exact partial sum to j = 400 plus a per-constant
geometric-tail certificate: L* is nondecreasing with increments in
{0, 1}, so for j >= 400, where L*(j) >= L*(400) = 269, the term
ratios obey term(j+1)/term(j) <= ((L+1)^2/L^2)/2 < 51/100 for K2
-- equivalent to 2L^2 - 200L - 100 > 0, true for all L >= 101 --
and term(j+1)/term(j) <= ((L+1)(2L+1)/(L(2L-1)))/2 < 51/100 for
K1 -- equivalent to 4L^2 - 402L - 100 > 0, true for all L >= 101;
the tail from j = 401 is then <= term(401) (100/49)), and checks
the closed-form rationals against the partial-sum bracket.

**Corollary D (single-residual reduction of the DIV face).** Since
EVERY run of a distinct-values orbit has dwell <= 2 L*(j) - 1
(Corollary A applies to all runs, hover or not), total run mass
obeys

sum_runs dwell 2^{-j(run)} <= sum_{j>=2} (2 L*(j) - 1) R_j 2^{-j},

with R_j the orbit's entry count into B_j. By the run-mass identity
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]](a), the
reciprocal-sum floor holds on every distinct-values orbit with sum_j j R_j
2^{-j} < infinity: a DIV-face realization must carry log-weighted entry-count
divergence. The hover hypothesis of the floor program is discharged; the spray
residual (S) -- entry counts, dwell-1 runs invisible to word pinning -- is the
sole remaining residual of the DIV face, carried live as the
[[research/g2_divergence/div/divclose_equivalence_package_l325/doors/spray_chain_pinning/_index|spray_chain_pinning]]
door.

## The mechanism kill (sign-blindness)

For width E >= 2 and odd residue r mod 2^E, the carry table of
3n + 1 records the letter v = v_2(3r + 1) (read below width) and
the successor residue; the twin 3n - 1 likewise on
v_2(3r - 1)-type entries. The negation r -> (2^E - r) mod 2^E
conjugates the two tables: 3(2^E - r) - 1 = 3 2^E - (3r + 1)
== -(3r + 1) (mod 2^{E}), so v_2(3(2^E - r) - 1) = v_2(3r + 1)
whenever that valuation is < E, and the successor residues negate
in step. The conjugacy carries letters and successor sets, so the
coupled carry x rotation automata of the two maps are isomorphic
and their path counts are literally equal at every width; and by
Lemma 5 (Terras completeness) every admissible letter word of
valuation sum S is realized at every fixed width E >= S + 1 (the
last letter costs the extra bit: the word pins a residue class mod
2^{S+1}), making the product language all-Sturmian -- the machine
cannot see the sign. Since the twin's
hover band contains the infinite-dwell in-block cycle {5, 7} in
B_2 (from the periodic word (1, 2): the 2-adic series
S = sum_i 2^{e_i} 3^{-i} = 15 gives the twin fixed point
+S/3 = 5, while for 3n + 1 the same series gives -S/3 = -5, a
negative-block point), no spectral certificate of this machine
class can bound dwell for either map. The dwell cap above enters
through the integer/residue side (Lemma 5's pinning classes and
Lemma 1's cut gamma_j = (2^{j+2} - 1)/3, the -1/3 integrality
point), which is exactly where the two maps differ.
