---
name: theory/g0_cycles/L936_uniform_green_branch_convergence/_proof
desc: |
  Divide the Green potential by n^s and telescope its branch fractions
  along a forward orbit. Distinct values incur only polynomial loss,
  while a uniform branch gap would force exponential source mass.
tags: []
sources: []
created: 2026-10-21T12:58:24Z
updated: 2026-10-21T12:58:24Z
---

# theory/g0_cycles/L936_uniform_green_branch_convergence/_proof

***

Put $H_s(n)=V_s(n)/n^s$ and $Z_s=\sum_{z>0,\ z\text{ odd}}z^{-s}<\infty$.
At every nonperiodic positive odd root $n$,
[[theory/g0_cycles/L902_positive_inverse_green_potential/_index|L902's
literal path identity]] and the fact that any source visits $n$ at
most once give

\[
 n^{-s}\le H_s(n)\le Z_s.                              \tag{1}
\]

If $U(x)=y$ with exponent $a$, the incoming branch through $x$ at
$y$ has fraction

\[
 b_s(x,y)=\left(\frac3{2^a}\right)^s\frac{V_s(x)}{V_s(y)}
 =\left(\frac{3x}{3x+1}\right)^s\frac{H_s(x)}{H_s(y)}.
                                                               \tag{2}
\]

It is strictly between zero and one: the numerator is one term of
$T_sV_s(y)=V_s(y)-1$. For a forward segment $x_j=U^j(x_0)$,
multiplication of (2) gives

\[
 H_s(x_m)=H_s(x_0)
   \frac{\prod_{j<m}(1+1/(3x_j))^{-s}}
        {\prod_{j<m}b_s(x_j,x_{j+1})}.                  \tag{3}
\]

If its preterminal values are distinct, their reciprocal sum is at
most the reciprocal sum of the least $m$ positive odd integers.
Consequently, including $m=0$,

\[
 \prod_{j<m}(1+1/(3x_j))^{-s}
 \ge e^{-s/3}(2m+1)^{-s/6}.                             \tag{4}
\]

Indeed, $\ln(1+t)\le t$ and
$\sum_{j=0}^{m-1}(2j+1)^{-1}\le1+\tfrac12\ln(2m+1)$ suffice.

## Infinite distinct orbits

Suppose an orbit is not eventually periodic. All its values are
distinct and nonperiodic. Among its $m$ branch destinations, at most
$|E|$ lie in the finite set $E$. At every other destination the
hypothesis gives $b_s\le\kappa$, while always $b_s<1$. For $m\ge|E|$,
(1), (3) and (4) imply

\[
 Z_s\ge H_s(x_m)\ge
 H_s(x_0)e^{-s/3}(2m+1)^{-s/6}\kappa^{-(m-|E|)}.         \tag{5}
\]

The right side tends to infinity because $0<\kappa<1$. This
contradiction proves eventual periodicity of every positive odd orbit.
No hypothesis about entry into $E$ was used.

## The specified finite set and cycle threshold

Assume now the second set of hypotheses. A nontrivial positive odd
cycle is disjoint from $F$, since every member of $F$ reaches one.
Let its length be $K_0$. Multiplying (2) around this cycle cancels
all $H_s$ factors and gives

\[
 \prod_{x\text{ on the cycle}} b_s(x,U(x))
 =\exp\!\left(-s\sum_x\ln\left(1+\frac1{3x}\right)\right)
 >e^{-sK_0/600000}.                                    \tag{6}
\]

Here every $x\ge200001$, and
$\ln(1+1/(3x))<1/600000$. On the other hand the branch bound
makes the left side at most $\kappa^{K_0}<e^{-sK_0/600000}$,
a contradiction. Thus the only eventual cycle is $\{1\}$. Together
with (5), every positive odd orbit reaches one. Even starts reduce
to odd starts by halving, so this also gives full shortcut convergence.

## Quantitative stopping time

Write $L=-\ln\kappa>0$. Fix a positive odd $z$, and let $t$ be its
first time in $F$. The preceding conclusions make $t$ finite.
If $t\ge1$, put $m=t-1$. The segment from $z$ to $U^m(z)$ has
distinct values outside $F$, and its endpoint is nonperiodic.
Equations (1), (3), (4) give

\[
 Lm\le s\ln z+\ln Z_s+\frac{s}{3}
                  +\frac{s}{6}\ln(2m+1).              \tag{7}
\]

Choose $K>s/L$, and put $\delta=L-s/K>0$. The function
$(s/6)\ln(2m+1)-\delta m$ is bounded above on $m\ge0$, say by
$D$. Then (7) yields

\[
 t=m+1\le K\ln z+1+\frac{K}{s}(\ln Z_s+s/3+D).          \tag{8}
\]

The case $t=0$ is absorbed by increasing the constant if needed.
After entry into $F$, the number of remaining odd steps is bounded
by the maximum of the finitely many verified stopping times on $F$.
This proves $\tau(z)\le K\ln z+B$ with finite $B$.
Finally $\kappa<e^{-s/600000}$ gives $s/L<600000$, so a choice
strictly between these two numbers is allowed.
