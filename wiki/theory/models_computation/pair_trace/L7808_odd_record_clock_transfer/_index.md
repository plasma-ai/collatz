---
name: theory/models_computation/pair_trace/L7808_odd_record_clock_transfer
desc: "Odd and record clocks give coercive source potentials, free even edges and exact finite-source boundary demands."
tags: []
sources: []
id: L7808
statement: |
  For the positive shortcut map, let h_x(y) be the full clock of the first
  hit of x from y, O_x(y) its odd count, R_x(y) its strict running-record
  count, and m_x(y) its maximum. Fix a=O or a=R. For each source let
  q_y(0)=1, q_y be nonnegative and nonincreasing, and q_y(j)->0.
  Then f_a(x)=x^(-2) sum_(y hits x) h_x(y)^2 q_y(a_x(y)) satisfies
  x^(-2)<=f_a(x)<=zeta(2), f_a(x)->0, and
  sum_y f_a(y)^(-1/4)/y^2<=zeta(3/2).
  At noncyclic x, z=Tx, set rho=1_(x odd) for a=O and
  rho=1_(z>m_x(y)) for a=R. Put
  d_a(x)=x^(-2) sum h_x(y)^2(q_y(a_x(y))-q_y(a_x(y)+rho)).
  Then f_a(z)=g(x)^2(f_a(x)-d_a(x))+B_a(x), where B_a is the
  contribution at z from sources never hitting x. Even edges have d_a=0.
  At odd noncyclic x, x^2 B_a(x)/g(x)^2>=16/27. If z is noncyclic,
  B_a(x)=z^(-2)+f_a(3x+1); this equality is not asserted for cyclic z.
  The Bellman inequality f_a(z)>=g(x)^8 f_a(x) is equivalent to
  x^2 d_a(x)<=x^2 B_a(x)/g(x)^2+(1-g(x)^6)x^2 f_a(x).
  For q_y(j)=2^y/(2^y+j), it holds at every noncyclic x<2^200000
  by an exact finite source-height certificate and analytic source bound.
  No global Bellman inequality is established.
status: proved
tier: 0
lean: Collatz.L7808.claim
depends_on: [L7800]
created: 2026-10-27T00:00:00Z
updated: 2026-11-23T20:33:20Z
---

# theory/models_computation/pair_trace/L7808_odd_record_clock_transfer

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7808_odd_record_clock_transfer/_proof|_proof]]: Proof of L7808 at author standing, with the stated hypotheses and limitations.

***

The [proof](_proof.md) establishes the stated result at author standing.
The declaration named in the `lean:` field, `Collatz.L7808.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide); its Lean proof uses the Lean proof of
L7800, and carries the finite source-height certificate below `2^200000` as a
kernel-checked computation over the sources `3 <= y < 200000`. No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the card stays author-recorded (tier 0).

The clock changes the observable, while the propagated trace retains its
original weights \(1/y^2\). For the record clock the entire age demand
on \(x\to z\) comes from sources \(y<z\) whose first exit from
\([1,z)\) is exactly \(z\). It is a finite, fully guarded sum.
The finite envelope is a computationally supported corollary; transfer
and coercivity do not assume global orbit completion.

**Dependency roles.** [[theory/models_computation/pair_trace/L7800_first_hit_potential/_index|L7800 supplies positive-carry source domination]].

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
