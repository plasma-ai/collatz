---
name: theory/g0_cycles/L13059_paired_aggregate_run_budget/run_calculus
desc: "Three affine centres give exact run quotients, a positive logarithmic identity, and a centre-jump sum with its full integrality criterion."
tags: []
sources: []
created: 2026-10-30T11:44:00Z
updated: 2026-10-30T11:44:00Z
---

# theory/g0_cycles/L13059_paired_aggregate_run_budget/run_calculus

[[theory/g0_cycles/L13059_paired_aggregate_run_budget/_index|..]]

These are author-recorded identities supporting the open aggregate
budget. They retain the ordinary integer quotients but do not bound the
valuation regenerated across arbitrarily many resets.

## Three centres and junctions

For labels $a=0,1,2$, set

$$\phi_0(z)=z,\qquad\phi_1(z)=5z-1,\qquad\phi_2(z)=17z+5.$$

With $(p_a,q_a)=(4,2),(5,3),(6,4)$, the native block maps satisfy
$\phi_a(F_a(z))=3^{q_a}\phi_a(z)/2^{p_a}$. A homogeneous run of
length $s$ has one quotient $v$:

$$\phi_a(z)=2^{p_as}v,\qquad\phi_a(z')=3^{q_as}v.$$

For an ordinary path with $z\ge1$, $v$ is a positive integer. This
uses every exact block division, not denominator clearing. At a junction
from an $a$-run to a $b$-run, write $\phi_a(z)=m_az+n_a$.
The common state gives

$$m_b3^{q_as}v-m_a2^{p_bs'}v'=\kappa_{ab},
\qquad\kappa_{ab}=m_bn_a-m_an_b.$$

Thus $\kappa_{01}=1$, $\kappa_{02}=-5$, $\kappa_{12}=-42$,
and reversing the subscripts changes the sign. For a cyclic maximal
run, the neighboring unlike runs also force
$v_2(v)<p_a$ and $v_3(v)<q_a$: otherwise the unique native forward
or backward block would again be $a$. Those restrictions require the
corresponding neighbor and are not endpoint conditions on an open path.

Let $c_a=-n_a/m_a$, so the centres are $0,1/5,-5/17$. For a cycle
with all states greater than $1/5$, put
$h_a(z)=\log(\phi_a(z)/(m_az))$. The product of the run multipliers
and the telescoping of the actual state ratios give

$$\varepsilon=A\log2-K\log3
 =\sum_{\text{runs}}\bigl(h_a(z_{\rm start})-h_a(z_{\rm end})\bigr).$$

Every label-one and label-two run contributes positively; label-zero
runs contribute zero. If the cycle minimum is $z_0\ge1$, and $t_a$
is the number of runs of label $a$, then

$$z_0<\frac{5t_2/17+t_1/4}{\varepsilon}.$$

Indeed a label-two term is below $5/(17z_{\rm start})$, and a
label-one term is below $1/(5z_{\rm end}-1)\le1/(4z_0)$.
This bound charges runs separately. It supplies no upper bound on their
number and therefore no aggregate payment.

## Centre-jump sum and ordinary admission

Root a cyclic word at a run boundary. Let its successive run labels and
lengths be $a_j,s_j$, $1\le j\le R$, with $a_{R+1}=a_1$.
Put $B_j=\sum_{i\le j}p_{a_i}s_i$ and
$K_j=\sum_{i\le j}q_{a_i}s_i$. Solving the affine run equations,
or telescoping the change of centre at each junction, gives

$$(z-c_{a_1})(2^A-3^K)
 =\sum_{j=1}^R(c_{a_j}-c_{a_{j+1}})2^{B_j}3^{K-K_j}.$$

For example, multiply the relation
$z_{j+1}-c_{a_{j+1}}=\lambda_j(z_j-c_{a_j})+
(c_{a_j}-c_{a_{j+1}})$ through the remaining suffix multipliers,
sum, and use $z_{R+1}=z_1$; clearing the full denominator gives the
identity above.

Write $D=2^A-3^K>0$, $z=\tau/D$, and multiply the sum by 85.
Its coefficients are in $\{\pm17,\pm25,\pm42\}$, and the resulting
integer $T$ satisfies

$$T=85\tau-85c_{a_1}D.$$

If $d=D/\gcd(\tau,D)$ is the reduced denominator, then
$D\mid T$ is equivalent to $d\mid85$. It does not characterize an
ordinary cycle. The word consisting of label 1 has $D=5$, $\tau=1$,
$T=0$ and fixed point $1/5$. This is a counterexample to that unrestricted
criterion; it is not a counterexample with an expanding run.

The exact ordinary criterion is instead

$$85D\mid T+85c_{a_1}D.$$

Equivalently require $D\mid T$ and
$T/D+85c_{a_1}\equiv0\pmod{85}$. When $\gcd(D,85)=1$, the
first condition alone suffices. Positivity and every native block remain
necessary. For the positive rational periodic point, the intermediate
rotation identity preserves the same odd denominator, so an integer
initial point does propagate to native ordinary integer states.

## Two-run cancellation divisors

For $w=2^s0^t$ put $X=81^s$, $Y=64^s$, $U=16^t$, $V=9^t$.
Then $D=YU-XV$ and

$$17\tau=5V(X-Y).$$

If $g=\gcd(\tau,D)$, the powers of two and three are units modulo
$g$. Thus $g\mid5(X-Y)$, and $D=Y(U-V)-V(X-Y)$ also gives
$g\mid5(U-V)$. Consequently

$$g\mid5\gcd(81^s-64^s,16^t-9^t).$$

For $w=2^s1^t$, replace $U,V$ by $32^t,27^t$. Now

$$85\tau=17D+42V(X-Y)=42Y(U-V)-25D.$$

Since $g$ is prime to six, these two equalities imply

$$g\mid7\gcd(81^s-64^s,32^t-27^t).$$

These are exact bounded-run reductions. They do not bound the gcd for a
word with unboundedly many run types and lengths. No external S-unit
theorem or unexamined exceptional-set claim is a premise here.

The [evidence entry point](evidence/_index.md) checks the centre-jump
identity, the denominator-85 scope and the stated small constants in
both two-run divisibilities. The ordinary aggregate statement remains
open, including the endpoint of exact zero return.
