---
name: theory/wall/foundations/L30_golden_mean_conjugacy/_proof
desc: |
  Proof of L30 (golden-mean conjugacy): (i) by the two affine
  branches on their clopen classes, (ii) by induction on the level
  (the Terras bijection) and the inverse-limit passage to a
  homeomorphism, (iii) by unique block parsing for psi and the
  C-time gluing induction for pi = psi o Q, (iv) by inspection,
  (v) by exact cylinder arithmetic, with nonatomicity from the
  geometric cylinder-mass bound.
tags: []
sources: []
created: 2026-07-23T20:30:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/wall/foundations/L30_golden_mean_conjugacy/_proof

[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|..]]

***

Notation as on the claim page: C and T the charter and shortcut maps
on Z_2, pi and Q their parity itineraries, psi the block substitution
0 -> 0, 1 -> 10, Sigma_GM the golden-mean subshift.

**(i) Branch structure.** On the clopen set 2Z_2 the map is
x -> x/2, on the clopen set 1 + 2Z_2 it is x -> 3x + 1; both are
affine, hence continuous, and a map continuous on each member of a
finite clopen cover is continuous. Halving is a bijection
2Z_2 -> Z_2 (inverse y -> 2y), so every y has exactly one even
preimage. The odd branch x -> 3x + 1 is affine with unit slope
(3 is a 2-adic unit), hence injective; its image is
3(1 + 2Z_2) + 1 = 4 + 6Z_2 = 4 + 2Z_2 = 2Z_2, the evens. So an odd
preimage exists iff y is even, and it is (y - 1)/3, which is odd
whenever y is even (mod 2: (y - 1) * 3^{-1} == (y - 1) * 1 == 1).
Combining branches gives the counts — two preimages over evens, one
over odds — and surjectivity. QED (i).

**(ii) Full-shift conjugacy for T.** First the finite core, by
induction on k: the first k T-parities of x depend only on
x mod 2^k, and the induced map from residues mod 2^k to {0,1}^k is a
bijection.

Base k = 0 is trivial. For the step, suppose it holds at k - 1. The
first parity of x is x mod 2, determined by x mod 2^k. Both branches
of T are affine with unit multiplier over their branch (x -> x/2 on
evens, x -> (3x + 1)/2 on odds), and each divides by exactly one 2:
if x == x' (mod 2^k) then x and x' take the same branch and
T(x) == T(x') (mod 2^{k-1}) (the difference x - x' is divisible by
2^k, and T(x) - T(x') equals (x - x')/2 or 3(x - x')/2). By
induction the remaining k - 1 parities of T(x) depend only on
T(x) mod 2^{k-1}, hence on x mod 2^k. Injectivity: suppose x and x'
share their first k parities. The shared first parity puts them on
the same branch, and the remaining k - 1 parities of T(x), T(x')
agree, so by induction T(x) == T(x') (mod 2^{k-1}); inverting the
branch (multiply by 2, then by the unit 3^{-1} on the odd branch)
gives x == x' (mod 2^k). A map injective from 2^k residues into 2^k
words is a bijection.

Passage to Z_2: the level-k statements are coherent (truncating the
word truncates the residue), so Q is a bijection Z_2 -> {0,1}^N — a
point of Z_2 is exactly a coherent tower of residues, a point of
{0,1}^N exactly a coherent tower of finite words. Q is continuous
both ways because cylinder preimages are residue classes and residue
classes are cylinders (the level-k bijection identifies them);
alternatively, a continuous bijection from compact Z_2 to Hausdorff
{0,1}^N is a homeomorphism. Q o T = sigma o Q holds by definition of
itinerary: Q(T(x))_i = T^{i+1}(x) mod 2 = Q(x)_{i+1}. The Haar push:
Haar measure gives every residue class mod 2^k mass 2^{-k}, and the
level-k bijection carries these classes onto the 2^k cylinders of
length k, so Q_* Haar gives every length-k cylinder mass 2^{-k} —
the uniform Bernoulli(1/2, 1/2) measure. QED (ii).

**(iii) Golden-mean conjugacy.** Three parts.

*(psi is a homeomorphism {0,1}^N -> Sigma_GM.)* For t in {0,1}^N let
psi(t) be the concatenation w(t_0) w(t_1) ... with w(0) = 0,
w(1) = 10. Blocks are nonempty, so psi(t) is a well-defined infinite
word, and every 1 in psi(t) heads a block 10, so no factor 11
occurs: psi lands in Sigma_GM. Bijectivity is unique block parsing:
reading s in Sigma_GM left to right, a current symbol 1 cannot be
followed by 1 (admissibility), so the block starting there is
forcedly 10 and decodes to 1; a current symbol 0 is forcedly the
block 0 and decodes to 0. No choice point arises, each block
consumes one or two symbols, so every position of s lies in exactly
one block and the decoded t is the unique psi-preimage. Continuity:
the first m blocks cover at least the first m symbols, so the first
m symbols of psi(t) are determined by t_0 ... t_{m-1}; a continuous
bijection from compact {0,1}^N to Hausdorff Sigma_GM is a
homeomorphism.

*(pi = psi o Q.)* Fix x in Z_2, write t = Q(x), and let
c(i) := i + #{j < i : t_j = 1} — the C-time consumed by i T-steps,
since an odd T-step spends two C-steps. By induction on i:
C^{c(i)}(x) = T^i(x), and the first c(i) symbols of pi(x) spell
psi(t_0 ... t_{i-1}). Base i = 0 is empty. Step: let
y = T^i(x) = C^{c(i)}(x). If y is even (t_i = 0):
C^{c(i)+1}(x) = y/2 = T^{i+1}(x), c(i+1) = c(i) + 1, and the
itinerary appends the parity 0 = w(0). If y is odd (t_i = 1):
C^{c(i)+1}(x) = 3y + 1, which is even (mod 2:
3y + 1 == y + 1 == 0), then C^{c(i)+2}(x) = (3y + 1)/2 = T^{i+1}(x)
with c(i+1) = c(i) + 2, and the itinerary appends (1, 0) = w(1).
Since c(i) >= i -> infinity, every finite prefix of pi(x) is a
prefix of psi(Q(x)), so pi(x) = psi(Q(x)).

*(Conclusion.)* pi = psi o Q is a composition of homeomorphisms,
hence a homeomorphism Z_2 -> Sigma_GM, and
pi(C(x))_k = C^{k+1}(x) mod 2 = pi(x)_{k+1} = (sigma pi(x))_k gives
the intertwining. QED (iii).

**(iv) Count match.** For s in Sigma_GM the candidate sigma-preimages
inside {0,1}^N are 0s and 1s; 0s never creates a factor 11 and is
always admissible; 1s is admissible iff s_0 = 0. Under pi, sequences
starting with 0 correspond to even points and sequences starting
with 1 to odd points, so two-over-evens / one-over-odds matches (i)
exactly. (A consistency check of (i) against (iii); no new content.)
QED (iv).

**(v) Quarantined measure bookkeeping.** Stationarity of (2/3, 1/3):
the incoming mass of state 0 is (2/3)(1/2) + (1/3)(1) = 2/3 and of
state 1 is (2/3)(1/2) = 1/3. A stationary Markov chain on the
golden-mean transition graph defines a sigma-invariant measure on
Sigma_GM: cylinder weights are products of transition probabilities
started from the stationary vector, stationarity gives shift
invariance on cylinders, and cylinders generate the Borel
sigma-algebra. Pulling back through the homeomorphism pi gives a
C-invariant Borel probability nu on Z_2 with
nu(1 + 2Z_2) = mu_M[1] = 1/3.

Nonatomicity and Z+ null: along any admissible word, consecutive
transitions from state 1 are impossible, so of any two consecutive
transitions at least one leaves state 0, and every transition from 0
carries probability 1/2; pairing the m - 1 transitions of a length-m
cylinder and bounding the initial mass by 2/3, its mass is at most
(2/3)(1/2)^{floor((m-1)/2)} -> 0 (the sharp maximum is
(2/3)(1/2)^{floor(m/2)}, attained at alternating words; the pairing
bound suffices here), so every single sequence — and via the
homeomorphism every single point of Z_2 — has nu-measure zero. Z+ is
countable, hence nu-null.

Haar defect: for any ball B inside 2Z_2 (3 is a unit in Z_2, so
(B - 1)/3 is a ball of odd points for every even ball B — no
refinement is needed), the preimage is
C^{-1}(B) = 2B union (B - 1)/3, where 2B has half the Haar mass of B
and (B - 1)/3 has the same Haar mass as B (translation by a unit
multiple preserves Haar), giving mu(C^{-1}B) = (3/2) mu(B); for a
ball B of odd points only the even preimage 2B exists, giving
(1/2) mu(B). So Haar is not C-invariant, and the C-natural reference
measure is nu, with odd-class mass 1/3. QED (v).
