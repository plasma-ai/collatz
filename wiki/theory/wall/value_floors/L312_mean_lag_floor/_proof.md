---
name: theory/wall/value_floors/L312_mean_lag_floor/_proof
title: L312 -- proof
desc: |
  Proof of L312 (mean-lag floor): the sup-lag refutation by the
  bounded-lag certificate stream; Theorem ML -- factor bound
  derived in place, ramp consumed, ledger summed, divergence
  pigeonholed, floor extracted; the threshold identity
  27(2c-3) - 3c = 3(17c-27); the toll and rationing arithmetic;
  and the honest not-a-kill close.
tags: []
sources: []
created: 2026-07-23T23:19:05Z
updated: 2026-10-07T19:48:36Z
---

# L312 -- proof

***

Setting as on
[[theory/wall/value_floors/L310_blindness_boundary/_index|L310]]; c =
log2(124/41) exactly, as integer pairs. Note 2c - 3 > 0: it says
(124/41)^2 > 8, i.e. 124^2 = 15376 > 13448 = 41^2 x 2^3.

## Gate: classification before evaluation

Lag-value functionals read the whole anchor stream: the stage-J
value of any of the functionals below needs all J lags, factors
through no bounded window and no per-point column. Class A under
L310's boundary; the boundary kills do not apply; evaluation
proceeds on the candidate's own arithmetic.

## (i) Sup-lag growth is not forced

The candidate "sup l_j -> infinity separates divergence" would be
forced only if every divergence-compatible certificate stream had
unbounded lags. It does not. Take the 27-letter parity word

    W = 0 0 1 0 (1 1 0)^7 1 1     (27 steps, 17 odd),

and repeat it. Word-level depth profile via L310's Lemma V (a
maximal odd-run of length L means depths L, L-1, ..., 1 across
it) and the value-exact cap-2 evaluator D3(t) = max(3 v_t,
3 v_{t+1} - 2, 3 v_{t+2} - 4): machine-checked (evidence, block
C), the stream's coast set is exactly the multiples of 27, and
every committed clause of the cap-2 flat-return regime holds --
the position after each coast is even, all odd-runs have length
<= 2, every run of length L entering at offset k from its coast
obeys 3L <= 2k, pd-free gaps are <= 3, coast-to-first-pd is
<= 4 -- while the funded compare 124^17 > 41^17 2^27 holds
big-integer. So a certificate stream exists that satisfies every
committed wall with lag sequence CONSTANT at 27: no
committed-wall argument can force sup-lag growth. The stream is
an engineered word [no integral realization claimed -- and none
could be funded at that cell: 3^17 < 2^27 makes the cell
subcritical, and the realized corridor floor sits at (19, 30) by
L307's pinch; the verdict consumes only certificate-level
existence]. Whether an integral divergent orbit could realize
bounded lags is exactly the open flat-return question -- no claim
either way.

## (ii) Theorem ML: the mean-lag floor

**Hypotheses.** The T-orbit of x_0 diverges; coast times are
cofinal; eventually every depth is <= 2. Fix a horizon past which
the cap holds and every value is >= 41 (divergence leaves only
finitely many values below 41), and let s_0 < s_1 < ... be the
coast anchors past it, l_j = s_j - s_{j-1} the lags. A segment is
a CHAIN step if l = 1 and INTER-CHAIN if l >= 2; C_J, J'_J, L'_J
are the running chain count, inter-chain count, and inter-chain
lag mass.

**Step 0 (the factor bound, derived).** For odd x >= 41,
T(x)/x = (3x+1)/(2x) <= 62/41, since 41(3x+1) <= 124x iff
x >= 41. An even step halves. So over a segment of length l with
O odd steps, x_end / x_start <= (62/41)^O (1/2)^(l-O) =
(124/41)^O 2^{-l}, i.e.

    Delta log2 x <= O c - l.

**Step 1 (per-segment ceilings, clause (a)).** A chain step is
one halving (the index after a coast is even, by L310's Lemma V
consequences; a lag-1 segment is exactly that one even step):
Delta log2 x = -1, so 3 Delta log2 x = -3 exactly. An inter-chain
segment (l >= 2) under the cap obeys the committed ramp
3 O <= 2 l - 3 (L296; re-verified exhaustively at word level in
evidence for l <= 20). Since the Step-0 bound is monotone
increasing in O, substitute the ramp's O <= (2l-3)/3:

    3 Delta log2 x <= 3(Oc - l) <= (2l - 3) c - 3 l
                    = l (2c - 3) - 3c.

**Step 2 (the ledger, clause (b)).** Sum Step 1 over the first J
segments:

    3 log2(x_{s_J} / x_{s_0}) <= (2c-3) L'_J - 3c J'_J - 3 C_J
                               = R_J.

Divergence forces x_{s_J} -> infinity along the (cofinal) coast
subsequence: the x_{s_J} are integers, and an infinite bounded
integer subsequence would repeat a value, making the orbit
periodic, contradicting divergence. Hence R_J -> +infinity, a
full limit.

**Step 3 (the floor, clause (c)).** J'_J -> infinity: chains
strictly shrink (Delta log2 = -1), so if only finitely many
segments were inter-chain the values x_{s_J} would eventually be
non-increasing, contradicting Step 2's divergence along anchors.
Since C_J >= 0,

    (2c-3) L'_J - 3c J'_J = R_J + 3 C_J >= R_J -> +infinity.

If limsup L'_J / J'_J < tau = 3c/(2c-3), then for some eps > 0
eventually L'_J <= (tau - eps) J'_J, giving (2c-3) L'_J -
3c J'_J <= -(2c-3) eps J'_J -> -infinity (as J'_J -> infinity and
2c - 3 > 0), a contradiction. Hence limsup L'_J / J'_J >= tau:
the running mean of inter-chain lags is pinned at or above tau in
the limsup. The demand is genuinely aggregate: single lags can sit
far below tau (chains at 1) or above any bound (realized
convergent lags reach 59 on the evidence battery); only the mean
is forced.

**Step 4 (threshold identity, clause (d)).** As integer pairs,
27(2c - 3) - 3c = -81 + 51c = 3(17c - 27) exactly. So tau < 27
iff 27(2c-3) > 3c iff 17c > 27 iff 124^17 > 41^17 2^27 -- the
corridor's first-cell funded compare, re-read: the ramp-tight
(17, 27) cell sits above the mean-lag line by exactly the
per-segment slack 3(17c - 27) reader units (about 0.43; display
only). One big-integer comparison carries both facts.

**Step 5 (integer certificate form, clause (e)).** Exponentiate
Step 1 over a run of consecutive ramp-eligible segments:
x_end^3 41^(2L'-3J') 2^(3L'+3C) <= x_start^3 124^(2L'-3J').
Exponentiating Step 0 alone (no ramp) over any 41-fenced run of
segments gives the unconditional telescope
x_end 41^SumO 2^SumN <= x_start 124^SumO. Both are verified in
vivo on the evidence battery. QED

## (iii) The toll and the rationing

At every N, floor((2N-3)/3) = floor(2N/3) - 1 (check the three
residues; verified for N <= 200 in evidence). So under the ramp,
a segment of length N affords at most floor(2N/3) - 1 odd steps:
exactly ONE odd slot less than the cap-free density floor(2N/3).
In value units, the re-issued cone costs its segment exactly one
odd slot = c bits of growth ceiling. R_J is the running ledger of
that toll: each anchor appends (2c-3)l - 3c (inter-chain) or -3
(chain) -- the reader's value MOVES at every re-issue, which is
the seeing requirement the blindness boundary demands.

Chain rationing at the minimum cell: aggregate the ledger over a
period of n ramp-tight (17, 27) segments plus one chain. The
period's reader value is (2c-3) 27n - 3cn - 3 = 3n(17c - 27) - 3,
positive iff (17c - 27) n > 1, i.e. iff
124^{17n} > 41^{17n} 2^{27n + 1}: at n = 7 the compare is
124^119 > 41^119 2^190 (POSITIVE) and at n = 6 it is
124^102 < 41^102 2^163 (NEGATIVE). One chain
step per seven funded minimum-cell segments is affordable; one
per six is not. (General streams ration by the same ledger at
their own lags -- the inventory-free statement is Theorem ML's,
not the table's.)

## (iv) Not a kill (the honest close)

The floor is a necessary condition ON divergence, not a bound on integral
orbits: nothing here bounds R_J above on any integral orbit, and the bounded-lag
stream of (i) shows the committed walls plus the floor are jointly satisfiable
at certificate level. What a kill via this reader still needs is exactly an
integral upper wall on R_J or the lag mean -- recorded on the
[[research/wall/value_floors/mean_lag_floor_l312/doors/integral_upper_wall/_index|integral_upper_wall]]
door. The contrapositive gauge stands on its own: an integral orbit whose lag
stream keeps R_J bounded above is not a divergent cofinal-coast orbit of
eventual depth cap 2. QED
