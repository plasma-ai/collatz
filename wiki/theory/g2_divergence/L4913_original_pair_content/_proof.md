---
name: theory/g2_divergence/L4913_original_pair_content/_proof
title: Proof of the original pair content formula
desc: Primewise content accounting and the dyadic-state repetition argument for two actual original prefixes.
tags: []
sources: []
created: 2026-10-28T01:05:00Z
updated: 2026-10-28T01:05:00Z
---

# Proof of the original pair content formula

This is a complete author-recorded proof of
[[theory/g2_divergence/L4913_original_pair_content/_index|L4913's pair formula and nonvanishing statement]].

Put $X_l=T^{N_l}(n)$ and $L=N_j-N_i$. Composing the actual
intervening affine word gives

$$
C_j=3^O C_i+2^{N_i}C,
\qquad 2^L X_j=3^O X_i+C.
$$

The integer coefficients in the statement are exactly those of
$2^{d_+}(3^{s_i}z+C_i)-2^{d_-}(3^{s_j}z+C_j)$. Consequently

$$
E=2^{N_i+d_+}X_i-2^{N_j+d_-}X_j.
$$

Since $O>0$, the two powers in $\Delta$ cannot be equal, and
$\Delta\equiv2^{d_+}\pmod 3$. Thus $v_3(A)=s_i$, while at
every prime other than three the valuation of $A$ is that of
$\Delta$. Subtracting $\Delta C_i$ from $B$ proves

$$
\gcd(A,B)=3^{\min(s_i,v_3(B))}
\gcd\bigl(\Delta,2^{N_i+d_-}C\bigr).
$$

The second gcd is prime to three. Because $3^{s_i}$ divides $An$,
the valuations of $B$ and $E=An+B$, truncated at $s_i$, agree.
This also covers $B=0$ or $E=0$ with the stated convention.

Let $g=\gcd(A,B)>0$. Its odd part is
$3^\rho\gamma$, where $\gamma=\operatorname{oddpart}\gcd(\Delta,C)$.
For $E\ne0$, division by $g$ subtracts $v_2(g)$ from the precision
and divides the coefficient height by $g$. Hence

$$
\frac{2^{v_2(E/g)}}{(|A|+|B|)/g}
=\frac{2^{v_2(E)}3^\rho\gamma}{|A|+|B|}.
$$

No uncomputed image index or formal suffix factor enters this identity.

## Nonvanishing on a divergent positive orbit

If $E=0$, then $X_j=2^{d-L}X_i$. If $d-L\ge0$, the later
state returns to $X_i$ by halvings, giving a cycle. If $d-L=-q<0$,
then $X_i=2^qX_j$, so $q$ actual halvings from $X_i$ reach $X_j$.
The original orbit also reaches $X_j$ after $L$ steps. If $L\ne q$,
a state repeats at distinct times, again giving a cycle. If $L=q$,
all the intervening steps are even, contradicting $O>0$.
Every case contradicts divergence. This uses one deterministic orbit
of positive integers; it is not a statement about arbitrary parity words.

## Useful exact specializations

Write $N_l=t_l+1$, $d=K_j-K_i$ and $\kappa_l=K_l-t_l$. Then

$$
\rho=\min\{s_i,v_3(2^{\kappa_j-\kappa_i}X_i-X_j)\}.
$$

Negative powers of two are three-adic units. For odd $X_i,X_j$ and
unequal $\kappa_i,\kappa_j$, the two dyadic exponents in $E$
are different, giving
$v_2(E)=N_i+\min(d_+,L+d_-)$. For equal $\kappa_i,\kappa_j$,
$d=L$ and $v_2(E)=N_j+v_2(X_i-X_j)$ whenever $E\ne0$.

The nonvanishing argument is specific to two rows. It does not assert
nonvanishing of every signed combination of three or more rows. Nor does
it exclude positive cycles of a control map: actual cycle rows can have
nonzero coefficients and zero evaluation. The retained research account
states these boundaries and their exact witnesses.
