---
name: theory/models_computation/pair_trace/L7809_finite_record_forest
desc: "An exact finite record forest retains source histories and gives a scalar sufficient boundary estimate for no divergence."
tags: []
sources: []
id: L7809
statement: |
  For each positive integer n, let S(n) be its first orbit value greater
  than n, or cemetery if its orbit repeats in [1,n]. Each noncemetery
  edge has exact affine data S(n)=(3^o_n*n+b_n)/2^m_n and clock
  kappa_n=3^o_n/2^m_n. Define P_z(s,t)=sum_y h_z(y)^2 s^y t^R_z(y)
  over original sources for which z is a running record, including y=z.
  Then P_z=s^z+t*sum_(n<z,S(n)=z) kappa_n^2 P_n, with every term
  decidable in finite integer intervals. For z=(3x+1)/2, the complete
  record-clock demand with A_y=2^y is (4/9) times the sum over monomials
  s^y*t^r with y<z of their coefficient times
  A_y/[(A_y+r-1)(A_y+r)].
  Consequently J_z=P_z(1/2,1) satisfies
  J_z=2^(-z)+sum_(n<z,S(n)=z) kappa_n^2 J_n and
  D_R(x)<=(4/9)(J_z-2^(-z)).
  If J_z<=4/3 for every z>=3, record Bellman holds at every noncyclic input,
  L529 follows using L6000, and the original trace from mu_0(y)=1/y^2
  is uniformly tight. The uniform bound is not proved.
status: proved
tier: 0
lean: Collatz.L7809.claim
depends_on: [L7808, L6000, L7800]
created: 2026-10-27T00:00:00Z
updated: 2026-11-24T18:27:42Z
---

# theory/models_computation/pair_trace/L7809_finite_record_forest

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7809_finite_record_forest/_proof|_proof]]: Proof of L7809 at author standing, with the stated hypotheses and limitations.

***

The [proof](_proof.md) establishes the stated result at author standing.
The declaration named in the `lean:` field, `Collatz.L7809.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide); its Lean proof uses the Lean proofs of
L7808, L7800 and L6000. No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the card
stays author-recorded (tier 0).

This recurrence resums full first-exit segments. Its auxiliary weight
\(2^{-y}\) does not change the initial trace measure.
[[theory/models_computation/pair_trace/L7810_exponential_record_boundary/_index|L7810 isolates the unproved uniform scalar bound]].

**Dependency roles.** [[theory/models_computation/pair_trace/L7808_odd_record_clock_transfer/_index|L7808 defines the record-clock demand and proves coercivity and exact transfer]]; [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds completion on each distinct first-record prefix]].

## Verification

Read the statement and its hypotheses. The
[[research/spine_potential/reachable_pair_potential/evidence/_index|shared evidence reconstructs the exact finite inputs and source-tail enclosures]].
From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/reachable_pair_potential/evidence/main.py
```

The executable checks do not establish a global Bellman inequality or an
asymptotic no-divergence statement.

## Roadmap

The stated result is proved at tier 0. No further obligation is claimed for this statement.
The [[research/spine_potential/reachable_pair_potential/proof_sketch|complete sketch identifies the remaining no-divergence input]].
