---
name: theory/g2_divergence/b1/L10_parity_words_above_floor/_proof
desc: |
  Proof of L10 (parity words above the floor): admissibility by
  one-line parity, the substitution bridge from the L9 orbit
  interleaving, finite-prefix realization via the Terras bijection,
  the exact drift identity by telescoping, the floor and
  distinct-values caps by monotone packing (with the real-W
  falsifier for the integer pin), the density window by
  rearrangement, unbounded drift by a cube-versus-linear count, and
  cycle pinning via the periodic identity and cyclic no-11.
tags: []
sources: []
created: 2026-07-23T20:20:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/g2_divergence/b1/L10_parity_words_above_floor/_proof

***

Conventions as in the claim: C and T are the charter and shortcut
maps; a C-orbit n_0, n_1, ... has parity word w_j = n_j mod 2,
one-counts a(k) = #{j < k : w_j = 1}, e(k) = k - a(k), drift
D(k) = a(k) log 3 - e(k) log 2, all logarithms exact. B, B_div, V are
those of [[theory/g2_divergence/b1/L9_bad_set_structure/_index|L9]], whose map
bridge (0), floor (b), and decomposition (c) are consumed throughout
(the only in-corpus dependency). Literature input: the Terras parity
bijection (Terras 1976), used in (a') only.

## Part (a): admissibility and the substitution bridge

**Claim.** (1) The parity word of any C-orbit on Z_{>=1} contains no
factor 11. (2) The C-parity word of n is the image of the T-parity
word of n under the substitution s : 1 -> 10, 0 -> 0, and s is a
bijection from {0,1}^N onto the no-11 words of {0,1}^N, as symbol
spaces. Realized infinite C-words form a proper subset of the no-11
subshift; no infinite-word realization is asserted.

**Proof.** (1) If n_j is odd then n_{j+1} = 3 n_j + 1 is even (odd
times odd plus one). So a 1 in the word is always followed by a 0.

(2) By the orbit interleaving of L9(0)(i): an odd T-step at value m
appears in the C-orbit as the two steps m (odd), 3m + 1 (even) --
word contribution "10" -- while an even T-step appears as the single
even C-step "0". Reading the whole orbit gives the per-orbit
correspondence: C-word = s(T-word). Bijectivity on symbol spaces:
injectivity is immediate (the images of 1 and 0 begin with distinct
letters... more precisely, decode greedily: in a no-11 word every 1
is followed by a 0, so scanning left to right, each 1 begins a "10"
block and each remaining 0 is the image of a lone 0; this decoding
inverts s, giving injectivity and surjectivity onto no-11 words at
once).

Properness of realized words: (10)^infinity = s(1^infinity) would
require a positive integer whose T-parities are all 1. But the
all-ones T-word of width t is realized exactly by the residue class
-1 mod 2^t (induction: T(n) odd iff n == -1 mod 4 given n odd, and
each further odd step doubles the modulus), so a positive integer
with all T-parities 1 would satisfy n == -1 mod 2^t for every t --
forcing n = -1 in Z_2, which no positive integer is. Every infinite
0-1 word IS the T-parity word of a unique 2-adic integer; the trap
an infinite-realization reading falls into is exactly the gap
between Z_2 and Z_{>=1}. QED (a)

## Part (a'): finite-prefix realization

**Claim.** Let w be a finite no-11 word of length l with a ones, and
set t = l - a if w ends in 0, t = l - a + 1 if w ends in 1. Then
{n in Z_{>=1} : the length-l C-parity prefix of n equals w} is
exactly one residue class mod 2^t.

**Proof.** Count T-steps first. Decompose w greedily as in (a): say
it contains a' full "10" blocks, z lone zeros, and possibly one
trailing truncated "1". If w ends in 0 then a' = a, l = 2a + z, and w
spans t = a + z = l - a T-steps. If w ends in 1 then a' = a - 1,
l = 2(a - 1) + z + 1, and the trailing 1 opens one more T-step:
t = (a - 1) + z + 1 = l - a + 1. In both cases the length-l C-prefix
of n determines and is determined by the first t T-parities of n --
for a trailing 1 nothing is lost by truncation, since the next
C-letter after an odd value is forced to be 0 by (a)(1). By the
Terras parity bijection (Terras 1976: for every t, the map
n mod 2^t -> (first t T-parities of n) is a bijection from residues
mod 2^t onto {0,1}^t), the n realizing those t T-parities form
exactly one residue class mod 2^t. QED (a')

## Part (b): the exact drift identity and two caps

**Claim (identity).** For every k >= 0, exactly and in Q:
n_k = n_0 * 3^{a(k)} * 2^{-e(k)} * prod over {j < k : w_j = 1} of
(1 + 1/(3 n_j)). Hence log n_k = log n_0 + D(k) + E(k) with
E(k) = sum over {j < k : w_j = 1} of log(1 + 1/(3 n_j)) >= 0, strict
if a(k) >= 1.

**Proof.** Per step: odd n_j gives
n_{j+1} = 3 n_j + 1 = 3 n_j (1 + 1/(3 n_j)); even n_j gives
n_{j+1} = n_j / 2. Multiplying the k per-step identities telescopes
the left side to n_k and collects 3^{a(k)}, 2^{-e(k)}, and one factor
(1 + 1/(3 n_j)) per odd step. Take logarithms. Each factor exceeds 1,
so E(k) >= 0 with strictness iff there is at least one odd step. QED

**Cap 1 (floor cap).** If n_j > W for every odd step j < k, with
W > 0 real, then E(k) <= a(k) log(1 + 1/(3W)) <= a(k)/(3W).

**Proof.** m -> log(1 + 1/(3m)) is strictly decreasing, so each of
the a(k) terms is < log(1 + 1/(3W)); then log(1 + x) <= x. QED

**Cap 2 (distinct-values cap; W pinned integer).** If W in Z_{>=1}
and the odd-step values {n_j : j < k, w_j = 1} are pairwise distinct
integers > W, then E(k) <= sum_{i=1..a(k)} log(1 + 1/(3(W + i)))
<= (1/3) log(1 + a(k)/W).

**Proof.** Write a = a(k) and sort the odd-step values increasingly
as m_1 < m_2 < ... < m_a. Because they are distinct integers all
> W and W is an INTEGER, m_1 >= W + 1, and inductively
m_i >= W + i: the i smallest distinct integers exceeding an integer
W are at least W + 1, ..., W + i. Term-wise monotonicity gives
E(k) <= sum_{i=1..a} log(1 + 1/(3(W + i))). Then log(1 + x) <= x and
sum_{i=1..a} 1/(W + i) <= integral from W to W + a of dx/x
= log((W + a)/W) = log(1 + a/W) (each term 1/(W + i) is at most the
integral of 1/x over [W + i - 1, W + i]), giving the outer bound
after dividing by 3. QED

**The integer pin is load-bearing.** For real W the first displayed
bound of Cap 2 is FALSE. Witness (a = 1): take the single odd-step
value 17 and W = 33/2, so 17 > W. The display would give
E <= log(1 + 1/(3(W + 1))) = log(1 + 2/105), but the true value is
E = log(1 + 1/51), and 1/51 > 2/105 (integers: 105 > 102). The
packing step m_i >= W + i is exactly what fails: a distinct integer
exceeding a REAL W need only be >= ceil(W + epsilon), which can fall
strictly below W + 1. Every downstream consumer of Cap 2 must
therefore instantiate W as an integer (W = V = 2^68 in this corpus);
Cap 1 needs no such pin. This witness is machine-checked in the
evidence.

For B-orbits, Cap 1 applies with W = V by the floor L9(b); for B_div
orbits Cap 2 also applies with W = V (values pairwise distinct by
L9(c); V is an integer). Consequence (boundary condition): along
B_div orbits, using a(k) <= ceil(k/2) from (a),
log n_k = log n_0 + D(k) + O((1/3) log(1 + (k + 1)/(2V))) -- values
track drift to within logarithmic error.

## Part (c): the odd-step-density window

**Claim (finite k, all B-orbits).** If n_j > V for all j <= k, with
k >= 1, then a(k)/k > [log 2 + (1/k) log(V/n_0)] /
[log 6 + 1/(3V)]. Hence liminf_k a(k)/k >= log2/(log6 + 1/(3V)) on
every B-orbit.

**Claim (exact edge, B_div).** On divergent orbits:
liminf_k a(k)/k >= log2/log6, limsup_k a(k)/k <= 1/2, and
limsup_k D(k) = +infinity.

**Proof.** Finite k: from the identity,
D(k) = log(n_k/n_0) - E(k) > log(V/n_0) - E(k), using n_k > V. Insert
Cap 1 (E(k) <= a(k)/(3V)) and expand D(k) = a(k) log 3 -
(k - a(k)) log 2:
a(k) log 3 + a(k) log 2 + a(k)/(3V) > k log 2 + log(V/n_0), i.e.
a(k) [log 6 + 1/(3V)] > k log 2 + log(V/n_0), which is the display
(k >= 1 permits dividing by k). Letting k -> infinity kills the
(1/k) log(V/n_0) term and gives the liminf bound.

Exact edge on B_div: replace Cap 1 by Cap 2 at W = V (applicable as
noted in (b)): E(k) <= (1/3) log(1 + a(k)/V) <= (1/3) log(1 + k/V)
= o(k). Then a(k) log 6 > k log 2 + log(V/n_0) - E(k), and dividing
by k log 6 and taking liminf gives liminf a(k)/k >= log2/log6
exactly.

Upper bound: by (a)(1) ones are never adjacent, so among any k
consecutive letters at most ceil(k/2) are ones:
limsup a(k)/k <= 1/2.

Unbounded drift: suppose D(k) <= D* for all k. By the identity and
Cap 2, n_k <= n_0 e^{D*} (1 + k/V)^{1/3} =: G(k) for every k, and G
is increasing, so all of n_0, ..., n_k are <= G(k). But those are
k + 1 pairwise distinct positive integers (L9(c), divergent case), so
k + 1 <= G(k). The left side is linear in k and G(k)^3 =
n_0^3 e^{3 D*} (1 + k/V) is linear in k, so (k + 1)^3 <= G(k)^3 fails
for all large k -- a cubic cannot stay below a linear function.
Contradiction; hence limsup D(k) = +infinity. QED (c)

**Calibration remark (heuristic, never proof).** Under the
random-parity model T-parities are iid fair bits, so a typical
C-word, through the substitution of (a), has odd density
(1/2) / ((1/2) * 2 + (1/2) * 1) = 1/3. The B_div edge log2/log6
(~0.38685) exceeds 1/3 -- certified by the integer inequality
2^3 = 8 > 6 (i.e. 3 log 2 > log 6) -- by ~0.0535: a divergent orbit
must run persistently and quantifiably odd-richer than typical,
forever. The SIGN of this margin is 3n+1-specific (see the cousin
calibration on the claim page): on 5n+1 the edge log2/log10 sits
BELOW 1/3, certified by 2^3 = 8 < 10.

## Part (d): cycle pinning strictly below the edge

**Claim.** A nontrivial C-cycle v_0 -> v_1 -> ... -> v_{p-1} -> v_0
(not containing 1) with a odd and e = p - a even values satisfies
a >= 1, e >= 1, and exactly 2^e = 3^a * prod over odd cycle values v
of (1 + 1/(3v)) > 3^a; hence a/p < log2/log6. If every cycle value
exceeds an integer W >= 1, then 0 < log2/log6 - a/p =
(e log 2 - a log 3)/(p log 6) <= (a/p)/(3W log 6) <= 1/(6W log 6),
and at W = V = 2^68 this is < 2^{-70}.

**Proof.** a >= 1: an all-even cycle halves at every step, so
v_p = v_0/2^p < v_0, not a cycle. e >= 1: by (a)(1) an odd value is
followed by an even one, and the cycle has length p >= 2 (a fixed
point would need v = 3v + 1 or v = v/2, both impossible in Z_{>=1}).
The identity: apply (b)'s product identity around one period
(n_p = n_0 = v_0) and cancel v_0. Strictness: every factor exceeds 1
and a >= 1. Density: a/p < log2/log6 iff a log 6 < p log 2 iff
a log 3 < (p - a) log 2 = e log 2 iff 3^a < 2^e, which is the strict
inequality just proved.

Pinning. First the middle equality: log2/log6 - a/p =
(p log 2 - a log 6)/(p log 6) = (e log 2 - a log 3)/(p log 6), using
e = p - a. From the identity,
e log 2 - a log 3 = sum over odd v of log(1 + 1/(3v))
<= a log(1 + 1/(3W)) <= a/(3W) (cycle values > W), giving
log2/log6 - a/p <= (a/p)/(3W log 6).

Next a/p <= 1/2, which requires the CYCLIC no-11 property: the
wrap-around pair v_{p-1} v_0 also excludes 11 (an odd v_{p-1} forces
v_0 = 3 v_{p-1} + 1 even, the same one-line mechanism as (a)(1)), and
a cyclic binary word of length p with no two ones adjacent cyclically
has a <= floor(p/2) <= p/2 -- the linear bound alone would allow
a = (p + 1)/2 for odd p, so the cyclic property is load-bearing here.
This gives log2/log6 - a/p <= 1/(6W log 6).

Numeric bound at W = 2^68: log 6 > 1 (since 6 > e, certified by
e < 3 < 6), so 6W log 6 > 6W > 4W = 2^{70}, hence
1/(6W log 6) < 2^{-70}. Positivity (the window is nonempty on its
left) is the strict density inequality above. QED (d)

**Relation to the classical cycle equation.** Clearing denominators
in the identity recovers v_min (2^e - 3^a) = rho > 0 in its standard
form; the product form used here keeps the error structure explicit
term by term, which is what the pinning consumes. Known
cycle-exclusion results in the literature are stated in the
T-convention and enter the corpus as constraints on B_cyc, not
re-derived here.

## Remarks

1. Density notions: (c) and (d) are statements about individual orbit
   words -- liminf/limsup of a(k)/k along ONE orbit -- not about
   densities of integer sets; no almost-all step appears anywhere.
2. Exact arithmetic: the identity is in Q; the caps use
   log(1 + x) <= x and one integral comparison; every numeric
   constant in the claims is an exact expression, and every
   load-bearing comparison reduces to an integer inequality (8 > 6,
   8 < 10, 111 > 102, e < 3, 2^e vs 3^a).
3. The finite verification enters only as the floor V through L9(b).
4. The refuted infinite-realization wording of (a) is recorded on the
   claim page (statement repairs); no proof step here ever used the
   false direction, and (a') is the true realization statement.
