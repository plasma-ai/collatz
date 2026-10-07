---
name: theory/wall/foundations/L65_shadow_episode_structure/_proof
desc: |
  Proof of L65 (shadow-episode structure): (i) by a parity-tracking
  induction (matched parities preserve the difference up to the step
  multiplier, so depth >= e + 1 forces a full period and drops the
  ledger by exactly e), iterated; (ii) by summing per-episode halving
  consumption against the elementary chain 2^{e(k)} <= 4^{a(k)} n_0;
  (ii') by transporting a difference through matched parities.
tags: []
sources: []
created: 2026-07-23T20:30:00Z
updated: 2026-10-07T20:33:45Z
---

# theory/wall/foundations/L65_shadow_episode_structure/_proof

[[theory/wall/foundations/L65_shadow_episode_structure/_index|..]]

***

Notation as on the claim page: w is an expanding realizable
golden-mean word with a odd and e even symbols, p = a + e,
F_w(x) = M x + c_w its period map, M = 3^a/2^e > 1, x_w its fixed
point, and d = v_2(n - x_w).

**The fixed point.** Composing the step maps in word order gives
F_w(x) = M x + c_w with M = 3^a/2^e exactly (each odd symbol
contributes a factor 3, each even symbol a factor 1/2) and c_w a
rational with 2-power denominator. Solving F_w(x) = x gives x_w =
c_w/(1 - M); clearing the 2-power denominators writes x_w with
denominator 2^e - 3^a, which is even minus odd = odd, so x_w is a
rational with odd denominator and hence a well-defined point of Z_2
with v_2(n - x_w) finite for every integer n != x_w. It is negative
in the expanding case: c_w = F_w(0) > 0 (every step map sends
nonnegative reals to nonnegative reals and w contains an odd
symbol), while 1 - M < 0.

## (i) Episode theorem

**Following claim.** If x in Z_2 has v_2(x - x_w) >= e + 1, then the
next p parities of x spell w, and v_2(F_w(x) - x_w) =
v_2(x - x_w) - e.

*Proof of the claim.* Run the two orbits x_i (step maps applied to
x) and y_i (started at y_0 = x_w) through the p steps of w, and set
h_i = x_i - y_i, so h_0 = x - x_w. If parities have matched through
step i, the step map moves the difference by exactly its multiplier:
an odd step maps h to 3h (valuation unchanged), an even step maps h
to h/2 (valuation drops by exactly 1). By induction, as long as
parities have matched so far, v_2(h_i) = v_2(h_0) - (halvings so
far) >= v_2(h_0) - e >= 1, so x_i === y_i (mod 2): the parity of x_i
equals that of y_i, which is symbol i of w because y follows its
periodic word (realizability). The induction never breaks -- before
every step the remaining valuation is >= 1 -- so x's next p parities
spell w, and after the period the difference has been multiplied by
exactly M = 3^a/2^e: v_2(F_w(x) - x_w) = v_2(h_0) - e. QED claim.

**Iteration.** From entry depth d, after j completed periods the
depth is d - je, and the claim applies to period j + 1 whenever
d - je >= e + 1, i.e. for all j <= (d - e - 1)/e. The guaranteed
period count is therefore J >= floor((d - e - 1)/e) + 1 =
floor((d - 1)/e) >= floor((d - e)/e), the claimed form. Each period
consumes exactly e halvings by construction (the word's even
symbols). The exact value identity is the j-fold iterate of the
affine period map, F_w^j(x) = x_w + M^j (x - x_w) -- an algebraic
identity, applicable because the itinerary was just proved to follow
w^j -- and the depth ledger v_2(C^{pj}(n) - x_w) = d - je is the
claim iterated. QED (i)(following, values, ledger, halvings).

**Exit growth.** x_w < 0 gives, at any completed period J,
x_w + M^J (n - x_w) = M^J n + (M^J - 1)|x_w| > M^J n = 6^{D(w)J} n,
using M = 6^{D(w)} (the definition of D(w)) and M^J > 1. The
additive term (M^J - 1)|x_w| is positive exactly because the +1 of
the odd step pushed the fixed point negative; the 3n-1 mirror flips
it. QED (i).

## (ii) Depth budget

Each episode i follows w_i for J_i >= floor((d_i - e_i)/e_i) full
periods and consumes exactly e_i halvings per period, so its step
range contains at least J_i e_i >= d_i - 2 e_i halvings (for
integers d, e >= 1, floor((d - e)/e) e >= d - 2e: write d = qe + r
with 0 <= r < e; then floor((d-e)/e) e = (q-1)e = d - r - e >=
d - 2e). The step ranges are pairwise disjoint and contained in the
first k steps, so the counts sum into e(k): sum_i (d_i - 2 e_i) <=
e(k).

For the chain: along a positive integer orbit every value is >= 1,
an odd step maps m to 3m + 1 <= 4m, and an even step maps m to m/2
exactly. Hence n_k <= 4^{a(k)} 2^{-e(k)} n_0, and n_k >= 1 gives
2^{e(k)} <= 4^{a(k)} n_0, exact at every k. Taking log_2 and
substituting a(k) = k - e(k): e(k) <= 2(k - e(k)) + log_2 n_0, i.e.
3 e(k) <= 2k + log_2 n_0, i.e. e(k) <= (2/3)k + (log_2 n_0)/3.
(This de-logarithmed density chain is the elementary instance of
L31's prefix floor (iii)(b), liminf a(k)/k >= 1/3; it is re-proved
inline to keep the page self-contained.) Chaining the two displays
proves (ii). The raw-sum corollary adds 2 e(w_i) <= 2E per episode:
sum_i d_i <= e(k) + 2Em. QED (ii).

## (ii') Depth bridge

Both points' orbits pass through the same p step maps (their
parities match by hypothesis: each takes the branch its parity
dictates, and the parities agree). As in the following claim, an odd
step maps the difference h to 3h and an even step to h/2, so after
the p steps h_p = h_0 3^a/2^e. Both endpoints lie in Z_2, so
v_2(h_p) = v_2(h_0) - e >= 0, i.e. v_2(h_0) >= e.

The regime-I consequence chains four displayed facts. D(w) =
a(w) log_6 3 - e(w) log_6 2 <= a(w) log_6 3, so windows w_i with
D(w_i) -> infinity have a(w_i) -> infinity; the golden-mean
condition (no 11) forces e(w_i) >= a(w_i) - 1 -> infinity; D(w_i) >
0 eventually makes each w_i expanding; and germ closure (the
stratification apparatus of L44) supplies a negative rational
periodic point x_i whose word begins with w_i, of period <=
|w_i| + 5. The bridge applied to the orbit point n_{t_i} at the
window's start and to x_i -- their itineraries agree on the |w_i|
symbols of w_i -- gives v_2(n_{t_i} - x_i) >= e(w_i) -> infinity.
QED (ii').

The arrival/episode distinction is real: the closure word u_i may
extend w_i by up to 5 symbols, so the episode threshold e(u_i) + 1
of (i) can exceed the guaranteed arrival depth e(w_i) by about 6;
(iii) is therefore stated for arrivals, the weaker and hence correct
target.

[(iii) is a named open problem, not a theorem; nothing further to prove on this
page. Its constraint stack lives on the
[[research/wall/foundations/shadow_episode_structure_l65/doors/entry_tracking/_index|entry_tracking]]
door.]
