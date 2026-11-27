---
name: theory/models_computation/pair_trace/L7806_source_age_bellman
desc: "Open global source-age renewal demand sufficient for no divergent positive Collatz orbit."
tags: []
sources: []
id: L7806
statement: |
  For every noncyclic positive integer x, the source-age kernel
  f_A of L7804 with A_y=2^y satisfies f_A(Tx)>=g(x)^8 f_A(x).
  Equivalently g(x)^2 d_A(x)<=B_A(x)+(g(x)^2-g(x)^8)f_A(x).
  In particular its only-even-predecessor instances require D_A(x)<=4.
  This is open, is sufficient for L529 using L6000, and is not claimed
  necessary or strictly weaker than L529.
status: open
depends_on: [L7804, L6000]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T08:55:19Z
---

# theory/models_computation/pair_trace/L7806_source_age_bellman

[[theory/models_computation/pair_trace/_index|..]]

***

This assertion is open. No proof, refutation, or verification tier is claimed.


With \(A_y=2^y\), define the functions exactly as in L7804. The
missing statement is

\[
g(x)^2d_A(x)\le B_A(x)+(g(x)^2-g(x)^8)f_A(x)
\quad\text{for every noncyclic positive integer }x.          \tag{D}
\]

Its equivalent Bellman form is \(g(x)^2\Phi_A(Tx)\le\Phi_A(x)\).
Coercivity and finite initial charge of \(\Phi_A\) are proved,
but (D) is established only on the finite domain in L7805. The full
source pair and its age remain in (D); an omitted small source cannot
be charged to a geometric tail over large source labels.

The consumer is exact: on a divergent positive source, L6000 bounds
\(L_m\), while the Bellman inequality would bound
\(\Phi_A(T^m y)/L_m(y)^2\). Coercivity makes that impossible.
This does not exclude positive cycles, and it is not a claim of a
strictly weaker keystone.


**Dependency roles.** [[theory/models_computation/pair_trace/L7804_source_age_transfer/_index|L7804 proves coercivity and the exact equivalent transfer demand]]; [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies the conditional divergent-source contradiction]]. [[theory/models_computation/pair_trace/L7805_source_age_finite_certificate/_index|L7805 proves only the stated finite first test]].

## Verification

Read the statement and its conditional argument with their scope restrictions. The
[[research/spine_potential/reachable_pair_potential/evidence/_index|shared evidence preserves exact finite witnesses and omitted-source bounds]].
From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/reachable_pair_potential/evidence/main.py
```

The executable checks do not establish an infinite Bellman inequality or an
asymptotic no-divergence assertion.

## Roadmap

Prove or refute the displayed source-resolved demand at noncyclic inputs beyond the certified finite envelope. Its sufficiency for no divergence is proved; its necessity for this particular schedule is not proved. The [[research/spine_potential/reachable_pair_potential/proof_sketch|complete sketch locates that open step]].
