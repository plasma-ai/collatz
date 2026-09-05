---
name: theory/g1_tower/L378_consecutive_germ_empty/fenced_quantum
desc: |
  The fenced quantum on the long-range germ face: the continued
  fraction fence for log2(3) (kappa = 57 through 1e100) prices every
  germ return's drift at Delta > 1/(57 o), forces window length
  s > 2^145 above the height 2^295, and yields the re-anchoring rate
  law |F| <= 18.14 E X^{-1/2} — a price, never a prohibition.
tags: []
sources: []
created: 2026-07-23T20:10:00Z
updated: 2026-07-23T20:10:00Z
---

# theory/g1_tower/L378_consecutive_germ_empty/fenced_quantum

[[theory/g1_tower/L378_consecutive_germ_empty/_index|..]]

***

L378 empties the *consecutive* germ face by theorem. This page records what
governs the face the theorem leaves alive — long-range germ returns — namely a
Diophantine **price**: each one buys drift bounded away from zero, and above
height X they occur at rate O(X^{-1/2}) with explicit constants. Everything here
is fenced (valid for word lengths o up to the computed continued fraction
horizon 10^100) and none of it is a zero law; the walled door
[[research/g1_tower/consecutive_germ_empty_l378/doors/long_range_zero_law/_index|long_range_zero_law]]
records why no zero law can come from this genre of input.

Conventions ([map: T], as on [_proof.md](_proof.md)); additionally, for
a window [n0, n1] of the orbit with endpoints odd, s steps of which o
are odd: start y = 2^d m, end y' = 2^{d'} m', L3 = log2 3, and the
**drift** Delta = (s + d' - d) - o L3.

**Pair identity.** Over any window,
2^{s+d'} m' = 3^o 2^d m + C_W, where C_W = sum over even-step offsets
i of 3^{(number of odd steps after i)} 2^i — every term of the ledger
C_W is one +1 arrival at an even step, so C_W > 0 whenever the window
contains an even step. Equivalently, in product form,
prod over even steps (1 + 1/y_i) = 2^s y'/(3^o y), which at a germ
return (m' = m) equals 2^Delta. A germ-return window with no even
step is impossible outright (it would force 2^{s+d'-d} = 3^o, with
o >= 1), so every germ return contains an even step and, in
particular, **Delta > 0 at every germ return**: the +1's signature.
(On the
3x-1 twin lane the source term is -1 and the drift inverts; the twin
17-cycle realizes Delta < 0.)

**The fence (Lemma FR).** Let a_1, a_2, ... be certified partial
quotients of L3 with convergent denominators q_k, and let
q_K <= Q < q_{K+1}. For all integers p and all 1 <= q <= Q:
|q L3 - p| > 1/(kappa_Q q) with kappa_Q = max(a_1, ..., a_{K+1}) + 2.
*Proof:* choose j <= K with q_j <= q < q_{j+1}; by best approximation
of the second kind |q L3 - p| >= |q_j L3 - p_j| =
1/(alpha_{j+1} q_j + q_{j-1}) > 1/((a_{j+1} + 2) q_j) >=
1/(kappa_Q q). QED. The certified computation (interval continued
fraction of L3 from a proved enclosure) gives **kappa_Q = 57 at every
fence Q = 10^12 through 10^100**; the binding site is the convergent
preceding the partial quotient 55. The certificate is the same
Diophantine coin as the kappa = 57 staircase on
[[theory/g1_tower/L376_no_u1_return_pw/_index|L376]] (the no-u1-return gate
leg); `evidence/main.py` here re-certifies the
fence directly for all q <= 20000 and re-derives the constants.

**Fenced germ-return quantum (GRQ-F).** For a germ return with
1 <= o <= Q = 10^100: Delta > 1/(57 o) and
C_W >= 3^o 2^d m ln2/(57 o). *Proof:* Delta > 0 already holds by the
pair identity, and Delta = |o L3 - (s + d' - d)| > 1/(57 o) by Lemma
FR; then C_W = 3^o 2^d m (2^Delta - 1) >= 3^o 2^d m Delta ln2. QED.
The quantum's new content starts at o = 6 (3^o ln2/(57 o) exceeds 1
from o = 6 on, monotonely, since 3 o/(o+1) >= 3/2); the unconditional
EIM companion (via the depth law on claim L328) starts only at
o = 54 and remains the fallback beyond the fence.

**Dip forcing (fenced GRQ-H).** A germ return with o <= Q must dip:
min over even steps y_i < 57 (s - o) o/ln2. *Proof:*
2^Delta = prod(1 + 1/y_i) <= (1 + 1/y_min)^{s-o} gives
Delta <= (s - o)/(y_min ln2); combine with Delta > 1/(57 o). QED.
Above height X a germ return with o <= Q therefore needs
(s - o) o > X ln2/57, and by AM-GM s >= 2 sqrt(o(s - o)): **at
X = 2^295 every germ return spans s > 2^145 steps** (the o > Q branch
has s > o > 10^100 outright).

**The rate law (THEOREM GRQ-R-F).** Let a stretch of E steps stay
above height X and let F be any disjoint family of germ-return
windows inside it. For every real O with 1 <= O <= Q:
|F| <= E (57 O/(X ln2) + 1/O), and with O = sqrt(X ln2/57) (in range
exactly when 83 <= X <= 2^{670.75}):
|F| <= 2 E sqrt(57/(X ln2)) = 18.137 E X^{-1/2}. *Proof:* members
with o_i > O each span more than O steps and are disjoint, so there
are fewer than E/O of them; members with o_i <= O each pay
Delta_i > 1/(57 O) while sum Delta_i <= sum (s_i - o_i)/(X ln2) <=
E/(X ln2). QED. At X = 2^295 this is one germ return per 2^{143.3}
steps; the law is non-vacuous already at X = 2^20.

**The ceiling stands.** X^{-1/2} is polynomial, not a zero law, and
it is saturated: by the three-distance structure of the multiples of
L3 mod 1, no per-o Diophantine floor can beat c/o, so no input of
this genre closes the long-range face — a chain of germ returns with
word lengths o_i growing like i^{1+eps} keeps sum 1/(57 o_i)
summable and survives every counting kill of this shape. In observed
batteries the fence binds on 65-74 percent of realized germ returns
(the EIM floor on none, once the fence is available): a bulk law, not
a tail law. Closing the face outright requires a non-Diophantine
second reading of the ledger C_W — which is exactly what the
consecutive-face theorem on this claim provides, on the one face
where it is possible.
