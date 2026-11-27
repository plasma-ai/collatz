---
name: theory/g0_cycles/L2344_joint_reversal_unit_lattice/_proof
desc: "Reduced modulus, exact binary valuation, joint cocycle and positive unit recurrence."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:30:00Z
---

# theory/g0_cycles/L2344_joint_reversal_unit_lattice/_proof

***

## One oriented source

Use the closed paired return of L2339. At a normal slot of exponent $\alpha$ both original coordinates use $\alpha$; at a reversal they use $\alpha+H,\alpha-H$ and then swap. Put

$$\Delta=l-\sigma>0,\qquad \Gamma=B^2\sigma-l>0,\qquad \Delta+\Gamma=C\sigma.$$

Direct substitution gives

$$\begin{array}{lll}
\text{normal:}&2^\alpha\Delta'=3\Delta,&2^\alpha\Gamma'=3\Gamma+fC,\\
\text{reversal:}&2^{\alpha+H}\Delta'=3\Gamma+fC,&2^{\alpha-H}\Gamma'=3\Delta.
\end{array}$$

At each ordinary phase $\Delta$ is even and $\Gamma=C\sigma-\Delta$ is odd. A block of length $m_i$ and total $A_i$ ends at a reversal, so

$$\Gamma_{i+1}=3^{m_i}\Delta_i/2^{A_i-H}.$$

Its oddness proves the exact valuation $\nu_2(\Delta_i)=T_i=A_i-H$. In particular $\omega_i=\Delta_i/2^{T_i}$ is odd, positive and integral. The terminal exponent is at least $H+1$, so every letter of the reduced word, obtained by subtracting $H$ precisely at reversals, remains positive.

## The combined modulus

Since $r$ is odd, $B^r=-1\pmod{B+1}$ and $B^r=1\pmod{B-1}$. With $a=a_0+rH$ this gives

$$2^a-3^t\equiv-M_0\pmod{B+1},\qquad
2^a+3^t\equiv M_0\pmod{B-1}.$$

The odd numbers $B-1$ and $B+1$ are coprime. Therefore

$$g=\gcd(M_0,B^2-1).$$

Here $C=B^2-1$ includes its three-part; it is not the three-free $C$ used in L2338 and L2339. Because $3\nmid M_0$, the formulas for $g$ agree under either convention.

The identity $\Delta_{i+1}+\Gamma_{i+1}=C\sigma_{i+1}$ gives

$$2^{T_{i+1}}\omega_{i+1}\equiv-3^{m_i}\omega_i\pmod C.$$

Iterate this congruence around all $r$ cuts. Only powers of two are inverted; three need not be invertible modulo $C$. Odd $r$ and $\sum T_i=a_0$ imply

$$M_0\omega_i\equiv0\pmod C.$$

Thus $\Omega=C/\gcd(C,M_0)$ divides every $\omega_i$, for any positive odd forcing $f$.

For forcing one the actual denominators $\delta=\operatorname{den}(S/(B+1))$ and $d=\operatorname{den}(W/(B-1))$ divide $g_D$ and $g_M$, respectively. Their numerator residues follow the same reduced signed linear cocycle: at a reversal $2^H=-1\pmod\delta$ and $2^H=1\pmod d$, so both multipliers become $-3\,2^{-(\alpha-H)}$. At normal slots the multiplier is $3\,2^{-\alpha}$. The product is $-3^t2^{-a_0}=1\pmod{\delta d}$. This statement concerns the homogeneous numerator residues. It does not give an integer lift of the affine reduced signed cycle or cancellation of its remaining denominator.

## Recurrence and phase floors

Define the usual positive affine numerator of a block $\beta=(\beta_0,\ldots,\beta_{m-1})$ by

$$R(\beta)=\sum_{j=0}^{m-1}3^{m-1-j}2^{\beta_0+\cdots+\beta_{j-1}}.$$

Composing the normal laws and terminal reversal gives

$$2^{A_i+H}\Delta_{i+1}=3^{m_i}\Gamma_i+fCR_i.$$

Substitute $\Delta_{i+1}=2^{T_{i+1}}\omega_{i+1}$ and $\Gamma_i=3^{m_{i-1}}\omega_{i-1}$, then divide by $\Omega$. This is the claimed positive recurrence. Stepping by two visits every cut because $r$ is odd. For $f=1$, $\omega_i=3^\rho u_i$ and $C=3^\rho C_{\mathrm{L2339}}$, hence $v_i=K_i/Q$ exactly.

At a phase $s$ normal steps into block $i$, let $\mathrm{rem}$ be the remaining exponent total. Then

$$\Delta_s=3^s2^{\mathrm{rem}-H}\omega_i.$$

The remaining letters include the terminal exponent at least $H+1$, so $\mathrm{rem}-H\ge m_i-s$. Consequently $\Delta_s\ge2^{m_i}\omega_i$. Since $l>\Delta_s$ and $C\sigma=\Delta_s+\Gamma>\Delta_s$, the two strict phase floors follow.

## Controls and scope

All 118 retained positive literal $3x+f$ controls satisfy these identities with their actual forcing. The local transition $(213,35)\mapsto(5,53)$ has $H=3,\alpha=4$ and satisfies both reversal laws after orientation. For a general odd multiplier $p$, replace 3 by $p$ throughout; the reduced gcd and exact binary arguments do not themselves separate the maps. The existence of this integer lattice is therefore not an exclusion theorem. The guarded rational counterexample L2340 has every normalized unit above five and remains outside the actual ordinary conductor.
