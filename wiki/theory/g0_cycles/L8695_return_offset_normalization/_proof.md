---
name: theory/g0_cycles/L8695_return_offset_normalization/_proof
desc: "Offset composition, ordinary integrality, and the exact missing-43 normalization."
created: 2026-10-28T21:41:38Z
updated: 2026-10-28T21:41:38Z
---

# theory/g0_cycles/L8695_return_offset_normalization/_proof

In $Y=X+1$ a single return is

$$
Y\longmapsto\frac{3^{a+4}Y+258\,2^a}{2^{a+8}}.
$$

Composing these rows proves $C+D=258G$ with positive integral $G$.
Since $D$ is prime to six, $D\mid C$ is equivalent to $D\mid43G$.
This is exactly integrality of the fixed anchor.

For an odd number of returns let $h_1,h_2$ be the physical half words
in Conventions. A single return sends the two values $X,2X+1$ to
$2P_a(X)+1,P_a(X)$, respectively, so induction gives

$$
T_{h_1}(X)=2\Phi_w(X)+1,\qquad T_{h_2}(2X+1)=\Phi_w(X).
$$

Their positive-exponent concatenation closes. If an integer starting value
ever acquired a nontrivial dyadic denominator under a literal odd step,
that denominator could never disappear: for odd numerator $n$ and $t>0$,
$(3n+2^t)/2^{t+f}$ still has odd numerator. Closure at the integer starting
value forbids this. All physical values are therefore integers, and each
is odd, since an even integer could not have an integral successor under
an odd numerator divided by $2^f$, $f\geq1$.

At a canonical integer anchor, the current return equation modulo
$2^{a_i+2}$ gives $v_2(X_i+1)=a_i+1$. The preceding return equation
modulo three gives $X_i\equiv2\pmod3$. Thus $U_i$ is a positive odd
integer. Substitution in the $Y$ row gives

$$
2^{a_{i+1}+8}U_{i+1}=3^{a_i+4}U_i+43.
$$

Modulo 43 its two multiplicative coefficients are units, so zero versus
nonzero residue is invariant. At the initial phase,

$$
U_0=\frac{43G}{2^{a_0}D};
$$

taking valuations gives the stated branch equivalence.

This row does not preserve full positive valuations. Indeed

$$
81\cdot201541+43=256\cdot63769,\qquad
v_{43}(201541)=2,\quad v_{43}(63769)=1.
$$

The proof is specific about ordinary integrality. A rational calibration
in the same valuation branch need not satisfy $D\mid43G$. Clearing its
denominator changes the forcing and is not this integer-source premise.
