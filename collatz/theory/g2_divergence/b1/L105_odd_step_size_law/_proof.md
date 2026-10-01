---
name: theory/g2_divergence/b1/L105_odd_step_size_law/_proof
desc: |
  Proof of L105 (SL(eps), odd-step size law): preimage algebra for
  (i), the chain law (ii) by reading the chain forward through
  L10(b)'s exact drift identity with the caps transported at their
  correct typing (Cap-2 integer-W), the window (iii) from the
  cleared identity, and the cousin covariance (iv) by the same
  algebra with flipped sign.
tags: []
sources: []
created: 2026-07-23T21:40:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/g2_divergence/b1/L105_odd_step_size_law/_proof

***

Notation as in the statement: C is the charter map, alpha = log2 3
(irrational; used only as an exponent of 2 -- every displayed
inequality involving alpha is equivalent to an integer comparison via
2^alpha = 3), a branch node is an even z == 1 (mod 3), and a backward
C-chain (v_0, ..., v_r) has every v_{j+1} odd with
3 v_{j+1} + 1 = 2^(sigma_j) v_j, E = sum of the sigma_j.

## Part (i): pointwise

An odd C-preimage of z is an odd u with C(u) = 3u + 1 = z. Solving,
u = (z - 1)/3, an integer iff z == 1 (mod 3); and when z is even,
z - 1 is odd, so its cofactor u in z - 1 = 3u is odd. Conversely if u
is odd then z = 3u + 1 is even and == 1 (mod 3). An odd z has only the
even preimage 2z (3u + 1 = z is even for odd u, impossible); an even
z not == 1 (mod 3) admits no integer u. So branch nodes have exactly
one odd C-preimage, everything else none. The pinning
z/3 - 1/3 = u < z/3 is the identity 3u = z - 1 read in Q.

On a ray: substituting z = 2^s w gives u_s = (2^s w - 1)/3, and
3 u_s = 2^s w - 1 < 2^s w gives the upper face
u_s < 2^s w / 3 = 2^(s - alpha) w (the identity 2^alpha = 3, no
approximation). Root comparison: u_s < w iff 2^s w - 1 < 3w iff
2^s < 3 + 1/w. For w >= 1 the right side lies in (3, 4], so the
inequality holds iff 2^s <= 3, i.e. iff s <= 1. (For odd w the shift
s = 1 is admissible exactly when w == 2 (mod 3); s = 0 needs w even.)
QED (i)

## Part (ii): chain law and faces

Read the chain forward: v_r -> 3 v_r + 1 = 2^(sigma_{r-1}) v_{r-1}
-> (sigma_{r-1} halvings) -> v_{r-1} -> ... -> v_0. This is a C-orbit
segment from v_r to v_0 with exactly r odd steps, occurring AT the
odd values v_r, v_{r-1}, ..., v_1, and E halvings. The exact drift
identity of
[[theory/g2_divergence/b1/L10_parity_words_above_floor/_index|L10]](b),
applied to this segment (n_0 = v_r, n_k = v_0, a(k) = r, e(k) = E),
gives exactly

v_0 = v_r * 3^r * 2^(-E) * PROD_{j=1..r} (1 + 1/(3 v_j)).

Rearranging yields the displayed chain law; clearing denominators
(one factor 3 v_j per term, and 2^E 3^r across) gives the equivalent
integer form
3^r v_r * PROD (3 v_j + 1) = 2^E v_0 * PROD (3 v_j).

**Upper face.** Every factor (1 + 1/(3 v_j)) exceeds 1, so
v_0 > v_r 3^r 2^(-E), i.e. v_r < 2^E 3^(-r) v_0 = 2^(E - r alpha) v_0
(strict for r >= 1).

**Cap-1.** With v_j > W (real W > 0) each factor is strictly below
1 + 1/(3W), so the product is < (1 + 1/(3W))^r and
v_r > 2^(E - r alpha) v_0 (1 + 1/(3W))^(-r). The further bound
(1 + 1/(3W))^(-r) >= 1 - r/(3W) is Bernoulli
((1 + x)^(-r) >= 1 - rx for x >= 0, r >= 1).

**Cap-2 (integer W).** Let W be an integer >= 1 and v_1, ..., v_r
pairwise distinct integers > W. These are the hypotheses of
[[theory/g2_divergence/b1/L10_parity_words_above_floor/_index|L10]](b)
Cap 2 for the forward segment above (its odd-step values are exactly
v_1, ..., v_r), which bounds the drift term by
E(k) <= (1/3) log(1 + r/W); exponentiating,
PROD (1 + 1/(3 v_j)) <= (1 + r/W)^(1/3), and the chain law gives
v_r >= 2^(E - r alpha) v_0 (1 + r/W)^(-1/3). The integrality of W is
load-bearing: L10's extremal step packs distinct integers > W into
{W + 1, ..., W + r} at best, which fails for real W (distinct
integers > 109/10 start at 11 < 109/10 + 1 -- exactly the (17, 11)
witness recorded in the standing prose; the face as stated with real
W is false).

**Distinctness is automatic off cycles.** If v_i = v_j with i < j,
the segment from v_j to v_i is forward, so the forward orbit of v_j
returns to v_j: v_j lies on a C-cycle. The forward path v_j -> v_0
then places v_0 on the same cycle (a periodic orbit consists exactly
of its cycle values). Contrapositive: v_0 on no C-cycle forces
v_1, ..., v_r pairwise distinct.

**SL(eps) packaging.** For rational eps in (0, 1) and a chain with
r <= eps W odd steps above floor W: the upper face gives the right
inequality; Cap-1 with Bernoulli gives
v_r > 2^(E - r alpha) v_0 (1 - r/(3W)) >= 2^(E - r alpha) v_0
(1 - eps/3). QED (ii)

## Part (iii): realizability window

From the cleared identity,
2^E v_0 * PROD (3 v_j) = 3^r v_r * PROD (3 v_j + 1) >
3^r * PROD (3 v_j), since v_r >= 1 and each 3 v_j + 1 > 3 v_j.
Dividing by PROD (3 v_j): 2^E v_0 > 3^r. Taking log2 gives
E + log2 v_0 > r alpha -- the display is the definition of alpha
applied to the integer inequality, not a float step. QED (iii)

## Part (iv): cousin covariance

For 3n - 1: an odd u maps to 3u - 1 = z, so u = (z + 1)/3, an integer
iff z == 2 (mod 3), odd iff z even (z + 1 odd, same cofactor-parity
argument as (i)). Now 3u = z + 1 > z: the child sits just ABOVE z/3
-- the flipped face. At odd steps the forward identity reads
3 n_j - 1 = 3 n_j (1 - 1/(3 n_j)), so the chain product becomes
PROD (1 - 1/(3 v_j)) < 1 on the v_0 side, i.e.
v_r = 2^(E - r alpha) v_0 * PROD (1 - 1/(3 v_j))^(-1)
> 2^(E - r alpha) v_0: the pure scaling UNDER-estimates, mirroring
C's over-estimate. For 5n + 1: u = (z - 1)/5 on even z == 1 (mod 5),
5u = z - 1 < z, and the same algebra runs at alpha_5 = log2 5. The
mechanism is sign-blind infrastructure at exponent grade; the
C-specific content at this grade is alpha's value and the correction
sign. QED (iv)

## Remark: what the floor ladder consumes

Reading the engine of
[[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_index|L52]]
against these faces: its renormalization consumes (i)'s exact pin
3u = z - 1 (only the upper direction load-bearing), its box-fit and
seed steps consume (i)'s upper face, and its weight induction
consumes (ii)'s upper face iterated per child -- the alpha-boost. The
lower faces (Cap-1, Cap-2) and the window (iii) are consumed NOWHERE
in the ladder: the engine is one-sided ("children are at least a
factor 3 smaller per odd step", never "at most"). This is why the
Cap-2 repair recorded on this page had zero blast radius in-tree.
