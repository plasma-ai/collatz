---
name: research/g2_divergence/coset_minimum_reduction_l568/routes/structured_strata_closure/evidence/rung_local_epsilon_PROOF_AUDIT
title: "E-5 rung-local epsilon — proof and finite-record audit"
desc: |
  Tier-0 lead record auditing the E-5 rung-local epsilon: the four-line
  threshold derivation for arbitrary odd D, D_prev >= 3 and the two
  numerical thresholds the route names, against the pinned six-row table.
tags: []
sources: []
created: 2026-08-01T07:48:24Z
updated: 2026-09-17T15:18:18Z
---

# E-5 rung-local epsilon — proof and finite-record audit

***

This is a Tier-0 lead record for REVIEW, not a result of record.  It audits
only the rung-local epsilon and the two numerical thresholds already named by
the route.  It does not re-audit the Evertse–Ferretti theorem, the route's
linear-form normalization, or the anchor-origin bridge.

## Definitions and exact scope

For consecutive target rungs let

\[
D=|2^A-3^K|,\qquad D_-=|2^{A_-}-3^{K_-}|,
\]

and assume (D,D_-\ge 3).  (This is automatic on every finite pair tested
once the predecessor condition (D_-\ge3) starts; it should be explicit in
an abstract standalone lemma.)  Put

\[
\beta=\operatorname{bitlength}(D-1),\qquad
\rho=\lceil\log_2(DD_-)\rceil,\qquad
\varepsilon=\frac{\rho+2-\beta}{\rho+1}.
\]

The finite record consists of two related predecessor conventions:

1. the 42-cell full intermediate-convergent (mediant) chain for
   \(\log_2 3\) with (K\le 20000), tested on all 38 consecutive pairs with
   (D_-,D\ge3); and
2. the route's nine-cell pinned transport spine, tested in its own recorded
   predecessor convention.  Its six displayed target rows run from
   ((19,12)) through ((149,94)); the driver harmlessly also tests the
   earlier eligible pair ((5,3)\to(8,5)).

No conclusion beyond these finite epsilon-floor data is inferred.  The
threshold lemma below, unlike the epsilon floor, is algebraic for arbitrary
odd (D,D_-\ge3).

## Four-line threshold derivation

1. By the definition of bit length,
   (2^{\beta-1}\le D-1<2^\beta).  Hence
   (DD_->3\cdot2^{\beta-1}>2^\beta), so
   \(\rho\ge\beta+1\).  In particular (0<\varepsilon<1).
2. Since
   (1-\varepsilon=(\beta-1)/(\rho+1)), for every
   (i\ge\rho+1) and every odd head (y<D/2),
   \[
   y\le(D-1)/2<2^{\beta-1}
     =(2^{\rho+1})^{1-\varepsilon}
     \le(2^i)^{1-\varepsilon}.
   \]
   Thus the small-form event covers all such heads at the shallowest allowed
   exponent and therefore at every deeper exponent.
3. The (n^{n/\varepsilon}) threshold at (n=2) is exact:
   (2/\varepsilon\le\rho+1) iff
   (2\le\rho+2-\beta), i.e. iff \(\rho\ge\beta\).  Line 1 is stronger, so
   (2^i\ge2^{2/\varepsilon}).
4. For the coefficient-height threshold (H^*=D),
   (2^\rho\ge DD_->D); hence already
   (2^{9i}>D), so (2^i>(H^*)^{1/9}).

Thus both displayed Evertse–Ferretti height thresholds and coverage clear at
every rung satisfying the explicit hypotheses, with no growth comparison
between (D_-) and (D).

## Finite epsilon floor and constant comparison

The exact driver reproduces the route's six-row pinned table:

| predecessor -> current | epsilon |
|---|---:|
| (8,5) -> (19,12) | 1/3 |
| (19,12) -> (27,17) | 15/37 |
| (27,17) -> (46,29) | 3/8 |
| (46,29) -> (65,41) | 43/101 |
| (65,41) -> (84,53) | 4/9 |
| (84,53) -> (149,94) | 77/219 |

On the full 42-cell chain, all 38 eligible pairs have
\(\varepsilon\ge1/3\), and the exact minimum is

\[
\frac{561}{1600}=0.350625
\]

at ((569,359)\to(1054,665)), reproducing `0.3506` to four decimal
places.  These are finite computations, not an all-rung epsilon floor.

For (n=2,s=3,D_{\rm deg}=1), the displayed Corollary 3.2 count is a
positive constant times

\[
\varepsilon^{-9}
\log(3/\varepsilon)
\log((\log 3)/\varepsilon).
\]

Each factor decreases as \(\varepsilon\) increases on (0<\varepsilon\le1)
(both logarithms are positive there).  Therefore the finite inequality
\(\varepsilon\ge1/3>1/5\) implies
\(C(\varepsilon)<C(1/5)\) on every recorded pair.  This comparison is not
claimed for an uncomputed rung whose epsilon might fall below (1/5).

## Independent verification and controls

- `rung_local_epsilon_sweep.py --max-k 20000 --expect-chain-cells 42`
  constructs the chain from an exact continued-fraction tail recurrence.
  `results.json` has status PASS and all gates true.
- `independent_verify.py --max-k 20000` constructs the chain instead by the
  exact Stern–Brocot bracket (1/1<\log_2 3<2/1), using only comparisons
  (2^A<3^K).  It imports no primary-driver code, matches all 42 coordinate
  pairs, rechecks all 38 eligible-pair predicates, and independently obtains
  (561/1600) at the same transition.  Its JSON and transcript say PASS.
- As a chain-construction mutation control, the full mediant chain has zero
  failures of (D_-^4\ge D), whereas the convergent-only subsequence has
  exactly the three archived failures
  ((19,12)\to(65,41)),
  ((84,53)\to(485,306)), and
  ((1054,665)\to(24727,15601)).

## Limitation relevant to the route wording

The threshold-clearance derivation is all-rung under its explicit
(D,D_-\ge3) hypotheses.  The lower bound \(\varepsilon\ge1/3\), the decimal
minimum `0.3506`, and consequently (C(\varepsilon)<C(1/5)) are only finite
facts on the recorded predecessor chains.  REVIEW should preserve this
quantifier distinction when replacing the route's "re-committal owed"
language.
