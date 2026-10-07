---
name: theory/wall/wallb/d1/L266_every_horizon_demand/_proof
title: Proof of L266 (the every-horizon demand)
desc: |
  Proof of L266: MF1 from the D3 recursion along pd-free stretches;
  MF2 by anchor minimality at pd points, the bare-x clock telescope
  priced at >= 41, and the prefix-as-factor bound; the four
  corollaries (linear floor, RL3a cap face, self-pricing with the
  load-bearing +1, shape control); the crossing exhibit; the dip
  ledger defined as the frequency residual.
tags: []
sources: []
created: 2026-07-24T01:21:12Z
updated: 2026-10-07T19:36:07Z
---

# Proof of L266 (the every-horizon demand)

***

Conventions as on the claim page: T-map, q = 3, v(x) = v_2(x+1),
D3(x) = max_{k>=0} (3 v(T^k x) - 2k) (attained, certified stopping),
x pd iff D3(x) = 3 v(x), Phi(x) = x^24 2^{5 D3(x)}, K_up =
62539/39168. At pd points Phi(x) = x^24 2^{15 v(x)} — the form every
comparison below uses.

## Lemma MF1 (pd-advance)

On any T-orbit, for any index s, the first pd time p(s) >= s exists
and 3 v(x_{p(s)}) >= 2 (p(s) - s).

*Proof.* Existence is pd-recurrence (OL0, cited). The D3 recursion is
D3(x) = max(3 v(x), D3(Tx) - 2): the defining max over the orbit of x
either attains at k = 0 (value 3 v(x)) or strictly later (value
D3(Tx) - 2). If x is not pd then D3(x) > 3 v(x), so the second branch
is active and D3(T x) = D3(x) + 2. Along the pd-free stretch
s <= k < p(s) this applies at every step, so
D3(x_{p(s)}) = D3(x_s) + 2 (p(s) - s). At the pd time p(s),
D3(x_{p(s)}) = 3 v(x_{p(s)}); and D3(x_s) >= 0 always (at odd points
D3 >= 3 v >= 3; at even points the max still dominates the eventual
odd term). Hence 3 v(x_{p(s)}) >= 2 (p(s) - s). By RL1 (L265) a
1-run of exactly that depth starts at p(s). This is L265's RL-defer
read as an advance bound — the packaging is the lemma; there is no
new proof burden. ∎

## Theorem MF2 (every-horizon demand)

Divergent T-orbit, s0 past its last point < 41, s* the min-Phi pd
time >= s0. For m >= 1, k'(m) the first pd time > s* + m, V(m) the
max depth over pd times in (s*, k'(m)], E_alpha(m) the max factor
excess of the word on [s*, k'(m)), alpha < 39168/62539 rational.
Then 15 V(m) + 24 K_up E_alpha(m) > 24 (1 - alpha K_up) m.

*Proof.* Write k' = s* + n', so n' > m by definition of the
settlement point, and let O be the ones-count of the parity word on
[s*, k').

Step 1 (anchor minimality in depth-and-size form). Both s* and k'
are pd times with k' >= s*, so Phi(x_{k'}) >= Phi(x_{s*}) by the
anchor's minimality. At pd points Phi = x^24 2^{15 v}, so taking
log2:

24 log2 x_{k'} + 15 v(x_{k'}) >= 24 log2 x_{s*} + 15 v(x_{s*}),

i.e. 15 (v(x_{k'}) - v(x_{s*})) >= 24 (log2 x_{s*} - log2 x_{k'}).

Step 2 (the bare-x clock telescope). Each odd step multiplies x by
(3x+1)/(2x) = (3/2)(1 + 1/(3x)), contributing L3 - 1 +
log2(1 + 1/(3x)) to log2 x; each even step contributes exactly -1.
Over [s*, k') with O odd steps:

log2 x_{k'} - log2 x_{s*} = O L3 - (n' - O) + err,

where 0 <= err <= O c41 because every odd point on the tail is
>= 41, so 1/(3x) <= 1/123 and log2(1 + 1/(3x)) <= log2(124/123) =
c41 (< 3/256 by the N3 certificate). Substituting into Step 1:

15 (v(x_{k'}) - v(x_{s*})) >= 24 n' - 24 O L3 - 24 err
                           >= 24 n' - 24 O (L3 + c41)
                           >= 24 n' - 24 O K_up,

the last step by L3 + c41 <= K_up (N2 + N3, L265).

Step 3 (assembly). v(x_{s*}) >= 0 and v(x_{k'}) <= V(m) (k' is a pd
time in (s*, k']). The full prefix [s*, k') is a factor of itself,
so O <= alpha n' + E_alpha(m). Since 1 - alpha K_up > 0 below the
wall:

15 V(m) >= 24 n' - 24 K_up (alpha n' + E_alpha(m)),
15 V(m) + 24 K_up E_alpha(m) >= 24 (1 - alpha K_up) n'
                              > 24 (1 - alpha K_up) m. ∎

The only anchor property used is Phi(x_{k'}) >= Phi(x_{s*}) —
future-minimality at settlement points. (L291's DL0 exploits exactly
this to re-anchor the theorem at every free pd time; its DL1 keeps
the compare term explicit and prices non-minimal anchors.)

## Corollaries

**(i) Linear event-size floor.** V(m) >= 0, so
15 V + 24 K_up E <= (15 + 24 K_up) max(V, E) whenever the left side
is positive, and MF2 gives max(V(m), E_alpha(m)) >= c(alpha) m with
c(alpha) = 24 (1 - alpha K_up)/(15 + 24 K_up) > 0. Exact values:
c(53/100) = 602233/8701900, c(62/100) = 19691/4350950.

**(ii) Cap specialization = RL3a.** If the tail word were
(alpha, D)-upper-capped, then E_alpha(m) <= D for every m, and by
RL2 + RL1 (L265) every pd depth is <= CAP = D/(1 - alpha), so
V(m) <= CAP. MF2 at horizon m forces
24 (1 - alpha K_up) m < 15 CAP + 24 K_up D, i.e.
m < (15 CAP + 24 K_up D)/(24 (1 - alpha K_up)) = N*(alpha, D) —
Fraction-identical to L265's demand crossing. Horizons are
unbounded, so the cap fails: RL3a is MF2's cap face.

**(iii) Settlement self-pricing.** Apply MF1 at s = s* + m + 1.
Since k'(m) is the first pd time > s* + m, it is also the first pd
time >= s* + m + 1, so p(s) = k'(m) and
3 v(x_{k'}) >= 2 (k' - s* - m - 1), i.e.
k'(m) - (s* + m) <= (3/2) v(x_{k'}) + 1 <= (3/2) V(m) + 1. The +1 is
exactly load-bearing: at the orbit of 8 (anchor a = 0, m = 1) the
lag is 2 while (3/2) v - 1 = 1/2 — the -1-stressed bound fails (as
does (3/2) v = 3/2 with the +1 dropped), while the true bound
(3/2) v + 1 = 5/2 holds.

**(iv) Shape control.** At unsettled horizons the inequality is
false in general. The L265 witness x_0 = 2^100 (3 2^300 - 1)
realizes the parity word 0^100 with no pd time in [0, 100): at
m = 99 the window has V = 0 (empty pd set) and E < 0 (every factor
of an all-zero word has excess -alpha * length), so the naive left
side is <= 0 < 24 (1 - alpha K_up) * 99. The settlement pays depth
exactly 300 at k = 100 — the same fd-deferral escape RL-defer
prices, here showing k'(m) is load-bearing. Above the wall the
demand coefficient 24 (1 - alpha K_up) is negative (checked at
alpha = 663/1000): the theorem's regime boundary is the wall itself.

## The word-side crossing exhibit

For alpha = 5/8, D = 1: CAP = 8/3, the capped class admits the
horizon-free ceiling 15 CAP + 24 K_up on the demand's left side, and
the demand line 24 (1 - alpha K_up) m crosses that ceiling strictly
between m = 1575 and m = 1576 (the bracket of N*(5/8, 1) =
1022552/649; the margins are 377/649 and 272/649). The real slope-5/8
mechanical word holds max factor excess exactly 7/8 < 1 to length
1876 with max 1-run 2 (RL2 calibration): the arithmetic bites on real
word data at the predicted horizon, orbit-free — nothing tunes it.

## The dip ledger (definition only)

Delta(a) := log2 Phi(x_a) - log2 min{Phi(x_k) : pd k >= a} >= 0, for
pd times a on the tail (the min is attained — M3 in strengthened
form, L304's terrain). Re-anchoring the demand at a costs exactly
the compare term MF2's Step 1 discards, which is bounded by
Delta(a); restarts are free exactly at forward-running Phi minima. A
manufacture-frequency floor is precisely a bound on the dip profile.
This round defines the object and stakes no claim on it; the ledger
is worked as terrain by
[[theory/wall/wallb/d1/L291_dip_ledger/_index|L291]] (dip-penalized demand,
bounded-dip recurrence, dip-density dichotomy) and
[[theory/wall/wallb/d1/L292_three_roads/_index|L292]] (the three-roads
synthesis).

## MF3 and the replays (instrument legs)

The alternation-ledger instrument checks committed lemmas in vivo —
OL1 (3 dv <= 2 N) on every consecutive-pd hop and OL7 horn
membership on every funded hop of the battery — and replicates the
construction lane's pd-shadow finding with an independent stack: the
t_0 = 4 escalating cascade (stages [4, 8, 14, 24, 41, 69, 116], word
length 283, realized by a bit-by-bit CRT lift with member bit length
282, stage entries at depths v = t_i exactly) carries 115 in-word
consecutive-pd hops with ZERO funded — escalation and cashing
exclude each other, the same count the constructing lane reports
from its own stack. These are instrument and data legs (the
pay-quantum line and funded fraction are fenced data, not lemmas);
the theorem chain above does not consume them.
