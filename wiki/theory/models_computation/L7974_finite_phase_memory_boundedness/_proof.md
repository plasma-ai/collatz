---
name: theory/models_computation/L7974_finite_phase_memory_boundedness/_proof
desc: |
  Exact finite-jump decomposition and repeated-block divisibility exclude nonzero drift for one infinite integer trajectory.
tags: []
sources: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:10:00Z
---

# theory/models_computation/L7974_finite_phase_memory_boundedness/_proof

***

The native maps and phase are those of
[[theory/models_computation/L7972_native_a_return_maps/_index|L7972]].
Discard the finite initial segment on which the fixed rule is not assumed.
Its removal does not affect boundedness. Set

\[
 L=\log(4/3),\qquad \beta=\frac{\log(9/8)}L,
 \qquad \theta_n=\frac{\log t_n}L.
\]

The phase is the rotation \(T\theta=\theta-\beta\pmod1\), with V on
\([0,\beta)\) and U on \([\beta,1)\). The number \(\beta\) is irrational:
a rational relation would give a nontrivial equality between powers of2
and3. All functions below use right-continuous half-open phase intervals.

## The finite-jump decomposition

For a native step \(Qz'=pz+c\), the phase satisfies \(t'=(p/Q)t\).
Consequently

\[
 \frac{z'}{t'}-\frac zt=g(\theta),\qquad
 g(\theta)=d(\theta)e^{-L\theta},\qquad d=\frac cp.
\]

The finite-window hypothesis says that \(d\) is piecewise constant with
all cuts in a finite subset of \(r_j=T^j0\), \(j\in\mathbb Z\).
Include \(r_0=0\) and \(r_{-1}=\beta\) even when their jumps vanish.
Let \(J_j\) be the jump of \(g\) at \(r_j\), including its circle jump
at0, and let \(S=\sum_jJ_j\). All these numbers are rational: the
phase \(e^{Lr_j}\) is a rational product of powers of2 and3.

The function \(b(\theta)=4e^{-L\theta}\) has just one circle jump,
of size1 at0. The jumps of \(g-Sb\) have total zero. Finite cumulative
summation therefore gives finitely supported numbers \(H_j\) with

\[
 H_{j+1}-H_j=J_j-S\mathbf1_{j=0}.
\]

Construct a periodic right-continuous function \(h\) with these jumps
and \(h'=-Lh\) away from them. On a phase interval it has the form
\(h=K/t\). Across a nonzero cut \(r_j\), increase \(K\) by
\(e^{Lr_j}H_j\). The boundary condition uniquely determines its first
value as

\[
 K_{\rm first}=4H_0+3\sum_{j\ne0}e^{Lr_j}H_j.
\]

Indeed the last coefficient is the first plus the displayed sum without
its factor3, and the circle jump is \(K_{\rm first}-3K_{\rm last}/4\).
This also proves existence and uniqueness of \(h\).

At \(r_j\), the jump of \(h\circ T-h\) is \(H_{j+1}-H_j\).
Thus \(h\circ T-h\) and \(g-Sb\) have identical jumps and both solve
\(f'=-Lf\) between their cuts. Their difference is continuous and
periodic and solves the same equation. Since \(L>0\), that difference
is zero. The identity holds also at the included boundary points:

\[
 g=\frac{4S}{t}+h\circ T-h.
\]

The function \(K(\theta)=t h(\theta)\) is bounded and piecewise
constant. Put \(v_n=z_n/t_n-h(\theta_n)\). We have exactly

\[
 v_{n+1}-v_n=\frac{4S}{t_n},\qquad
 z_n=t_n\left(v_0+4S\sum_{i<n}\frac1{t_i}\right)+K(\theta_n). \tag{1}
\]

If \(S=0\), boundedness follows immediately. It remains to exclude
nonzero \(S\) for an infinite integer trajectory.

## Long matched blocks in one phase orbit

Let \(q\) be a sufficiently large continued-fraction denominator of
\(\beta\), and write \(\epsilon=\|q\beta\|\). Compare the driver
letters at positions \(i\) and \(i+q\), for \(0\le i<q\).
The shift of phase is either \(+\epsilon\) or \(-\epsilon\).
The letters differ exactly when \(\theta_i\) or \(\theta_{i+1}\)
lies in a single half-open interval of length \(\epsilon\) adjacent
to0. These are the two discontinuities0 and \(\beta\) of the coding,
transported to the same interval by \(T\).

Among \(\theta_0,\ldots,\theta_q\), at most one point lies in that
interval. The best-approximation property of consecutive convergents says
that for \(0<d<q\), \(\|d\beta\|\) is at least the previous
convergent error, strictly larger than \(\epsilon\). The distance
for \(d=q\) is exactly \(\epsilon\); two such points cannot both
belong to an interval of that length with one endpoint excluded.
Thus the q comparisons have at most two mismatches, and if there are
two they are adjacent. A matching run has length at least
\(\lfloor(q-2)/2\rfloor\).

Remove a fixed number of letters from the two ends of such a run to
accommodate the finite past and future used by the correction rule.
We obtain two identical multiplier and correction blocks of length
\(\ell\ge q/2-O(1)\), starting at indices \(a\) and \(b=a+q\),
where \(a\le q+O(1)\). The constants depend only on the fixed rule
and the discarded initial segment, not on \(q\).

## The integer obstruction

Let \(\Delta_j=z_{b+j}-z_{a+j}\). On these identical blocks,

\[
 \Delta_j=\frac{2^{A_j}}{3^{E_j}}\Delta_0,\qquad E_j\ge2j.
\]

Every \(\Delta_j\) is an ordinary integer and2 is coprime to3, so
\(3^{2\ell}\mid\Delta_0\). The native affine equations have a
uniform linear envelope. Indeed every phase subproduct lies between
\(3/4\) and \(4/3\), while \(|c/Q|\le14/27\). Hence

\[
 |z_n|\le\frac43|z_0|+\frac{56}{81}n.
\]

For these indices \(|\Delta_0|=O(|z_0|+q)\). For all sufficiently
large convergent denominators, divisibility forces \(z_b=z_a\).

Suppose first that \(S>0\). Formula(1), together with
\(1\le t_n<4/3\), gives a fixed \(B\) such that

\[
 3Sn-B\le z_n\le\frac{16}{3}Sn+B.
\]

It follows that

\[
 z_b-z_a\ge3Sq-\frac73Sa-2B
             \ge\frac23Sq-O(1)>0
\]

for sufficiently large \(q\), contradicting \(z_b=z_a\).
If \(S<0\), apply the same argument to \(-z\) and \(-g\).
The affine equations and integer divisibility are preserved; alternatively
the native digit sets are symmetric. Thus necessarily \(S=0\), and(1)
proves the stated boundedness.

## Scope and verification

The decisive integrality is divisibility of the difference of two values
of the same fixed integer trajectory. A family of finite least residues
does not select this trajectory. A purely3-adic lift lacks the real size
bound, and a real path lacks integer divisibility. No bounded-type
continued-fraction hypothesis is used.

The proof is author-recorded and has no independent audit. Its elementary
continued-fraction input is exactly the consecutive best-approximation
property stated above. The exact tests in the
[[research/record_depth_duality/evidence/_index|evidence account]] include all
phase cylinders at the specified comparison lengths and all243 correction
assignments from \(\{-1,0,1\}\) on the five four-letter future cylinders.
They also preserve the native constant trajectory \(z=1\), for which
\(S=0\) and \(K=1\).

The argument says nothing about how to assign a fixed finite rule to a
general native path. It supplies no logarithmic bound and no FAST or
original-endpoint reduction. Bounded control cycles are compatible with
the conclusion; it is not an exclusion for the3x-1 or5x+1 controls.
