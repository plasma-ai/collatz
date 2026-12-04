---
name: research/models_computation/moving_scale_hubs/residue_forcing
title: Exact residue forcing and the unresolved mean discrepancy
desc: Boundary roots and a missing ternary digit prevent finite residue closure; an exact Poisson equation has logarithmic oscillation stability but leaves the actual mean price open.
created: 2026-10-28T03:20:00Z
updated: 2026-10-28T03:20:00Z
---

# Exact residue forcing and the unresolved mean discrepancy

The target remains boundedness of every positive integer Collatz orbit.
The [[research/models_computation/moving_scale_hubs/fractional_potential|fractional whole-target sketch]]
has two open uniform inputs: return coalescence and original-cohort
discrepancy. The identities below retain actual source integers and do not
establish either input. All proofs and computations are author-recorded.

## Actual components and the boundary correction

Use the shortcut map \(T(n)=n/2\) for even \(n\), and
\(T(n)=(3n+c)/2\) for odd \(n\), with \(c\in\{1,-1\}\).
Fix integer \(A\ge2\), \(B=2A\), and \(H\ge B\). A component
\(f\) consists of all original sources \(1\le n<B\) with one
specified nonzero first exit at height \(H\). Its old and new masses
are \(L=\#(f\cap[1,A))\), \(N=\#(f\cap[A,B))\).
Put \(m=L+N\) and \(u=2N-L\).

Every odd member and all its doubles below \(B\) belong to the same
component. For odd counts \(o_k\) in shells
\(I_{-1}=[A,B)\), \(I_k=[A/2^{k+1},A/2^k)\), \(k\ge0\),
the complete doubling rays give
\[
 N=\sum_{k\ge-1}o_k,\qquad
 L=\sum_{k\ge0}(k+1)o_k,\qquad
 u=2o_{-1}+\sum_{k\ge0}(1-k)o_k.
\]
The infinite formal profile \(o_k=o_{-1}(2/3)^{k+1}\) centers this
last expression, but it is not a law of a finite integer component.

Let \(r\) count odd members with \(T(n)\ge B\), and let \(R\)
count members having a positive odd inverse below \(B\). Then
\[
 N=R+r,\qquad \delta=3R-m,\qquad u=\delta+3r.
\]
For the plus map, the component at \(A=512,H=1024\) with exit 1079
contains 719 but not its image 1079. Therefore membership of an odd
source cannot be equated with membership of its image in the restricted
original-source set. It has 85 odd members, 84 internal odd inverses
and one boundary root. At subsequent heights the roots can merge:

| Height | Exit | \(L\) | \(N\) | \(R\) | \(r\) | \(\delta\) | \(u\) |
|---|---|---|---|---|---|---|---|
| 1024 | 1079 | 141 | 85 | 84 | 1 | 26 | 29 |
| 2048 | 2429 | 159 | 148 | 112 | 36 | 29 | 137 |
| 4096 | 4616 | 171 | 190 | 131 | 59 | 32 | 209 |

These are distinct initial integers, not multiple visits or independent
word samples. The root price is addressed by the
[[research/models_computation/moving_scale_hubs/root_first_dip|complete first-dip decomposition]].

## Exact interval hierarchy and the missing digit

For \(M=3^d,d\ge1\), write \(C_{M,r}(I)=\#\{n\in f\cap I:
n\equiv r\pmod M\}\), where \(I\subset[1,B)\) is half-open.
Set \(J_I=(3I+c)/2\), \(s_r=(3r+c)/2\pmod{3M}\), and let
\(\beta_{M,r}(I)\) count boundary roots in \(I\) with residue \(r\).
All modular divisions by 2 use its inverse. Splitting even and odd sources
gives exactly
\[
 C_{M,r}(I)=C_{M,r/2}(I/2)
   +C_{3M,s_r}(J_I\cap[1,B))+\beta_{M,r}(I).             \tag{1}
\]
For example \(x\in J_{[a,b)}\) means \(3a+c\le2x<3b+c\);
rounding the endpoints would change the count.

The coarse approximation to the second term has defect
\[
 \eta_{M,r}(J)=C_{3M,s_r}(J)-\tfrac13 C_{M,s_r\bmod M}(J).
\]
Its sum over \(r\) is zero: the fine residues cover the eligible
class modulo 3 once, and each eligible coarse class occurs three times.
This zero sum does not bound its fractional price after conditioning on
one component. Odd inversion needs one more ternary digit. Within the
actual exit-1079 component, parents 71 and 107 have equal residues modulo
9 but children 47 and 71 do not; parents 71 and 125 have equal residues
modulo 27 but children 47 and 83 do not. Each pair is in a common shell.
Thus exact closure on these fixed coarse cells is false.

The [[../library/krasikov_lagarias_2003_bounds_difference_inequalities/_index|Krasikov--Lagarias lower inequalities]] use infima over
target residue classes and minima over lifts. They are not equalities for
this selected component and supply no spectral estimate for (1). The
qualified floor interface retained in the whole-target sketch is unchanged.

## Full-box Poisson equation and its mean

Let \(x_r=C_{M,r}([1,B))\), \(\ell_r=C_{M,r}([1,A))\), and
\(\beta_r=\beta_{M,r}([1,B))\). Define operators on residue vectors by
\[
 (Ez)_r=z_{r/2},\qquad (Oz)_r=z_{(3r+c)/2},\qquad
 \eta_r=C_{3M,s_r}([1,B))-(Ox)_r/3.
\]
Every internal admissible odd inverse is positive and below \(B\).
The even-source correspondence is with sources below \(A\). Consequently
\[
 x=E\ell+\tfrac13 Ox+\eta+\beta.
\]
With \(v=2x-3\ell\), this becomes
\[
 (I-K)x=b,\qquad K=\tfrac23E+\tfrac13O,\qquad
 b=\beta+\eta-\tfrac13Ev.                              \tag{2}
\]

To bound this operator, apply the same random sequence of its two affine
maps to two residues. After \(n\) steps with \(o\) odd-map choices,
their difference is multiplied by \(3^o/2^n\) modulo \(3^d\).
They coincide once \(o\ge d\). The Dobrushin coefficient therefore
satisfies \(\tau(K^n)\le\Pr\{\operatorname{Bin}(n,1/3)<d\}\).
Summing this tail gives the mean waiting time for \(d\) successes, namely
\(3d\). Finite-state stationarity and this coupling yield a unique
stationary probability \(\pi\), convergence \(K^nx\to(\pi x)\mathbf1\),
and the telescoping resolvent
\[
 \pi b=0,\qquad x-(\pi x)\mathbf1=\sum_{n\ge0}K^nb,
 \qquad \operatorname{osc}(x)\le3d\operatorname{osc}(b). \tag{3}
\]
The randomness here proves a finite matrix bound, not a law for integer
orbits. At \(d=O(\log A)\) this norm costs only a logarithm. The forcing
still contains \(v\), the unknown cohort discrepancy.

Since \(u=\sum_r v_r\), put \(v_0=v-(u/M)\mathbf1\).
Projecting (2) onto stationarity gives
\[
 u=3M\pi\beta+3M\pi\eta-M\pi Ev_0.                    \tag{4}
\]
Every term and its factor \(M\) remains. For the plus exit-1079
component at \(A=512,H=1024,M=9\),
\[
 \pi(\beta+\eta)=127/133\ne0,\qquad
 u=891/133+2538/133+428/133=29.
\]
Thus omitting \(-Ev/3\) from (2) is incompatible on actual sources.
The analogous three terms at \(H=2048\), exit 2429, are
\(87966/665,11538/665,-8399/665\), summing to 137; at \(H=4096\),
exit 4616, they are \(142236/665,8559/665,-2362/133\), summing to 209.

There is also a purely algebraic limitation. The nonnegative integer
vectors \(x=3h\mathbf1,\ell=h\mathbf1,\beta=h\mathbf1\), with
all fine counts equal to \(h\), satisfy (2) with \(b=0\) and zero
oscillation, but \(u=3hM\). This is an abstract vector countermodel,
not asserted to be realizable by a first-exit component. It refutes only
a mean bound from the vector equation and oscillation estimate alone.

## Surrogate spectra, precision and controls

The linear-density interior surrogate is \(P=(E+O)/2\), not the
full-box \(K\). Its analogous resolvent bound is \(2d\). For fixed
\(M\), coupling gives nonconstant spectral radius at most \(1/2\).
At \(M=9\) its exact characteristic polynomial is
\[
 \frac{(z-1)(2z-1)^2(2z+1)^2(4z^2-2z+1)(4z^2+2z+1)}{256}.
\]
The two ternary signs are conjugate under \(r\mapsto-r\). The same
coupling proof for multiplier 5 gives the same spectral bound modulo
\(5^d\). A surrogate gap therefore supplies no control-map separator.

A precision-independent exponential mixing prefactor is false. For any
\(n\ge1\), use modulus \(3^{2n+1}\) and initial residues 0 and
\(3^n\). After multiplying all \(n\)-step outputs by \(2^n\),
the first support has numerators \(b\in[0,3^n)\); the second has
\(3^o3^n+b\in[3^n,3^{2n}+3^n)\). The bound on \(b\) follows
inductively from \(b_{k+1}=b_k\) or \(3b_k+2^k\), with
\(b_k\le3^k-2^k\). No numerator wraps modulo \(3^{2n+1}\), so the
supports are disjoint and \(\tau(P^n)=1\). This uses zero only as an
abstract residue state. It is compatible with the precision-dependent
bound (3).

Even a proposed pointwise estimate
\(|u_f|\le C_dD_{d,f}+C2^{-\gamma d}m_f\) leaves a fractional
remainder \(O(2^{-p\gamma d}A^p)\). For \(p=5/3\), paying that
bound linearly requires \(d\ge(2/(5\gamma))\log_2 A+O(1)\), plus
control of \(C_d\) and the actual discrepancy price at growing precision.
Fixed mod-9 and mod-27 experiments do not supply those quantifiers.

For \(5x+1\) the full-box operator with the same cohort centering is
\(K_5=(2/3)E+(1/5)O\), of row sum \(13/15\). Its inverse has
sup-norm at most \(15/2\). Thus even stronger contraction on this
control leaves the unknown source forcing. The literal plus inverse,
positive root assignments and boxed predecessor floor must do separating
work in any successful uniform argument; none is established here.

## Remaining prices and evidence

The exact comparison
\[
 Z_A\le2^{p-1}\left(\sum_{j,f}t^j|\delta_f|^p
                  +3^p\sum_{j,f}t^jr_f^p\right)
\]
is sufficient only; it can lose useful cancellation. Likewise pricing the
three terms of (4) separately needs all their dimension factors. Neither
their uniform price nor the separate old-source return bank is bounded
by (3). The two
[[theory/models_computation/moving_scale_hubs/L8719_fractional_uniform_suppliers/_index|uniform suppliers]]
remain open. The exact full interval hierarchy still lacks an aggregate
forcing estimate, even though its full-box oscillation estimate is proved.

From the repository root run the
[[research/models_computation/moving_scale_hubs/evidence/_index|residue evidence entry point]]:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --residue-only
~~~

It uses only original sources below 4096, with the residue and first-dip
comparisons at \(A=512\). Both ternary panels finish by actual repetition;
quinary heights beyond \(2^{22}\) retain explicit unresolved cases and
geometric price bounds. Exact rational matrices verify (2)--(4) at
\(M=3,9,27\); integer cube roots enclose fractional prices. These finite
checks establish neither a uniform arithmetic estimate nor boundedness.
