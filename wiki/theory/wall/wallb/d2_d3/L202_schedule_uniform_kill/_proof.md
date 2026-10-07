---
name: theory/wall/wallb/d2_d3/L202_schedule_uniform_kill/_proof
desc: |
  Proof of D3-UK by the four-step bar map, in order of load: (1)
  the jump directions are schedule-blind and force B1 <= 0,
  B0 <= 0; (2) one exact DESC member converts pointwise positivity
  into a strict margin E_D <= -delta(x*) < 0; (3) the cancellation
  identity transfers the margin to the climb face,
  E_C >= (L3 - 1)*delta(x*) > 0; (4) far anchor members violate,
  since E_C > 0 dominates the vanishing Theta(2^{-t}) correction.
tags: []
sources: []
created: 2026-07-24T03:45:00Z
updated: 2026-10-07T20:06:53Z
---

# theory/wall/wallb/d2_d3/L202_schedule_uniform_kill/_proof

[[theory/wall/wallb/d2_d3/L202_schedule_uniform_kill/_index|..]]

***

## Setting

q = 3; T(x) = (3x+1)/2 for odd x, x/2 for even x. Fix a template
(K, m, U) with K >= 2 and U containing the forms x and x + 1
(U = U_PRIMARY = {x, x+1, x-1, x+3, 3x+1} committed; general finite
U under the genericity proviso of L167's proof section "General
finite U: genericity, correctly scoped", inherited as a hypothesis). A MARF is
R(x) = alpha*log2 x + sum_{u in U} beta_u nu2(u(x)) + gamma_{x mod 2^m}
with rational alpha, beta_u and a rational table gamma on Z/2^m;
B1 is the block aggregate over the forms u = c(x+1) and B0 over the
forms u = cx. A schedule is ANY function
delta: {n >= n0} -> (0, infinity); R is delta(.)-valid above n0 iff
R(T^K(x)) - R(x) <= -delta(x) for every x >= n0. Log scale
t(x) := floor(log2 x). Suppose, for contradiction, that some R is
delta(.)-valid above some n0.

Two elementary one-sided bounds are used, always on the adverse side
(proofs on the L201 _proof.md, in this lane): for y > 0,
log2(1 + y) < 2y (E1) and log2(1 + y) > y/(1 + y) (E2).

The four families over the template, exact at every member (the
recession directions of L167's kill, re-derived fresh; full
constructor detail on the L201 page):

- CLIMB (anchor): x_0 == -1 mod 2^t, t >= K + m + 6, parity word
  1^K, exact endpoint identity 2^K x_K = 3^K x_0 + c_K with
  c_K = 3^K - 2^K; response Delta R = E_C + alpha*eps_C EXACTLY,
  where E_C := alpha*K(L3 - 1) - K*B1, eps_C = log2(1 + y_C),
  y_C = c_K/(3^K x_0) rational and Theta(2^{-t}); the increment
  vector is constant in (t, w) and Delta gamma = 0.
- DESC: x_0 = 2^t(2w + 1), word 0^K; response
  Delta R = E_D := -K*alpha - K*B0 EXACTLY, with ZERO correction —
  no logarithm error term at any member.
- JUMP_X1: x_0 = 2^K y with y a deep CLIMB member; word 0^K, zero
  logarithmic correction beyond the exact alpha term; the
  potential-form coordinate nu2(x + 1) jumps by D_pot >= t across
  the window while every other read stays constant in t. Response:
  A1 + D_pot*B1 with A1 constant in t.
- JUMP_X: x_0 = 2^{K-1} z with 3z + 1 = 2^{t+1} v, v odd; word
  0^{K-1} 1; the nu2(x) coordinate jumps by t - (K - 1); response
  A0 + D_x*B0 + alpha*eps_J with A0 constant in t and eps_J
  absorbed adversely by E1.

The cancellation identity, which holds IDENTICALLY in
(alpha, B0, B1) — per-coordinate in the ring of linear expressions
over Q[L3], and with L3 replaced by L_q at any odd q >= 3:

E_C + (L3 - 1) * E_D = -K*B1 - K*(L3 - 1)*B0.

(Direct check: the alpha-coordinate of the left side is
K(L3 - 1) + (L3 - 1)(-K) = 0; the B1-coordinate is -K; the
B0-coordinate is -K(L3 - 1).)

## Step 1 — the jump directions are schedule-blind: B1 <= 0 and B0 <= 0

Apply validity at the JUMP_X1 members: A1 + D_pot*B1 <= -delta(x_0)
< 0 for every t. Divide by D_pot >= t and let t grow through the
family: the left side tends to B1 while A1/D_pot vanishes — and the
right side needs NO control at all, because it is merely negative.
Dividing by t erases ANY bounded-below right-hand side; the only
property of delta used is positivity. Hence B1 <= 0. Symmetrically,
at the JUMP_X members the nu2(x) read jumps by t - (K - 1) and the
correction alpha*eps_J is absorbed on the adverse side by E1
(|eps_J| < 2|y_J| = Theta(2^{-t})); dividing by t - (K - 1) gives
B0 <= 0. This is the load-bearing observation of the whole theorem:
the DIRECTIONS of the constraint cone are read off from divergent
coordinates, and a divergent coordinate is blind to the schedule.
No oscillation, decay, or growth of delta is visible to it. (The
adversarial verification attacked exactly this point — could a wild
schedule re-enter through the direction constraints? — and found the
blindness structural: the schedule appears only on the bounded side
of an inequality divided by a divergent factor.)

## Step 2 — one exact DESC member: a strict margin from bare positivity

Pick ONE DESC member x* = 2^t(2w + 1) >= n0 (any deep enough t
serves). Validity at x* reads E_D <= -delta(x*), and delta(x*) > 0
is strict by pointwise positivity. Because the DESC response is
EXACT — zero correction — there is no error term to pay: positivity
at a single finite point becomes the strict inequality

E_D <= -delta(x*) < 0.

This is where the fixed-delta kill's -1 slack reappears: not as a
normalized margin (unavailable, since a non-constant schedule cannot
be scaled to 1), but as the concrete number delta(x*) attached to
one exact member. The margin is n0- and schedule-dependent; its
existence is not.

## Step 3 — the identity transfers the margin to the climb face

By the cancellation identity and Step 1 (B1 <= 0, B0 <= 0):

E_C = -K*B1 - K*(L3 - 1)*B0 - (L3 - 1)*E_D
    >= -(L3 - 1)*E_D
    >= (L3 - 1)*delta(x*) > 0,

using L3 > 1 (certified by the enclosure 84/53 < L3 < 485/306, from
2^84 < 3^53 and 3^306 < 2^485) and Step 2. The strict single-member
margin has become a strictly positive climb limit expression.

## Step 4 — far anchor members violate

Validity at a CLIMB member x_0 of depth t reads
E_C + alpha*eps_C(x_0) <= -delta(x_0) < 0, so it forces
E_C < |alpha|*eps_C(x_0) < |alpha|*2*y_C(x_0) (E1, adverse side),
with y_C = Theta(2^{-t}). But E_C >= (L3 - 1)*delta(x*) is a FIXED
positive rational independent of t. Choosing t large enough that
|alpha|*2*y_C(x_0) < (L3 - 1)*delta(x*) — possible since y_C halves
(at least) with each unit of depth — produces a member at which
validity fails. Contradiction. No MARF over the template is
delta(.)-valid above n0. QED.

## Why this kills every reading of the door

The schedule quantifier is universal and shape-free, so every
registered rate instantiates it: s1 = c/t(x), s2 = c/t(x)^p, every
Theta(1/x)-scale schedule including the L201 boundary exhibit
delta_C, and — the s3 interface — every potential-indexed schedule
delta(x) = delta_r(R(x)) whose values are positive on the orbit
range (the composition is again a pointwise-positive schedule; the
subsumption is stated and consumed on the
[[theory/wall/wallb/d2_d3/L203_s3_confrontation/_index|L203]] page). The four steps
consume, in order of load: DESC exactness (the zero-correction
family converts positivity into a strict margin), jump
schedule-blindness (directions survive every right-hand side), the
cancellation identity (the margin changes faces), and the vanishing
anchor correction (the far family realizes the violated face). A
requirement-side weakening moves only right-hand sides; none of the
four mechanisms reads a right-hand side beyond its sign.

## Fences

F1 — pointwise-positive only: a delta vanishing anywhere above n0
exits to region-restricted validity (the region door; L203 routes
it). F2 — K >= 2: at K = 1 the JUMP_X word 0^{K-1} 1 degenerates
and the five-family compound of L167 would be needed; not claimed.
F3 — margins n0-dependent; only existence is uniform. F4 — general
finite U rides the genericity proviso of L167's genericity scoping
as a hypothesis (the U_PRIMARY class is certificate-grounded). F5 —
q = 3 committed; the mechanism is machine-checked at q in {3, 5, 9}
with climb gain K(L_q - 1), and no general-q theorem is claimed.
