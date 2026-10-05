---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/theta_bracket_halfrow_kill/evidence/audit
title: "Refutation-first audit of Theorem A'"
desc: |
  Refutation-first audit of the tier-0 candidate proof of Theorem A'
  (not a result of record): the one-slice error found and the surviving
  bound.
tags: []
sources: []
created: 2026-07-31T00:48:17Z
updated: 2026-09-17T16:43:23Z
---

# Refutation-first audit of Theorem A'

***

Everything here audits a tier-0 candidate proof. It is not a result of record.

## Dependency chain audited

1. For fixed real `x`, the label set `S(x)={Lambda(x,t):0<t<1}` has at most `q+1` members.
2. As `x` varies, a new label can appear only at a collision of two marked fractional parts, including collision with the fixed mark `0`.
3. Each colliding pair pays for at most one new label; simultaneous collisions are charged with pair multiplicity.
4. Beyond `X0`, each pair difference crosses at most one integer.
5. Hence the far-tail language has at most `(q+1)+q(q+1)/2` labels; the near starts add at most `X0` plus the stated seam allowance.
6. The inherited parity conversion preserves degree two, and the inherited envelope then fires for `theta<1/2`.

## Obligation audit

| obligation | audit | standing after audit |
|---|---|---|
| Arc count at fixed `x` | With `G_i=m_i+f_i`, the vector is `m_i+1{f_i>t}`. The `q` fractional marks plus `0` cut `(0,1)` into at most `q+1` arcs. | survives |
| Only collision sites change `S(x)` | Off collisions the cyclic order and every integer part are locally constant. An integer crossing is exactly collision with `G_0=0`. | survives |
| One new label per ordinary collision | Only the vanishing/reappearing arc changes its indicator vector. `arc_transition.py` exhausts 9,205 exact rational internal/wrap moves through `q=6`; maximum new-label count is one. | survives |
| Simultaneous events | A cluster of `r` marks can be separated by a generic infinitesimal perturbation into at most `binom(r,2)` adjacent pair swaps. The event count uses pair multiplicity, so this pays for all new arcs. Endpoint/wrap clusters include the fixed zero mark in the same count. | survives; this perturbation sentence should be made explicit in any filing |
| Finiteness of total events | For `i<j`, `G_j-G_i=theta0*k+kappa*h_k(x+i)` is continuous and strictly decreasing to `theta0*k`; it therefore meets each integer at most once and only finitely many integers lie in its bounded range. | survives |
| Off-by-one `x=n-1` | The report's prose says `n>=X0` and then uses `W(X0)`, which skips the single slice `x=X0-1`. Repair without changing the displayed bound: put `n=X0` in the near/seam part and take the tail `n>=X0+1`; the one added near start is paid by the explicit `J0+1` allowance (indeed `J0>=2`). | survives after explicit prose repair; no exponent or displayed RHS change |
| Concavity constant | `h_k(y)<theta*k*y^(theta-1)`. Minimality of certified `X0` gives `kappa*theta*X0^(theta-1)<=1/q`; hence total variation is at most `k/q<=1`. The lower limit is open, so an interval of length one still contains at most one crossed integer. | survives |
| Exact word/bound smoke test | `probe.py` certifies all ceil decisions with Stern–Brocot bounds for `mu`, computes collision-free suffix-automaton counts at `N=60000`, and checks all eight `q` through 1024 for both `theta=1/4,2/5`. All 16 displayed bounds pass. | survives finite check |
| Exact pair-event census | Certified algebraic/dyadic root intervals and Stern–Brocot bounds enumerate all 1,400,120 pairs across the 16 `(theta,q)` rows from `X0` to `x=200000`; maximum crossings per pair is one, with no bad row. | survives finite check |
| Corollary B inherited envelope | This experiment did not independently re-audit the ground page's parity-conversion seam, strip/envelope constants, or the quantifier from factor complexity to nonrealizability. | remains an explicit inherited audit obligation |

## Separate limitation verdict on survey Lead E

The claimed *saturation* at `theta=1/2` is not proved by Theorem A′. Its load-bearing lower bound
`p(q) >= (1-o(1))(kappa theta q)^(1/(1-theta))` is explicitly only a conjecture/heuristic plus finite-prefix measurement; the report's candidate-provable fragment is only `Omega(q^theta)`, far too weak to establish saturation. Thus the phrases “provably unachievable beyond” and “true and final boundary” cannot be filed as a theorem or hard fence. The honest entry is a conjectural limitation supported by measurements. This does not damage the upper bound or Corollary B for `theta<1/2`.

## Audit outcome

The new core upper bound survives this audit after the explicit one-slice bookkeeping repair, which fits inside its already displayed seam allowance. Corollary B remains a candidate composition until its inherited page legs receive a whole-chain audit. The separate saturation claim remains conjectural.
