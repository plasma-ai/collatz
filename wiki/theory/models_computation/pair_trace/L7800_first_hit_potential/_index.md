---
name: theory/models_computation/pair_trace/L7800_first_hit_potential
desc: "An all-source first-hit clock potential satisfies the exact trace Bellman inequality; its coercivity is equivalent to no divergence."
tags: []
sources: []
id: L7800
statement: |
  For the positive shortcut Collatz map T, let tau_x(y), the first hit
  of x from y, be the least m>=0 with T^m(y)=x, let O_x(y) be the number
  of odd inputs among y,...,T^(tau_x(y)-1)(y), and let
  h_x(y)=3^(O_x(y))/2^(tau_x(y)) be its affine clock, or h_x(y)=0 if
  there is no hit.
  For 1<p<=2, F_p(x)=sum_y h_x(y)^p and f_p(x)=F_p(x)/x^p are finite,
  1<=F_p(x)<=zeta(p)x^p, and f_p(Tx)>=g(x)^p f_p(x), where
  g(x)=c(x)x/T(x), c(x)=1/2 for even x and 3/2 for odd x.
  In particular Phi(x)=f_(3/2)(x)^(-1/3) satisfies
  g(x)^2 Phi(Tx)<=Phi(x) and sum_y Phi(y)/y^2<=zeta(3/2).
  Using L6000 at its recorded scope, f_p(x) tends to zero as x tends to
  infinity if and only if every positive orbit is bounded. Thus coercivity
  of this particular Phi is target-equivalent and remains open.
status: proved
tier: 0
lean: Collatz.L7800.claim
depends_on: [L6000]
created: 2026-10-27T00:00:00Z
updated: 2026-11-23T16:45:28Z
---

# theory/models_computation/pair_trace/L7800_first_hit_potential

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7800_first_hit_potential/_proof|_proof]]: Proof of L7800: An all-source first-hit clock potential satisfies the exact trace Bellman inequality; its coercivity is equivalent to no divergence.

***

The [proof](_proof.md) establishes the stated result at author standing.
The declaration named in the `lean:` field, `Collatz.L7800.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide); its Lean proof uses the Lean proof of
L6000. No `Fidelity.lean` pins and no independent whole-statement fidelity
audit of that declaration are retained, so the card stays author-recorded
(tier 0).

**Dependency role.** [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies finite completion on a hypothetical divergent integer orbit]].

## Verification

Read the statement and its proof with their scope restrictions. The
[[research/spine_potential/reachable_pair_potential/evidence/_index|shared evidence preserves exact finite witnesses and omitted-source bounds]].
From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/reachable_pair_potential/evidence/main.py
```

The executable checks do not establish an infinite Bellman inequality or an
asymptotic no-divergence assertion.

## Roadmap

The stated result is proved at tier 0. The global source-age Bellman assertion remains open; this claim does not prove no divergence. The [[research/spine_potential/reachable_pair_potential/proof_sketch|complete sketch locates that open step]].
