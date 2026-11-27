---
name: theory/models_computation/pair_trace/L1405_future_valuation_obstruction
desc: "Fixed discounted binary and ternary forecasts cannot supply bounded drift for any constant signed linear height correction."
tags: []
sources: []
id: L1405
statement: |
  For the shortcut 3x+1 map, define Q,L,B_theta,C_eta and V as below.
  For every fixed theta,eta in [0,1), finite beta>=0 and real c_1,c_2,
  there is no finite C such that V(Omega_(t+1))-V(Omega_t)<=C for all
  positive adjacent starts n,n+1 and all t>=0. Each V is finite and
  satisfies V>=d^2/2. The conclusion concerns constant parameters, not
  arbitrary state-dependent or time-dependent laws.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T20:45:00Z
updated: 2026-10-24T21:07:24Z
---

# theory/models_computation/pair_trace/L1405_future_valuation_obstruction

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L1405_future_valuation_obstruction/_proof|_proof]]: The ternary reset, an incoming common-odd segment, and a binary revelation impose incompatible signs.

[[theory/models_computation/pair_trace/L1405_future_valuation_obstruction/evidence/_index|evidence/]]: Exact finite anchor, valuation, predictor-enclosure and revelation checks for L1405.

[[theory/models_computation/pair_trace/L1405_future_valuation_obstruction/reset_formulas|reset_formulas]]: Fixed-discount ternary limits, the complete parameter interface, and the empty initial square on a common-odd run.

***

## Definitions

Let T be the shortcut 3x+1 map. On the trajectory of a positive adjacent
start (n,n+1), let X=T^t(n), Y=T^t(n+1), and let d be their odd-count
difference. Set a(x)=v_2(x+1), b(x)=v_3(x+1), kappa=log 2,
lambda=log 3, mu=lambda-kappa, and

~~~text
L=log((X+1)(Y+1)), r=a(X)-a(Y), Q=(d+r)^2+r^2,
B_theta(x)=(1-theta)sum_(j>=0)theta^j a(T^j x)+theta/(1-theta),
C_eta(x)=(1-eta)sum_(j>=0)eta^j b(T^j x),
S_B=B_theta(X)+B_theta(Y), S_C=C_eta(X)+C_eta(Y),
Psi=L+c_1 S_B+c_2 S_C,
V=Q+beta*(max(Psi,0))^2.
~~~

At theta=0 use B_0=a, and at eta=0 use C_0=b. All coefficients and
discounts in the statement are constants, independent of the original
start, time, endpoints, and discrepancy. The series are finite without
assuming convergence, as proved below.

## Standing and significance

Author-recorded proof, tier 0. [The proof](_proof.md) gives three incompatible
constant-coefficient requirements. [The reset formulas](reset_formulas.md)
give the fixed-discount limits, the full parameter-change term, and the
constraints they place on varying coefficients. The latter constraints do
not exclude all varying coefficients or adaptive discounts.

The instantaneous ternary correction in
[[theory/models_computation/pair_trace/L1404_joint_valuation_reset/_index|L1404
pays a common-odd step but loses its budget at an even reset]]. The present
forecast moves that loss earlier in the run; it does not supply the missing
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/_index|late
signed-reset payment on the fixed original annulus]]. These changing-start
counterfamilies refute the stated uniform supplier, not convergence.

## How to verify

Read the proof and its tail estimates. From the repository root, run
`uv run --no-sync python wiki/theory/models_computation/pair_trace/L1405_future_valuation_obstruction/evidence/main.py`.
The exact finite evidence checks the anchor formulas, rational predictor
enclosures, and revelation coordinates. It does not prove the limiting
arguments independently.

## Roadmap

The constant-coefficient exclusion is established at author tier.
State-dependent coefficients and discounts must pay the complete interface
in [the reset formulas](reset_formulas.md); no such arithmetic law is held.
