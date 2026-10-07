---
name: theory/wall/wallb/d1/L265_run_ledger/_proof
desc: |
  Proof of L265 (the run ledger): RL1 by the odd-step value form
  T(x) + 1 = 3(x+1)/2; RL2 by pricing the factor 1^r against the
  cap; RL-defer by attainment algebra on the D3 recursion; RL3a by
  running the anchored depth demand against the run cap below the
  certified wall; the localized form, the 0^100 uniform-window
  witness, and the vanishing-collar refinement.
tags: []
sources: []
created: 2026-07-24T01:10:00Z
updated: 2026-10-07T20:26:12Z
---

# theory/wall/wallb/d1/L265_run_ledger/_proof

[[theory/wall/wallb/d1/L265_run_ledger/_index|..]]

***

Throughout: T(x) = (3x+1)/2 for odd x, x/2 for even x; v(x) = v_2(x+1);
L3 = log2 3; D3, pd, Phi and the anchor machinery as fixed on the claim
index (D3's max is attained under the certified stopping rule; M1/M3/
AF(i) are L304's terrain, consumed as stated;
OL0/W2 and the product identity OL2 are
[[theory/wall/wallb/d1/L241_prepayment_ledger/_index|L241]]'s).

## Lemma RL1 (depth <-> run identity)

For odd x, T(x) + 1 = (3x+1)/2 + 1 = 3(x+1)/2, and since 3 is odd,
v(T(x)) = v_2(3(x+1)/2) = v(x) - 1: the germ(-1) depth decrements by
exactly one along every odd step. In particular v(x) = 1 forces
v(T(x)) = 0, i.e. T(x) + 1 odd, i.e. T(x) even. Iterating from an odd
x_s with v(x_s) = d >= 1: for 0 <= j <= d,
x_{s+j} + 1 = 3^j (x_s + 1) / 2^j (induction on j, each step applying
the odd-branch identity, legitimate because v(x_{s+j}) = d - j >= 1
keeps x_{s+j} odd for j < d), and at j = d the depth is 0, so x_{s+d}
is even. Conversely a maximal 1-run entered at step s starts at an odd
x_s whose depth d equals the run length: the run cannot end before
step s + d (each of x_s, ..., x_{s+d-1} is odd) and cannot continue
past it (x_{s+d} is even). So maximal 1-runs of the parity word are
exactly the germ(-1) climbs, a run of length r is entered at depth
exactly r, and the 1-run profile is the arrival-depth profile. QED.

## Lemma RL2 (run cap)

Let the word be (alpha, D)-upper-capped and let 1^r be a factor (a
1-run of length r). The cap at that factor reads r <= alpha r + D,
i.e. r (1 - alpha) <= D, i.e. r <= D / (1 - alpha). QED.

The calibration is data, not proof: the mechanical (lower Sturmian)
words at slopes 5/8, 41/65, 306/485, 665/1054 are each
(alpha, 1)-upper-capped with max run exactly 2 (checked exhaustively
in evidence, with the side certificates 3^p < 2^q resp.
3^665 > 2^1054 pinning which slopes are subcritical). The point of
carrying a supercritical slope in the battery: near the wall
1/(1 - alpha) < 3 on both sides, so the run cap does not distinguish
the sides — the kill below comes from the demand chain, not from run
combinatorics alone.

## Lemma RL-defer (deferral payment)

(a) Fix x_s and let a >= s be the first attainment index of D3(x_s)
(exists: the max is attained). By L241's OL0(a) the attainment point
x_a is pd, and by definition of attainment
D3(x_s) = 3 v(x_a) - 2 (a - s), i.e.
3 v(x_a) = D3(x_s) + 2 (a - s) >= 2 (a - s) since D3 >= 0 everywhere.

(b) Let [s, s+g) be a pd-free stretch and k = s + g the first pd time
after it. On fd points D3 rises exactly +2 per step (W2 recursion:
D3(x) = max(3 v(x), D3(Tx) - 2), and x fd means the max is the second
argument), so D3(x_s) = D3(x_k) - 2g. At the pd point x_k,
D3(x_k) = 3 v(x_k). D3(x_s) >= 0 gives 3 v(x_k) >= 2g, i.e.
v(x_k) >= (2/3) g. By RL1 a maximal 1-run of length v(x_k) >= (2/3) g
is entered at k. Deferral of the pd reckoning by g steps manufactures
a germ(-1) arrival of depth at least (2/3) g at the deferral's end.
QED.

## Certified constants

The three certificates are integer inequalities, checked in evidence:
N1: 2^84 < 3^53, so L3 > 84/53. N2: 3^306 < 2^485, so L3 < 485/306.
N3: 124^256 < 2^3 123^256, so 256 log2(124/123) < 3, i.e.
c41 := log2(124/123) < 3/256; and 124/123 = 1 + 1/(3*41) is exactly
the per-odd-step eta price at the value floor 41. Then
K_up := 485/306 + 3/256 = 62539/39168 > L3 + c41, the wall is
1/K_up = 39168/62539, and the collar to the certified subcritical
slope is 306/485 - 39168/62539 = 140454/30331415 > 0. The floor 41 is
load-bearing for this pricing: the analogous certificate at the next
odd value below fails (118^256 > 2^3 117^256, i.e.
log2(1 + 1/(3*39)) > 3/256), and with it the assembled chain constant
— this chain does not deliver RL3a at the wall 39168/62539 without the
floor.

## Theorem RL3a (anchored discrepancy kill, tail form)

Setting: (x_k) a divergent T-orbit (unbounded = divergent, L29(i)
consumed in T-orbit form), s0 past its last point < 41, s* the
min-Phi pd time >= s0 (exists unconditionally, M3). Fix rational
alpha < 39168/62539 and D >= 1; suppose toward a contradiction that
the parity word on [s*, infinity) is (alpha, D)-upper-capped.

1. Every tail 1-run has length <= CAP := D/(1 - alpha) (RL2), so by
   RL1 every pd-time depth on the tail is <= CAP (a pd time inside a
   climb sits at depth at most the run length; pd times at even
   points have depth 0).
2. pd times recur on the tail (OL0(b)); odd points stay >= 41 past
   s0 by choice of s0.
3. At any pd time k = s* + n, the anchored inequality AF(i) gives
   15 (v(x_k) - v(x_{s*})) >= 24 n - 24 O L3 - 24 eta~, where O is
   the ones-count of the word on [s*, k) and
   eta~ = sum over odd steps of log2(1 + 1/(3 x_j)) <= O c41 (every
   odd point on the tail is >= 41, and the per-step price is
   monotone decreasing in the point). AF(i) itself is two lines from
   the machinery: Phi-minimality of the anchor gives
   24 log2 x_k + 15 v(x_k) >= 24 log2 x_{s*} + 15 v(x_{s*}) (at pd
   times D3 = 3v, so log2 Phi = 24 log2 x + 15 v), and the product
   identity OL2 evaluates 24 (log2 x_k - log2 x_{s*}) =
   24 (O L3 - n + eta~).
4. The cap bounds O <= alpha n + D on the factor [s*, k). Substituting
   the certified upper bounds in their sound directions (L3 and c41
   appear only in subtracted terms; O only with negative
   coefficient): 24 n - 24 O L3 - 24 eta~ >= 24 n - 24 O (L3 + c41)
   >= 24 n - 24 (alpha n + D) K_up = 24 n (1 - alpha K_up)
   - 24 D K_up. The coefficient 24 (1 - alpha K_up) is positive
   exactly when alpha < 1/K_up = 39168/62539.
5. The left side of AF(i) is at most 15 CAP (v(x_k) <= CAP by step 1,
   v(x_{s*}) >= 0). Taking a pd time with n > N*(alpha, D) :=
   (15 CAP + 24 D K_up) / (24 (1 - alpha K_up)) — one exists by
   step 2 — makes the right side exceed 15 CAP, so 15 CAP >= left
   side >= right side > 15 CAP, a contradiction. QED.

The headline crossings evaluate exactly:
N*(62/100, 1) = 120612050/374129 (~322) and
N*(53/100, 1) = 538733300/28304951 (~19).

## Localized form

Let k* be the first pd time past s* + N*(alpha, D) (exists by OL0).
If the factor [s*, k*) already violates the cap, the violation is an
over-dense factor inside [s*, k*). Otherwise the chain of RL3a runs
up to k* with O <= alpha (k* - s*) + D, and step 5's arithmetic forces
v(x_{k*}) > CAP: by RL1 the maximal 1-run entered at k* has length
> CAP, and it completes within CAP + 1 further letters — the
violating structure (over-dense factor or over-long run) lands by
k* + CAP + 1. If k* is reached through a pd-free stretch of length g,
RL-defer gives that run length >= (2/3) g independently of the chain:
long deferral manufactures a deeper arrival — the escape route pays
more than the toll. In the no-deferral regime (payment run inside the
region), the position bound N** = N* + (5/2) CAP + 2 evaluates to
123821683/374129 (~331) at (62/100, 1) and 745901452/28304951 (~26)
at (53/100, 1).

## Uniform-window impossibility (the 0^100 witness)

Take y = 3 * 2^300 - 1 (so v(y) = 300) and x_0 = 2^100 y. The window
[0, 100) is all zeros (100 halving steps), hence (alpha, D)-capped
for every (alpha, D) and pd-free throughout (each point is even with
deep future: D3 exceeds 3v there), and the payment — the depth-300
arrival at k* = 100, satisfying 3 * 300 >= 2 * 100 — lies strictly
beyond the window horizon. So no bound computed from (alpha, D) alone
can confine the violation to a fixed window: fd-deferral escapes any
fixed horizon, and RL-defer is exactly the price of that escape. The
witness and the pricing are one finding, not a gap plus a patch.

## Vanishing-collar refinement

The only 41-dependent constant in the chain is c41. On a tail whose
points all exceed X0, the same one-line pricing gives
eta~ <= O c(X0) with c(X0) = log2(1 + 1/(3 X0)), and the chain runs
with wall 1/(L3 + c(X0)) -> 1/L3 as X0 -> infinity. Certified
instance: (3 * 2^20 + 1)^8192 < 2 (3 * 2^20)^8192 gives
c(2^20) < 1/8192 and collar(2^20) < (1/8192)(53/84)^2 < 1/12000 —
two orders below the floor-41 collar. A divergent orbit eventually
exceeds every X0 (choose s0 past its last point < X0; the anchor
construction is per-tail), so for every fixed rational
alpha < 306/485 (subcritical by N2) there is an X0(alpha) past which
the kill runs on the tail. The residual collar at any fixed floor
shrinks to nothing asymptotically; the surviving face is the critical
line itself. QED.
