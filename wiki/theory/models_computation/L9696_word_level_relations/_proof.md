---
name: theory/models_computation/L9696_word_level_relations/_proof
title: "Proof of L9696"
desc: "Termwise substitution proves the two-generator identity, and level validity proves the primitive low-complexity classification."
tags: []
sources: []
created: 2026-10-28T13:45:00Z
updated: 2026-10-28T13:45:00Z
---

# Proof of L9696

Let $A_j$ be the exponent sum before letter $j+1$, with $A_0=0$.
The word numerator is $N=\sum_{j<n}3^{n-1-j}2^{A_j}$.
All calculations modulo $D=2^E-3^n>1$ use units 2 and 3.

Put $d=\gcd(n,E)$, $m=n/d$, $e=E/d$, and choose
$\alpha m+\beta e=1$. Direct expansion gives

$$
z=2^e3^{-m},\quad t=2^\alpha3^\beta,\qquad
z^d=1,\quad t^m=2z^{-\beta},\quad t^e=3z^\alpha.
$$

Rotate the word at a minimum of $mA_j-ej$. The resulting values are
nonnegative, including across the old endpoint since the total
discrepancy is zero. Write them as $\rho_j+mk_j$ with
$0\leq\rho_j<m$ and $k_j\geq0$. Since
$\rho_j\equiv-ej\pmod m$ and $\beta e\equiv1\pmod m$,
$\eta_j=(j+\beta\rho_j)/m$ is an integer.

Using $2=t^m z^\beta$ and $3=t^e z^{-\alpha}$ in one numerator term,
then removing $t^{mk_j}$ with the first power relation, gives

$$
3^{n-1-j}2^{A_j}
=t^{e(n-1)}z^{-\alpha(n-1)}
\,2^{k_j}t^{\rho_j}z^{\alpha j+\beta(A_j-k_j)}
=t^{e(n-1)}z^{-\alpha(n-1)}
\,2^{k_j}t^{\rho_j}z^{\eta_j}.
$$

The last equality follows from
$m(A_j-k_j)=ej+\rho_j$. Summation proves the claimed relation.
Its prefactor is a unit. There are d occurrences of each residue
$\rho$, so replacing this relation by a single primitive track would
discard information when $d>1$.

## Primitive levels

When $d=1$, $z=1$, $t^n=2$, $t^E=3$. The discrepancies are distinct
modulo n, and the minimum rotation is unique. They define levels
$k_0=0,k_i\geq0$ on all residues $0\leq i<n$. Let
$P(T)=\sum_i2^{k_i}T^i$. Reducing $(T-1)P(T)$ modulo $T^n-2$ gives

$$
c_0=2^{k_{n-1}+1}-1,\qquad c_i=2^{k_{i-1}}-2^{k_i}\quad(i>0).
$$

If a prime divisor of D divided $t-1$, then $2=t^n=1$ modulo that
prime, impossible. Thus $t-1$ is a unit modulo D.

Write $r=E-n$, so $0<r<n$. The exponent leaving residue $\rho$ is

$$
a=1+\mathbf1_{\rho<r}+k_{(\rho-r)\bmod n}-k_\rho.
$$

This follows by subtracting consecutive discrepancies; validity is
exactly $a\geq1$. The coefficient $c_0$ never vanishes. If it is the
only nonzero coefficient, all levels equal zero. Conversely zero
levels give the upper mechanical word, whose prefixes are
$A_j=\lceil jE/n\rceil$, up to rotation.

If precisely one further coefficient $c_q$ were nonzero, then k would
be zero on $[0,q)$ and a positive constant c on $[q,n)$.
For $q\geq r$, validity at $\rho=q$ would require $k_{q-r}\geq c$,
which fails. For $q<r$, validity at $\rho=r$ would require
$k_0\geq c$, which also fails. Exactly two nonzero coefficients are
therefore impossible.

For the primitive mechanical word, $(t-1)P(t)=1$ modulo D.
Both P and its numerator N are units, proving coprimality.

## Repeated mechanical words

The mechanical word of type $(dm,de)$ repeats that of the primitive
type $(m,e)$ d times. Put $D_0=2^e-3^m$ and let its numerator be
$N_0$. Composing repetitions, or equating their fixed points, gives

$$
N=N_0\frac{D}{D_0},\qquad
\gcd(N,D)=\frac{D}{D_0},\qquad
\delta=\frac{D}{\gcd(N,D)}=D_0.
$$

When $D_0>1$, coprimality of $N_0,D_0$ was just proved; for $D_0=1$
it is automatic. In the slope range under consideration the primitive
base is nonintegral: $D_0=1$ would give $2^e=3^m+1$; modulo eight
excludes this for $e\geq3$, while the smaller exponents cannot satisfy
$m<e<2m$ and positive conductor.

For example $(2,2,1)^2$ has $D=295$, $N=2183=37\cdot59$ and
$\delta=5$. Full-conductor coprimality fails, although the primitive
mechanical numerator 37 is coprime to its conductor 5.
