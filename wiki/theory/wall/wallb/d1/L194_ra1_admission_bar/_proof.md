---
name: theory/wall/wallb/d1/L194_ra1_admission_bar/_proof
desc: |
  Proof of L194: totality of D3 from the rate certificate; Lemma W0
  by the even-point vanishing of the germ term; Lemma W1 by the
  exact in-climb depth sequence and tropical re-indexing; the
  recession theorem from the (x+1)-clock growth identity; the jump
  responses by W0 plus prepayment; the class exit by the witness
  pair against the fixed-template response shape; the bar clauses
  assembled.
tags: []
sources: []
created: 2026-07-24T01:20:00Z
updated: 2026-10-07T20:38:16Z
---

# theory/wall/wallb/d1/L194_ra1_admission_bar/_proof

[[theory/wall/wallb/d1/L194_ra1_admission_bar/_index|..]]

***

Throughout, T(x) = (3x+1)/2 for odd x, x/2 for even x; L3 = log2 3;
x_k = T^k(x_0); every sign decision reduces to an integer power
comparison.

## 1. D3 is total, with a certified stopping rule

For every x and k, x_k + 1 <= (3/2)^k (x + 1): an even step maps
x + 1 to (x + 1)/2 + 1/2 <= (3/2)(x + 1), an odd step maps x + 1 to
(3/2)(x + 1). Hence the k-th ledger term satisfies
3 v_2(x_k + 1) - 2k <= 3 log2(x_k + 1) - 2k
<= 3 log2(x + 1) - k(5 - 3 L3). The certificate 3^3 < 2^5 gives
5 - 3 L3 > 0, so the majorant decreases strictly and linearly in k;
the term at k = 0 is >= 0 whenever x is odd (and the k-th term is >= -2k
always via v_2 >= 0), so the sup is attained at some
k <= 3 log2(x + 1)/(5 - 3 L3) and D3 is a well-defined integer. The
sharper slope certificate 3^19 < 2^31 gives 5 - 3 L3 > 2/19, which the
evaluator uses: once the running best dominates the majorant — decided
exactly by 2^(best + 2k) >= (x_k + 1)^3 — no later term can win. An
evaluator that exhausts its cap raises; no computed value is ever a cap
artifact. By W0 below, D3 >= 0 at every positive integer (D3(x) =
max(0, D3(x_K) - 2K) with the k = 0 term equal to 0 at even x).

## 2. Lemma W0 (all-even windows)

Let the window [x_0, x_K] consist of K even steps. At an even point
x_j + 1 is odd, so v_2(x_j + 1) = 0 and the j-th term of D3(x_0) is
-2j, maximized at j = 0 with value 0. The terms at k >= K are the terms
of D3(x_K) shifted by -2K. Hence D3(x_0) = max(0, D3(x_K) - 2K), and
Delta D3 = D3(x_K) - D3(x_0) = min(D3(x_K), 2K), which lies in [0, 2K].

## 3. Lemma W1 (in-climb anchor windows)

Let x_0 = 2^t(2w+1) - 1 with t >= K + 6. For i <= t one checks
inductively x_i + 1 = 3^i 2^(t-i) (2w + 1): each step is odd because
v_2(x_i + 1) = t - i >= 1 forces x_i odd for i < t. So the parity word
is 1^K on the window and the in-climb ledger terms are
3(t - i) - 2i = 3t - 5i, strictly decreasing in i. Writing
S3 = max_{k >= t} (3 v_2(x_k + 1) - 2k) for the post-climb tail sup,
D3(x_0) = max(3t, S3) (the in-climb max is the i = 0 term). In the
x_K frame the in-climb terms start at 3(t - K) and the tail terms
gain +2K from re-indexing, so D3(x_K) = max(3(t - K), S3 + 2K) and the
displayed tropical formula follows. Two half-planes:

- **Tail-quiet (S3 <= 3t - 5K).** Then S3 + 2K <= 3t - 5K + 2K
  <= 3(t - K) and S3 <= 3t, so Delta D3 = 3(t - K) - 3t = -3K exactly.
  The response is 24(log2 x_K - log2 x_0) + 5(-3K); on the climb
  log2 x_K - log2 x_0 = K(L3 - 1) + eta with eta > 0 vanishing as the
  member grows, so the response is 24K(L3 - 13/8) + 24 eta, negative
  for members above an explicit size by 3^8 < 2^13 (L3 < 13/8). The
  climb's +K(L3 - 1) gain is absorbed.
- **Tail-loud (S3 >= 3t).** Then S3 dominates both maxima and
  Delta D3 = +2K; the response 24K(L3 - 1) + 10K + 24 eta is positive.
  This is the open validity face.

**Recession theorem.** By the growth identity above applied from x_t,
S3 <= 3 log2(x_t + 1) - 2t = t(3 L3 - 2) + 3 log2(2w + 1) (using
x_t + 1 = 3^t(2w + 1)). Tail-quiet needs S3 <= 3t - 5K, which holds
whenever t(5 - 3 L3) >= 3 log2(2w + 1) + 5K; since 5 - 3 L3 > 2/19
(certificate 3^19 < 2^31), the integer threshold
2t >= 19(3 bitlen(2w + 1) + 5K) suffices. So for every fixed w, all
large t are tail-quiet: the recession direction of the all-ones anchor
family — the binding face of the door's kill theorems — dies against
this candidate with Delta D3 = -3K exactly.

## 4. Jump responses (prepayment)

**JUMP_X1.** x_0 = 2^K x_K with x_K = 2^t(2w+1) - 1, t >= 2K/3. The
window is K even steps, and D3(x_K) >= 3t >= 2K (the k = 0 term at
x_K), so W0 gives Delta D3 = +2K exactly. The log-part is exactly -K
(pure halving), so the response is 24(-K) + 5(2K) = -14K, i.e.
-(7/12)K < 0 in 24ths — constant in (t, w). Meanwhile the coordinate
v_2(x + 1) jumps by +t across the same window, unbounded over the
family: the deep entry is prepaid at the predecessor, and no fixed
finite family of coordinate increments carries the response.

**F5 = JUMP_2K.** x_0 = 2^K x_K with x_K = 2^K(2^s v - 1): x_K is even
with x_K == -2^K mod 2^(K+s), the scale-tuned deep-entry form. Again K
even steps; the orbit of x_K reaches the odd point 2^s v - 1 after K
halvings, whose germ term contributes 3s - 2K to D3(x_K), so
D3(x_K) >= 3s - 2K >= 2K on the committed tuples (3s >= 4K at every
one; checked exactly member by member); W0 then gives Delta D3 = +2K
and the response is -(7/12)K < 0. The very coordinate that defeats
window-length-tuned linear forms is prepaid.

**JUMP_X, DESC.** JUMP_X (K - 1 even steps then one odd step into deep
v_2(x)): Delta D3 <= 2K by W0 applied to the even prefix plus a single
odd step's shift; responses are negative at every grid member, with one
engineered deep-tail K = 2 member (w~ == -1 mod 2^40) positive — the
short-window approach face, same face as tail-loud. DESC (all-even,
x_0 = 2^t(2w+1)): W0 applies verbatim and the response
24(-K) + 5 Delta D3 <= -24K + 10K < 0 always.

## 5. Class exit

The kill program's window certificates price functionals whose window
response has the fixed-template shape alpha Delta log2 x +
<beta, (Delta_u)_{u in U}> + Delta gamma for a fixed finite family U of
coordinates and fixed (alpha, beta, gamma) at fixed window data
(K, m): equal template inputs force equal outputs up to the vanishing
alpha eta gap. The witness pair at (K, t) = (4, 60) — one certified
tail-quiet anchor, one engineered tail-loud anchor (3^t u == -1 mod
2^(2t+1) forces a depth >= 2t arrival at k = t + 1, so S3 >= 6t -
2(t+1) > 3t), both == -1 mod 2^t — has every probed nu2-coordinate
increment identical across the two windows (including the scale-tuned
x +- 2^K reads) and the same parity class, yet Delta D3 = -12 on one
and +8 on the other. Any fixed template mapping these inputs would
return one value; R_A1 returns two. Hence R_A1 lies outside every
fixed-(K, m, U) template class, exiting exactly through the
increment-vector-constancy hypothesis: D3 reads the climb depth at
unboundedly many 2-adic scales through the discounted forward orbit.

The exit is witnessed against the probed coordinate family — the
exhibit grade of the claim. The general reading (no finite U at all
carries the response) is the recession theorem plus JUMP_X1: any
finite U misses all but finitely many of the scales that the family
{v_2(x + 1) jump = +t, response constant} exercises unboundedly.

## 6. Bar clauses

(i) is Sections 3-4 (symbolic laws) plus the committed grids (members
to ~2^608, past the ~2^180 convention). (ii) is the W1 formula's shape:
max-affine in (t, S3) with negative recession branch — an affine
response with kill-cone coefficients would have to agree with both
branches, impossible. (iii): R_A1 emits no fixed-template certificates
(Section 5); the mechanical duty on the shared sub-functional
R_M = log2 x + (5/8) v_2(x + 1) at delta = 1/8 is the exact window
trichotomy — Delta R_M > -delta iff x_K^8 2^(1 + 5 Delta v) > x_0^8 —
verified verdict-for-verdict on the 420-window battery by two
independently derived exact routes in the evidence. This restates the
original gate by content; the canonical checker it was cut against is
the certificate calculus's own row (L167), consumed black-box there
and not re-proved here.
