---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/compiler_extensions
desc: "Complete finite compiler extensions and pointwise palettes retain exact guards, while proposed collapse shortcuts have counterexamples."
tags: []
sources: []
created: 2026-10-28T22:56:33Z
updated: 2026-10-28T22:56:33Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/compiler_extensions

***

The full compiler problem
[[theory/models_computation/L9576_vanishing_native_compiler_family/_index|L9576]]
is distinct from histories merging at a prescribed comparison
endpoint. It remains open at arbitrary lookahead. Finite extensions
and failures of proposed collapse arguments are recorded here.

## Complete finite extension sieve

For a length-t state s, use the directed return obtained by
repeating its shortest finite period of length ell. This period
need not divide t. If the source residue is r_s, the periodic
input offset is C_s and D_ell=p^ell-q^ell, put

    h_s=(D_ell r_s+C_s)/q^t.

A compiler with u_s=U_s/q^t must satisfy

    U_s h_s = B_s modulo D_ell,

where B_s is a native (7ell,5ell) return offset. For a fixed upper
bound on U_s this congruence has a finite complete solution list.
Intersect the prime-to-six parts of U_s across states and join
every native de Bruijn edge, with its forced length and odd count.
The offset decoder and full-cylinder replay recover all guards.
This is an exhaustive compiler-class test, not a minimum-source census.

At t=3,4 with slopes at most 153/16 the surviving core counts are
19 and 1. The unique complete compiler in each case is the inherited
one, with slope 17/2 when the first digit is 0 and 153/16 otherwise.
Thus the minimax 153/16 of
[[theory/models_computation/L9573_finite_lookahead_native_compilers/_index|the first two lookaheads]]
persists through these two further finite scales. No all-scale
collapse or t=5 extrapolation is asserted.

## Two invalid collapse shortcuts

At state 0000 the inherited compiler has u=17/2,c=6. Its native
negative fixed point is -211/115, at distance 901/115 from c.
It is not within u(128/243)^4/115 of c. The small interval must be
centered at c plus u times the prefix real shadow. Even that
corrected interval does not by itself pin the first native parity:
words 1011011 and 0111110 have offsets 421 and 422, opposite first
parities, and fixed-point distance

    1/115 < (153/16)(128/243)/115.

An additional arithmetic lattice condition would be needed.

Using only states 0001 and 0111 also does not yield the single
t=4 core. Their separate congruences leave 5747 common cores.
Core 3707 has candidates (U,B)=(3603204,5678490025) and
(600534,5028084721), respectively. They satisfy the separate
return constraints and the slope bound but are not full compilers;
other states and edges remove them. A proof cannot discard those
constraints or reuse the t=4 numerator cutoff at t+1 unchanged.

## Initial-state palettes

The proof of
[[theory/models_computation/L9574_vanishing_compiler_source_floor/_index|the compiler source floor]]
gives at the actual initial state s the stronger local form

    g>2/u_s-107/115.

Other slopes must be positive and finite in that compiler but need
not be small. Hence a palette of complete compilers whose cheap
initial windows cover every code would suffice. No theorem here
converts such a palette into one compiler with small maximal slope.

For an initial state a reaching b in i edges and returning in j,
the concatenated native return has length 7(i+j) and 5(i+j) odds.
If the outward native word has n steps and k odds, then

    u_b/u_a=3^(k-5i)2^(7i-n)
             <=3^(5j)2^(2i-5j).

For fixed total odd budget K=5(i+j), 3^min(n,K)/2^n is maximized
at n=K; this proves the bound. A bound on one initial slope
therefore gives finite bounds on every remote slope. Complete
cycle-and-edge joins give the following pointwise optima:

| Lookahead | Initial state | Minimum slope | Complete compilers under the initial test bound |
| --- | --- | --- | --- |
| 1 | 0 | 17/2 | 8 |
| 1 | 1 | 153/16 | 8 |
| 2 | 00 | 17/2 | 826 |
| 2 | 01 | 17/2 | 658 |
| 2 | 10 | 153/16 | 1270 |
| 2 | 11 | 153/16 | 1258 |

The one-symbol test bounds the selected slope by 153/16; the
two-symbol test uses 17/2 or 153/16 according to its first bit.
No smaller value is omitted. These finite equalities do not refute
an eventual palette improvement.

Mere forward retiming of 17g+12 cannot improve these pointwise
values at any lookahead. Its words 0111110 and 1100111 have least
prefix multipliers 1/2 and 9/16. Later macros multiply prefix
multipliers by at least 243/128, and (243/128)/2>9/16. A useful
repair must change native history, not only move forward on this
same comparison orbit.

## Infinite-state qualification

Shrinking slopes need not force unbounded constants along a
single source. For a chain g_j put u_j=(32/81)^j and
c_j=1-u_j g_j. Then F_j(g_j)=1 and the exact transition is

    F_(j+1) composed with sigma_e = T_10 composed with F_j,
    T_10(Y)=(3Y+1)/4.

Here c_j tends to 1. These maps are not integral on all unrestricted
future cylinders and do not give a full compiler. They refute only
the assertion about constants. Inverse output multipliers expand,
so the real-shadow contraction proof does not apply. Any useful
infinite-state extension must control the output multiplier and
transported terminal constants as well as source slopes.

The uniform full compiler family, initial-state palette and
unrestricted endpoint-history hybrid all remain open separately.
Their ability to give a fixed-source floor has not been connected
unconditionally to the full SLOW/FAST or characteristic-factor
coverage suppliers. No strict-weakness or keystone claim is made.
