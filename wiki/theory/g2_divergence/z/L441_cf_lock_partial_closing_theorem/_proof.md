---
name: theory/g2_divergence/z/L441_cf_lock_partial_closing_theorem/_proof
desc: |
  Proof of L441: the Diophantine spine from the certified ladder's
  determinant and straddle certificates alone; Lemma S by the
  mismatch criterion at the half-integer-shifted lattice (zero
  window, then the quadratic defect count by residue families);
  Lemma D by the chord/tangent bound |2^t - 1| <= |t|; Theorem L by
  the zero window feeding the wall's chained defect floor at zero
  defects; and the exact residual (R-a)/(R-b) derivations.
tags: []
sources: []
created: 2026-07-24T01:05:00Z
updated: 2026-10-19T19:53:44Z
---

# theory/g2_divergence/z/L441_cf_lock_partial_closing_theorem/_proof

[[theory/g2_divergence/z/L441_cf_lock_partial_closing_theorem/_index|..]]

***

## 0. Conventions and the Diophantine spine

Throughout, L3 = log2 3 and beta = 1/L3 = log3 2 in (0,1). Both are
irrational: 2^a = 3^b is impossible for positive integers by parity.
Write e(n) = floor(n beta) = max{j : 3^j <= 2^n} (the two are equal
because 3^j <= 2^n iff j <= n log3 2). The canonical mechanical word
is W(n) = e(n+1) - e(n) in {0,1}, n >= 0.

**The certified ladder.** The ten continued-fraction convergents h/q
of L3 are 1/1, 2/1, 3/2, 8/5, 19/12, 65/41, 84/53, 485/306,
1054/665, 24727/15601; equivalently q/h runs over the convergents of
beta. Nothing beyond the tenth convergent is certified anywhere in
this claim: every "for all scales" clause below either stays on this
ladder or is explicitly conditional. A rung (h, q) is SUPERCRITICAL
iff 3^q > 2^h (equivalently h/q < L3, equivalently q/h > beta) and
subcritical otherwise; D = |3^q - 2^h| > 0 (irrationality). The
certified spine consists of three exact machine facts per
consecutive pair (h, q), (h', q'):

- (C1) the determinant identity |q' h - q h'| = 1;
- (C2) the straddle: the signs of 3^q - 2^h alternate along the
  ladder (supercritical exactly at the 1st, 3rd, 5th, 7th, 9th
  rungs; the tenth, (24727, 15601), is subcritical);
- (C3) the recursion h_{k+1} = a_{k+1} h_k + h_{k-1} with integer
  partial quotients a >= 1 (recovered values 1, 2, 2, 3, 1, 5, 2,
  23), hence h_{k+1} - h_k >= h_{k-1}.

From C1 + C2 alone (no continued-fraction theory imported): delta =
beta - q/h and delta' = beta - q'/h' have opposite signs (C2, since
sgn(delta) = sgn(3^q - 2^h)), so beta lies strictly between q/h and
q'/h', hence

    |beta - q/h| < |q/h - q'/h'| = |q h' - q' h|/(h h') = 1/(h h'),

and symmetrically |L3 - h/q| < 1/(q q'). These two displays are the
only Diophantine inputs used below.

## 1. Lemma S (supply at the aligned phase)

Fix a consecutive certified pair (h, q), (h', q') and let delta =
beta - q/h (so |delta| < 1/(h h'), and delta < 0 iff the rung is
supercritical). The ALIGNED MID-CELL COMPARATOR is the rational
mechanical word

    M(n) = floor((2q(n+1) + s)/(2h)) - floor((2qn + s)/(2h)),

with s = -1 at a supercritical rung and s = +1 at a subcritical one:
slope q/h, intercept c = s/(2h) chosen to OPPOSE the drift of the
true slope. M is h-periodic with exactly q ones per period (one of
the h rotations of the rung's Christoffel profile).

**Claim S1 (supercritical zero window).** At a supercritical rung,
W(n) = M(n) for all n in [1, h'-2], and the single disagreement in
[0, h'-2] is the boundary letter n = 0 (W(0) = 0, M(0) = 1).

**Claim S2 (subcritical zero window).** At a subcritical rung,
W(n) = M(n) for all n in [0, h'-2]. (Realized first defect: exactly
n = h + h' - 1 at all four certified subcritical rungs with
certified successors -- the three-distance-sharp position; the
PROVED window is [0, h'-2].)

**Claim S3 (quadratic defect count).** At a supercritical rung, for
every L >= 1 the defect count d(L) = #{n in [0, L) : W(n) != M(n)}
satisfies

    d(L) <= 2(L+1)^2/(h h') + 4(L+1)/h' + 2,

with the integer form d(L) h h' <= 2(L+1)^2 + 4(L+1) h + 2 h h'.

*Proof.* (i) THE MISMATCH CRITERION. Write x_n = {n q/h + c} and
y_n = {n beta}, so y_n = {x_n + eps_n} with eps_n = n delta - c. The
letters read off cuts: M(n) = 1 iff x_n in [1 - q/h, 1), and W(n) =
1 iff y_n in [1 - beta, 1). Both of M's cut points (0 == 1 and
1 - q/h) lie in the lattice (1/h)Z, and W's cuts (0 and 1 - beta)
sit within |delta| of them. Because {c h} = {s/2} = 1/2, the point
x_n is an odd multiple of 1/(2h) mod 1: its distance to the lattice
(1/h)Z -- in particular to both cuts -- is at least 1/(2h), and in
general equals (2i+1)/(2h) for some integer i >= 0. Now suppose x_n
is at distance > |eps_n| + |delta| from both cuts. Then the letters
agree: y_n differs from x_n by at most |eps_n| on the circle, and
each W-cut differs from the corresponding M-cut by at most |delta|,
so y_n cannot be on the opposite side of a W-cut from x_n's side of
the matching M-cut -- that would require a displacement larger than
(distance) - |delta| > |eps_n|. Hence

    W(n) != M(n)  ==>  dist(x_n, cuts) <= |eps_n| + |delta|,

and since dist(x_n, cuts) >= 1/(2h) always, a mismatch at n forces
|eps_n| + |delta| >= 1/(2h).

(ii) ZERO WINDOW. Supercritical rung: delta < 0, c = -1/(2h), so
eps_n = 1/(2h) - n|delta|. For n >= 2 with n|delta| <= 1/(2h):
|eps_n| + |delta| = 1/(2h) - (n-1)|delta| < 1/(2h). For n with
n|delta| > 1/(2h): |eps_n| + |delta| = (n+1)|delta| - 1/(2h) <
1/h - 1/(2h) = 1/(2h) provided (n+1)|delta| < 1/h, which holds for
all n + 1 <= h' by |delta| < 1/(h h'). So no mismatch is possible
for 2 <= n <= h' - 2 (the stated window keeps a one-step margin).
The two boundary letters are evaluated directly. n = 0: W(0) =
e(1) - e(0) = 0 while M(0) = floor((2q - 1)/(2h)) -
floor(-1/(2h)) = 0 - (-1) = 1 -- the single defect. n = 1: W(1) =
e(2) - e(1) = 1 - 0 = 1, and M(1) = floor((4q - 1)/(2h)) -
floor((2q - 1)/(2h)) = 1 - 0 = 1, because q <= h gives 4q - 1 < 4h
and 2q - 1 < 2h, while beta > 1/2 (i.e. 2^2 > 3) gives q/h > 1/2,
so 4q - 1 >= 2h + 1 whenever h >= 2 (at h = 2 there is no
supercritical rung; the rung (1,1) has empty window [1, h'-2] and
is excluded as degenerate throughout). This proves S1.

Subcritical rung: delta > 0, c = +1/(2h), eps_n = n delta - 1/(2h);
the same two-case computation gives |eps_n| + |delta| < 1/(2h) for
2 <= n <= h' - 2, and the boundary letters agree directly: W(0) =
0 = floor((2q + 1)/(2h)) - floor(1/(2h)) = M(0) (using q < h, true
at every subcritical rung), and W(1) = 1 = M(1) (using q/h > 1/2 as
above, valid at every certified subcritical rung except (2,1), which
has q/h = 1/2 -- there M(1) = floor(5/4) - floor(3/4) = 1 directly).
This proves S2.

(iii) QUADRATIC BOUND. Supercritical rung. The orbit {x_n} visits
each of the h odd multiples of 1/(2h) once per h consecutive n; the
residue at distance (2i+1)/(2h) from a given cut on a given side is
visited once per period, and there are at most 4 (cut, side)
families per distance index i. By (i), a mismatch at a visit of a
distance-(2i+1)/(2h) residue forces |eps_n| + |delta| >=
(2i+1)/(2h). For i >= 1 this is impossible while n|delta| <= 1/(2h)
(then |eps_n| + |delta| <= 1/(2h) + |delta| < 3/(2h)), so it forces
(n+1)|delta| - 1/(2h) >= (2i+1)/(2h), i.e. (n+1)|delta| >=
(i+1)/h, hence n + 1 > (i+1) h' by |delta| < 1/(h h'). For i = 0
the same conclusion holds for n >= 2 (the case n|delta| <= 1/(2h)
gives |eps_n| + |delta| = 1/(2h) - (n-1)|delta| < 1/(2h) for
n >= 2); the letters n in {0, 1} contribute the trailing +2. So for
each i, each of the at-most-4 families admits mismatching visits
only at n >= (i+1) h', at most (L + 1 - (i+1) h')/h + 1 of them in
[0, L). Summing over the I + 1 values of i with (i+1) h' <= L + 1
(so I + 1 <= (L+1)/h'):

    d(L) - 2 <= 4 [ sum_{i=0}^{I} (L + 1 - (i+1) h')/h  +  (I+1) ]
             <= 4 [ (L+1)^2/(2 h h') + (L+1)/h' ],

where the arithmetic sum is maximized by its real-variable bound
m(L+1) - h' m^2/2 <= (L+1)^2/(2 h') at m = I + 1. This is the
displayed bound. QED.

**Two-sided controls (alignment and constants are load-bearing;
machine).** The ANTI-aligned phase (wrong intercept sign) realizes
defects at linear rate: at (84, 53) it produces at least
(h' - 2)/h defects on [0, h'-2). And the constant-(1/4) variant of
S3 (d <= (L+1)^2/(4 h h'), no linear or constant term) FAILS at
(84, 53), L = 26000, where d(26000) = 12983 sits within a factor 4
of the proved bound (realized tightness). Both are pinned in
`evidence/main.py`; the proved constants (2, 4, 2) are honest, not
crude.

## 2. Lemma D (demand in integer form)

**Claim D1.** At every consecutive certified pair, D q' < 2^h.

*Proof.* By the spine, |L3 - h/q| < 1/(q q'), so |q L3 - h| < 1/q',
i.e. 3^q = 2^{h + t} with 0 < |t| < 1/q' <= 1. On |t| <= 1 the
two-sided bound |2^t - 1| <= |t| holds: for t in [0, 1] by the
chord (2^t is convex, so on [0,1] it lies below the chord 1 + t
through (0,1) and (1,2)); for t in [-1, 0] by the tangent at 0
(2^t >= 1 + t ln 2 >= 1 + t since t <= 0), so 1 - 2^t <= -t. Hence
D = 2^h |2^t - 1| <= 2^h |t| < 2^h / q'. QED.

**Consequences (the demand budget).** (a) bits(D) <= h -
floor(log2 q'), where bits(x) denotes the binary length (bits(x) =
k iff 2^{k-1} <= x < 2^k): D < 2^h/q' <= 2^{h - floor(log2 q')}.
(b) For EVERY binary word w of length h with q ones at positions
j_0 < ... < j_{q-1}, the word constant c_w = sum_i 3^{q-1-i}
2^{j_i} satisfies c_w < 2^{h-q} 3^q: the i-th one cannot sit later
than position h - q + i (there are q - 1 - i ones after it), so
c_w <= 2^{h-q} sum_i 3^{q-1-i} 2^i < 2^{h-q} 3^{q-1} sum_{i>=0}
(2/3)^i = 2^{h-q} 3^q. (c) At a supercritical rung, floor(q L3) = h
(since h < q L3 < h + 1/q' <= h + 1), so 3^q < 2^{h+1} and
bits(c_w) <= h - q + ceil(q L3) = 2h - q + 1 -- uniformly over
all rotations of the rung profile, in particular for c_max(h, q) =
max over the h rotations. (The realized aligned-phase values are
far inside this crude budget: bits at the two kill rungs are 88 and
1062 against budgets 116 and 1444; see `evidence/main.py` D2.)

## 3. Theorem L (canonical kill at every certified scale)

**Supplier pin (wall corpus).** The chained defect
floor -- "Theorem A" on its home page, registry id
[[theory/wall/wallb/d1/L261_cf_ladder/_index|L261]] -- is
consumed exactly as committed there: *fix a supercritical profile
w0 with constants D and c_max (max over rotations of the word
constant); if an integral T-orbit window of length ell has word
agreeing with the periodic extension of w0 at any fixed phase
except at d positions, and every defect-free maximal run's start
value is <= X (all window values <= X suffices), then 2^{ell - d}
<= (D X + c_max)^{d+1}.* Here T is the shortcut Collatz map priced
through parity words in the affine convention of this page
(following a word w of length p with k ones maps x to
(3^k x + c_w)/2^p). At d = 0 the demand reads 2^{ell} <= D X +
c_max. Nothing else is consumed from the wall.

**Theorem L.** Let (h, q) be a certified supercritical rung with
certified successor (h', q'), D = 3^q - 2^h, c_max = c_max(h, q).
For any b0 >= 1 set

    L := bits(D 2^{b0} + c_max) + 2.

If L <= h' - 2, then no integral T-orbit whose value entering the
window is <= 2^{b0} (run-start form; all window values <= 2^{b0}
suffices) realizes the canonical word's shifted window W[1 : L) --
the zero-entropy schedule cannot be walked for L - 1 steps at value
scale 2^{b0}.

*Proof.* Suppose an orbit realizes W(1), ..., W(L-1) with its value
entering the window <= 2^{b0}. Since L - 1 <= h' - 3 < h' - 2, the
window [1, L) sits inside the zero window of Claim S1, so the
walked word equals M(1), ..., M(L-1): a defect-free (d = 0)
length-(L-1) window of the periodic extension of the rung profile
at fixed phase 1. (The shift to [1, L) discharges the single n = 0
boundary defect; the window values of the shifted window are values
of the same orbit, so the <= 2^{b0} hypothesis persists.) The pin
at d = 0, ell = L - 1, X = 2^{b0} demands 2^{L-1} <= D 2^{b0} +
c_max. But by construction 2^{L-1} = 2^{bits(D 2^{b0} + c_max) + 1}
> 2 (D 2^{b0} + c_max) -- contradiction. QED.

**Instantiation (exact big-integer compares; machine).** At
(h, q) = (84, 53): b0 in {1, 5, 10, 20, 40, 60} all satisfy
L <= h' - 2 = 483 (realized L from 92 to 138). At (h, q) =
(1054, 665): b0 in {60, 100, 400, 1000, 5000, 10000, 23000, 23683}
all satisfy L <= h' - 2 = 24725; indeed the full sweep b0 = 1, ...,
23683 is verified in-window one scale at a time (no monotonicity
shortcut), and at b0 = 23683 the criterion holds with EQUALITY
(L = 24725 = h' - 2). Boundary loud: b0 = 23684 gives L = 24726 >
24725 -- it exits the certified window, so the largest scale served
by the certified ladder is exactly b0 = 23683. (The smaller
supercritical rungs (3,2), (19,12) serve small b0 but are not
needed.)

**Repairs against the recorded argument (explicit).** (1) The
recorded instantiation ran the demand with c_mid, the constant of
the phase-0 aligned rotation. The walked window starts at phase 1,
and the committed uniform form of the supplier prices any fixed
phase through c_max; this page therefore states and verifies the
criterion with c_max. The repair is conservative and every recorded
conclusion survives: c_max has bits 90 (at (84,53)) and 1063 (at
(1054,665)) against c_mid's 88 and 1062, all fourteen recorded kill
rows re-verify, the full-sweep bound b0 <= 23683 is UNCHANGED, and
the boundary still exits. (2) The recorded boundary prose quoted
L = 24728 at b0 = 23684; the exact value is 24726 (> 24725; the
conclusion is unchanged).

## 4. The exact residual (certified-open)

**(R-a) C_canon(b0): availability beyond the certified ladder.**
For b0 > 23683 the same proof kills b0 iff some supercritical rung
(h, q) with successor (h', q') satisfies h' - 2 >= bits(D 2^{b0} +
c_max) + 2. Via Lemma D's budget, bits(D 2^{b0} + c_max) <=
max(h + b0 - floor(log2 q'), 2h - q + 1) + 1, so the recorded
sufficient form

    h' >= max(h + b0 + 6 - floor(log2 q'), 2h - q + 6)

holds with a one-bit margin (the derivation gives + 5 in the first term). The
spine's recursion h_{k+1} - h_k >= h_{k-1} -> infinity serves the FIRST term for
every b0 at infinitely many k. The SECOND term -- a recurring multiplicative
lower bound h' >~ (2 - q/h) h ~ 1.37 h -- holds at the certified supercritical
rungs (19,12), (84,53), (1054,665), fails at the toy rung (3,2), and is forced
by NO in-tree statement at uncertified rungs; nor is anything known in-tree to
force small c_max there. C_canon for all b0 is therefore exactly open: an
explicit CF-growth-type condition on L3. See the
[[research/g2_divergence/z/cf_lock_partial_closing_theorem_l441/doors/r_a_canonical_availability/_index|r_a_canonical_availability]]
door, including how the sibling rotation-constant budget collapses the second
term to an additive form.

**(R-b) The uniform-intercept timing lemma (full-family supply).** The
slope-beta mechanical family is W_gamma(n) = floor((n+1) beta + gamma) - floor(n
beta + gamma), gamma in [0,1) (gamma = 0 is canonical; every tail of a member is
a member, so "all intercepts" subsumes "all orbit tails"). The missing
statement: for every gamma and every certified supercritical rung, SOME rotation
of the rung profile has defect count <= F0 + 2(L+1)^2/(h h') on [0, L), with an
absolute constant F0. If (R-b) holds, set d* = floor(F0 + 2(L+1)^2/(h h')) and
suppose an integral T-orbit with all window values <= 2^{b0} realizes
W_gamma[0 : L). The pin of section 3 at the rotation (R-b) supplies, with its
actual defect count d <= d* and X = 2^{b0}, gives 2^{L-d} <= (D 2^{b0} +
c_max)^{d+1}; since D 2^{b0} + c_max >= 2, the left side does not increase and
the right side does not decrease as d rises to d*, so 2^{L-d*} <= (D 2^{b0} +
c_max)^{d*+1}. Hence W_gamma is killed at every scale b0 for which some L
satisfies 2^{L-d*} > (D 2^{b0} + c_max)^{d*+1}. This is not (R-a)'s d = 0
availability: d* grows quadratically in L, so the kill is not shown at every
scale (R-a) serves, and the canonical face is not shown to close in full on
(R-a) alone. The lemma is three-distance-shaped; classical machinery
exists in the literature but is NOT consumed here (fence). Battery evidence and
the exact open shape live on the
[[research/g2_divergence/z/cf_lock_partial_closing_theorem_l441/doors/r_b_uniform_intercept_timing/_index|r_b_uniform_intercept_timing]]
door.

## 5. Sign ledger and caps

The kill mechanism is SIGN-AWARE: each kill rung is a supercritical
periodic core, a minus-sign object -- the realizer x = c_w/(2^h -
3^q) of the aligned rotation is NEGATIVE at both kill rungs
(realized floors -6144 at (84,53) and -3664766 at (1054,665),
machine D2; the sign law is the wall's, registry id
[[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]], quoted as
provenance only), and neither realizer is integral. The Diophantine
spine (C-block, Lemma D) and both residual conditions are
SIGN-BLIND: pure continued-fraction facts about L3, no orbit sign
anywhere -- filed as such.

Caps, loud: the CF ladder is the ten certified terms and NOTHING
beyond (every claim at b0 > 23683 is conditional and says so); the
canonical-word horizon computed anywhere is 26000; S1 at
(1054, 665) is checked on the full window [1, 24725]; the (R-b)
battery is the twelve (gamma, rung) cells stated on its door; the
kill sweep is the exact per-scale check b0 = 1..23683.
