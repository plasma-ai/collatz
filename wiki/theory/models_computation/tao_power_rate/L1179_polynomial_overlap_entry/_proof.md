---
name: theory/models_computation/tao_power_rate/L1179_polynomial_overlap_entry/_proof
title: "Proof of L1179"
desc: "An ordinary integer rounding construction creates two deep compatible entries; a central composition count makes their joint occurrence polynomially probable."
tags: []
sources: []
created: 2026-10-24T23:46:32Z
updated: 2026-10-24T23:46:32Z
---

# Proof of L1179

***

Write $\sigma=\log_2 3$. Fix $E\geq7$ and let M grow. Put

$$n=8M,\quad q=3^n,\quad d_1=4M,\quad j_2=M+2,
 \quad N_2=6M-2,\quad q_2=3^{N_2},$$

$$D=\lfloor\log_2 q\rfloor-d_1-E-5,\quad
 g=E+3,\quad d_2=D-g.$$

All depths are positive for sufficiently large M. Let $r_2$ be the
smallest positive odd integer prime to three at least $q_2/2^D$, and set

$$r_1=2^D r_2-q_2,\quad l_1=3+d_1,\quad l_2=l_1+D,
 \quad e_2=l_1+g,\quad \xi=r_1 2^{l_1-1}\pmod q.$$

## Exact black entries

The positive odd integers prime to three have gaps at most four. The
number $q_2/2^D$ is not an integer, so

$$0<r_1<4\cdot2^D\leq q2^{-d_1-E-3}.$$

Both cores are odd and prime to three. In particular the frequency is
primitive. Moreover

$$D-\log_2 q_2=(2\sigma-4)M+O_E(1)\longrightarrow-\infty,$$

so $r_1<q_2$ eventually. These inequalities imply

$$2^{d_1}r_1<\epsilon q/8,\qquad
 2^{d_2}r_2=2^{-g}(q_2+r_1)<\epsilon q_2/4.$$

At $(1,3)$ the centered numerator is exactly $2^{d_1}r_1$, and its
remaining depth is $d_1$. At $(j_2,e_2)$ the identity
$r_1=2^D r_2-q_2$ gives centered numerator $2^{d_2}r_2$ and depth $d_2$.
An odd centered core r at the top has modular half of absolute value
$(3^N-|r|)/2>\epsilon3^N$, so the point immediately above either top is
white. These are the stated tops.

## Disjoint triangles with linear projection overlap

The first triangle has logarithmic size
$s_1=\log(\epsilon q/r_1)>(d_1+3)\log2$. It contains its top-row
columns through

$$1+\left\lfloor\frac{d_1+3}{2\sigma}\right\rfloor.$$

The second triangle based at $(j_2,l_2)$ has size

$$\frac{s_2}{\log2}
 =D-E-\log_2(1+r_1/q_2)>D-E-1.$$

Its lowest real height is

$$l_2-\frac{s_2}{\log2}
 =l_1+E+\log_2(1+r_1/q_2)>l_1.$$

Thus it lies entirely above the first triangle and is disjoint from it.
Its top-row projection starts at $j_2$ and extends more than
$(D-E-1)/(2\sigma)$ columns. For large M this reaches beyond the first
displayed endpoint. The overlap is consequently at least

$$o_M\geq\left\lfloor\frac{4M+3}{2\sigma}\right\rfloor-M
 =\left(\frac2\sigma-1\right)M+O(1).$$

The coefficient is positive since $\sigma<2$. The first triangle starts
at the left boundary of the strip and has a white point immediately above
its top. In the source decomposition it is its maximal component. The
second entry lies above that top, so its component is different; enlarging
the displayed second triangle cannot decrease the projection overlap.

## Probability on the central fiber

In the uniform composition law $A_n=2n$, impose the event $\mathcal E_M$

$$b_1=3,\qquad \sum_{j=2}^{M}b_j=4M-3,\qquad
 b_{M+1}=g,\qquad b_{M+2}=3.$$

The height at column M is $4M=l_1-3$. Since heights increase strictly,
no earlier column after the first entry crosses above $l_1$. The next
pair crosses the top and is unmarked, because $g\geq10$. The following
pair is marked and lands at height $e_2$ in column $j_2$, where it is
black. Thus the first two stopped entries have exactly the claimed data
on every path in $\mathcal E_M$.

There are two internal splits for each pair of sum three and $g-1$ for
the pair of sum g. The middle segment has $2M-2$ positive letters with
sum $4M-3$, and the remaining segment has $6M-4$ positive letters with
sum $12M-g-3$. Therefore

$$\Pr_{n,2n}(\mathcal E_M)=
 \frac{4(g-1)\binom{4M-4}{2M-3}\binom{12M-g-4}{6M-5}}
      {\binom{16M-1}{8M-1}}.$$

Each binomial coefficient has a bounded displacement from its central
index. Stirling's formula gives

$$\Pr_{n,2n}(\mathcal E_M)
 \sim (g-1)2^{-g-5}\sqrt{\frac2{3\pi}}\,M^{-1/2}.$$

The constant is positive for every fixed E. This proves that a bound
$Ce^{-co_M}$ for this local entry event is false for any fixed $C,c>0$.

## Typical local slopes do not remove the event

Fix $1<s'<2$ and $\rho>0$. Under independent geometric letters of mean
two, a fixed block of length ell has mean below $s'$ with probability
at most $e^{-c_0\ell}$, by Chernoff. Choose ell sufficiently large that
this probability is below $\rho/4$. The sliding blocks split into ell
classes of disjoint blocks. Independence within each class and a binomial
Chernoff bound show that the probability that more than a rho fraction
of sliding blocks are bad is $O(e^{-c_1n})$, with constants depending on
$s',\rho,\ell$ and with bounded endpoint errors absorbed.

Conditioning on $A_n=2n$ divides this bound by a quantity comparable to
$n^{-1/2}$, so it remains exponentially small. Subtracting it from the
polynomial probability of $\mathcal E_M$ leaves the same asymptotic
equivalent. Thus the local successor remains polynomially probable with
the required typical-block condition.

## Why the global estimate remains open

The construction has

$$d_1+d_2=\lfloor\sigma n\rfloor-2E-8.$$

It does not spend depth close to the full central height $2n$. Further
white points or further traps after these two entries still require
analysis. The counterexample refutes a local exponential charge per
overlap, not a global exponential lower tail for the total white count.
