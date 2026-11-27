---
name: theory/models_computation/L9884_joint_halving_reserve
desc: "An explicit rational contrast-square reserve pays 1096 finite inequalities and every parameter in one compatible halving family, while failing other native edges."
tags: []
sources: []
id: L9884
statement: |
  Use the complete machine D, f and transition counts C of L9883. For
  t=(s,d), put Z_t=3 C_(s,d)-sum_e C_(s,e). The 947 positive rational
  coefficients in evidence/assets/reserve.json define, for n>1,
  R(n)=sum c_t C_t(n)+sum lambda_t Z_t(n)^2
       +sum lambda_(q(n),t) Z_t(n)^2+Phi(f(n)), and R(1)=0,
  where Phi is the listed finite nonnegative lookup and is zero elsewhere.
  This function is total and nonnegative on positive integers, and one
  positive integer multiple is natural-valued. It pays the 1096 finite
  edge/block inequalities specified by the retained sources and recipes,
  including the 191-edge packet, by at least their literal native clocks.
  For every integer t>=0, n_t=4*3^(t+38)+2 and m_t=n_t/2 satisfy
  R(n_t)-R(m_t)=2t^2+2t+c, where
  c=25868995703423073361220714798591495388490502195478260321381549/
    12934497851654133546897788310922922613232593626567810966220624>0.
  The same function fails strict payment at 536 -> 268 and on the retained
  native step-32 edge; it is not a global Collatz rank.
status: proved
tier: 0
depends_on: [L9883]
created: 2026-10-28T04:00:00Z
updated: 2026-10-28T09:27:23Z
---

# theory/models_computation/L9884_joint_halving_reserve

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9884_joint_halving_reserve/_proof|_proof]]: Author-recorded argument, with exact scope and remaining limitations.

[[theory/models_computation/L9884_joint_halving_reserve/evidence/_index|evidence/]]: Rational reserve coefficients, native recipes, whole-ray identities and finite periodic diagnostics.

***

The [proof](_proof.md) gives a finite symbolic certificate on one infinite
source/quotient domain. It also exposes the candidate's native failures.
The lower bound and the paired-domain identity are unconditional; global
payment is false for this particular coefficient list.

**Standing: author-recorded, tier 0.** Exact replay is not independent
verification and does not raise the standing of the Collatz target.

**Dependency role.** [[theory/models_computation/L9883_local_feature_circulation/_index|L9883 defines the complete count machine and its literal feature conventions]].

The [[research/models_computation/nonlinear_divisibility_reserves/_index|joint reserve sketch]]
retains this certificate as a complete partial-domain construction and gives
the replacement algebra and its remaining all-input gap.

## Verification

From the repository root:

    uv run --no-sync python wiki/theory/models_computation/L9884_joint_halving_reserve/evidence/main.py

The default reconstructs all native guards and exact rational inequalities,
the paired pump and complete local-lookup coverage, the finite failed-repair
witnesses, all four control cycles, and the separate periodic detection
diagnostic. `--quick` omits only that diagnostic, not any clause of the
displayed reserve statement. No floating point or optimizer is used.

The 947 coefficients, two defining transition tables, 1029 small sources,
191 packet sources, and three native recipes are mathematical inputs. The
earlier coefficient lists are retained solely to check the failure analysis;
their success summaries are not inputs.

## Roadmap

The stated partial certificate and its counterexamples have no remaining
mathematical obligation.
[[theory/models_computation/L9890_bounded_degree_count_obstruction/_index|L9890 excludes global payment by the fixed-machine bounded-degree polynomial algebra]]
at author standing. The whole-target sketch therefore uses growing
height-profile peaks; their compatible all-input even-exit payment remains open.
