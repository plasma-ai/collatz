---
name: theory/models_computation/tao_power_rate/L1156_finite_profile_potential_obstruction
title: "L1156: fixed valuation profiles cannot support the entry potential"
desc: "Three separate first-entry transitions with identical finite profiles force initial potential at least 4n-O(1)."
tags: []
sources: []
id: "L1156"
statement: "Fix epsilon in (0,1/100), integer K >= 0, lambda >= 0, and c0 in R. A real nonnegative function Lambda(N,xi,H)=A(N,H,(v2(bar xi+k 3^N)) for |k|<=K)+c0 log_2|bar xi| satisfying every Bellman supersolution inequality (B1) of L1154 cannot satisfy Lambda(n,xi,4n)<=beta n+C uniformly with beta<4. The same conclusion holds with a uniformly bounded correction and with any fixed number of low binary and ternary digits adjoined to the profile."
status: "proved"
tier: 0
depends_on: ["L1154"]
created: "2026-10-24T13:04:26Z"
updated: 2026-10-24T13:14:24Z
---

# L1156: fixed valuation profiles cannot support the entry potential

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L1156_finite_profile_potential_obstruction/_proof|_proof]]: Three separate first-entry transitions with identical finite profiles force initial potential at least 4n-O(1).

[[theory/models_computation/tao_power_rate/L1156_finite_profile_potential_obstruction/evidence/_index|evidence/]]: Finite exact transition and profile checks, with deliberately different intermediate frequencies.

***

## Statement

Fix $0<\epsilon<1/100$, an integer $K\geq0$, and constants
$\lambda\geq0,\ c_0\in\mathbb R$. For the centered representative
$\bar\xi$ of a primitive frequency at level $N$, set

$$\mathbf b_K(N,\xi)=
\bigl(v_2(\bar\xi+k3^N)\bigr)_{-K\leq k\leq K}.$$

Let $A$ be any real-valued function of its displayed arguments. A
nonnegative potential of the form

$$\Lambda(N,\xi,H)=A(N,H,\mathbf b_K(N,\xi))
                    +c_0\log_2|\bar\xi| \tag{P}$$

that satisfies every supersolution inequality (B1) of
[[theory/models_computation/tao_power_rate/L1154_entry_budget_recurrence/_index|L1154's entry recurrence]]
cannot satisfy
$\sup_\xi\Lambda(n,\xi,4n)\leq\beta n+C$ with $\beta<4$.
The same conclusion holds after adding a uniformly bounded correction to
(P), or adjoining any fixed number of low binary and ternary digits of
$\bar\xi$ to the arguments of $A$.

The restriction is on frequency information, not on the dependence on
$N,H$: that dependence is arbitrary. The logarithmic coefficient $c_0$
is fixed. The theorem does not cover precision increasing with $N$ or
arbitrary dependence on the full normalized real residue.

## Standing and evidence

**Proved, author-recorded (tier 0).**
The [[theory/models_computation/tao_power_rate/L1156_finite_profile_potential_obstruction/_proof|proof]]
uses three separate admissible first-entry transitions. Their profiles
match, so a potential of form (P) cannot distinguish their intermediate
frequencies up to a bounded error. **The transitions do not form one
actual stopped chain.** This is not a refutation of the sparse-chain budget.

From the repository root:

    uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L1156_finite_profile_potential_obstruction/evidence/main.py

The checker verifies separate transitions and exact profile equalities for
$K=0,2,8,16$, with and without additional fixed ternary digits. It does not
test an infinite family or infer an attained common-frequency chain depth.
No independent review or Lean proof is retained.

## Roadmap

The obstruction has no remaining mathematical obligation at author standing.
A useful repair must keep more frequency information. The
[[research/models_computation/tao_power_rate/_index|research sketch]]
retains the full-frequency recurrence and a stochastic alternative.
