---
name: theory/wall/wallb/connector/L332_theorem_aw_anchored_depth_law/_proof
desc: |
  Proof of L332 (THEOREM AW): AW-1 by two lines of 2-adic
  arithmetic on x + c, AW-2 by one per-step ratio bound plus a
  strict integer certificate per sign, AW-3 by splitting the
  defining max of D3 at a mid-climb point into present, within-climb,
  and beyond-climb terms; the theorem's four clauses fall out of
  AW-1/AW-2/AW-3 plus anchor-minimality alone. Twin transport,
  pole sharpening, and the dichotomy close the page.
tags: []
sources: []
created: 2026-07-23T22:40:00Z
updated: 2026-10-07T20:35:28Z
---

# theory/wall/wallb/connector/L332_theorem_aw_anchored_depth_law/_proof

[[theory/wall/wallb/connector/L332_theorem_aw_anchored_depth_law/_index|..]]

***

Notation as on the claim page: T_c(x) = (3x + c)/2 at odd x, x/2 at
even x; v(x) = v_2(x + c) at odd x; D3(x) = max_{k>=0}(3 v(T_c^k x) - 2k);
x is pd iff D3(x) = 3 v(x); Phi(x) = x^24 2^{5 D3(x)},
Phi_v(x) = x^24 2^{15 v(x)}, equal exactly at pd points; a K-local
anchor is a pd time p with Phi(x_p) <= Phi(x_k) for every pd
k in [p, K]. Everything below is stated for c = +1 and transported to
c = -1 at the end; "odd step" means a step from an odd point.

**Attainment of the defining sups.** Along any T-orbit,
v(x_k) <= log2(x_k + 1) and one T-step at most multiplies x + 1 by
3/2 (odd case exactly, even case smaller), so
3 v(T^k x) - 2k <= 3 (log2(x+1) + k log2(3/2)) - 2k, and the
coefficient 3 log2(3/2) - 2 = 3 L3 - 5 is negative by the certificate
3^3 < 2^5. The terms of D3 (and of any C_p below, the same terms
restricted to k >= p + d) are eventually dominated by a strictly
decreasing affine majorant, so both sups are attained at finite
indices. Even points contribute 0 - 2k < 0 and never bind.

**Lemma AW-1 (climb mechanics, both signs).** Let x be odd with
v_c(x) = d, so x + c = 2^d m with m odd. Then
3x + c = 3(x + c) - 2c = 2(3 * 2^{d-1} m - c), so
T_c(x) = 3 * 2^{d-1} m - c. For d >= 2 this is odd, and
T_c(x) + c = 3 * 2^{d-1} m gives v_c(T_c x) = d - 1 exactly. For
d = 1 it is 3m - c with m odd: even. QED.

Consequence (the climb block): a depth-d entry at time p funds
exactly d - 1 forced odd steps of depths d - 1, ..., 1 at times
p + 1, ..., p + d - 1, followed by the cash step from x_{p+d-1}
(depth 1) landing even at p + d. The climb's odd points are exactly
x_p, ..., x_{p+d-1} — d odd steps in total. Since a climb step is
x -> (3x + c)/2 > x for x >= 1, the values increase along the climb.

**Lemma AW-2 (strict Phi_v-descent along the climb).** At a climb
step (odd x, v_c(x) >= 2, so the value moves by (3x + c)/(2x) and the
depth decrements by AW-1):

    Phi_v(T_c x) / Phi_v(x) = ((3x + c)/(2x))^24 / 2^{15}

as exact rationals. On c = +1 this is < 1 iff (3x + 1)^24 < 2^39 x^24.
For x >= 13, (3x + 1)/x <= 40/13, and the certificate
40^8 < 13^8 * 2^13 cubes to 40^24 < 13^24 * 2^39, so
(3x + 1)^24 <= (40/13)^24 x^24 < 2^39 x^24. At x in {3, 7, 11} the
inequality fails ((3x+1)/x is 10/3, 22/7, 34/11, all > 2^{39/24}),
and the machine leg confirms the exception list is exactly {3, 7, 11}
over all climb points (odd, depth >= 2) below 10^5. The raw
inequality also fails at 1, 5 and 9, but those have depth 1 and take no
climb step — the lemma is a statement about climb steps, and its
exception census is scoped to them. On c = -1:
(3x - 1)^24 < 3^24 x^24 < 2^39 x^24
for every odd x >= 1 off-pole, by the certificate 3^8 < 2^13 cubed —
no threshold on the twin side. QED.

**Lemma AW-3 (mid-climb pd criterion).** Let p be a pd point of
depth d >= 2 and

    C_p := sup { 3 v(x_k) - 2(k - p) : k >= p + d, x_k odd }

(attained, by the majorant above; even points never bind). Then for
j = 1, ..., d - 1:

    D3(x_{p+j}) = max( 3(d - j), C_p + 2j ),

so x_{p+j} is pd iff C_p <= 3d - 5j.

*Proof.* The defining max of D3(x_{p+j}) ranges over k >= p + j and
splits into three kinds of term. (a) The present term (k = p + j):
3 v(x_{p+j}) = 3(d - j) by AW-1. (b) Within-climb terms
(k = p + j + i, 1 <= i <= d - 1 - j): 3(d - j - i) - 2i =
3(d - j) - 5i, strictly below the present term. (c) Beyond-climb
terms (k >= p + d): each term 3 v(x_k) - 2(k - (p + j)) exceeds its
basepoint-p reading 3 v(x_k) - 2(k - p) by exactly 2j, so their sup
is C_p + 2j. The max is therefore max(3(d - j), C_p + 2j), and
pd-ness of x_{p+j} reads 3(d - j) >= C_p + 2j, i.e. C_p <= 3d - 5j.
QED.

Two remarks the theorem uses. First, the per-step erosion rate is 5:
3 from the depth decrement plus 2 from the discount — this "5" is the
width of the theorem's window. Second, the display never uses
pd-ness of p: the split (a)/(b)/(c) is pure orbit arithmetic. The pd
hypothesis only selects which p the theorem speaks about (the j = 0
instance of the same split reads D3(x_p) = max(3d, C_p), so p pd is
exactly C_p <= 3d).

**THEOREM AW.** Let p be a K-local anchor of a plus orbit with depth
d = v(x_p) >= 2, x_p >= 13, and K >= p + d - 1.

Every pd point the argument compares against p is one of the climb
points x_{p+1}, ..., x_{p+d-1}, odd by AW-1; so the weaker hypothesis
quantifying over odd pd k in [p, K] only suffices verbatim, and the
full-pd K-local and free-anchor (K = infinity) forms follow a
fortiori.

*(i) The climb is pd-free.* Suppose p + j is pd for some
1 <= j <= d - 1. Values increase along the climb, so
x_p, ..., x_{p+j} are all >= 13, and AW-2 applies at each of the j
climb steps: Phi_v(x_{p+j}) < Phi_v(x_p), strictly. Transport both
ends through the two-form equality at pd points:
Phi(x_{p+j}) = Phi_v(x_{p+j}) < Phi_v(x_p) = Phi(x_p). Since
p + j <= p + d - 1 <= K, this contradicts the K-local anchor
property at p. QED.

*(ii) The tight-future window 3d - 5 < C_p <= 3d.* The upper bound
is pd-ness of p (the j = 0 remark under AW-3). For the lower bound:
by (i) the point p + 1 is not pd, so by AW-3 at j = 1,
C_p > 3d - 5. QED.

*(iii) The forced repay.* Let k* be an attainment index of C_p, so
k* >= p + d and x_{k*} is odd. First, x_{k*} is pd: the defining max
of D3(x_{k*}) ranges over k >= k* >= p + d, all beyond-climb indices,
and for each such k, 3 v(x_k) - 2(k - k*) =
(3 v(x_k) - 2(k - p)) + 2(k* - p) <= C_p + 2(k* - p) =
3 v(x_{k*}) — the sup is attained at its own present term. Next,
the integer form of (ii): C_p > 3d - 5 with all quantities integers
gives 3 v(x_{k*}) - 2(k* - p) >= 3d - 4, i.e.

    3 v(x_{k*}) >= 3d - 4 + 2(k* - p).

Pairing with the upper leg C_p <= 3d (pd-ness of p) gives the
two-sided sandwich

    2(k* - p) - 4 <= 3(v(x_{k*}) - d) <= 2(k* - p):

a deep anchor pins its future to within slack 4 (in 3v-units) of the
saturated line 3(v(x_{k*}) - d) = 2(k* - p), i.e. depth escalation
at rate 2/3 per T-step, forced by anchor-minimality alone. QED.

*(iv) The window collapse.* Anchors are pd times, and by (i) no pd
time lies in (p, p + d - 1]; the point p + d is even, hence not pd.
So the next K-local anchor p' satisfies p' >= p + d + 1, and the
inter-anchor window starting at p carries at least the climb's d odd
steps: r >= d. The face d > r of the anchored window calculus is
therefore EMPTY at real anchors, and d = r occurs exactly when the
window is the climb plus its cash step and nothing else — the single
boundary word. QED.

**Twin transport (c = -1).** AW-1 was proved for both signs at once.
AW-2's twin leg has no threshold, so the twin theorem holds with
x_p >= 3 (the only use of x_p >= 13 was AW-2's plus-side threshold;
values increase along twin climbs too, and the twin exception set is
empty off-pole). The attainment argument, AW-3, and all four clauses
never use the sign of c beyond AW-1's arithmetic, so they transport
verbatim. On pole orbits the twin hypothesis set is empty by the
sharpening below.

**Pole sharpening.** On any twin orbit reaching x = 1 (absorbing:
T_{-1}(1) = 1), let x_j be any pre-pole point and let the orbit meet
1 at time j + k. The defining max of D3_{-1}(x_j) contains the pole
term 3 v_2(1 - 1) - 2k = 3 v_2(0) - 2k = +infinity. So
D3_{-1} = +infinity at every pre-pole point, no pre-pole point is pd,
and the twin pd/anchor instrument has no finite pd time at all on the
orbits that realize its root. Twin cycles avoiding 1 — the 5-cycle
(5, 7) and the 17-cycle (17, 25, 37, 55, 41, 61, 91) in odd values —
have every v_2(x - 1) finite along a periodic orbit, hence finite D3
and realized pd times (machine leg). QED.

For sound machine evaluation on pole-bound orbits, note the
recurrence D3(x) = max(3 v(x), D3(T x) - 2): scan forward to the
absorbing value, seed the recurrence there, and evaluate backward,
letting +infinity propagate. A forward stopping rule certified by the
decreasing majorant is unsound on these orbits — the majorant
argument dies at v_2(0) — which is why the evidence leg evaluates the
twin side backward from the absorber.

**The anchored dichotomy.** Along a divergent plus orbit, free
anchors are cofinal. The premise chain, sourced: (a) pd times are
cofinal on any orbit —
[[theory/wall/wallb/d1/L265_run_ledger/_index|L265]]'s RL-defer clause
(unconditional, any orbit: D3-attainment times are pd) with RL3a's
unconditional s* existence; (b) Phi -> infinity along pd times on a
divergent orbit — bounded pd values would recur, forcing eventual
periodicity, contradicting divergence, and Phi >= x^24 at pd points;
(c) the running Phi-minimum over pd times is then attained
infinitely often (cofinal suffix-minima of a sequence tending to
infinity), and these attainment times are the free anchors. All
anchors eventually have x_p >= 13: Phi is non-decreasing
along successive anchors and unbounded, while at bounded x the bound
v <= log2(x + 1) caps Phi. So the theorem's hypotheses are live at
every deep free anchor from some point on, and every anchor window is
exactly one of the two horns: d <= 1 (shallow — no germ discount on
the window's entry read; no positive premium rate is claimed, that
quantification being the named open gap of the
v2_gap_shallow_premium door) or d >= 2 (deep — the theorem forces
the tight-future window (ii) and the slack-4 repay (iii), so the
zero-premium face is not a free escape but a forced 2/3-rate depth
escalation, with the boundary word d = r the only zero-premium
survivor and it carrying the repay obligation). The horns are
exhaustive and exclusive at every anchor by the dichotomy d <= 1 vs
d >= 2. No kill on divergence is claimed: the deep horn's escalation
is a structure statement on integral orbits, mined further by the
deep-horn ladder law
[[theory/wall/wallb/connector/L334_theorem_dl_deep_horn_ladder/_index|L334]]
and priced by the undercut ledger
[[theory/wall/wallb/connector/L336_theorem_uc_undercut_ledger/_index|L336]].

**Why no deep true anchor exists on a convergent plus orbit.** A
convergent orbit meets 1, which is pd with Phi(1) = 2^15; any pd
point x >= 3 has Phi(x) >= 3^24 > 2^15. So a pd time before the
orbit's arrival at 1 is undercut within any window reaching that
arrival: deep K = infinity anchors do not exist there, and realized
in-vivo anchor terrain is K-local — exactly the form the theorem
quantifies over.
