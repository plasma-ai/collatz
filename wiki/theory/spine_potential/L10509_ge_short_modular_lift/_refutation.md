---
name: theory/spine_potential/L10509_ge_short_modular_lift/_refutation
title: "A proposed linear-height modular lift from full rank \u2014 refutation"
desc: "A period with one changed final digit has full augmented rank modulo five but every height-33 kernel form has coefficient sum zero."
tags: []
sources: []
created: 2026-10-28T22:50:00Z
updated: 2026-10-28T22:50:00Z
---

# A proposed linear-height modular lift from full rank — refutation

***

Take $s=16$, $d=32$, and $a=0110010111111011$. Let $e$ be three
copies of $a$, with only the final digit changed from 1 to 0.
Put $B_{j,i}=a_{(i+j)\bmod16}$ for $0\le i,j<16$.
Its column sum is 11 and its determinant is 1683, nonzero modulo 5.

The following integer vector satisfies $Bv=561e_{15}$:

~~~text
v = [-80,-36,283,118,-190,-366,41,140,
     250,-168,-113,52,173,162,-58,-157].
~~~

Moreover $\gcd(561,v_0,\ldots,v_{15})=1$. These exact identities
show that the least positive $D$ with $DB^{-1}e_{15}$ integral is 561:
an integral multiple $t v/561$ forces $561\mid t$ by Bezout.

For any integral kernel coefficients $c_0,\ldots,c_{32}$ put
$u_i=c_i+c_{i+16}+c_{32}[i=0]$. The unique changed digit appears
only at $(j,i)=(15,32)$, giving

$$
Bu-c_{32}e_{15}=0,\qquad 561\mid c_{32},
\qquad P(1)=\sum_i u_i=\frac{c_{32}}{11}.
$$

Therefore height at most 33 forces $c_{32}=0$ and $P(1)=0$
as an integer. This proves the failure of the claimed small lift.

For completeness the primitive vector

~~~text
[-641,-36,283,118,-190,-366,41,140,250,-168,-113,52,
 173,162,-58,-157,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,561]
~~~

lies in $\ker M$ and has coefficient sum 51 and height 641.
Its nonzero sum modulo 5 proves that the augmented row is independent
of the rows of $M$ modulo 5. The first 16 columns are $B$, so $M$
itself has full row rank. All premises of the refuted claim hold.

This window has singular leading difference Hankel block. It does
not refute a supplier restricted to the normal indices of
[[theory/spine_potential/L10508_ge_difference_coset_escape/_index|the difference-normal construction]],
nor a height bound $32^s$. On this same word, $X^{16}-1$ has height
one, fits all 16 residuals and has $N>0,S\ge0$. Thus sign selection
repairs the obstruction to the coset-only test. Its full positive
source price, retained in the shared evidence, remains unpaid.
