---
name: theory/g0_cycles/L2338_reversal_unit_conductor_criterion/_proof
desc: "Closed three-adic reset, exact binary clocks, the positive skip-two kernel, and reconstruction of every ordinary phase."
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-11-27T16:34:15Z
---

# theory/g0_cycles/L2338_reversal_unit_conductor_criterion/_proof

Use the notation of the claim. First suppose the closed positive odd
integer paired return exists. At each normal step both coordinates use
the same exponent; at a reversal the old $l$ uses $\ell+H$, the old
$\sigma$ uses $\ell-H$, and the resulting coordinates swap.

## Positivity and the closed reset

The half-return affine map has the form
$l\mapsto a_0\sigma+b_0$, $\sigma\mapsto c_0l+d_0$, with
positive coefficients and $a_0c_0=3^{2t}/2^{2a}<1$.
Thus it has at most one rational fixed pair. Alternatively, the positive
unit construction below produces such a pair, so uniqueness identifies it
with any existing paired return and proves $l>\sigma$ at every cut.
This observation avoids assuming an orientation inequality as an extra
hypothesis. For an actual crossing source the same inequality follows
directly: $1<l/\sigma<B^2$ is preserved, because a normal positive
step pulls the ratio toward one and a reversal replaces the updated ratio
by $B^2$ divided by it.

Write $\Delta=l-\sigma$. The transition identities are

$$\Delta'=\frac{3\Delta}{2^\alpha}\quad\hbox{(normal)},$$

$$\Delta'=\frac{(B^2-1)(3\sigma+1)-3\Delta}
 {2^{\ell+H}}\quad\hbox{(reversal)}.$$

Set $\rho=\nu_3(B^2-1)=1+\nu_3(H)$, using
$B^2=4^H$. Every phase of a closed ordinary cycle is prime to three.
At every transition,

$$\nu_3(\Delta')\ge\min\{\nu_3(\Delta)+1,\rho\}.$$

A minimum below $\rho$ on a finite closed orbit is impossible: its
predecessor would have strictly smaller valuation. Therefore
$\nu_3(\Delta)\ge\rho$ throughout. At a reversal the two terms
in its numerator have valuations exactly $\rho$ and at least
$\rho+1$, so the output valuation is exactly $\rho$.
Normals increase it by one. The same argument works for rational phases
with denominators prime to three.

## The exact binary clock and recurrence

At the end of block $i$, the two literal input numerators have unequal
valuations $\ell_i+H$ and $\ell_i-H$. Their difference consequently
has valuation $\ell_i-H$. Transport through the normal prefix gives
$\nu_2(\Delta_i)=T_i$ at the start of the block. Together with the
reset this gives

$$u_i=\frac{\Delta_i}{3^\rho2^{T_i}}>0,
\qquad u_i\in\mathbb Z,\qquad \gcd(u_i,6)=1.$$

Subtracting the two ordinary block endpoint identities gives

$$B^2\sigma_{i+1}-l_{i+1}=3^{\rho+m_i}u_i.$$

Add this to $\Delta_{i+1}$, and shift the index, to obtain

$$C\sigma_i=2^{T_i}u_i+3^{m_{i-1}}u_{i-1}=:G_i.\tag{1}$$

Substitute (1) into the endpoint identity
$2^{T_i}l_{i+1}=3^{m_i}\sigma_i+R_i$. The result is

$$B^2 2^{T_i+T_{i+1}}u_{i+1}
 =3^{m_i+m_{i-1}}u_{i-1}+CR_i.\tag{2}$$

This derivation uses the same paired return on both sides.

## The unique positive kernel

The equations (2) move from index $i-1$ to $i+1$. Since $r$ is odd,
they form one cycle. Start at vertex zero. At each step, with current
vertex $v$, use the equation with $i=v+1$ and next vertex $v+2$.
Write its coefficients as
$d_j=B^2 2^{T_i+T_{i+1}}$ and $n_j=3^{m_i+m_{i-1}}$.
Initialize $D_0=N_0=1$, $K_0=0$, and accumulate

$$D_{j+1}=d_jD_j,\qquad N_{j+1}=n_jN_j,\qquad
K_{j+1}=n_jK_j+D_jR_i.$$

Then $D_j u_v=N_j u_0+CK_j$. At closure,

$$D_r=2^{2a},\qquad N_r=3^{2t},\qquad
u_0=\frac{CK_r}{2^{2a}-3^{2t}}=\frac{CK}{DM}.\tag{3}$$

All $R_i$ are positive. The denominator is positive by hypothesis,
so (3) and (2) determine a unique positive rational solution.
The same construction from each starting index gives a positive numerator
over the same denominator $DM$.

Both $DM$ and $C$ are prime to six. The first nonzero kernel is an odd
$R_i$; subsequent updates preserve oddness because every $D_j$ for
$j>0$ is even and $n_j$ is odd. Also each kernel update is nonzero
modulo three: $n_j$ is divisible by three, while $D_jR_i$ is not.
Thus every $u_i$ has valuations zero at two and three.

At any other prime, (2) transports a negative valuation unchanged, since
$d_j,n_j$ are units and $CR_i$ is integral. Hence every $u_i$ has
the same reduced denominator, exactly
$DM/\gcd(DM,CK)$. In particular, one unit is integral if and only
if all are, and this occurs exactly when $DM\mid CK$.

## One grid congruence and the converse

Equation (2) also gives the exact identity

$$2^{T_i}G_{i+1}-3^{m_i}G_i
 =C\left(R_i-3^\rho2^{T_i+T_{i+1}}u_{i+1}\right).\tag{4}$$

When the $u_i$ are integers, $C$ is prime to six, so
$G_i\equiv0\pmod C$ propagates to every index.
Assume the divisibility and this one congruence. Define

$$\sigma_i=G_i/C,\qquad
l_i=\sigma_i+3^\rho2^{T_i}u_i.$$

Both coordinates are positive odd integers. They are prime to three,
because $G_i\equiv2^{T_i}u_i\not\equiv0\pmod3$.
Definition (1) also gives
$B^2\sigma_i-l_i=3^{\rho+m_{i-1}}u_{i-1}>0$.
Thus $1<l_i/\sigma_i<B^2$. Using (4) and this last identity,

$$2^{T_i}l_{i+1}=3^{m_i}\sigma_i+R_i,\qquad
2^{A_i+H}\sigma_{i+1}=3^{m_i}l_i+R_i.\tag{5}$$

These are the two ordinary endpoint equations, with total exponents
$A_i-H$ and $A_i+H$. Their words differ only in the terminal
exponent, so they have the same numerator $R_i$.

For clarity, the parity-cylinder converse used here is elementary.
If positive odd $x,y$ satisfy $2^E y=3^m x+R$ for a word of
positive exponents, reducing modulo the first power of two gives an
integer first iterate. If another letter remains, reduction modulo the
next power shows that this iterate is odd, since the tail numerator is
odd. Repeat; the final oddness is that of $y$. Thus every exponent is
exact. Positivity follows at every step from $3x+1>0$.
Apply this separately to the two equations (5). It supplies all interior
ordinary phases, their exact shared normal exponents, and their distinct
terminal exponents. Swapping at each terminal step closes the pair.

The same construction works over odd-denominator rationals before imposing
the integer congruence: the kernel has two- and three-adic unit values,
$\sigma_i=G_i/C$ is positive and a unit at two and three, and (5)
holds. This proves the existence and orientation used in the necessity
argument without assuming integer solvability.

Since the reversal count is odd, following the original coordinate
through two circuits gives an ordinary return of length $2t$ and total
exponent $2a$. Its primitive period may be smaller. The statement neither
shortens the word nor infers primitive rank, minimality, or either residual
gcd guard. For an actual source, $S_i=l_i+B\sigma_i$ and
$W_i=l_i-B\sigma_i$, with the un-oriented difference recovered using
the original reversal tags, belong to this same return.

**Verification record.** Complete author argument. Finite rational controls
check the identities and distinguish the missing ordinary integrality.
There is no independent review or exclusion theorem; the card's `lean:`
field names the kernel formalization of the statement.
