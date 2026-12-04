---
name: theory/models_computation/L10950_arithmetic_product_finite_payers/_proof
desc: "Exact natural payers on 117 guarded returns and 65 odd-unit edges fail on fresh ordinary sources."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T23:31:54Z
---

# theory/models_computation/L10950_arithmetic_product_finite_payers/_proof

***

Let the body readers be defined as in
[[theory/models_computation/L10949_coupled_reader_bank_separators/_index|L10949's normalized boundary-body specification]].
Write q_s(u) for a body with its sign channel. At Q, use products

    q_s(mu)*r_(-s)(oddpart(243mu+s)).

The second argument is computed from the very same positive mu. It need
not itself be a Q boundary. No independent residue realizers are used.
For odd units use S(n)=oddpart(3n+1) and ungated bodies q(n), with products
q(n)r(S(n)). All maps and coefficients in these functions are nonnegative
integers. Fixed multiplication, finite carry or borrow, removal of initial
zero digits, canonical flush and tensor products give finite natural
readers for these arithmetic products. L10951 gives the complete direct
unit relation used to compare their two endpoints.

## The return witness

`assets/source_image_exact_primal.json` specifies 69 feature names and
nonnegative integer coefficients, including 22 new arithmetic-product
terms. A base name means q_s(mu); a pair name means the product above.
Their sum is g(s,mu). The largest coefficient has 271 digits. The
117 paths in `assets/source_image_data.json` are the 99 core-derived and
18 whole-source return paths of L10949; all are replayed literally.
Direct integer evaluation gives drop at least one on every path.

Therefore the arithmetic tuple (1,g(s,243^j u),j) when E=1, and
(0,0,j+1) when E=0, strictly decreases on all original 331 rows.
This finite fit does not prove a finite binary representation of the
composition g(s,243^j u); L10947 excludes a blanket closure argument.

The same g fails on a fresh genuine j=0 return
nu=541833983 -> 1028637953, corresponding to the original shortcut block
84808795 -> 161004199. Replaying the two-sign CRT families for j=0,...,12
and six successive positive progression members gives 75 positive drops
out of 156. The first failure is the displayed return. These failures
disprove universality of this fixed g, not of the arithmetic-product family.

Replacing the composition by a scalar-clock expression gamma^j*g(s,u)
also fails, even allowing real gamma>=0. The nonflip edge
227950557396993 -> 432749886308353 forces a lower bound on gamma, whereas
the flip edge 21673518054143 -> 41145819430913 forces an incompatible
upper bound on a positive power of gamma. The replay compares these bounds
as exact fractions; their full integer values are recomputed into output.
No rounded decimal is used to decide the contradiction.

## The direct odd-unit witness

`assets/unit_arithmetic_primal.json` specifies 41 feature names and natural
coefficients, including 13 pair terms. Evaluate its base bodies without a
GE sign gate (the positive channel), and define

    F(n)=sum_i weight_i*feature_i(n),
    f(1)=0,    f(n)=1+F(n) for odd n>1.

The halt gate is essential. The 65 listed sources are exactly those of
`L9496_reset_and_binary_affine_duals/evidence/assets/binary_dual.json`;
their targets are their actual S images. All 65 drops are positive integers.
Among the other 1299 odd units below 4096, this f fails 544 edges, first
17 -> 13. It pays 5 -> 1, 7 -> 11, 41 -> 31 and
51978239 -> 77967359. The eight consecutive odd shortcut edges from
51978239 to 1332145439 include four failures:
77967359 -> 116951039, 263139839 -> 394709759,
394709759 -> 592064639 and 888096959 -> 1332145439.

Each original GE core edge contains five odd steps, so this f would need
drop at least five across it. Exact replay gives 193 failures among the
331 rows, first 53851 -> 102235 (nu=344063). This is a necessary block
test, and no passing assertion for an enlarged core is made.

## Complete controls

The adapted native readout, evaluated with its native odd map, is tested
on every step of the cycles

| Map | Complete shortcut cycle | Number of odd steps |
| --- | --- | --- |
| 3x-1 | 5,7,10 | 2 |
| 3x-1 | 17,25,37,55,82,41,61,91,136,68,34 | 7 |
| 5x+1 | 13,33,83,208,104,52,26 | 3 |
| 5x+1 | 17,43,108,54,27,68,34 | 3 |

Each row returns to its first source after the last listed vertex. The
scalar drops telescope to zero although the required odd margin is
positive. The replay identifies failed odd-payment edges and failed full
lexicographic rank edges in every complete cycle. Vertices divisible by 3
in the 5x+1 controls are retained; the Collatz unit entry argument must not
be imported into that different map.

## Isolated flip witness and failed ordinary clock

The same evidence retains `assets/flip_exact.json`, a 66-term nonnegative
combination of original F1 and LSB coefficient-two readers on the original
canonical tail. Clearing its exact rational coefficients gives a natural
payer on all 168 flip rows and positive drops on 228 of all 331 rows.
For the rational normalization, adding k*v2(m) has incompatible necessary
bounds: original row 88 (295425030488063 -> 560845956317183) has clock
drop 7 and forces a lower bound, while row 57
(201405191668993 -> 382355168559103) has clock drop -30 and forces a
strictly smaller upper bound. The exact fraction comparison is replayed.
This witness pays only 75 of the 99 induced complete returns and 7 of
18 additional ordinary families. Its failure motivates complete return
constraints; it is not used as a premise for the two arithmetic-product fits.

## Verification scope

The integer witnesses prove finite existence and their explicit
counterexamples disprove universality of these two particular functions.
They neither exclude all arithmetic-product readers nor construct a paying
cone. The fresh ordinary counterexamples remain mandatory constraints for
any subsequent construction. The arithmetic and state relation are held;
universal coefficients and terminal payment remain open.
