---
name: theory/g0_cycles/L2060_constant_height_integral_residue_trap/_proof
desc: "Proof of L2060: A common integral residue traps odd affine returns, including expanding and unequal blocks."
tags: []
sources: []
created: 2026-10-26T13:00:00Z
updated: 2026-10-26T13:00:00Z
---

# theory/g0_cycles/L2060_constant_height_integral_residue_trap/_proof

***

## Integral residue trap

A negative input has positive output. Odd sign parity therefore supplies
a positive-to-positive edge whose endpoint $r$ satisfies $0<r<T<Q$.
It is the only positive representative of the common residue below $Q$.
Its successor, if positive, is again below $T<Q$ and equals $r$.
If the successor were negative, then

$$t_i-\lambda_i r>r-Q,$$

because $(1+\lambda_i)r-t_i<(1+\lambda_i)T-t_i<Q$.
There is no negative integer in that residue class above $r-Q$.
Zero is impossible by oddness. The successor is therefore $r$, and
induction proves the assertion. Substitution forces
$r=t_i/(1+\lambda_i)$ at every edge.

For actual blocks $t_i=cR_i/2^{A_i}$ and
$\lambda_i=3^{n_i}/2^{A_i}$. A common residue modulo $Q=2^E$
is supplied if $E\le\min A_i$ and all $R_i/3^{n_i}$ agree modulo
$Q$. A shared initial normal word with total $E$ suffices, since

$$\frac{R_i}{3^{n_i}}=\sum_{j<n_i}\frac{2^{\alpha_0+\cdots+\alpha_{j-1}}}{3^{j+1}}.$$

Every later term is divisible by $2^E$ in the 2-adic sense. This is a
congruence of the same integral source; it is not a new inverse-conductor
condition. Unequal lengths and totals are allowed. If the fixed values
all agree, the lemma forces constant $U$ but does not by itself exclude
the ordinary sum or reduce the word to a single block.

## Equal normal prefixes

Here every $U_i\equiv C/N\pmod q$. Set $T=C/q$ and write
$A_i=m+b_i$. A positive successor of the selected $r$ is below
$T<q$. A negative successor is at least $T-(N/q)r$, which exceeds
$r-q$ because

$$(1+N/q)r-T<(N/q)T=NC/q^2<q.$$

The trap forces constant $r$ and hence $C=(N+2^{A_i})r$ forces
constant totals. L2057 gives $C<2^{m-n}3^n$. Thus
$9^n\le2^{2m+n}$ implies $C<q^2$ and $NC<q^3$.
Since $m\ge n+H$, a convenient sufficient range is
$(9/8)^n\le4^H$. This works on both sides of $q=N$.

## Two separated runs in a common prefix

Let $r$ count the letters of $P_0,P_1,P_2$, so $r\ge1$ and
$n=j+s+r+1$. Use the two anchors at the starts of the ones-runs.
A normal letter at least two preserves $[0,2c)$, bounds a positive
input by $\max(w,2c)$ and cannot increase a negative magnitude.
A ones-run multiplies by $(3/2)^{\text{length}}$.

Starting at the first anchor with zero, the offset after the second run,
reversal and $P_0$ obeys

$$|\mu|<\max(2B,3(3/2)^s).$$

Before the reversal the image lies in $[0,2c(3/2)^s)$; its positive
part afterward is below $B$, and its negative magnitude below
$3(3/2)^s$. The following $P_0$ has the asserted effect.
Starting at the second anchor with zero instead gives a positive offset
below $2B(3/2)^j$. Applying the equal-sign-edge lemma and each exact
clock yields

$$2^{j+1}<\max(2B,3(3/2)^s),\qquad
2^{s+1}<2B(3/2)^j.$$

With $\theta=\log_2(3/2)<2/3$, either $j<H$ or
$j<\theta(s+1)$, while $s<H+\theta j$. If $j<H$ then
$j+s<8H/3$. Otherwise
$j<(6H+6)/5$, $s<(9H+4)/5$. In all cases $j+s<3H+2$.
Now $m\ge n+H+r$ and $n<3H+r+3$ imply $8m>9n$.
Since $9^4<2^{13}$,

$$9^n<2^{13n/4}<2^{2m+n}.$$

The equal-prefix trap applies. Nonconstant totals are excluded.
Constant totals are outside the exclusion conclusion; using the repeated
one-block case L2050 retains that claim's external qualification.

The congruence and the short real interval both matter. A rational
minimum need not occupy the unique representative; short shared prefixes
need not give a modulus exceeding $T$.
