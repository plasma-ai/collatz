---
name: theory/models_computation/L9693_parametric_native_inverse_descent/_proof
title: "Proof of L9693"
desc: "An affine normalization gives four explicit word rules; a common terminal segment gives strict whole-height comparison; inverse denominators isolate integrality."
tags: []
sources: []
created: 2026-10-28T10:30:00Z
updated: 2026-10-28T10:30:00Z
---

# Proof of L9693

For a positive exponent word u, let $n_u=|u|$, $E_u=\sum u$,
$D_u=2^{E_u}-3^{n_u}$ and

$$
F_u(x)=\frac{3^{n_u}x+N_u}{2^{E_u}},\qquad
N_u=\sum_{j<n_u}3^{n_u-1-j}2^{E_{u,j}}.
$$

Here $E_{u,j}$ is the j-letter prefix sum; concatenation obeys
$F_{uv}=F_v\circ F_u$. A word with $D_u>0$ gives a positive rational
native cycle. All its labels have odd numerator and denominator.
The whole maximum is $\max_i(3x_i+1)$, including every production
before its halvings.

Use the words and coefficients of the statement, and put

$$
S=\sum_{i=0}^{r-2}a^i,\qquad K=a^2c^2S-ac+1>0.
$$

The two state maps have the coefficients in the statement. Their slopes
are positive. States refer to the previous input block, so they return
after one cyclic L/H word, including the LL transition.

## Four word identities and closure

Set $f_A=b/(1-a)<0$ and $\gamma=F_B(f_A)-f_A>0$. The latter is
positive since $c<1$, $d>0$ and $f_A<0$. In the coordinate
$x=f_A+\gamma z$ the A and B maps are $az$ and $cz+1$.
The state maps become

$$
H_0(z)=\frac{Kz}{a^2cS}+\frac1a-\frac1{a^2cS},\qquad
H_1(z)=\frac{Kz}{ac^2S}-\frac1{ac^2S}.
$$

The identity $a^{r-1}=1+(a-1)S$ now gives by substitution

$$
F_{AA}H_0=H_1F_H,\qquad
F_{A^{r-1}BB}H_1=H_0F_L,\qquad
F_{BA}H_1=H_1F_H.
$$

For the remaining rule write $h=a^k$. Since $B=A^kQ$ and $A=PQ$,
the normalized maps of Q and P are

$$
F_Q(z)=\frac ch z+1,\qquad
F_P(z)=\frac{ah}{c}z-\frac hc.
$$

In particular $F_PH_0=a^kH_1$. Also direct substitution gives

$$
H_0F_LH_0^{-1}(z)
=a^rcz+1+c-a^{r-1}c
=F_{PA^{r-1}QB}(z).
$$

Thus all four displayed output words are actual positive words with
$F_{\mathrm{out}}H_s=H_{s'}F_{\mathrm{in}}$.
Multiplying slope identities around the closed state path cancels the
state slopes. Unique factorization of powers of two and three gives
$n_v=n_w$ and $E_v=E_w$. Hence $D_v=D_w>0$.
The affine identities send the fixed point of w to that of v. Positivity
of every image phase follows from its positive word and conductor,
without imposing an extra sign assumption on the state maps.

## Whole-height comparison

Let f be the positive fixed point of $F_H$, whose slope is $ac<1$.
The map $F_A(x)=ax+b$ increases every positive input, so
$F_L(x)>F_H(x)$ for $x>0$.

Every cut of a mixed positive L/H cycle exceeds f. To prove this,
take its minimum cut $m\leq f$ and a predecessor $z\geq m$.
An H predecessor gives $F_H(z)\geq F_H(m)\geq m$, with equality
only if $z=m=f$. An L predecessor gives strictly more than m.
Following the equality case backwards would encounter L, which is
impossible in a mixed cycle. Thus every cut exceeds f. H strictly
decreases each cut. A greatest cut U consequently follows L, say
$U=F_L(x)$ with $x>f$.

For $Z=AQ$, write $C_Z(u)$ for the largest production along Z when
its endpoint is u. Each production is an affine function of u with
positive slope, so $C_Z$ is strictly increasing. In a positive path
$A^jQ$, $j\geq1$, each A begins above the preceding A's input.
The last copy dominates the earlier copies phase by phase. Hence the
whole charge of this block equals $C_Z$ at its endpoint. Both
$L=A^{r+k}Q$ and $H=A^{k+1}Q$ have that form, and therefore

$$
M_w=C_Z(U).
$$

Consider the output on the transition ending at U. Both L output words
have an AQ suffix immediately before their final B. Let V be the cut
just before this final B. Its endpoint is $H_0(U)$, so

$$
V=F_B^{-1}(H_0(U)),\qquad
V-U=\left(\frac{\mu_0}{c}-1\right)(U-F_L(f)),
$$

where

$$
\frac{\mu_0}{c}-1=\frac{1-ac}{a^2c^2S}>0.
$$

The identity follows by substituting $f=F_H(f)$ in the constant term.
Since $U=F_L(x)>F_L(f)$, it yields $V>U$. The image includes every
production of this AQ segment. Consequently

$$
M_v\geq C_Z(V)>C_Z(U)=M_w.
$$

This compares the complete maxima, not only the greatest cuts.

## Exact inverse arithmetic

In the original coordinate the inverses are

$$
G_0(y)=\frac{a^2cSy-bacS(c-1)+bc-dacS+d}{K},
$$

$$
G_1(y)=\frac{ac^2Sy-bac^2S+bc+d}{K}.
$$

Let $C$ be the reduced numerator of the dyadic rational K. Clearing
$2^{rE_A+2E_B}$ gives the explicit integer

$$
\begin{aligned}
C={}&\sum_{i=0}^{r-2}
3^{(i+2)n_A+2n_B}2^{(r-i-2)E_A}\\
&-3^{n_A+n_B}2^{(r-1)E_A+E_B}
+2^{rE_A+2E_B}.
\end{aligned}
$$

Only the last term in the sum is odd. Modulo three only the final
power of two survives. Thus C is odd, coprime to three, and is indeed
the reduced numerator. The same power of two clears the coefficients
in each inverse numerator: $a,b$ have denominators dividing $2^{E_A}$,
and $c,d$ denominators dividing $2^{E_B}$. Each inverse is therefore
an affine integer numerator divided by C.

Suppose the image v is ordinary and a closed inverse parse has been
supplied. Every decoded cut has denominator dividing C. Independently,
its closed positive word expresses it as $N_w/D_w$. Its reduced
denominator therefore divides $\gcd(C,D_w)$. Coprimality is sufficient
for integrality.

More exactly, every phase of a rational native cycle has the same
reduced denominator. Each denominator divides its conductor, which is
coprime to six; multiplication by three, addition of one and division
by a power of two cannot change its odd denominator. Thus one integral
decoded cut is necessary and sufficient for every label to be integral.
The labels are then positive odd integers, and each stated branch
equation forces its exact native valuation.

A parse that closes only after p laps of an ordinary image of type
$(n,E)$ has type $(pn,pE)$. Its sufficient arithmetic test uses
$2^{pE}-3^{pn}$, not $2^E-3^n$: repetition can introduce new prime
factors. Height is unaffected by merely repeating the source cycle.

Finally an ordinary cycle containing one repeats the exponent two, so
has $E=2n$. If the supplied type has $E<2n$, the decoded ordinary cycle
is nonterminal. The argument does not assert ordinary preservation by
the forward maps; for $r>2$ those maps may have other denominator
factors. Nor does it force a closed inverse parse or its integral
residue at primes shared by C and the conductor.
