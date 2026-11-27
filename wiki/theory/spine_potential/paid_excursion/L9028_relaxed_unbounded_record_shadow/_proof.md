---
name: theory/spine_potential/paid_excursion/L9028_relaxed_unbounded_record_shadow/_proof
desc: "Author proof of L9028 with its precise domain and controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/paid_excursion/L9028_relaxed_unbounded_record_shadow/_proof

***

Prescribe stage j>=1 as4j odd branches, followed by a balanced
block of length2^j. Reset the balanced block's local coefficient c
to1; prescribe an odd branch when c<2 and an even branch when c>=2.
Throughout the balanced block, 1<=c<3. Its total multiplier exceeds1,
since equality would equate nonzero powers of2 and3. Every global
nonempty prefix therefore has coefficient greater than1.

Put a=3/2. Before the balanced part of stage j the global coefficient
is at least a^(2j(j+1)). Odd branches leave the shifted carry fixed;
an even branch increments it by the reciprocal of its input
coefficient. Thus the entire balanced block adds at most

    2^j/a^(2j(j+1)).

The first term is32/81 and successive term ratios are at most
2/a^8=512/6561. Consequently

    28<=Gamma<=28+(32/81)/(1-512/6561)
              =28+2592/6049<29.

Global lambda tends to infinity. Within stage j,
lambda_u<=3^j a^(2j(j+1)), whereas the elapsed time at the start
of that stage is2j(j-1)+2^j-2. Hence log(lambda_u)/u tends to0.

Let z_j be the even count in the balanced block. Its terminal local
coefficient is less than3. Thus its odd count is less than
2^j log_3(2)+1<2^(j+1)/3+1, and z_j>2^j/3-1. At the start
of the block the complete future shadow is at least

    1+z_j/3>2/3+2^j/9.

These starts are genuine future coefficient minima: all local
balanced coefficients are at least1, and all subsequent boosts and
completed-stage multipliers exceed1. The shadow is therefore
unbounded even on the proposed record subsequence.

The first inputs are27,41,62. The third prescribed odd branch is
not native and produces187/2. Once a state has odd numerator and
denominator2^k with k>=1, either prescribed branch gives odd
numerator and denominator2^(k+1). All later states are distinct,
and they differ from the three initial integers.

Every state in stage j is at least

    h_j=27 a^(2(j-1)j),

because positive affine carry only adds to the homogeneous state.
The number of states through stage j is

    1+2j(j+1)+2^(j+1)-2<=6*2^j.

The last inequality follows directly for j=1,2,3 and then by induction.
Also 2^j<=sqrt(h_j): it holds at j=1 and propagates since
sqrt(h_(j+1)/h_j)=a^(2j)>2. For X>=27 take the last j with
h_j<=X. Later stages contribute no state below X, giving
N(X)<=6 sqrt(X). No state is below27.

This countermodel keeps finite shifted carry, positive distinct states,
the stated sublinear census, and unbounded coefficient
growth. It does not keep ordinary integer parity. It refutes an
inference of bounded record shadow or exponential coefficient growth
from those analytic conditions alone, not either assertion restricted
to actual infinite positive Collatz survivors. Moving finite native
realizers cannot repair the failure at the fixed original27.
