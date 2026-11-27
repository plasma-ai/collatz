---
name: theory/g0_cycles/L8681_translated_return_folds/_proof
desc: "Common translated affine charts fold three complete padding languages of the actual four-step return."
created: 2026-10-28T11:35:00Z
updated: 2026-10-28T11:35:00Z
---

# theory/g0_cycles/L8681_translated_return_folds/_proof

The actual $R_B$ edges have $b=(1,2,1,4)$, physical exponent pairs
$(3,1),(1,2),(2,1),(1,5)$, and only the final exchange. They give
$R_B(X)=(81X+83)/256$. Write $P_a=R_BL^a$. Then

$$ P_a(X)=\frac{3^{a+4}(X+1)+2^{a+1}}{2^{a+8}}. $$

For $H(X)=\alpha(X+1)-s$, the target numerator is

$$N_a=81s\,3^a+(258\alpha-256s)2^a.$$

The following words have exactly length $a+4$, sum $a+8$, and
the required numerator. Thus $HP_a=T_{w_a}H$ as an affine identity.

| $a$ | $H=(65X+44)/27$ | $H=(278X-49)/81$ | $H=(155X+26)/81$ |
|---:|---|---|---|
| 0 | — | $3,1,1,3$ | $2,1,4,1$ |
| 1 | $3,2,1,2,1$ | $2,2,1,3,1$ | $1,2,2,3,1$ |
| 2 | $2,1,3,1,2,1$ | $2,1,2,3,1,1$ | $1,1,3,1,3,1$ |
| 3 | $2,2,1,1,1,1,3$ | $2,1,1,4,1,1,1$ | — |
| 4 | — | — | $1,1,1,2,1,4,1,1$ |

Their numerator formulas are respectively
$63\cdot3^a+422\cdot2^a$,
$327\cdot3^a-148\cdot2^a$, and
$129\cdot3^a+86\cdot2^a$.
One chart is used throughout any chosen language, so arbitrary cyclic
concatenations join at the same transformed actual anchors. For
$X\ge1$ their lower bounds are $109/27,229/81,181/81$, all above
one. [[theory/g0_cycles/L8678_localized_return_descent/_index|L8678 makes
the closed localized target an ordinary integer cycle]] of half the
original length.

The original unit supplies a second explanation of anchor integrality.
An incoming integral $P_a$ gives $2^{a+8}X'\equiv2^{a+1}\pmod{81}$,
so $X'\equiv50\pmod{81}$. Closure makes this true at every anchor.
All three displayed charts are integral on that residue class.

The first chart has an exact limitation: at padding zero the greedy
decoder ends with 13 rather than one. At $a\ge4$ its first two
exponents are $2,a-1$, leaving numerator 211 for $a+2$ rows. This
is below $3^{a+2}-2^{a+2}$, so precisely paddings 1,2,3 work.
The other two charts cover the stated alphabets; no unrestricted
alphabet assertion is needed for their descents.

The first chart is also obtained from the whole-return map
$h_0(X)=65(X+1)/48$ by removing the common target suffix
$S=(2,2)$, whose map is $(9y+7)/16$: $H=S^{-1}h_0$.
This is an explicit compatible change of cut. Choosing different
charts independently at neighboring returns would not give such a join.
