---
name: theory/g0_cycles/L2836_joint_defect_terminal_count/_proof
desc: "Joint endpoint defects preserve integer seams and give an exact ternary interval count with at most one unit reversal."
tags: []
sources: []
created: 2026-10-27T13:00:00Z
updated: 2026-10-27T13:00:00Z
---

# theory/g0_cycles/L2836_joint_defect_terminal_count/_proof

[[theory/g0_cycles/L2836_joint_defect_terminal_count/_index|..]]

***

The height relation gives
$\alpha_i=f_i+r_i-r_{i+1}\ge1$. For example, at a sign change from
$h_i\ge0$ to $h_{i+1}<0$, it equals $f_i+h_i\ge1$; the other cases
are immediate. Multiply the two actual path equations by their height
factors and add them. This gives

$$
3S_i+d(2^{\ell_i}+2^{r_i})=2^{\alpha_i}S_{i+1}.
$$

Subtracting the fixed endpoint coordinate $T$ proves the epsilon
recurrence. Subtracting $X$ from the second path proves the delta
recurrence. The same formulas hold with three replaced throughout by
any positive odd multiplier. Both $T$ and $X$ must be retained: dropping
them does not give a closed recurrence on the two defects alone.
$\varepsilon_0=0$ is sum closure; together with $\delta_0=0$ it is
exactly exchanged endpoints. This includes every actual full source.

Unrolling the two halves gives

$$
2^a S_t=A S_0+dF.
$$

Using $S_t=S_0-\varepsilon_0$ proves the quantization identity.
$S_0,S_t$ have the same parity (odd if $h>0$, even if $h=0$), so
$\varepsilon_0$ is even. Since $D$ is odd and coprime to $2^a$,
$D\mid dF$ is equivalent to $2D\mid\varepsilon_0$.
Lifting the two canonical starts changes $S_0$ by
$2^{a+1}(qk+l)$ and changes $S_t$ by $2A(qk+l)$; their difference
gives the claimed lift formula.

Now suppose $\varepsilon_0=0$ and $S=dF/D$ is integral. Solve for
the remaining endpoints and starts in terms of $X$:

$$
Y=S-qX,\qquad x=(PX-dB)/A,\qquad y=(S-x)/q.
$$

The four strict positivity conditions give $I_{\rm pos}$. The roots
of $U_t=2qX-S$ and $U_0=2x-S$ are the two stated endpoints, so their
product is negative exactly in the intervening open interval.

We check all integrality and parity conditions. The first path is
ordinary exactly when $X$ is odd and $PX\equiv dB\pmod A$.
Backward substitution through the suffixes then gives odd integer
intermediate values. Since $DS=dB+dq\rho(f)$ and $a\ge h+1$,

$$
A(S-x)\equiv AS+dB\equiv q\pmod{2q}.
$$

Thus $y$ is an odd integer. Also $Y$ is odd, using the parity of $S$.
Direct substitution gives $2^JY=Ay+d\rho(f)$, so the same exact
itinerary argument gives the full second ordinary path. Positive
initial values and $d>0$ make all forward values positive. Conversely
every ordinary pair satisfies these equations and congruences.

At each suffix insertion the permitted odd endpoint progression splits
into three subprogressions, exactly one of which has the required new
residue modulo $3^{j+1}$. The integers in an open interval $I=(l,u)$
and a progression $R+L\mathbb Z$ number

$$
\max\left(0,\left\lceil\frac{u-R}{L}\right\rceil
 -\left\lfloor\frac{l-R}{L}\right\rfloor-1\right).
$$

The points of the old progression in $I$ are consecutive, giving
$N_{j+1}\le\lceil N_j/3\rceil$. At full length this is the exact
ordinary reversal count.

Finally every positive word $v$ of length $t$ and total $V$ satisfies

$$
0<\frac{\rho(v)}{2^V}
\le\sum_{r=1}^t\frac{3^{r-1}}{2^r}
=\left(\frac32\right)^t-1.
$$

Moreover $C/P=2^{-h}\rho(f)/2^J$. Both $B/P$ and $C/P$ lie between
zero and the displayed upper bound. The interval between the two roots
has length $|dG|/(2P)$, and $I$ is no longer. Dividing this width by
the final spacing $2A$, with the strict open-interval count, proves
the claimed ceiling bound. At $d=1$ it is at most one.

This last ceiling cannot be replaced by a floor. A single residue can
survive $\lceil1/3\rceil=1$ at every insertion. The missing input is a
phase bound excluding that residue from $I$ in the filtered unit
domain, including $\delta_0=0$. The theorem supplies no such bound.
