---
name: research/wall/wallb/d2_d3/growth_amortization_l248/leads/plain_bar_subsumption
desc: |
  A single-hop plain-bar certificate telescopes, along any chain whose
  intermediate hops stay above n0, into a Reading-A certificate at
  C = 0. So L248's fence-free (A, c in (0,1)) kill IMPLIES the plain
  bar's conclusion, widening it from rational c to every real c and
  from m in {0, 2, 4} to every m. Subsumption at statement
  level only: both proofs share the four-family machinery, so this is
  a refutation coupling, not independence.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-27T23:39:26Z
updated: 2026-10-07T21:15:31Z
---

# research/wall/wallb/d2_d3/growth_amortization_l248/leads/plain_bar_subsumption

[[research/wall/wallb/d2_d3/growth_amortization_l248/leads/_index|..]]

***

**The observation.** Fix the schedule `k(x) = floor(c log2 x)` and the MARF
template `(m, U_PRIMARY)`. A plain-bar certificate is `(R, delta > 0, n0)` with

    R(T^{k(x)}(x)) - R(x) <= -delta        for every x >= n0,

which is `R(hop(x)) - R(x) <= -delta` in this row's notation. Reading A asks for
`(R, delta > 0, n0, C >= 0)` with

    R(hop^r(x)) - R(x) <= -r*delta + C     for every x >= n0 and every r
                                           whose intermediate hops stay >= n0.

Given a plain-bar certificate, take the same `R`, `delta`, `n0` and `C = 0`.
Along any chain admitted by Reading A's own scope condition, every intermediate
point `hop^i(x)` is `>= n0`, so the single-hop inequality applies at each link
and the sum telescopes:

    R(hop^r(x)) - R(x) = sum_{i<r} [ R(hop^{i+1}(x)) - R(hop^i(x)) ] <= -r*delta.

So **every plain-bar certificate is a Reading-A certificate at C = 0.**
Contrapositively, L248's `(A, c in (0, 1))` kill — which is fence-free, holds at
every real `c` in `(0, 1)`, and at general `m` reads `r*delta <= osc(gamma) + C`
with `r` unbounded, leaving no `delta > 0` — rules out plain-bar certificates
too, at every real `c` and every `m`.

**What it is good for.**

1. *A dependency reading.* L248 cannot be consuming the plain-bar row as a
   premise for the `c < 1` quadrant: the implication runs the other way. That is
   the structural reason a verifier can classify the plain-bar citation on this
   row as attributive rather than load-bearing — the row's own slope-survival
   lemma derives the weak cone, and the plain bar enters as the strict statement
   that the amortized weakening honestly degrades.
2. *A refutation coupling.* Any certificate refuting the plain bar at some
   rational `c` in `(0, 1)` also refutes this row's `c < 1` quadrant directly,
   by the telescoping above. The coupling runs one way: a Reading-A
   certificate that needs `C > 0` is not a plain-bar certificate, so a
   refutation of this row's quadrant need not refute the plain bar. This
   row's survival therefore implies the plain bar's conclusion, not
   conversely.
3. *A scope widening, stated where it is cheap.* The plain bar's conclusion is
   rational-`c` and `m in {0, 2, 4}`; the argument here carries it to
   every real `c` in `(0, 1)` and every `m`, at no extra cost.

**What it is NOT.** Not an independence result and not a replacement: both proofs
read the same four forcing families (ANCHOR, JUMP_X1, DESC, JUMP_X), and this
row's own scope prose records that its degradation analysis re-reads the plain
bar's admission-bar legs. Nothing here promotes either row, and nothing here
touches the `c = 1` quadrant, which stays conditional on H_Fa. The whole
observation is one line of telescoping and is checkable by inspection; it earns
no tier and gates no claim.
