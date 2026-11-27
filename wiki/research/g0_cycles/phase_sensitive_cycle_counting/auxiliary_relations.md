---
name: research/g0_cycles/phase_sensitive_cycle_counting/auxiliary_relations
desc: "Explicit signed coefficient rules pass finite tests but become homogeneous identities or exceed their height budget at zero return."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T23:14:49Z
---

# research/g0_cycles/phase_sensitive_cycle_counting/auxiliary_relations

***

The [whole-target argument](./_index.md) needs a uniform bound on the
zero return class. An auxiliary preserves the signs in a linear
combination of rotated numerators until after exact modular cancellation.
It can certify a finite word without assuming independence of residues.

Let \(\rho_i\) be the rotated numerators, \(D=2^N-3^K>0\),
\(M=2^{N+J}\), and \(X=\max_i\rho_i/D\). A sufficient separator is

\[
M\mid c\mathbin{\cdot}\rho,\qquad
c\mathbin{\cdot}\rho\ne0,\qquad
\|c\|_1 X<M.
\]

Replacing X by the global bound B-1 is sufficient too. Under integer
closure the signed sum \(c\mathbin{\cdot}x\) is an integer multiple
of M strictly between -M and M, hence zero, contradicting its numerator.
[[theory/g0_cycles/L1113_auxiliary_height_criterion/_index|L1113 proves
the implication and the scope of allowing larger moduli]].

## Finite certificates and the exact kernel

One retained coefficient vector for each of the 7 necklaces at (8,5)
and 99 at (13,8) satisfies the global-height test. Their l1 norms range
from 3 to 6 and from 6 to 64 respectively. For example w=10110110 has
\(c=(0,1,1,-1,1,0,0,1)\), dot product \(2048=M\), and
\(5(130-1)<2048\). The evidence checks all necklaces and all literal
vectors without a lattice package. These are complete finite certificates,
not a uniform coefficient theorem.

Let \((Lz)_i=2z_{i+1}-3^{w_i}z_i\). Then \(L\rho=Dw\), and L is
invertible. Its even rows, and differences between odd rows, supply
N-1 independent exact homogeneous relations. Their norms are at most
3 and 10. A generic short-vector result can therefore return a zero
dot product. The nonzero condition is an independent obligation.

## A symbolic rule on a full-denominator group

For the word of an actual integer start a, put \(H=2^N,E=2^J\), so
M=HE, and write \(\delta=T^N(a)-a\). Then
\(\rho_0=Da+H\delta\). Choose any odd row
\(\ell=-3e_i+2e_{i+1}\), with \(\ell\mathbin{\cdot}\rho=D\).
For \(\delta\ne0\), set \(v=v_2(\delta)\) and

\[
t=2^{J-v},\qquad c=t(e_0-a\ell).
\]

It gives \(c\mathbin{\cdot}\rho=M\delta/2^v\ne0\) and
\(\|c\|_1\le t(1+5a)\). The parameter-only condition

\[
(B-1)(5B-4)<2^{N+v}
\]

is sufficient for the global height bound. At (46,29) its left side
is 133885328766336, below \(2^{47}=140737488355328\), so it holds
for every even nonzero displacement in that cell. The full class
d=-1864 has seven starts

```text
75870, 76664, 76746, 77112, 77193, 77621, 80595.
```

All use v=3, t=16384 and M=2^63, and every dot product is -233M.
This derives the certificates from a coefficient rule and a cell bound,
rather than enumerating individual divisibility failures. At delta=0,
however, the same vector is an exact homogeneous identity.

## Moving off the kernel does not repair zero return

Take \(c=t e_0+\beta\ell\) with \(at+\beta=sH\). Then

\[
c\mathbin{\cdot}\rho=H(Ds+\delta t),\qquad
M\mid c\mathbin{\cdot}\rho\ \Longleftrightarrow\ E\mid Ds+\delta t.
\]

For \(\delta=2^v\delta'\ne0\), choose \(s=2^v\), then choose t
in the residue class \(-D(\delta')^{-1}\pmod{2^{J-v}}\) nearest
to sH/a. This minimizes the magnitude of beta within that class. For
the seven starts it gives these signed dot-product quotients:

```text
581255, 1674025, 1785632, 2280757, 2389801, 2961583, 6767638.
```

All seven pass both the global and word-specific height bounds. Their
coefficients are reconstructed by the evidence.

At delta=0, E must divide s. The first nonzero wrap is s=E, giving
\(c\mathbin{\cdot}\rho=DM\) and \(c\mathbin{\cdot}x=M\).
Even the exact weighted absolute size \(\sum_i|c_ix_i|\) is at least
M. The zero wrap has zero numerator; every nonzero wrap fails the strict
height budget. Splitting beta among odd rows does not change this dot
product. This diagnoses this construction, not every possible auxiliary
method.

## The global-height obstruction and its repair

[[theory/g0_cycles/L1114_global_height_auxiliary_obstruction/_index|L1114
provides primitive nonintegral decorated words on which the global-height
criterion has no certificate at any dyadic modulus]]. On that family the
reduced integer numerators already fit below B. The strict budget
therefore forces every modular relation to have zero dot product.

The word-specific height repairs the explicit (720,432) example: a
two-coordinate Bezout construction satisfies \(\|c\|_1 X<M\) while
failing the global bound. This family is separately removed from the
canonical integer window by L1148. It refutes an unfiltered global-height
supplier, not the zero-count target for actual integer paths.

For a fixed cyclic word of reduced denominator q, L1113 gives the sharper
diagnosis. If \(\mu_M\) is the optimal normalized nonzero auxiliary
size \(\|c\|_1X/M\), then \(\mu_M\to1/q\) along dyadic moduli.
Consequently some dyadic modulus admits a certificate exactly when q>1.
Allowing arbitrary extra digits merely expresses nonintegrality again.
It does not establish q>1.
[[theory/g0_cycles/L1118_fixed_modulus_auxiliary_completeness/_index|L1118
gives an explicit rounding rule at the fixed modulus \(2^{N+J}\)]],
with normalized size at most \(1/q+\Sigma X/(2M)\). On the nontrivial
positive 3x+1 cells this also characterizes q>1, with the stated L328
qualification for the uniform tail. The [fixed-modulus analysis](fixed_modulus.md)
separates this complete certificate criterion from the still-open
construction of uniform strictness without assuming nonintegrality.

## Controls and the remaining link

For odd multiplier m and unit forcing f, the row
\(f(-m e_i+2e_{i+1})\) pairs with the signed numerator vector to D.
All identities retain the positive 3x-1 cycles through 5 and 17,
positive 5x+1 cycles through 13 and 17, negative 3x+1 through -17,
and the positive trivial cycle. At zero return, the nonzero wrap has
signed coordinate sum M and fails the strict bound in every control.

The hardest input is unknown: a nonzero modular auxiliary within its
height budget for a hypothetical zero-return positive 3x+1 word,
derived from a restriction absent from these controls. Neither a small
vector without the nonzero condition nor a denominator computation
assuming q>1 supplies it. The finite successes and exact failure points
are author-recorded; L526 remains open.
