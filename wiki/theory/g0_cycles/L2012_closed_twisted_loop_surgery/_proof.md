---
name: theory/g0_cycles/L2012_closed_twisted_loop_surgery/_proof
desc: "Use the common source coordinates to identify the complete denominator change under cuts and coupled exchanges."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2012_closed_twisted_loop_surgery/_proof

***

For a signed half-word let $E_i$ be its prefix totals and
$\chi_i$ the sign before its $i$th letter. Set

$$
\rho=\sum_i3^{t-1-i}2^{E_i},\qquad
\rho_s=\sum_i\chi_i3^{t-1-i}2^{E_i},\qquad
z=\frac{k\rho}{D},\quad w=\frac{k\rho_s}{M}.
$$

The common source's oriented inverse pair is

$$
l=\frac{(B+1)z+(B-1)w}{2},\qquad
\sigma=\frac{(B+1)z-(B-1)w}{2B}.                            \tag{1}
$$

These are phases of the positive full exponent word obtained by using
$\alpha_i\pm H$ at reversals and $\alpha_i$ elsewhere, with the sign
flipped at each reversal. Its return denominator is $DM$.
The full positive word ensures positivity and that all phases are
two-adic odd units.

Since $D,M$ are odd and coprime, (1) shows that ordinary integrality
is equivalent to both full conditions

$$
D\mid k(B+1)\rho,\qquad M\mid k(B-1)\rho_s.                 \tag{2}
$$

An integral initial phase propagates to all phases: the recurrence
introduces only powers of two in denominators, while the full return
formula has odd denominator. Thus no inverse phase is omitted.

## Deleting an even return

Let $Z_i=(B+1)z_i=l_i+B\sigma_i$ at the two ends of $P$.
The retained $J$ sends $z_1$ to $z_0$, so

$$
k(B+1)\rho_J=D_J Z_0-3^{t_J}(Z_1-Z_0).                    \tag{3}
$$

The old $Z_i$ are ordinary integers. Because the two endpoints have
the same $w$, equation (1) gives $Z_1-Z_0=2(l_1-l_0)$.
For $D_J>0$, (3) and $\gcd(D_J,6)=1$ make the new sum condition
equivalent to $D_J\mid l_1-l_0$. The unchanged $w$ automatically
satisfies the new difference condition. If $D_J<0$, its positive
numerator gives a negative sum fixed point; $D_J=0$ cannot occur
for positive length and total. This proves the criterion.

A successful cut has primitive full period at most $2t_J<2t$.
Its residual gcd guards are separate obligations. A useful sufficient
condition for preserving them is a return of $z$ modulo one as well:
if $\delta_D=\operatorname{den}(z)>1$, then
$\delta_D\mid D_P$ and hence $\delta_D\mid D_J$.
The actual difference denominator remains unchanged. This residue
condition still does not imply the full divisibility in (3).

## Exchanging two closed loops

For a word $U$, its positive affine map is
$(3^{t_U}z+k\rho_U)/2^{a_U}$. Concatenation gives

$$
\rho_{UV}=3^{t_V}\rho_U+2^{a_U}\rho_V.                      \tag{4}
$$

The two twisted maps for $A,B$ have a common fixed point, so they
commute: after translation to that point they are scalar multipliers.
Thus $X=AB$ and $Y=BA$ have the same twisted affine map, while (4)
gives $d=D_B\rho_A-D_A\rho_B$.

Expanding three blocks using (4) gives

$$
\rho_{YVX}-\rho_{XVY}
=(3^{n+t_V}-2^{a+a_V})d=-D_{XV}d.                          \tag{5}
$$

The full twisted maps still agree, so only the sum condition in (2)
can change. The original integral source makes its new condition
exactly the divisibility in the statement. Also

$$
D_T=2^aD_{XV}+3^{n+t_V}D_X,
$$

and $\gcd(D_{XV},3)=1$, proving the gcd identity. If $d\ne0$ and
both words are integral, $D_T\mid k(B+1)dD_{XV}$. Therefore

$$
D_T\le k(B+1)|d|\,\gcd(D_T,D_{XV})
\le k(B+1)|dD_X|.
$$

## Exact scope controls

At $H=2$, the normal loop $P=(3)$ and the odd loop $Q=(3,1)$
reversed at its first position both fix $-1/5$ before scaling by $k$.
For $PPQ^5$, the minimum clearing forcing is $k=30262465$.
Deleting its first $P$ retains $PQ^5$ with
$D_J=8211461$ and $l_1-l_0=-61684800$, coprime to $D_J$.
All retained phases have denominator $8211461$.
Exchanging a single $PQ$ to $QP$ instead can decrease the real
maximum while leaving denominator eleven. Thus unchanged twisted
data and real descent do not imply ordinary transport.

Conversely put $X=PQ$, $Y=QP$ and $V=PPPQPQQQQP$.
Then $n_T=21$, $a_T=49$, $D_T=562939493068109$,
$D_X=101$, and $d=-48$. At $k=27868291736045$ both complete
sources are positive odd integer cycles, primitive and not rotations
of each other. Their maxima are

$$
93177679123849>93154720872649.
$$

This is a genuine paired integral descent at nonunit forcing.
The original positive numerator has gcd 101 with $D_T$; the stated
$k$ clears the remaining large factor and the paired change preserves
the full residual sum modulus 101. The evidence reconstructs every
inverse phase. This refutes a blanket impossibility of such operations,
but supplies no forcing-one residual source or universal operation.
