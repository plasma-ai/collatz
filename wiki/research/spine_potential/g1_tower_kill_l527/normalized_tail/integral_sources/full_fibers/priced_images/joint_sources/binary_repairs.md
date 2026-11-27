---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/binary_repairs
desc: |
  Common-polynomial, product and equal-value constructions retain their
  exact finite scopes; specialized shift and paid Gaussian failures leave value arithmetic open.
tags: []
sources: []
created: 2026-10-28T10:00:00Z
updated: 2026-10-28T10:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/binary_repairs

***

## Component contacts and product repair

Require one polynomial $B$ with $\deg B,\deg A_i\le D$ and
$B\Phi_i-A_i=O(Z^L)$ for every component of the literal Thue source.
The exact coefficient kernel ranks are:

| D,L | one component | two | four | eight |
| --- | --- | --- | --- | --- |
| 32,56 | 10 | 0 | 0 | 0 |
| 64,112 | 18 | 0 | 0 | 0 |
| 187,264 | 112 | 36 | 0 | 0 |

At the last cut the two-component survivor has exact common precision 286,
full congruence image and positive saving greater than 141 bits. This finite
fact proves no cofinal price bound.

There is an exact refinement obstruction. If every component has at most
one support position below $L$, and each interval
$[D+1-t,L-1-t]$, $0\le t\le D$, contains a support $p$, then its
contact equation isolates the nonzero scalar multiple $c_pB_t$.
Consequently $B=0$. At 32 components this criterion isolates 33,65,188
coefficients at the three cuts. For Thue supports the gaps are
$O(\sqrt D)$, so sufficiently deep refinement has the same obstruction
when $L/D$ stays above one. Changing degrees or contacts is not excluded.

Taking $L=D+\lfloor D/(h+1)\rfloor$ repairs rank in the six tests
with $h=2,4$ and $D=32,64,187$. At $h=2$ the ranks are 15,25,66
and orders 52,97,268. At $h=4$ the ranks are 17,21,44 and orders 45,88,241.
All are full congruence images except the first four-component image,
which has one excess bit. These are feasibility tests only.

For separate positive component pairs, the product construction is

$$
u=u_0u_1,\qquad v=v_0u_1+v_1u_0,
$$

with residual
$(v_0-\alpha_0u_0)u_1+(v_1-\alpha_1u_1)u_0$.
Its guaranteed order is the minimum of the two summand orders; actual
cancellation must be retained. At (64,112) the independently minimizing
component points have guaranteed order 126 but actual order 129 and
positive saving greater than 2 bits. At (187,264) actual order 281 gives
negative saving. Therefore neither a uniform success nor a uniform
failure follows from these two cuts.

Coordinated component choices give retained witnesses with order 127,
odd content 659681 and saving greater than 12 bits at (64,112); and order 284,
odd content 3820595 and saving greater than 16 bits at (187,264). The checker
reconstructs their coefficient lifts and the combined product polynomials.
Their paid prefix factor is included: at clearing degree $2D$, multiply
the product pair of polynomials by $3^k$ to represent precisely the
displayed integer evaluations. The exact witness is sufficient; no
bounded search is treated as a cofinal argument.

The [equal-value projection](_index.md) avoids the product construction
and its extra coordinate price. It supplies exact finite lifts and full
images at relaxed cofinal contacts, while leaving the value bound open.

## Full evaluated content in the Gaussian forms

The [phase-preserving Gaussian calculation](../structural_repairs.md)
has a negative leading graph-price saving for the paired source.
A different test evaluates its integer pair first and cancels the
entire odd gcd. At all nine cuts below $u,v>0$ and $u$ is odd, so
the entire gcd is legally removable. The actual residual is recomputed
for each source; the paired cancellation order is not assumed for Thue.

| j,r | source | gcd(u,v) | actual order | paid saving |
| --- | --- | --- | --- | --- |
| 16,4 | paired | 7 | 346 | negative |
| 16,4 | odd quadratic | 7 | 367 | negative |
| 16,4 | Thue | 7 | 264 | negative |
| 32,9 | paired | 7 | 1085 | negative |
| 32,9 | odd quadratic | 7 | 1085 | negative |
| 32,9 | Thue | 189 | 827 | negative |
| 64,18 | paired | 64141 | 3682 | negative |
| 64,18 | odd quadratic | 4682293 | 3737 | negative |
| 64,18 | Thue | 33 | 2843 | negative |

Full evaluated-content cancellation fails to rescue these rows. No
uniform bound on the gcds, or failure theorem for another auxiliary
family, follows from this finite test.

## Specialized shifts and the correctly rescaled binary identity

[[theory/g1_tower/L3323_specialized_thue_shift_independence/_index|L3323 excludes finite specialized Thue shift closure even with theta corrections]].
For $F_b=\sum_n\epsilon_n4^nZ^{2n^2+bn}$ and
$\Theta_b=\sum_n4^nZ^{2n^2+bn}$, there is no nontrivial rational-function
combination of finitely many $F_b$ equal to a combination of theta
terms and a rational function. The proof groups supports by
$(b\bmod4,8h-b^2)$ and derives eventual periodicity of the Thue signs.

The exact specialized test uses $b=14,16,18,20,22$, coefficient
degrees 0 through 32, and all coefficients in the exponent window 1800
through 5700. The 165 theta columns have rank 120; adjoining 165 twisted
columns raises rank to 285. The theta exceptions are retained, including
$\Theta_b=1+4Z^{b+2}\Theta_{b+4}$.

The binary identity is outside this obstruction. Its exact specialization is

$$
F_b(Z)=\sum_m\epsilon_m16^mZ^{8m^2+2bm}
-4Z^{b+2}\sum_m\epsilon_m16^mZ^{8m^2+(2b+8)m}.
$$

Keeping amplitude 4 in its children is false: at $b=14$, the coefficient
of $Z^{36}$ would be -4 instead of -16. After $R$ descents the amplitude
is $4^{2^R}$, as well as the changed quadratic scale and shifted argument.
Mere descent followed by truncation has the retained negative quadratic
price. A construction of auxiliary forms must price the correctly
changing states and control directions, not just state count or volume.

Formal shift independence does not exclude a rational relation among
the dyadic evaluations. That arithmetic evaluation step, and the
separate actual-H1 transfer, remain open.
