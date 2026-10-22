---
name: theory/g2_divergence/L885_signed_lift_parent_continuation
desc: |
  L885: exact 2-adic criteria decide following Farey parents, and exact
  3-adic criteria decide positive parent predecessors, for the same signed
  lift after arbitrary mechanical repetition. Any such adjacent parent
  forces a growing lift on near-critical brackets.
tags: []
sources: []
id: L885
statement: |
  Let u=(A_u,K_u), v=(A_v,K_v) be positive integer coordinates with
  A_i>=K_i>=1 and A_u K_v-A_v K_u=-1. Let w_i be the lower
  mechanical binary word with ones at floor(j A_i/K_i), 0<=j<K_i,
  and let w=w_u w_v=w(A,K), (A,K)=u+v, delta=2^A-3^K,
  c=S(w). For the positive shortcut Collatz map T, suppose x>0
  has actual prefix w^r, r>=1, and the signed integer lift
  y=(delta x-c)/2^(rA) is nonzero. Set X=T^(rA)(x) and d=v_2(y).
  Then X begins with w_u if and only if d>=A_u, and X begins
  with w_v if and only if d=A_v-1. If either parent occurs next,
  |y|>=2^min(A_u,A_v-1). The parity prefix of X agrees with the
  infinite periodic word w^infinity for exactly d bits and differs
  at the next bit. Write c_u=S(w_u), c_v=S(w_v), and let P_i(x)
  mean that some positive integer has actual prefix w_i ending at x.
  Then P_u(x) holds if and only if 2^(A_u)x>c_u and
  y=2^(A_v-1-rA)3^(K_u-1) modulo 3^(K_u); negative exponents
  here mean powers of the unit 2 modulo that power of 3.
  P_v(x) holds if and only if 2^(A_v)x>c_v and 3^(K_v) divides y.
  In particular P_u(x) implies v_3(y)=K_u-1, and P_v(x) implies
  v_3(y)>=K_v. A specified orbit's actual preceding parent implies
  P_i(x); existence of another positive predecessor does not select
  that orbit's past. Along unimodular brackets
  1<=A_u/K_u<log_2(3)<A_v/K_v<=2 with K tending to infinity,
  any preceding or following parent is incompatible with one uniform
  finite bound on |y|, independently of r. This is a conditional
  statement about events with that parent context; maximality of r,
  Div, H2 and NT are not asserted to supply such a context.
status: proved
tier: 0
depends_on: [L884]
created: 2026-10-21T02:00:28Z
updated: 2026-10-21T02:19:38Z
---

# theory/g2_divergence/L885_signed_lift_parent_continuation

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L885_signed_lift_parent_continuation/_proof|_proof]]: Exact Wronskians turn following parents into 2-adic criteria and
positive parent predecessors into 3-adic criteria on the same signed
lift, at every repetition count.

[[theory/g2_divergence/L885_signed_lift_parent_continuation/evidence/_index|evidence/]]: Actual positive finite orbit checks of forward and predecessor criteria,
the exact periodic exit depth and signed-lift bounds, with retained
long realizers and controls of failed local and growing-word recentering.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0; no independent
review. The [proof](_proof.md) uses the exact Wronskians and parent
growth in [[theory/g2_divergence/L884_source_sensitive_inverse_window_floor/_index|L884]],
also tier 0. It derives the actual-prefix and endpoint identities
directly. The rational 2-adic periodic comparison is used only to
compute the finite prefix of the actual endpoint, never to assert
integer realization of an arbitrary infinite parity stream.

**Conventions and scope.** T(x)=(3x+1)/2 at odd x and x/2 at
even x; S(w) is the affine carry. The lift is the displayed signed
integer, not a freely selected modular representative. A maximal r
implies only d<A. It implies neither of the two conditions in the
forward criterion. The 3-adic predecessor tests concern this same lift;
they supply no cross-conductor weld or L568 inventory.

The result supplies a pointwise lift floor at every repetition count,
provided an actual preceding or following parent is proved. It does not imply an
all-address window floor or a recurrence theorem. The
[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/parent_continuation|reblocking analysis]]
retains the exact positive finite counterexamples to unconditional
continuation, cropping and bounded local renewal.

**How to verify.** From the repository root, run:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L885_signed_lift_parent_continuation/evidence/main.py
```

The evidence checks actual positive branch sequences, both conductor
signs, every valuation boundary in the finite grid, and the retained
finite realizers. It does not test a divergent orbit or establish
cofinal continuation from the global hypotheses.

## Roadmap

The stated criterion has no open proof obligation at author standing.
Its use toward the global CARRY joint needs actual such parent-context
events and a uniform signed-lift bound on one common cofinal set.
The [[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/_index|source-cover sketch]]
keeps that obligation separate from L884's short-window family.
