---
name: theory/g0_cycles/L2950_minimum_anchored_triangle/_proof
desc: A minimum forces a short nonzero triangle, whose factorization prevents a strict norm certificate.
tags: []
sources: []
created: 2026-10-27T13:24:38Z
updated: 2026-10-27T13:24:38Z
---

# theory/g0_cycles/L2950_minimum_anchored_triangle/_proof


Write the odd-step recurrence as

\[
3x_i+1=2^{a_i}x_{i+1},\qquad a_i\ge1,
\]
with cyclic indices, distinct positive integer labels, and minimum
\(m=x_0\). Set \(N(z)=|z|_\infty|z|_2|z|_3\). A nonzero integer,
or more generally a nonzero element of \(\mathbb Z[1/6]\), has \(N(z)\ge1\).
Every label of an ordinary closed unit-offset orbit is prime to six: it is
odd, and reducing its incoming row modulo three excludes divisibility by three.

The cases \(m=1\) and \(m=3\) give the trivial odd cycle or the descent
\(3\mapsto5\mapsto1\). Thus a nontrivial cycle has \(m\ge5\).
Its first exponent is one, since an exponent at least two sends it below
its minimum. A two-state cycle would have the other exponent \(b\ge2\)
and satisfy \((2^{b+1}-9)m=5\), which gives no \(m\ge5\). An all-one
word has negative fixed point. Thus the following rows are available.

Let \(r\) be the initial run of ones. Since exponent one is equivalent
to the current odd value being three modulo four,

\[
r=v_2(m+1)-1,\qquad x_j+1=(3/2)^j(m+1),\qquad
r\le\log_2(m+1)-1.
\]

Put \(b=a_r\ge2\). For \(r\ge2\), subtracting rows of the matrix
with columns \((1,x_i,x_{i+1})\) gives

\[
\Theta=\frac{2-2^b}{2}(x_{r-1}-x_{r-2})x_{r+1}\ne0
\]

on rows \((r-2,r-1,r)\). The first two transitions have exponent one;
substituting \(3x_r+1=2^b x_{r+1}\) gives exactly the displayed factor.
All four labels are less than \(H=(m+1)^{\log_2 3}\), because the initial
ones increase to \(x_r\), and the \(b\)-step decreases.

For \(r=1\), minimality forces \(a_1=2\): an exponent at least three
would give \(x_2\le(9m+5)/16<m\). Then
\(x_2=(9m+5)/8\). An exponent at least two at \(x_2\) would give
\(x_3\le(27m+23)/32<m\), so \(a_2=1\). Direct row subtraction gives

\[
\Theta=(x_2-m)x_2\ne0
\]

on rows \((0,1,2)\). Here \(x_3<9(m+1)/4\le H\), since
\(m+1\ge6\) and \(6^{\log_2(3)-1}>9/4\).

Subtract the first row from the other two in either triangle. Its two
products of coordinate differences are each bounded by \(H^2\), proving
\(0<|\Theta|\le2H^2\). On the other hand, the factorizations have a
positive ordinary label as a factor, of norm equal to that label and at least
\(m\). The remaining nonzero integer factors have norm at least one.
Consequently \(N(\Theta)\ge m\).

This uses ordinary integrality in the formula for the initial run, the norm
floor for gaps, and the fact that a closed positive label is prime to three.
It supplies nonzero selection and height together, but selects a family that
cannot yield a norm below one. No minimum estimate from another claim is used.

For comparison, every primitive cyclic sequence of distinct real labels of
length at least three has some nonzero triangle with these columns. If all
were zero, the points \((x_i,x_{i+1})\) would lie on a line, giving one affine
map permuting a finite ordered set. An increasing such map is the identity;
a decreasing one has square the identity. Its primitive period is at most two.
The same argument applies if all cyclic consecutive triples were zero,
because overlapping pairs determine the same line. This rank fact supplies
no useful norm bound.

**Verification scope.** The evidence checks the displayed formulas on 11,182
ordinary local minimum windows with odd \(33\le m<100000\). The general proof
above is not based on that enumeration. On the retained 306-state rational
control the selected relative rows are \((3,4,5)\), with an initial run of five
ones; its norm is approximately \(184416.1074\).
