---
name: research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/exchange
desc: "Positional commutators group actual prefix and suffix multiplicities on a common ternary modulus before taking a positive part."
tags: []
sources: []
created: 2026-10-28T10:00:00Z
updated: 2026-10-28T10:00:00Z
---

# research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/exchange

***

This is the concrete arithmetic attempt at
[[theory/models_computation/pair_trace/L7799_weighted_harmonic_variation/_index|the open variation payment]].
Use the functions and ordered pullbacks of
[[theory/models_computation/pair_trace/L7795_harmonic_marking_identities/_index|the harmonic identity]].

## Keep the other marks averaged

For $0\le i<n$, $0\le k<n$, let $D_{n,k,i}$ be the odd-minus-even
difference at position $i$, after averaging the $k$ forced odd positions
among the other $n-1$ positions and all remaining free bits.
The exact consumer gives

$$
 d_{n,k}:=M_{n,k+1}-M_{n,k}=\frac1{2n}\sum_iD_{n,k,i},
 \qquad
 V_n\le W_n:=\frac1{2n}\sum_{k<n}\tau_{n,k}\sum_i(D_{n,k,i})_+,
 \quad W_0=0.                                      \tag{1}
$$

An estimate $\sup_n(487/500)^nW_n<\infty$ would suffice. It is
stronger than the needed $V$ estimate and remains open.
Each mean in (1) is formed before its positive part. Replacing it by
a sum of absolute individual terminal values loses this construction.

Set $A=E+O$, $B=O$, $T_z=A+zB$, $H=O-E$ and $C=EO-OE$.
Coefficient extraction counts the marked subsets exactly:

$$
 D_{n,k,i}=
 \frac{\operatorname{coeff}_{z^k}(T_z^iHT_z^{n-1-i}f)(2,3)}
 {\binom{n-1}{k}2^{n-1-k}}.                         \tag{2}
$$

Direct noncommutative multiplication gives
$T_zH-HT_z=(2+z)C$. Therefore

$$
 \sum_{i=0}^{n-1}T_z^iHT_z^{n-1-i}
 =nHT_z^{n-1}
 +(2+z)\sum_{i=0}^{n-2}(n-1-i)T_z^iCT_z^{n-2-i}.     \tag{3}
$$

The first-position boundary $HT_z^{n-1}$ is present. It has no established
nonpositive sign. The factor $2+z$ also remains in coefficient extraction.

## Group the exact terminal exchanges

For a term $T_z^iCT_z^t$, group actual ordered prefix/suffix pairs by
prefix odd count $u$, suffix odd count $v$, and the suffix's fine
residue $a$. Put $Q=3^{u+2}$, $\epsilon=a/3^v$,
$d=2^{-(t+2)}\bmod Q$ in $1,\ldots,Q-1$.
By
[[theory/models_computation/pair_trace/L7797_common_conductor_exchange/_index|the exchange identity]],
the two terminal residues differ by this coarse rotation with the same
fine offset.

Let $N_{u,v,a}(j)$ count the actual pairs whose $OE$ endpoint is
$3^vj+a$. These are integer multiplicities, not independently chosen
residue samples. Before the factor $2+z$ in (3), coefficient extraction
weights their fiber by $\binom{u+v}{k}$. The fiber's signed contribution is

$$
 \sum_{j=0}^{Q-1}N_{u,v,a}(j)
 \left[
 L\left(\frac{(j+d)\bmod Q+\epsilon}{Q}\right)
 -L\left(\frac{j+\epsilon}{Q}\right)\right].          \tag{4}
$$

When $v>0$, $\epsilon>0$. Subtracting $\min_jN_{u,v,a}(j)$ copies
of the complete coarse cycle changes (4) by zero. All residual
multiplicities remain.

With negative-exponential Fourier transforms, (4) equals

$$
 \frac1Q\sum_{\ell=1}^{Q-1}
  \widehat N_{u,v,a}(-\ell)
  (e^{2\pi i\ell d/Q}-1)\widehat L_\epsilon(\ell).     \tag{5}
$$

The zero mode disappears exactly, without an absolute-value estimate.
The fine offset cannot be averaged away: it controls the near-zero
harmonic pole. The $v=0$ suffix is all even and is evaluated at its two
actual nonzero endpoints, not by inserting $L(0)$ into (5).

The elementary alternative of replacing the modular rotation by a small
real displacement $1/4$ is wrong. Already at $t=0$, the rotation
$4^{-1}/Q$ is near $1/4$ or $3/4$, depending on $Q\bmod4$, and the
wrap changes the sign. Even $Cf$ has different signs at the root and
its even child.

## First test and remaining input

For the actual $OE$ root $(4,9)$, suffix length seven, $v=2$, $a=8$,
the nine multiplicities are

$$
 (0,0,0,1,2,0,0,0,1).
$$

Thus the tempting unit-discrepancy bound on each fiber is false.
The retained exact test removes 72 complete-cycle words out of 4096
at suffix length 12, and 7281 out of 65536 at suffix length 16.
The remaining 58255 words in the latter test are not discarded.
These figures measure exact cancellation, not a bound at arbitrary depth.

The optional positional diagnostic evaluates $W_n$ on complete word sets
through depth 22. Its floating upper-end estimates at depths 16, 18, 20,
21 and 22 are respectively approximately 0.006671, 0.014995, 0.032752,
0.040202 and 0.029316. The harmonic tail is paid, but arithmetic rounding
is not certified. These are first tests, not inequalities for $W_n$.
The exact $V_{27},V_{28}<1/8$ certificates concern the smaller $V$,
not $W$. The diagnostic is reproducible through the evidence owner's
optional producer.

**Open input.** Estimate (5), summed with (2)--(3)'s actual ordered
weights and boundary, strongly enough to bound the positive variation
in (1). The common rotation separates one part of the phase from the
suffix odd count and provides a place to seek cancellation. Its
multiplicity and near-zero fine-offset dependence remain coupled.
Complete cycles alone and the false unit-discrepancy assertion do not
supply the estimate.
