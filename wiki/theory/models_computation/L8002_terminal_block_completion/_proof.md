---
name: theory/models_computation/L8002_terminal_block_completion/_proof
title: "Proof of terminal-block completion and its recovery condition"
desc: "Affine interpolation at one, a full cycle-height bound and the exact native prefix domain."
tags: []
sources: []
created: 2026-10-27T13:00:00Z
updated: 2026-10-27T13:00:00Z
---

# Proof of terminal-block completion and its recovery condition

***

This proves [[theory/models_computation/L8002_terminal_block_completion/_index|L8002]].
The source word has positive integer numerator S and odd positive denominator
D. Changing its last two exponents to a_{n-1}+a_n,v changes the numerator
from S to N=S+2^E-Q. Thus W acts affinely by

\[
W(z)=\frac{3^n z+N}{F},\qquad F=2^{E+v}.
\]

Its fixed point is theta_0=N/D_0. This is positive and less than x_0:
N>0 and

\[
D_0x_0-N=2^E((2^v-1)x_0-1)+Q>0.
\]

The exponent-two affine map is A(z)=(3z+1)/4, with
A^r(z)=1+(3/4)^r(z-1). Solving A^r(W(theta_r))=theta_r gives

\[
D_r=4^rF-3^{n+r},\qquad
\theta_r=1+\frac{3^r\Delta}{D_r},\qquad \Delta=N-D_0.
\]

All D_r are positive, and D_{r+1}=4D_r+3^{n+r}>D_r. For r>0 the
factor 3^rD_0/D_r is strictly between zero and one. Hence theta_r lies
between theta_0 and 1 and is less than x_0. All labels are positive.
The numerator at each cyclic phase is odd, as is the denominator; thus the
positive exponents of the word are the actual native valuations, not merely
formal division instructions.

## Full cycle maximum and terminality

For the first n-2 maps, comparison with the source follows from strict
monotonicity and theta_r<x_0. The merged next map lowers the corresponding
source last label by an extra factor 2^{a_n}. The value before the appended
block is smaller than

\[
W(x_0)=\frac{x_0+1}{2^v}-\frac{Q}{2^{E+v}}<x_0.
\]

Every appended exponent-two label lies between that value and 1, both less
than x_0. Each old-position label is strictly below its source counterpart,
and each appended label is below the source label x_0. Applying the strictly
increasing function 3z+1 shows that the entire unhalved whole maximum is
strictly smaller. This also bounds all intermediate halving values.

W cannot consist entirely of 2s. If n>=3, that would give a_1=2 and v=2,
but a_1>=2 forces x_0=1 modulo 4 and v=1. For n=2 it would give
a_1=a_2=1, inconsistent with D>0. The native cycle at 1 has only exponent
2, so theta_0 cannot be 1, Delta is nonzero, and any integral completion
is nonterminal.

Since D_r is coprime to 3,

\[
\theta_r\in\mathbb Z\quad\Longleftrightarrow\quad D_r\mid\Delta.
\]

An integral anchor in this rational native cycle makes every label integral
by the actual valuations. As Delta is a fixed nonzero integer and D_r
increases, only D_r<=|Delta| need be tested. If Delta<0, positivity of
theta_0 already gives |Delta|<D_0 and no completion is integral.

## Native prefix domain and charge

For an ordinary integer source, let s>0 satisfy Ds+1=0 modulo 2^E.
[[theory/models_computation/L8000_native_binary_neighbor_branch/_index|L8000]]
gives its actual endpoint Y=x_*+Q_*s_*>1. For an odd integer Y, exactly
the first r prescribed exponents are 2 if and only if
Y=1 modulo 2^{2r+1}. This follows by induction from
A(Y)-1=3(Y-1)/4. Substituting the branch formula and multiplying by the
relevant powers of two gives

\[
3^n s\equiv 1+2^{a_n}(2^v-x_0-1)
 \pmod {2^{a_n+v+2r+1}}.
\]

This extra congruence is imposed inside the original domain. The endpoint is
1+(3/4)^r(Y-1). Because Y>1, the appended labels decrease; their largest
unhalved production, when r>=1, is 3Y+1. The full charge is therefore
H_W(s) for r=0 and max(H_W(s),3Y+1) otherwise.

For canonical s=(2^beta-1)/D with beta>=E, write

\[
Y=\rho_*+\frac{3^nQ_*2^{\beta-E}}D,
\qquad \rho_*=\frac{x_0+1}{2^v}-\frac{Q_*}D.
\]

If rho_*!=1, w=v2(rho_*-1)>=1, and q-v+beta-E>w, then
v2(Y-1)=w. The number of successive exponent-two steps is exactly
floor((w-1)/2), including the case zero. Thus taking a sufficiently large
canonical exponent does not freely prescribe a longer appended block.
For an ordinary source with D>1, rho_*=1 would imply D divides the power
of two Q_*, which is impossible. Rational source phases 31/5 and 23/5
do have this exception; they do not supply integer recovery.

## Control witnesses and limitation

For source phase 49/5, theta_0=65/37, Delta=28 and D_0=37; for 37/5
the values are 53/37, 16 and 37. The repeated terminal word (2,2,2)
gives 85/101, -16 and 101. The algebraic recovery test applies to the
terminal source as well, though the theorem's strict source-label hypothesis
does not. In each example |Delta|<D_0 excludes every r. The evidence
checks this complete exclusion on all 37 specified coefficient-three inputs.

At the production-five phases 13 and 17, appending three exponent-two steps
instead gives theta_3=11997/253 and whole maximum 150848/253, exceeding
both source maxima 416 and 216; at four steps the fixed point is negative.
The signed examples likewise fail positivity in these tests. The map
(mz+c)/4 has fixed point -1 for both controls, and multiplier greater than
one for m=5. The positive coefficient-three height argument does not
eliminate their integer cycles.

Finally, closure of a word at theta_r is not native landing there from a
different integer. Iterating that same affine word preserves a nonzero
difference from its fixed point. A native merging word or a direct integral
cycle decoder remains a separate, unproved input.
