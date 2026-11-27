---
name: research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/joint_fibers/finite_fibers
title: "Finite full-fiber tests and their scope"
desc: |
  Exact full coefficient witnesses, complete kernel certificates, critical-clock square comparisons and captured-pair controls.
tags: []
sources: []
created: 2026-10-30T08:37:42Z
updated: 2026-10-30T08:37:42Z
---

# Finite full-fiber tests and their scope

***

All prices below use the original native coefficient arrays, rho=2/3,
contact2m-2 and caps(m-1,m-2,m-2). A construction gives an upper bound,
not a global minimum. The [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|shared exact replay]] retains the arrays, source coefficients, integer kernel bases and rational correction data. Smith factors certify saturation, and exact square-root ceilings certify rounding; no search log is used as evidence.

## A short-head critical-clock family

Begin with10110010, so U=E=4. At stage j>=1 append j+3 odd letters,
reaching U_j, then enough even letters that

    E_j=max(E_(j-1)+1,floor(log2(3^U_j/(2^U_j(j+2)^2)))).

The floor is defined by exact integer comparisons. Eventually its second
argument dominates: E_j=log2(3/2)U_j-2log2(j+2)+O(1). Each late deposit
has real mass at most1/(j+2)^2. Thus the full real mass is finite. The
even block length is log2(3/2)(j+3)+O(log j), and the next-run clearance
is (3-2log2(3/2))j+O(log j), tending to infinity. Deep-anchor scores
decrease to minus infinity. The interior-pd formula of L12576 therefore
gives full H1, not merely increasing anchor lengths. This is a formal
literal word, with no asserted positive ordinary infinite realizer.

The complete native cone continues to have inexpensive witnesses where a
restricted primitive linear square becomes expensive:

| m | log2 full cone upper | log2 primitive square minimum | log2 bare allowance |
| ---: | ---: | ---: | ---: |
| 14 | 3.995 | 9.722 | 7.486 |
| 27 | 3.996 | 12.878 | 8.828 |
| 33 | 4.587 | 42.047 | 9.255 |
| 39 | 4.849 | 80.651 | 9.678 |
| 45 | 5.759 | 126.601 | 10.100 |
| 52 | 6.579 | 201.737 | 10.515 |
| 60 | 6.753 | 256.408 | 10.933 |

The square column restricts to (qX-p)^2 with the native degree caps and
linear contact m-1. The full saturated linear solution space is one
dimensional in each row. Its primitive integral generator gives the exact
minimum of this square family; Gauss content excludes a cheaper rational
rescaling with an integral square. No asymptotic square-family lower bound
or full cone minimum is asserted.

For comparison, the early m5 and m14 P10 cuts have ord F=8. Every nonzero
native form has P1 or P2 nonzero, so its norm is at least rho^(m-2).
The monomial z^(m-2)X^2 attains this whenever m<=2 ord F. Thus the early
minima rho^3 and rho^12 are consequences of the fixed initial zero block;
that mechanism cannot persist cofinally for one fixed ordinary source.

## Complete correction certificates

The [[theory/g1_tower/L12582_quadratic_fiber_rounding/_index|chosen-fiber certificate]] is evaluated using all original coordinates. The source denoted seed2 is the deterministic word generator in util/fiber_families.py, with the same short head and complete random middles; no infinite ordinary realization is inferred.

| source / m | log2 uniform half-sum bound | log2 chosen-fiber certificate | log2 constructed full price | log2 bare allowance |
| --- | ---: | ---: | ---: | ---: |
| critical /33 | 10.990270 | 8.363547 | 7.024735 | 9.255097 |
| critical /45 | 12.719699 | 9.967512 | 8.267987 | 10.099614 |
| critical /60 | 14.135055 | 11.092655 | 9.844210 | 10.933383 |
| seed2 /37 | 21.729194 | 18.982806 | 17.586686 | 20.008286 |
| ordinary C28 /56 | 45.401067 | 44.848749 | 44.818591 | 58.073505 |

At critical m60 the certificate exceeds the bare allowance by0.159272
bits, while the constructed integer form is inside. This does not refute
the allowance with a polynomial factor or source-dependent constant.
The C28 control is an ordinary convergent orbit, not an H1 example.

With the complete original-source-zero kernel instead:

| C / m | multiple of primitive source value | log2 certificate | log2 full price | log2 bare allowance |
| --- | ---: | ---: | ---: | ---: |
| 4099 /4 | 8198 | 4.892254 | 1.152003 | 7.197499 |
| 28 /56 | 1 | 44.676979 | 44.676979 | 58.073505 |
| nonliteral3 /48 | 1 | 30.266367 | 30.266308 | 23.301141 |

The C4099 form is outside its empty positive cone and has exact price20/9.
The nonliteral row uses the fixed series of L12581. Its full scalar image
has primitive value2^106, giving norm at least2^106/(3^47*9), about
28.336837 bits, for EVERY selected form. It therefore excludes the bare
allowance on the entire module. Its original consumer floor is16.336837
bits; the stronger content bound is additional finite information.

## Exact window and image controls

For the same seed2 word, complete old-cap extra-contact modules give:

| window | old module rank | old cone upper, log2 | all-nonzero transfer lower, log2 |
| --- | ---: | ---: | ---: |
| 10 to23 | 0 | 6.290 | infinity |
| 23 to37 | 9 | 10.240 | 36.985 |
| 37 to57 | 17 | 14.775 | 39.728 |
| 57 to76 | 38 | 13.968 | 24.879 |

These lower bounds use exact rational Gram pivots of complete retained
integer bases: projecting onto the last nonzero basis coefficient gives
||B||_w^2>=min_i||b_i^*||_2^2/3^(2m-2). Ratios of independently found
upper bounds, or floating Gram-Schmidt estimates, are not used. The first
two nonempty rows exceed one bit of acquisition per added order. The
[[theory/g1_tower/L12580_pd_window_zero_module/_index|explicit cofinal zero-window word]] decides the stronger infinite restriction and supplies fresh bounded squares at m24,120,601.

Eight full normalized point images are exactly one scalar congruence in
their respective finite tests: the indices are2^32,2^64,2^76,2^104 at
critical m14,27,33,45, and2^25,2^48,2^81,2^141 at C28 m12,20,33,56.
The normalization divides the two last coordinates by3. HNF, Smith
factors, congruence containment and equal indices certify these equalities.
[[theory/g1_tower/L12583_literal_odd_image_index/_index|The literal odd-index family]] prevents extending this finite pattern to a general theorem.

For the entire image-zero kernels at C28 m33 and m56, dividing by3z-2
gives ordinary value contents2^81 and2^141. The exact uniform-cover lower
bounds in L12582 have logarithms18.251453 and41.015955. An affordable
chosen fiber need not visit the worst point of this real covering problem.

Finally the nonliteral two-point source has, at m48 and56, captured
quadratic pairs strictly below their original integer floors, with nonzero
resultants of order/degree94/186 and110/218. Those resultants vanish at
rho but are not zero polynomials. The pairs share no algebraic function
over Q(z); their second-point values are nonzero. Source capture alone
cannot supply a common rational function or a second exact root.
