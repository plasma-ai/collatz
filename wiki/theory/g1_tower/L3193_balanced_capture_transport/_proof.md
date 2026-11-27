---
name: theory/g1_tower/L3193_balanced_capture_transport/_proof
desc: Balanced finite-lattice capture has a scale-invariant persistence condition and a separately charged release bound.
tags: []
sources: []
created: 2026-10-26T20:10:00Z
updated: 2026-10-26T20:10:00Z
---

# theory/g1_tower/L3193_balanced_capture_transport/_proof

***

The lattice $L_v$ has covolume $2^v$. A shortest nonzero vector $z$ of
$L_{H-1}$ satisfies $h(z)\le U=\sqrt{2^{H+1}/A}$. Here is the planar
area argument: half of a scaled copy of $C$ has area larger than a
lattice fundamental domain when the scale exceeds $U$. Two points of
that half-copy then have the same residue, so their nonzero difference
belongs to the lattice and the full scaled copy. Decrease the scale to
$U$; discreteness supplies the limiting lattice point.

If $v_2(z_1\rho+z_2)=H-1$, divide by the full coordinate gcd.
An odd common divisor would contradict shortestness. Division by the
two-part preserves the ratio $2^V/h$, and gives a primitive vector
with exact valuation below $H$. Its gain is at least
$2^{H-1}/U=\sqrt{A2^H}/\sqrt8$.

Otherwise $z\in L_H$. It is primitive: division by any odd common
factor preserves membership in $L_{H-1}$, and division by two also
preserves that membership because the valuation is at least $H$.
Either would contradict shortestness. This proves the dichotomy.

Suppose the two captured vectors remain independent in $L_{H_1}$.
Their integer determinant has absolute value at least $2^{H_1}$.
The diamond of their $h_1$-normalizations lies in $C_1$, so

$$
h_1(u)h_1(v)\ge\frac{2^{H_1+1}}{A_1}.
$$

Their capture bounds give the upper bound
$\chi\sqrt{2^{H_0+H_1+2}/(A_0A_1)}$. Comparing and squaring yields
$\chi^2 A_1/A_0\ge2^{H_1-H_0}$. In logarithmic form the necessary
threshold is

$$
\log_2\chi\ge
\frac{H_1-H_0-\log_2(A_1/A_0)}2.
$$

The area ratio has a minus sign in this expression. Also
$C_0/\chi\subset C_1$, proving $\chi\sqrt{A_1/A_0}\ge1$.
If $u$ is released, its exact gain at level one is at least
$2^{H_0}/(\chi h_0(u))$, which is the stated release bound.

Under the strict persistence inequality unreleased consecutive captures
are parallel. Primitive integer vectors on one rational line differ
only by sign. Thus eventual persistence at horizons tending to infinity
gives a fixed primitive vector with $z_1\rho+z_2=0$ in $\mathbb Z_2$.
Its first coordinate is nonzero, since $(0,\pm1)$ cannot lie in $L_H$
for $H\ge1$. Hence $\rho$ is rational.

## Counterexample to the opposite area sign

Let $\rho=0$, $H_0=2$, $H_1=3$, and

$$
h_0(a,b)=|a|+2|b|,\qquad
h_1(a,b)=|a-b/8|+|b|/32.
$$

Then $A_0=1$, $A_1=64$ and $\chi=1$. The shortest vectors of
$L_1$ for $h_0$ and $L_2$ for $h_1$ include, respectively,
$u=(1,0)$ with norm $1$ and $v=(1,8)$ with norm $1/4$.
They are primitive, captured and independent, and $u$ is never released.
Writing $b=2k$ or $4k$ proves these minimum assertions directly.
Moreover $S_0=1/2$ and $S_1=32/5$, below their respective balanced
thresholds $1/\sqrt2$ and $8$. For the second assertion, a $b$ of
valuation $V<3$ has $|a-b/8|\ge2^V/8$ and $|b|\ge2^V$;
$(a,b)=(0,1)$ attains the resulting gain $32/5$.

Replacing the minus area sign by a plus would assert parallelism here.
The counterexample concerns these geometric hypotheses, not a claim
that these particular polygons arise from Collatz carry kernels.

## Limits and controls

The release bound needs its own cofinal growth after division by $\chi$;
persistence alone does not supply it. At an ordinary integer $Y$ with
width $b$, a nonzero captured vector requires
$b\ge\sqrt{A2^H}/\sqrt2$. Below this threshold capture must be on
the actual root line. The lemma classifies this possibility and does
not exclude it. All of these lattice statements apply to the cycle
controls as well; no sign or multiplier-specific contradiction follows.
