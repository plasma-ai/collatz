---
name: theory/models_computation/pair_trace/L6031_center_bridge_height_bound/_proof
desc: "An exact cycle-center bridge has a literal source-height length bound, even with excess odd count."
tags: []
sources: []
created: 2026-10-27T09:30:02Z
updated: 2026-10-27T09:30:02Z
---

# theory/models_computation/pair_trace/L6031_center_bridge_height_bound/_proof

***

Words are chronological. The formal letters are $F_0(x)=x/2$ and
$F_1(x)=(3x+1)/2$, and the word clock is
$A_w=3^{\#1w}/2^{|w|}$. A unit is an integer prime to 3.

Put $A_w=3^{\#1w}/2^{|w|}$. Since $u_i$ fixes $c_i$,

\[
 F_{u_i^k}(z)=c_i+A_{u_i}^k(z-c_i).
\]

Writing $W=u_1^kX$ and $V=u_2^{k'}Y$, the common center image and the
identity $A_V3^{E_3}2^{E_2}=A_W$ prove $F_V(m)=F_W(x)$. Their clock
ratio is $K=A_V/A_W=3^{-E_3}2^{-E_2}$.

Since $c_2$ is integral and $x-c_1$ is a positive integer, the only
possible denominator primes in $m-c_2$ are 2 and 3. This proves the
two exact valuation tests, including negative $E_3$. Unit status is an
additional test: these inequalities alone do not imply $3\nmid m$.

An integer source with an integer formal word endpoint has literal
intermediates and parities. Indeed, the first wrong parity introduces
an odd numerator over 2; every subsequent forward letter strictly
increases its binary denominator exponent. It cannot end at an integer.
The actual plus map keeps the nonpositive integers nonpositive. Thus an
integer predecessor of the positive endpoint is positive.

The integers $x$ and $c_1$ realize the same first $l_1k$ letters, so
$2^{l_1k}\mid x-c_1$. Taking the binary valuation in the source formula
now gives

\[
 v_2(m-c_2)=v_2(x-c_1)+M-l_1k-|X|\ \geq M-|X|.
\]

For the global statement, write $F_V(z)=(3^Pz+C_V)/2^M$. Positive carry
and the common endpoint give, with $\gamma=A_V/A_t$,

\[
 \gamma m=\frac{x_t}{A_t}-\frac{C_V}{2^M A_t}\leq L.
\]

A strict gain has $\gamma>1$, hence $0<m<L$. The positive integer
$m-c_2$ therefore satisfies

\[
 M\leq |X|+v_2(m-c_2)\leq |X|+\log_2(L+|c_2|).
\]

Finally $P\leq M$ implies $A_t<A_V\leq(3/2)^M$. Substitution proves
the displayed endpoint bound. It allows arbitrary donor counts and
period repetitions. It does not exclude early gains, growing tails,
unbounded centers or compositions with rational effective centers.

A run can also be moved into the base state without changing the donor:
$x'=T^{l_1k}(x)$ satisfies $x'-c_1=3^{p_1k}2^{-l_1k}(x-c_1)$.
Substitution preserves the global clock after including the original
prefix clock. This is a change of representation, not a supply theorem.

The affine identity sign-conjugates to the minus map; the positivity
and finite-completion consumer have their stated plus-map domain.
The five-map transplant must use its own centers, valuation at 5 and
full literal guards. No convergence conclusion for either control follows.
