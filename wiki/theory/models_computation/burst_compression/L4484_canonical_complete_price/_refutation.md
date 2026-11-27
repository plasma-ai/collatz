---
name: theory/models_computation/burst_compression/L4484_canonical_complete_price/_refutation
title: "The canonical line can fail its complete evaluated price: argument"
desc: "A Thue-Morse order-32 witness fails after the entire original denominator and full evaluated gcd are accounted for."
tags: []
sources: []
created: 2026-10-28T04:40:00Z
updated: 2026-10-28T04:40:00Z
---

# The canonical line can fail its complete evaluated price: argument

***

At $n=32$, $M=576$, $s=-16$, the prescribed space has dimension one.
Its primitive integral generator uses coordinates $0,\ldots,48$ and
the equations with indices $-15,\ldots,32$. Exact reconstruction gives

$$E_*=338752,\qquad V_*=559290,\qquad
g=2^{2160}3^{20544},\qquad 2^{563425}<H<2^{563426}.$$

The available primitive precision is $557130$, below the actual height
by between 6295 and 6296 bits. This is a failure of the complete
evaluated price, not merely a large coefficient vector.

The checker reconstructs the integer matrix, verifies its nullity and
all equations, divides the generator by its full content, and computes
the original pair by the following integer recurrence. Set
$e_j=j^2+4j+2C_j$ and

$$S_0=1,\qquad S_j=3^{e_j-e_{j-1}}S_{j-1}
+2^{3\binom j2+3C_j+7j}.$$

Then $S_j=3^{e_j}\sum_{h=0}^j q^{\binom h2+C_h}z^h$, and

$$\begin{aligned}
A&=\sum_{k=0}^{d}r_k2^{k(3M+7)}S_{M-k}
3^{E_*-k(2M+5)-e_{M-k}},\\
B&=\sum_{k=0}^{d}r_k2^{k(3M+7)}3^{E_*-k(2M+5)}.
\end{aligned}$$

Every exponent is nonnegative. For precision it evaluates exact
rational moments until the finite tail sum's valuation lies below the
next term's lower bound; subsequent moments have nonnegative valuation,
so that comparison certifies the infinite remainder's valuation.
The height enclosure and gcd equality are exact integer checks.

This refutes the stated all-order assertion for the specified canonical
algorithm. It does not refute cofinal success, another local vector,
or the terminal odd-class supplier. Enlarging the local space, rather
than declaring the height problem impossible, remains a possible repair.
The fixed Thue-Morse word diagnoses this construction; it is not a
positive ordinary orbit or a counterexample to L528.
