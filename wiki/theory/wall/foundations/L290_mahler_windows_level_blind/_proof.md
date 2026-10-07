---
name: theory/wall/foundations/L290_mahler_windows_level_blind/_proof
desc: |
  Proof of L290 (finite windows level-blind and size-blind): the
  dictionary by induction through the branch congruences and the
  unique psi-block parsing; the Fourier clause by character theory
  of Z/2^m; the Mahler clause by clopenness and compactness; the
  pair (X, X') by the dilution construction over (10010)^infinity
  with the cycle-density certificate; the -7 witness by direct
  computation.
tags: []
sources: []
created: 2026-07-23T21:40:00Z
updated: 2026-10-07T20:08:47Z
---

# theory/wall/foundations/L290_mahler_windows_level_blind/_proof

[[theory/wall/foundations/L290_mahler_windows_level_blind/_index|..]]

***

Notation as on the claim page. T denotes the shortcut map (odd
x -> (3x + 1)/2, even x -> x/2), whose parity word psi-recodes to
the C-itinerary; z(w) is the number of 0s in the golden-mean word w
and e(w) its ending flag. Cited terrain: the conjugacy and block
parsing (L30), the divergence window and cycle-density bound (L31),
the bounded-iff-eventually-periodic dichotomy (L29).

**(1a) Terras bijection on Z_2.** The first shortcut parity
t_0(x) = x mod 2 depends only on x mod 2. Inductively, if
x == y mod 2^i with i >= 1 then the same branch applies to both and
T(x) == T(y) mod 2^(i-1): the even branch halves the difference,
lowering its valuation by one; the odd branch x -> (3x + 1)/2 maps
x + 2^i Z_2 onto T(x) + 3 * 2^(i-1) Z_2 = T(x) + 2^(i-1) Z_2 (3 is
a unit). So x mod 2^m determines t_0 ... t_{m-1}. The induced map
Z/2^m -> {0,1}^m is injective: for m = 1 immediate; for m > 1 and
x != y mod 2^m, either x != y mod 2 (index-0 parities differ), or
the same branch applies and T(x) - T(y) equals (x - y)/2 or
3(x - y)/2, so v_2(T(x) - T(y)) = v_2(x - y) - 1 <= m - 2 and the
length-(m-1) prefixes of T(x), T(y) differ by induction. Injective
between sets of size 2^m is bijective. QED (1a).

**(1b) One class per GM prefix.** Every C-itinerary prefix parses
uniquely into psi-blocks (L30's unique block parsing): w = psi(tau)
when w ends in 0 (complete final block), or w = psi(tau) followed by
the lone symbol 1 (an initial fragment of the block 10) when w ends
in 1; here tau is the shortcut parity word of the complete blocks
and |tau| = z(w), since each block (0 or 10) contains exactly one 0.
If w ends in 0, [C-itinerary starts with w] is exactly [shortcut
parity prefix = tau], one class mod 2^(z(w)) by (1a). If w ends in
1, the condition is [shortcut prefix = tau, then t_{z(w)} = 1], one
class mod 2^(z(w)+1) by (1a) at level z(w) + 1. (Examples: w = 1 is
the odds, level 1; w = 100 is 1 mod 4; w = 1001 is 1 mod 8.)
QED (1b).

**(1c) Two-sided dictionary.** A level-m cylinder is, by (1a), a
shortcut-prefix condition of length m; via psi it is the single
C-itinerary cylinder of the word w_r := psi(t_0 ... t_{m-1}(r)), of
depth |w_r| = m + (#1s in the shortcut prefix) <= 2m. Conversely
(1b) exhibits every depth-l itinerary cylinder as one 2-adic
cylinder of level z + e <= l. QED (1c).

**(2) Characters.** A character chi_a of (Z_2, +) with 2^m a = 0 is
constant on cosets of 2^m Z_2, so it factors through Z/2^m. The
functions Z_2 -> C factoring through Z/2^m form a C-vector space of
dimension 2^m with basis the level-m cylinder indicators; the 2^m
characters of the finite group Z/2^m are linearly independent
(orthogonality), hence a second basis of the same space. Both
displayed equalities follow. A Fourier coefficient of an empirical
measure (1/N) sum_{k<N} delta_{n_k} against chi_a is an average of
chi_a(n_k) -- a function of the level-m residue visit frequencies,
which by (1) are finite-depth itinerary data. QED (2).

**(3a) Threshold sets are cylinder unions.** {y in Q_2 : v_2(y) >=
v} = 2^v Z_2 is clopen in Q_2 and a polynomial P is continuous, so
{x : v_2(P(x)) >= v} is clopen in Z_2. A clopen subset of Z_2 is a
finite union of cylinders: open means covered by cylinders inside
it; closed in compact Z_2 means compact, so finitely many suffice
(refine to a common level if wanted). Membership data of orbit
points in a finite union of cylinders is itinerary data by (1).
QED (3a).

**(3b) Size-blindness.** r + 2^m t is a positive integer for every
integer t > -r/2^m: every nonempty cylinder meets Z+ unboundedly.
Hence a finite union of cylinders meets Z+ either not at all or in a
finite union of infinite arithmetic progressions -- unboundedly; no
finite-level condition expresses "nonempty but bounded positive
trace". And every 2-adic neighborhood of any point contains positive
integers of every sufficiently large archimedean size, so a
2-adically continuous functional of finitely many exact window
values is invariant under perturbations that change sizes
arbitrarily. The only archimedean shadow of a finite window along an
orbit is the integer sequence P(n_k) itself -- a fixed polynomial in
the orbit values, subsumed by them; it defines no new invariant.
QED (3b).

**(3c) Typing.** An integral sum f dmu with f 2-adic-valued and mu a
real measure would need R-linear combinations of Q_2 values; no such
structure exists (R and Q_2 share only Q compatibly, and neither is
a topological module over the other). The two displayed pairings are
the standard ones. QED (3c).

**(4a) X: nonempty, compact, invariant, in-class, integer-free.**
*Nonempty.* u := (10010)^infinity is golden-mean, and a factor of
length L = 5k + r (0 <= r <= 4) splits into k consecutive length-5
blocks, each a rotation of 10010 with exactly two 1s, and r further
symbols holding at most two 1s (no length-4 factor of u has three):
the 1-count lies in [2k, 2k + 2] and 2L/5 = 2k + 2r/5 in
[2k, 2k + 8/5], so the 1-count is within 2 of 2L/5 and the frequency
lies in [2/5 - 2/L, 2/5 + 2/L], inside [39/100, 41/100] whenever
2/L <= 1/100, i.e. L >= 200. Since L0 >= 340, u in Sigma_win.

*Compact, invariant.* Sigma_win is defined by factor conditions;
factors of sigma(s) are factors of s, so it is shift-invariant. It
is closed: if s_n -> s and w is a factor of s at position i with
|w| >= L0, then s_n agrees with s on the first i + |w| symbols for
large n, so w is a factor of s_n and its frequency constraint holds.
X = pi^(-1)(Sigma_win) is then compact with C(X) subset of X.

*All invariant measures in-window.* Let mu be C-invariant on X and
lambda := pi_* mu, sigma-invariant on Sigma_win. For any N >= L0,
invariance gives lambda[1] = (1/N) sum_{i<N} lambda(sigma^(-i)[1]) =
integral of (#1s in s_0 ... s_{N-1})/N dlambda(s), and the
integrand is the 1-frequency of a length-N factor of a point of
Sigma_win -- pointwise in [a, b]. So lambda[1] in [a, b], and
mu(1 + 2Z_2) = lambda[1] since pi carries the odd cylinder to [1].
No ergodic theorem is used.

*No eventually periodic positive integer.* A positive integer with
bounded orbit is eventually periodic (L29), entering a positive
C-cycle with period p and a odd steps; every positive C-cycle,
trivial or hypothetical, has odd density delta = a/p in
[1/3, log2/log6) (L31), and log2/log6 < 39/100 by the certificate
6^39 > 2^100, so 100a < 39p in integers. The itinerary tail is the
cycle's periodic word; a window of length L in it meets at most
L/p + 2 periods, so carries at most delta L + 2a ones, and its
1-frequency drops below 39/100 once L > 200ap/(39p - 100a)
(positive denominator by the integer inequality). Long factors of
the infinite tail exist, so pi(n) has a factor violating the lower
edge: n not in X. (Convergent instance: tail (100)^infinity,
delta = 1/3, explicitly below the edge for L >= 53.) A positive
integer in X therefore has an unbounded, i.e. divergent, orbit.
Positivity is load-bearing: NEGATIVE eventually periodic points do
lie in X -- the -7 cycle of (5) has periodic itinerary
(10010)^infinity, in-window, so all five of its points are in X.
QED (4a).

**(4b) Y.** 2^j -> 0 2-adically, so Y is a convergent sequence with
its limit: compact. C(2^j) = 2^(j-1) for j >= 1, C(1) = 4 = 2^2,
C(0) = 0: invariant, with unbounded positive trace {2^j}. The
itinerary of 0 is 0^infinity and delta_0 is C-invariant with
odd-mass 0 not in [a, b], carried by X': X' is not in the
statistics class. A union of two compact invariant sets is compact
invariant. QED (4b).

**(4c) Fullness.** Fix r mod 2^m and let w_r = psi(shortcut prefix
of r), |w_r| <= 2m, ending in 0. The sequence s_r := w_r 0
(10010)^infinity is golden-mean (appending 0 creates no 11) and lies
in Sigma_win: a factor of length L >= L0 either sits inside the
periodic tail (in-window as in (4a)) or touches the patched prefix
w_r 0 of length <= 2m + 1, in which case its 1-count is at least
2(L - 2m - 1)/5 - 2 (the tail part alone) and at most 2L/5 + 2 + m
(tail part plus at most m ones in w_r -- a GM word of length
<= 2m has at most m ones), and the two dilution inequalities
2(L - 2m - 1)/5 - 2 >= (39/100) L iff L >= 80m + 240 and
2L/5 + 2 + m <= (41/100) L iff L >= 100m + 200 both hold for all
L >= L0 = 100m + 240. So s_r in Sigma_win and x_r := pi^(-1)(s_r)
lies in X with itinerary starting w_r, hence x_r == r mod 2^m by
(1b) (w_r ends in 0, z(w_r) = m). Thus D_m(X) = Z/2^m, and
D_m(X') = Z/2^m by monotonicity. For languages: any GM word w of
length l <= 2m embeds the same way (w 0 (10010)^infinity, identical
dilution computation), so L_l(X) = all GM words of length l; every
factor of the itineraries of points of Y (0^j (100)^infinity and
0^infinity) is a GM word, so L_l(X') = L_l(X). QED (4c).

**(4d)** Immediate from (4a)-(4c): if P is finite-level and every
statistics-class set has P, then X has P, so X' has P (identical
finite-level data), yet X' has unbounded positive trace -- no such P
separates. Membership itself: X in, X' out, same data. QED (4d).

**(5) The -7 witness.** Exact orbit: -7 odd -> -20 -> -10 -> -5
odd -> -14 -> -7; parities 10010; odd elements {-7, -5}: odd-mass
2/5, inside [39/100, 41/100] exactly, and 2/5 > log2/log6 by the
certificate 2^5 < 6^2. S_7 is a single 5-cycle, so the only
C-invariant probability on it is the uniform measure nu_7
(invariance forces equal mass along a cycle). All five elements are
negative: the positive trace is empty. (5a) is then literal: nu_7 is
an existing object satisfying [invariant] + [in-window odd-mass] +
[its own exact data of any size]; hypotheses satisfied by an
existing object cannot be contradictory. (5b), in the
all-invariant-measures sense: let S be compact, C-invariant, in-class, with
unbounded positive trace; take n in S cap Z+. If n's orbit were
bounded it would be eventually periodic (L29), so forward invariance
would put a positive C-cycle inside S, whose uniform cycle measure
has odd-mass in [1/3, log2/log6) (L31) -- strictly below 39/100 by
the certificate -- an out-of-window invariant measure on S,
contradicting in-class. So every positive integer of S diverges, and
there is at least one. Conversely a divergent orbit's closure has
unbounded trace and in-window empirical statistics (L29, L31), but
the closure may carry out-of-window invariant measures -- hence the
regularity proviso in the statement; in the empirical-limit sense
the conjunction is the definition of a divergent orbit. QED (5).

**Where the wall is crossed.** (1)-(2) live entirely on the
Z_2/shift side. (3b), (4), (5) are integer-side and unconditional:
the pair (X, X') and the witness nu_7 exist regardless of the truth
of the conjecture, and no step assumes a divergent orbit exists.
