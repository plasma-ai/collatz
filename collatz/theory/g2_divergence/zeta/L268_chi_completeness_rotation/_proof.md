---
name: theory/g2_divergence/zeta/L268_chi_completeness_rotation/_proof
desc: |
  Proof of L268: the unrolled cycle equation, the rotation identity
  2^{a_1} R(sigma W) = 3 R(W) + d(W), both directions of
  chi-completeness, the sector windows as exact integer
  comparisons, and truncation exactness of the census.
tags: []
sources: []
created: 2026-07-23T22:30:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/g2_divergence/zeta/L268_chi_completeness_rotation/_proof

***

Throughout, c is a fixed odd nonzero integer and
T_c(x) = (3x + c)/2^{v2(3x + c)} on odd integers. W = (a_1, ..., a_r)
is a word of positive integers, E = a_1 + ... + a_r, A_0 = 0,
A_i = a_1 + ... + a_i, and

    d(W) = 2^E - 3^r,
    R(W) = SUM_{i=0}^{r-1} 3^{r-1-i} 2^{A_i}.

Both are odd: d(W) is even-minus-odd; the i = 0 term of R(W) is
3^{r-1} 2^0, the unique odd term. Note d and R depend on W only
through (r, E) for d, and through the full word for W; rotation
preserves (r, E), so d(sigma W) = d(W). *W is realized* (for c) if
some positive odd integer x has T_c-trajectory with exactly the
valuations a_1, ..., a_r (that is, v2(3 T_c^{i-1}(x) + c) = a_i for
i = 1, ..., r) and T_c^r(x) = x.

## 1. The unrolled cycle equation

**Lemma 1.** If the trajectory of an odd x_0 has valuations
a_1, ..., a_i in its first i steps (x_j = T_c^j(x_0)), then

    2^{A_i} x_i = 3^i x_0 + c SUM_{j=0}^{i-1} 3^{i-1-j} 2^{A_j}.

*Proof.* Induction on i. For i = 1 this is 2^{a_1} x_1 = 3 x_0 + c,
the defining step. Assume it at i; the step
2^{a_{i+1}} x_{i+1} = 3 x_i + c times 2^{A_i} gives

    2^{A_{i+1}} x_{i+1} = 3 (2^{A_i} x_i) + c 2^{A_i}
      = 3^{i+1} x_0 + c ( SUM_{j=0}^{i-1} 3^{i-j} 2^{A_j} + 2^{A_i} ),

which is the display at i + 1. QED.

At i = r, Lemma 1 reads 2^E x_r = 3^r x_0 + c R(W). Hence:

**Corollary (cycle equation).** T_c^r(x) = x with word W holds iff
x d(W) = c R(W), i.e. x = x(W) := c R(W)/d(W).

## 2. The rotation identity

**Lemma 2.** For sigma W = (a_2, ..., a_r, a_1):

    2^{a_1} R(sigma W) = 3 R(W) + d(W).

*Proof.* The partial sums of sigma W are A'_i = A_{i+1} - a_1 for
i = 0, ..., r - 1 (so A'_0 = 0). Multiplying by 2^{a_1}:

    2^{a_1} R(sigma W) = SUM_{i=0}^{r-1} 3^{r-1-i} 2^{A_{i+1}}
      = SUM_{j=1}^{r-1} 3^{r-j} 2^{A_j} + 2^{A_r},

(reindex j = i + 1; the j = r term is 2^E). Meanwhile

    3 R(W) = 3^r 2^{A_0} + SUM_{j=1}^{r-1} 3^{r-j} 2^{A_j}.

Subtracting, 2^{a_1} R(sigma W) - 3 R(W) = 2^E - 3^r = d(W). QED.

(Check at W = (1, 2): R = 3 + 2 = 5, sigma W = (2, 1),
R(sigma W) = 3 + 4 = 7, and 2 * 7 = 14 = 3 * 5 + (2^3 - 3^2). )

**Lemma 3 (rotation-stability).** d(W) | c R(W) iff
d(W) | c R(sigma W).

*Proof.* Multiply Lemma 2 by c:
2^{a_1} c R(sigma W) = 3 c R(W) + c d. Forward: d divides the right
side and gcd(d, 2) = 1 (d odd), so d | c R(sigma W). Backward:
3 c R(W) = 2^{a_1} c R(sigma W) - c d, d divides the right side,
and gcd(d, 3) = 1 (d = 2^E - 3^r == (-1)^E mod 3, never 0), so
d | c R(W). QED.

## 3. Part (a): chi-completeness

**Forward direction.** Assume sign(d) = sign(c) and |d| | |c| R(W)
-- equivalently d | c R(W), since d, c are nonzero. By Lemma 3 and
induction, d | c R(sigma^j W) for every j >= 0. Set

    x_j = c R(sigma^j W) / d,

an integer for every j. Each x_j is *odd*: v2(c) = v2(R) = v2(d) =
0. Each is *positive*: R > 0 always (a sum of positive terms), so
sign(x_j) = sign(c) sign(R) / sign(d) = +1 by the sector condition.
Lemma 2 applied to sigma^j W (whose first letter is a_{j+1}, indices
mod r), multiplied by c/d, reads

    2^{a_{j+1}} x_{j+1} = 3 x_j + c.

Since x_{j+1} is odd, v2(3 x_j + c) = a_{j+1} *exactly*: the
T_c-trajectory of x_0 = x(W) follows W letter by letter with exact
valuations. sigma^r W = W closes the cycle after r steps:
x_r = x_0. So W is realized, and moreover every rotation value
x_j realizes sigma^j W -- realization is a necklace property.

**Converse.** Let x > 0 realize W. The Corollary of Lemma 1 forces
x d(W) = c R(W), so d | c R(W) and hence |d| | |c| R(W); and
x > 0, R(W) > 0 force sign(d) = sign(c). QED (a).

## 4. Sector windows (exact integer comparisons)

Realized words live in finite E-windows per (c, r); these windows
are what makes census cells finite. Multiply the per-step relation
2^{a_{i+1}} x_{i+1} = x_i (3 + c/x_i) over a cycle: the x's
telescope to 1, giving 2^E = PROD_{i} (3 + c/x_i) with each x_i a
positive odd integer.

- c = -1: each factor 3 - 1/x_i lies in [2, 3), so
  2^r <= 2^E < 3^r: r <= E <= E_max(r) := max{E : 2^E < 3^r}. Here
  d < 0, matching sign(c).
- c = +1: each factor 3 + 1/x_i lies in (3, 4], with 4 attained
  only at x_i = 1, so 3^r < 2^E <= 4^r:
  E_min(r) := min{E : 2^E > 3^r} <= E <= 2r, and d > 0.
- c = +5: each factor 3 + 5/x_i lies in (3, 8], so
  E_min(r) <= E <= 3r, and d > 0.

All comparisons are between integer powers -- no floating-point
logarithm is consulted anywhere.

## 5. Part (b): truncation exactness

**(i) Unconditional structural exactness.** By part (a), membership
of a word W in the realized set is decided by one integer sign
check and one divisibility |d(W)| | |c| R(W) -- a finite exact
computation with no analytic or rounding channel. The census at
depth R* (the realized-word sets of all cells r <= R*, E in the
sector window) is therefore *exact*: no truncation can create or
destroy an atom at r <= R*. Any object built from the depth-R*
census differs from its untruncated counterpart only by the
contributions of atoms with r > R* -- the truncation error is
structural, never arithmetic. QED (b)(i).

**(ii) Quantitative margin (conditional on the external input P1).**
The adelic-rigidity dichotomy P1, quoted in the claim index as a
named external input, states in its own frame (pointed words w at
(K, N), Delta = 2^N - 3^K != 0) that the residue rhat_w decides
cycle-or-void, and on the void side |rhat_w| overshoots the cycle
window (B, say) by the certified relative factor 2^K - 1: the
interval (B, (2^K - 1) B) contains no |rhat_w| for any word. The
frame dictionary (K, N) = (r, E), S_w = R(W), Delta = d(W)
transports the statement verbatim to this page's frame: misses are
never near-misses -- atom membership carries certified relative
slack 2^r - 1 against any bounded-precision re-evaluation, both
twins. Dependency honesty: this part inherits P1's standing
(author-recorded external input, not yet filed in this corpus);
part (i) and part (a) stand alone, and no sibling claim of the
theme builds on (b)(ii). QED (b) as stated.
