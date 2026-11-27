---
name: theory/models_computation/tao_power_rate/L1154_entry_budget_recurrence
title: "L1154: entry-budget recurrence and a typical height reduction"
desc: "An exact column-consuming relaxation, its sufficient potential, and the exponential reduction to absolute top height 4n."
tags: []
sources: []
id: "L1154"
statement: "For 0 < epsilon < 1/100 and lambda >= 0, the relaxed entry budget V_lambda satisfies recurrence (B) in the statement. Actual stopped chains have all tops <= 4n outside a uniformly exponentially small event. For epsilon satisfying the white-exit estimate, a nonnegative supersolution of (B) on all states with Lambda(n,xi,4n) <= beta n+C uniformly for some beta < 2 implies the joint Fourier hypothesis (H)."
status: "proved"
tier: 0
depends_on: ["L1153"]
created: "2026-10-24T13:04:26Z"
updated: 2026-10-24T13:14:24Z
---

# L1154: entry-budget recurrence and a typical height reduction

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L1154_entry_budget_recurrence/_proof|_proof]]: An exact column-consuming relaxation, its sufficient potential, and the exponential reduction to absolute top height 4n.

[[theory/models_computation/tao_power_rate/L1154_entry_budget_recurrence/evidence/_index|evidence/]]: Integer comparisons of recursive conductor deletion with an independent backward-column dynamic program.

***

## Statement

Use the black points and stopped chains in
[[theory/models_computation/tao_power_rate/notation|the offset-size notation]],
and put $\alpha=\log_2 3$. Fix $0<\epsilon<1/100$ and $\lambda\geq0$.
For integers $N,H\geq0$ and a primitive frequency $\xi$ at level $N$, let
$V_\lambda(N,\xi,H)$ be the largest $\sum_i(d_i-\lambda)$ among chains
of black entries $(c_i,e_i)$ with strictly increasing columns,
$1\leq e_i$, tops $t_i=e_i+d_i\leq H$, and $e_{i+1}>t_i$.
Here $d_i$ is the remaining vertical black-run depth at the entry.
The empty chain is allowed. These chains need not be marked-walk realizations.
At levels $N<2$, set $V_\lambda=0$.

For an admissible first entry $(c,e)$, define

$$q=3^{N-2c+2},\quad
r=\operatorname{center}_q(\xi2^{1-e}),\quad d=v_2(r),\quad t=e+d,
\quad N'=N-2c,\quad \eta=(r/2^d)/2\pmod {3^{N'}}.$$

An entry is admissible when $1\leq c\leq\lfloor N/2\rfloor$,
$1\leq e$, $|r|\leq\epsilon q$, and $t\leq H$. Then

$$V_\lambda(N,\xi,H)=
\max\left(0,\max_{(c,e)}
\{d-\lambda+V_\lambda(N',\eta,H-t)\}\right). \tag{B}$$

The terminal frequency is immaterial at levels zero and one.
Every actual stopped chain is in this relaxation. Uniformly in $\xi$,
the probability that such a chain has a top above $4n$ is at most $Ce^{-cn}$.

Suppose in addition that $\epsilon$ satisfies the separated-triangle
white-exit estimate. If a real, nonnegative function $\Lambda$ on **all**
these states satisfies

$$d-\lambda+\Lambda(N',\eta,H-t)\leq\Lambda(N,\xi,H), \tag{B1}$$

and, for fixed $\beta<2,C$ and all sufficiently large $n$,

$$\sup_{3\nmid\xi}\Lambda(n,\xi,4n)\leq\beta n+C, \tag{B2}$$

then the joint size-twisted Fourier hypothesis **(H)** holds.
Recursive states are not restricted by $H\leq4N$.

## Standing and use

**Proved, author-recorded (tier 0).** The
[[theory/models_computation/tao_power_rate/L1154_entry_budget_recurrence/_proof|proof]]
establishes the recurrence and height reduction. Its last implication
adapts [[theory/models_computation/tao_power_rate/L1153_sparse_crossing_mixing_bridge/_index|L1153's predictable-process bridge]]
to the absolute height event; it does not assert that a supersolution exists.
The proof also records the exact entry-conductor identity and the sector where
an elementary non-cancellation condition supplies the desired depth budget.

Finite evidence compares (B) with a separate column dynamic program at small
levels, including odd levels and varying penalties. From the repository root:

    uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L1154_entry_budget_recurrence/evidence/main.py

These integer comparisons test indexing, not the infinite implication or
existence of a potential. No independent review or Lean proof is retained.

## Roadmap

The recurrence and conditional implication have no remaining proof obligation
at author standing. Constructing a supersolution is open.
[[theory/models_computation/tao_power_rate/L1156_finite_profile_potential_obstruction/_index|L1156 excludes a fixed valuation-profile class]],
while the [[research/models_computation/tao_power_rate/_index|research sketch]]
retains full-frequency and probability-weighted alternatives.
