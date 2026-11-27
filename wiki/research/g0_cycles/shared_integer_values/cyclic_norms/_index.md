---
name: research/g0_cycles/shared_integer_values/cyclic_norms
desc: >-
  Cyclic affine transport of nonzero added norms, an exact pencil-content identity, and the open strict divisor bound for positive unit cycles.
tags: []
sources: []
created: 2026-10-27T12:01:00Z
updated: 2026-10-27T15:04:44Z
---

# research/g0_cycles/shared_integer_values/cyclic_norms

[[research/g0_cycles/shared_integer_values/_index|..]]

[[research/g0_cycles/shared_integer_values/cyclic_norms/evidence/_index|evidence/]]: Deterministic exact replay of cyclic norms, pencil contents, counterexamples, literal controls and explicitly finite searches.

[[research/g0_cycles/shared_integer_values/cyclic_norms/failed_variants|failed_variants]]: Exact witnesses separating positive matching, closure roots, nonvanishing, coefficient size and prime-power control.

[[research/g0_cycles/shared_integer_values/cyclic_norms/neutral_coordinates|neutral_coordinates]]: Neutral and torsion coordinates, positive-label height components, and exact limits of norm and denominator-descent repairs.

***

The target is that every positive shortcut-Collatz periodic point
is 1 or 2 (L526). A hypothetical nontrivial cycle gives one connected
primitive cyclic list of odd integers y_j>=3, with literal rows
3y_j+1=2^e_j*y_(j+1), every e_j>=1, and exact closure. The same
value occurs at the incoming and outgoing edge of each vertex.

Put K=len(e), E=sum(e), A=2^E, D=A-3^K, and let S_i^(j)
be the prefixes of the word starting at phase j. Define

```text
P_j(X) = sum_(i=0)^(K-1) 2^(S_i^(j)) X^(K-1-i),
N_j=P_j(3),  D*y_j=N_j,
F0=X^K-A,  F1=X^(K+1)-3A,
C_cyc = gcd_j odd(Res_X(F1,P_j)).
```

Choose the least period of the odd shared values. Its label word is
primitive: if the labels repeated a shorter block, that block would act
by an affine map f with slope 3^r/2^T different from one. A periodic
point of f is its fixed point, so the values would already repeat at the
shorter block, contrary to minimality. A nontrivial positive integer
cycle avoids the odd value one and therefore has every odd value at
least three. These observations justify the supplier's domain.

The literal unit and exact successor matching give
2^e_j*P_(j+1)=X*P_j-F0. The added binomial satisfies
F1=X*F0+A*(X-3), so transport modulo F1 remains affine and its
norms contain phase information. F1 is Eisenstein at three, making
every phase norm nonzero even at noncoprime counts.

## Whole-target argument and standing

1. **Held reduction:** a nontrivial integer cycle supplies the primitive
   positive word, the shared values, D>0 and D dividing every N_j.
   Multiplication of its rows gives A=product_j(3+1/y_j), hence
   A<4^K and, more specifically, A<=(10/3)^K.
2. **Proved at author standing, [[theory/g0_cycles/L2487_cyclic_added_norm_consumer/_index|L2487]]:** the actual word supplies
   nonzero phase norms and their positive odd gcd C_cyc. No choice
   of a surviving torsion component is needed.
3. **Proved consumer, [[theory/g0_cycles/L2487_cyclic_added_norm_consumer/_index|L2487]]:** integrality forces D to divide
   C_cyc. This uses ordinary integer values of this one closed source.
4. **Open supplier [GAP 1], [[theory/g0_cycles/L2490_strict_cyclic_norm_supplier/_index|L2490]]:** prove C_cyc<D on the
   primitive positive unit sources with minimum at least three. The
   weaker conclusion D not dividing C_cyc would also suffice.
5. **Conditional conclusion:** steps 3 and 4 contradict each other,
   excluding the hypothetical nontrivial cycle and proving L526.

No proof of L526 or strictly weaker keystone is claimed. The supplier is
sufficient for the target and may be stronger. Its relation in the other
direction is unknown. Both genuine closure cancellation and extraneous
resultant factors remain inside GAP 1.

## What the algebra supplies

[[theory/g0_cycles/L2486_consecutive_norm_pencil_content/_index|L2486]] proves the exact identity

```text
gcd(content Res(F0,P_0+s(X-3)),
    content Res(F1,P_0+s(X-3))) = gcd(D,N_0).
```

Consecutive degrees ensure that every closure prime has a simple anchor
in at least one pencil. This repairs common ramification, including
prime powers. It computes the existing gcd and does not show it is
smaller than D. Unrestricted Bezout combinations of pencil coefficients
therefore do not resolve GAP 1.

The [[research/g0_cycles/shared_integer_values/cyclic_transport/_index|affine-cone
approach]] exposes the same arithmetic limitation in a different way.
[[theory/g0_cycles/L2484_finite_lap_denominator_equivalence/_index|L2484]] proves that unrestricted finite-lap strict certificates
exist exactly when the source denominator q exceeds one. The precise
two-lap supplier L2483 remains open; the unrestricted equivalence does
not prove it or a general impossibility of a unit-specific supplier.
The [[research/g0_cycles/shared_integer_values/adaptive_arity/_index|adaptive
zero-or-detector alternative]] L2187 leaves all integer sources in its
q<=H branch. A new supplier must work there rather than assume q>H.

## Concrete restrictions on the open estimate

[[theory/g0_cycles/L2488_foreign_factor_cover_restrictions/_index|L2488]] uses the affine recurrence to show that an irreducible
foreign factor of degree d can vanish at no more than floor(K/(d+1))
phases. Under E<2K, two foreign factors cannot cover the whole cycle,
and three irreducible quadratics cannot cover it either. These arguments
use actual positive labels, cyclic returns and the literal multiplier
three. They constrain cancellation without replacing arithmetic by a
count of subset sums.

[[theory/g0_cycles/L2489_literal_phase_derivative_forcing/_index|L2489]] uses the differentiated unit forcing at a ramified closure
prime p dividing K+1: at least one P_j has a simple zero at three.
The nineteen-state counterexample in the refutation of
[[theory/g0_cycles/L2491_cyclic_norm_exact_gcd/_index|L2491]] has a simple phase that still retains excess valuation. A physical offset divisible by p
removes the forcing modulo p, so integer clearings survive.

The remaining cyclic estimate must turn these transport restrictions and
positive-prefix coefficient geometry into a strict bound, retaining the
minimum-three hypothesis when it provides needed room. Larger mixed
factor covers, other residue roots and equal-order valuation cancellation
remain open cases. Even eliminating every foreign factor would leave
the possibility gcd(D,N_0)=D. A cover classification is useful only
if it contributes to that final missing-divisor or strict-size argument.
The displayed mechanisms have exact first tests; none is offered as an
untested rescue of the supplier.

The [[research/g0_cycles/shared_integer_values/balanced_returns/_index|balanced closure and literal-return construction]]
retains this same source while subtracting coupled integer columns.
It gives a finite anchored certificate, actual literal source changes,
and a strict certificate on an eight-state return. Its complete
prime-power control repairs the nineteen-state surplus in that finite
instance. The integer unit-entry supplier remains open, as does L2490;
the construction is an additional route to the missing strict estimate
or a smaller ordinary integer cycle, not a closure-ideal identification.

## Finite support and controls

The [[research/g0_cycles/shared_integer_values/cyclic_norms/evidence/_index|retained checks]] include all-phase norms
on the six principal words, 210 distinct small-denominator fixture words
and 500 deterministic primitive samples with K between 3 and 36. They
satisfy the stronger tested inequality for sources whose minimum exceeds
one. The finite-field test uses every primitive rotation class in the
specified short composition domain, giving 1061 words and 9549 complete
factorizations. These are finite observations, not a universal bound.

The literal controls are 3x-1 through 5 and 17, 5x+1 through 13 and
17, the offset-five three-cycle and seventeen-cycle, offset 47 and offset
59. Their physical polynomials retain cP_j and their actual multiplier.
The ordinary 27 transient has literal local rows but no cyclic endpoint
identity. A product-balanced packet of unrelated edges cannot supply
that identity either. The [[research/g0_cycles/shared_integer_values/cyclic_norms/failed_variants|failure analysis]]
keeps the exact witnesses and identifies the scope of each obstruction.
