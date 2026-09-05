---
name: theory/models_computation/L493_m5_survival_lower_bound/_proof
desc: |
  Proof of L493 (m5 survival lower bound): the death ledger from
  the L47 sum identities, the geometric weight at c = 17/13 with
  its per-step contraction laws, the 13-per-30-window jump census
  from 2^30 < 5^13, the block bound and geometric tail, and the
  exact base point k0 = 600; with the remark that the mechanism
  provably cannot run at m = 3 for any weight.
tags: []
sources: []
created: 2026-07-23T17:00:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/models_computation/L493_m5_survival_lower_bound/_proof

[[theory/models_computation/L493_m5_survival_lower_bound/_index|..]]

***

Notation from
[[theory/models_computation/L47_survival_sturmian_cocycle/_index|L47]] at
m = 5: nu_5, driving word s (jump levels are those j+1 with
s_{j+1} = 1), excess vectors g_j, counts N(j) = sum_e g_j(e),
fraction f(j) = N(j)/2^j. Fix the weight parameter c = 17/13 > 1.

**Step 1 (death ledger).** By the L47 sum identities,
N(j+1) = 2 N(j) at non-jump levels and N(j+1) = 2 N(j) - g_j(0) at
jump levels. Dividing by 2^{j+1}: f(j+1) = f(j) at non-jumps and
f(j+1) = f(j) - g_j(0)/2^{j+1} at jumps. Hence f is non-increasing,
and for any k > k0, telescoping gives f(k) = f(k0) - sum over jump
levels j+1 in (k0, k] of g_j(0)/2^{j+1}.

**Step 2 (weight).** Define V_j = sum_e g_j(e) c^{-e} and
W_j = V_j / 2^j (exact rationals). Three facts: (a) g_j(0) <= V_j
(the e = 0 term has coefficient 1 and all terms are nonnegative);
(b) at a non-jump step (M_0: g'(e) = g(e) + g(e-1)) each unit of
g_j(e) contributes c^{-e}(1 + 1/c) to V_{j+1}, so
V_{j+1} = (1 + 1/c) V_j = (30/17) V_j exactly, i.e.
W_{j+1} = (15/17) W_j; (c) at a jump step (M_1:
g'(e) = g(e+1) + g(e)) we get
V_{j+1} = c (V_j - g_j(0)) + V_j <= (1 + c) V_j = (30/13) V_j, i.e.
W_{j+1} <= (15/13) W_j. So W contracts by 15/17 at non-jumps, grows
by at most 15/13 at jumps, and every death term of Step 1 satisfies
g_j(0)/2^{j+1} <= W_j / 2.

**Step 3 (jump census).** nu_5(k) = floor(k log_5 2) + 1: with
a = floor(k log_5 2) we have 5^a <= 2^k < 5^{a+1} and 5^a = 2^k is
impossible for k >= 1, so a + 1 is the least exponent with
5^{a+1} > 2^k -- and both inequalities are exact integer
comparisons. The integer inequality I3: 2^30 < 5^13 says exactly
log_5 2 < 13/30. For any j and L >= 0 the number of jump levels in
(j, j+L] is dnu = floor((j+L) log_5 2) - floor(j log_5 2)
< L log_5 2 + 1 < 13L/30 + 1, so as integers 30 dnu <= 13L + 29;
for L = 30 this gives dnu <= 13 -- any 30 consecutive levels contain
at most 13 jumps.

**Step 4 (block bound).** For L >= 0 let
dmax(L) = floor((13L + 29)/30) and
B(L) = (15/17)^L (17/13)^{dmax(L)} (integer exponents only). If
(k0, k0 + L] contains dnu jumps then by Step 2, W_{k0+L} <=
W_{k0} (15/17)^{L - dnu} (15/13)^{dnu} = W_{k0} (15/17)^L
(17/13)^{dnu} <= W_{k0} B(L), using 17/13 > 1 and dnu <= dmax(L)
(Step 3). Moreover dmax(L + 30) = dmax(L) + 13, so
B(L + 30) = X B(L) with X = (15/17)^30 (17/13)^13
= 15^30 / (17^17 13^13) < 1 -- one exact rational inequality,
verified by the evidence as an integer comparison.

**Step 5 (tail).** Write the potential death indices j >= k0 as
j = k0 + 30q + r with q >= 0 and r in [0, 30). For each q the jump
levels j+1 lie in the 30-window (k0 + 30q, k0 + 30q + 30], so at
most 13 values of r occur (Step 3), and each death term is at most
W_j/2 <= (W_{k0}/2) X^q B(r) (Step 4). Any 13-subset of
{B(r) : r < 30} has sum at most S13, the sum of the 13 largest.
Hence the total death mass beyond k0 satisfies D(k0) :=
sum_{j >= k0, jump} g_j(0)/2^{j+1} <= (W_{k0}/2) S13
sum_{q >= 0} X^q = (W_{k0}/2) S13 / (1 - X) =: D, an exact rational
once W_{k0} is computed.

**Step 6 (base point and conclusion).** The exact DP (the L47
recursion) at k0 = 600 gives the exact integers N(600) and g_600
and the exact rationals f(600), V_600, W_600. The evidence verifies
D < f(600) as an exact rational comparison, so
c5 = f(600) - D > 0. For k <= 600, f(k) >= f(600) >= c5 by
monotonicity (Step 1); for k > 600, Steps 1 and 5 give
f(k) >= f(600) - D = c5. QED.

**Remark (why the mechanism cannot run at m = 3, for every weight
c > 0).** g(0) <= V holds for every c > 0, so both weight regimes
need excluding. (1) c > 1: contraction at jump density theta
requires ((1 + 1/c)/2)^{1 - theta} ((1 + c)/2)^theta < 1. For
theta >= 1/2 write p = (1 + 1/c)/2 < 1 < q = (1 + c)/2; then
p^{1-theta} q^theta = (pq)^theta p^{1 - 2theta} >= (pq)^theta, and
pq = (2 + c + 1/c)/4 >= 1 by AM-GM -- so the product is >= 1 for
every c > 1, and theta_3 = log_3 2 > 41/65 > 1/2 (the integer
inequality 3^41 < 2^65). (2) 0 < c <= 1 (where per-window
contraction CAN occur at m = 3): for any c > 0, D is by
construction an upper bound on the total death mass
f(k0) - lim_k f(k); at m = 3 that limit is 0 -- the m = 3 all-k
upper bound (L498, m3_survival_upper_bound, held in a sibling
cluster) gives N_3(k)/2^k -> 0 -- so D >= f(k0) and the certifying
gate D < f(k0) can never pass. Hence no weight c > 0 lets this
mechanism certify positive survival at m = 3, while
theta_5 < 13/30 < 1/2 lets it run at m = 5. The dichotomy is the
mechanism behind the gap claim
[[theory/models_computation/L492_survival_spectral_gap/_index|L492]], not
an accident of constants. Scope note: the c > 1 exclusion is
self-contained; the 0 < c <= 1 closure consumes the sibling upper
bound and fails with it if that claim ever falls.

**Remark (no banned move).** The all-k claim rests on the per-k
ledger (Step 1), the per-step weight inequalities (Step 2), and the
all-k census (Step 3, from I3); the k <= 600 table enters only as
the exact base point f(600), W_600 -- finite data feeding an all-k
induction, not evidence for one.
