---
name: theory/g0_cycles/L7908_literal_absolute_fold_obstruction/_proof
desc: "Absolute folding changes the antiperiodic conductor to D but cannot itself be a literal unit target below total 2t."
tags: []
sources: []
created: 2026-10-27T14:39:01Z
updated: 2026-10-27T14:39:01Z
---

# theory/g0_cycles/L7908_literal_absolute_fold_obstruction/_proof

***

The primitive source has $U_i\ne0$ at every phase. If $H_i>0$,
the two dyadic row valuations differ, so their difference cannot
vanish. If $H_i=0$ and $U_i=0$, two odd source values a half period
apart would coincide, contrary to primitivity. Antiperiodicity then
makes $W=|U|$ positive and periodic and supplies a sign crossing.

Write $\eta_i=\operatorname{sign}(U_i)$. At a noncrossing, multiplying
the signed U recurrence by $\eta_i$ gives
$$f_i=-\eta_i s_i(2^{H_i}-1).$$
At a crossing the forcing opposes the old sign, so $s_i=\eta_i$ and
$$2^{\alpha_i}W_{i+1}=2^{H_i}-1-3W_i,\qquad
f_i=2^{H_i}-1-6W_i.$$
Unrolling the periodic W equation gives $D W_0=\sum c_i f_i$.
The rows and forcings are ordinary since U is ordinary. Ordinary S
has not been used.

Suppose W obeys the literal unit recurrence. Rotate to a crossing,
write $u=W_0>0$, $H=H_0>0$, and use L7907, reversing the U sign
by a half-period shift if necessary. The source cyclic values are
odd in the 2-adics. One normalized row is odd and the other even
at this phase, so their ordinary difference u is odd. The source
crossing and proposed target equations give
$$2^H-1=3u+2^{\alpha_0}W_1,\qquad
2^{\alpha_0}W_1=3u+1.$$
It follows that
$$u=\frac{2^{H-1}-1}{3},\qquad
2^{\alpha_0}W_1=2^{H-1}.$$
Since $W_1$ is a positive integer, it is a power of two. Its odd core
is 1. Dividing the proposed periodic W row by its lowest powers of
two produces an ordinary positive literal unit cycle. Its exponent
$v_i=\alpha_i+\nu_2(W_{i+1})-\nu_2(W_i)$ equals
$\nu_2(3\,\operatorname{odd}(W_i)+1)\ge1$, and its total is a.
A periodic odd cycle containing 1 consists entirely of 1, so all its
letters are 2 and its total is $2t$. This contradicts $a<2t$.

For an ordinary common dyadic rescaling $R_i=2^b W_i$, with integer
b, one has $\operatorname{low}(R_i)=2^b\operatorname{low}(W_i)$.
Dividing its proposed recurrence by $2^b$ reduces to the excluded W
recurrence. No phase-dependent correction is covered by this argument.

The argument uses positive ordinary target rows and deterministic
forward evolution through 1. Its signed U identity is specific to
literal positive unit forcing. The generic operation $U\mapsto|U|$
alone supplies no distinction from other multipliers or signs.
