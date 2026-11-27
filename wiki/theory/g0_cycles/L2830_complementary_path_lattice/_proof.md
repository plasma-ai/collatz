---
name: theory/g0_cycles/L2830_complementary_path_lattice/_proof
desc: "Exact itinerary residues, complementary endpoint sums, an interval count and the unit prefix bound."
tags: []
sources: []
created: 2026-10-27T10:00:13Z
updated: 2026-10-27T10:16:05Z
---

# theory/g0_cycles/L2830_complementary_path_lattice/_proof

***

## Exact itinerary residues

Write $E=\sum e_i=a+h$ and $J=\sum f_i=a-h$. Iterating the affine
recurrence along $e$ gives

$$
2^E X=Ax+dB.
$$

The endpoint is an odd integer exactly when
$Ax+dB\equiv2^E\pmod {2^{E+1}}$, equivalently $x\equiv r\pmod L$.
This congruence implies that every intermediate value is an integer:
splitting the numerator at any prefix shows its prefix numerator is
divisible by the corresponding power of two, since the remaining power
of three is odd. Backwards from the odd endpoint, the recurrence forces
each preceding integer to be odd. All prescribed exponents are therefore
exact. Positive initial value and positive forcing give positive values
throughout. This proves sufficiency as well as necessity of the single
full-word congruence. It also shows $r$ is odd and $0<r<L$.

## Complementary ordinary paths

Suppose $x=r+Lk$ and put $y=(S-x)/2^h$. Since $J\ge t\ge1$, we have
$a>h$. Reducing $DS=d(B+C)$ modulo $2^h$, and using that $C$ is a
multiple of $2^h$, gives $S\equiv x\pmod {2^h}$. Thus $y$ is an integer.
Let $X=(Ax+dB)/2^E$ and define $Y=S-2^hX$. Direct substitution yields

$$
3^t y+d\rho(f)=2^J Y.
$$

When $h>0$, $F$ and $S$ are odd, so $Y$ is odd. When $h=0$, $F$ and
$S$ are even, while $X$ is odd, so $Y$ is again odd. Applying the exact
itinerary argument to $f$ proves that $y$ has precisely its required
word, including an odd endpoint. In particular $y$ lies in the unique
residue class modulo $2^{J+1}$ for $f$.

If $0<x<S$, then $y>0$. Moreover

$$
Ax+dB<AS+d(B+C)=2^aS,
$$

so $Y>0$. Hence both paths are positive ordinary paths. Conversely, any
positive pair has $x=r+Lk$ and $0<x<S$. Since $0<r<L$, these inequalities
are equivalent to the bounds on $k$ in the statement. Increasing $k$ by
one decreases $y$ by $L/2^h=2^{a+1}$. This proves the complete lattice
parametrization. The identity $DS=dF$ also follows by eliminating the
endpoints from either proposed sum equality, so no independent sum
condition has been omitted.

## Endpoint-defect form

Let $r_f$ be the least positive starting residue for $f$, and let
$X_e,Y_f$ be the endpoints of the paths starting at $r,r_f$. Define

$$
a_e=r-2^hX_e,\qquad b_f=Y_f-2^hr_f,\qquad
\kappa=\frac{b_f-a_e}{2D}.
$$

The complement of $r$ is congruent to $r_f$ modulo $2^{J+1}$, so
$S-r-2^hr_f$ is a multiple of $2^{a+1}$. Substitution in the affine
endpoint formulas gives

$$
\kappa=\frac{S-r-2^hr_f}{2^{a+1}}\in\mathbb Z.
$$

Writing the two positive starts independently as
$x=r+2^{E+1}k$ and $y=r_f+2^{J+1}l$, with $k,l\ge0$, now gives

$$
2^hk+l=\kappa.
$$

Consequently the number of positive pairs is
$\max(0,\lfloor\kappa/2^h\rfloor+1)$. This retains an integer
endpoint-sum defect, which need not remain zero after deleting initial
letters from the two paths.

## Reversal interval

Set $U_0=x-2^hy=2x-S$ and $U_t=2^hX-Y$. The two affine endpoint
formulas give

$$
U_t=\frac{A(2x-S)+dG}{2^a}.
$$

The product $U_0U_t$ is negative exactly when $x$ lies strictly between
its two roots $b_0,b_1$. Positive pairs also require $0<x<S$, giving
the interval $(\mathrm{lo},\mathrm{hi})$. The number of integers $k$
with $\mathrm{lo}<r+Lk<\mathrm{hi}$ is the claimed ceiling-minus-floor
expression. Since the interval lies in $(0,S)$ and $r$ is the least
positive residue, the positivity bounds on $k$ are automatic. Strict
endpoints correctly exclude zero differences.

For comparison with the existing unit window, put $n=2x-S$,
$M=2^a+A$ and $\delta=y-X$. Direct substitution gives

$$
Mn+dG=-2^{a+h+1}\delta.
$$

Both $y$ and $X$ are odd, so $\delta$ is even. Hence the lattice
also reads $-S<n<S$ and
$Mn\equiv-dG\pmod {2^{a+h+2}}$. At $d=1$ this is exactly
[[theory/g0_cycles/L2127_boundary_residue_window/_index|L2127's window]],
whose symbol $G$ has the opposite sign. The parameter $\kappa$
above is a least-residue sum-matching parameter; it is not the
closing defect $\delta$. In particular $\kappa=0$ need not mean
that the pair closes into a source. The finite continuation ranks
of L2127 apply to nonzero $\delta$ and do not treat a closed source,
where $\delta=0$.

## Prefix recursion and its limit

For a tail residue $r_v\pmod {L_v}$, its possible first odd values are
$r_v+L_vj$. Exactly one $j$ in $\{0,1,2\}$ makes its predecessor
$(2^b(r_v+L_vj)-d)/3$ integral. Adding three to $j$ adds $2^bL_v$
to the predecessor, proving the recursive residue formula. The result
is odd because its numerator and divisor are odd.

At $d=1$, write $u=r_v+L_vj$. Then $1\le u<3L_v$ and $b\ge1$, so

$$
0<\frac{2^bu-1}{3}<2^bL_v.
$$

This is the stated unit property. The same bound holds for forcing
$-1$, with numerator $2^bu+1$, and for multiplier five with positive
unit forcing and five choices of $j$. Thus this prefix bound alone
cannot distinguish the natural control maps or prove a universal
exclusion. No vanishing claim for the reversal count follows here.
