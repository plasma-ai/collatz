---
name: theory/g2_divergence/L10259_signed_paid_pencil_saturation/_proof
title: "Signed paid pencils realize every direction at their fixed precision: argument"
desc: |
  Explicit original coordinates, complete content and coefficient prices, with the precise applicability limits.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Signed paid pencils realize every direction at their fixed precision: argument

***

## Conventions and payment

Use shifted ordinary states z=n+1 and original prefix polynomials
P_t=(a_t,E_t), so P_t(z)=2^t z_t. For a row c at anchor T write
F_j(c)=sum_l c_l P_(T+l+j). Every a_t is odd, so the parity of every
delayed leading coefficient is the parity of sum_l c_l. A genuine zero
has odd leading coefficient and evaluates to zero at this same z.

The assumptions retain the entire original paid rows. Their contents g1,g2
are odd because A and A+2*beta are odd. All the scalar multipliers in
the statement are odd; no local-coordinate normalization is substituted.

## Exact signed section

Since d,p,m,A are odd, t is integral. Direct substitution gives

    h1+h2=beta*m,
    h1*A+h2*(A+2*beta)=beta*d*p,
    (h1+h2)*E=beta*d*2^nu*m.

Therefore h1*F+h2*Fplus=beta*d*f. The cross-payment factors in c
clear the two different input contents and lift scalars, giving exactly
lambda1*lambda2*beta*d*f as the delay-one output.

The coefficient sum of c is h1+h2 modulo 2, hence odd. Its initial
value is zero because both original rows vanish there. Its delay-one
value is the positive nonzero odd multiple
lambda1*lambda2*beta*d*2^nu*m. This is the actual first failure.
The target is primitive: gcd(p,2^nu*m-z*p)=gcd(p,m)=1.
Consequently the complete output gcd is exactly the stated scalar.
The row gcd rho divides both output coordinates, is odd, and divides
the scalar. Dividing the whole row by rho preserves the first failure,
primitive target and precision. The triangle inequality gives the price.

The output map on this two-row rational span is injective: the two
unscaled outputs have determinant -2*beta*E, which is nonzero. Hence
the coefficient rows in this span with the specified projective output
form one rational line. Its primitive integral coefficient row is c/rho;
every other integer row on that line is an integer multiple. This gives
the least nonzero price within that line, not within the full support.

## Binary instantiation and counterexample to exhaustion

[[theory/g2_divergence/L10257_synchronized_binary_paid_sections/_index|The synchronized binary formulas]]
at two simultaneously available adjacent donor phases give exactly these
F,Fplus, with beta=c_segment*3^r. Their paid rows are supplied by
[[theory/g2_divergence/L4915_unweighted_actual_first_return_images/_index|the actual first-return section]].
These results instantiate the assumptions; the signed-section identity
itself is the direct algebra above.

For the one ordinary source

    n=695043993217074413482397858526745179,

take actual cuts 126 and 133, donor phases 1 and 2. The exact precision
is 136 and the chosen primitive target is

    (125333,337129884659181634528699800108487796).

Its quality is

    87112285931760246646623899502532662132736
    /337129884659181634528699800108613129.

The uncombined rows at that pair have no nonternary capture. Even their
upper bound with all ternary content captured is

    (n+1)/1779635807344159305861754283376486524197.

The signed target exceeds that bound. Its selection coefficients before
the input lift multipliers, divided by their gcd, are

    (1294813897365570146695648970103062482020,
     -1294813897365570146695648970103062481769).

The full reduced original coefficient price is

    17868432963819837206925621694054484954644946977717132265785477101612558161223715528918265094918890621343085503773855354438493.

The direct first-return lift of the same target has price

    40001991226346682219866314733668639880941594632573256627978015766731809122596665749.

Both are constructive upper prices in the full support. Six signed targets,
all original rows, scalars, both contents and literal clocks are rebuilt by
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/evidence/_index|the evidence]]. No cofinal rate follows.

## Scope and controls

This lemma uses one integer source in its actual-zero hypotheses, but its
linear algebra is not special to the positive ternary map. It does not
exclude signed cycles or native quinary trajectories. A vanishing target
is excluded by m>0. In particular the signed 9Z direction at z=0 cannot
be consumed as a first failure. The remaining height estimate must use
additional dynamical information.
