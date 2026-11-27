---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/rational_power_scope
title: "Rational-power windows and the scope of literal repetition"
desc: "The binary equivalence, formal-window quantifiers, affine commutants, and a positive original repetition certificate with full primitive content."
tags: []
sources: []
created: 2026-10-28T11:54:18Z
updated: 2026-10-28T11:54:18Z
---

# Rational-power windows and the scope of literal repetition

***

[[theory/g2_divergence/L4579_binary_rational_power_equivalence/_index|The exact rational-power equivalence]] reformulates the
binary integer instance. At P=243,Q=128 it retains the original
arithmetic class y_0=107 modulo 115 and z_0=(36y_0-172)/115.
It does not exclude that class. The finite source exclusion L9445 still
needs arbitrary-source amplification; binary exclusion would in turn
need general-H2 extraction to settle L528.

## What formal real windows do and do not show

For every formal binary sequence s, the tail

    eps_n=[s_n-(1-r)sum_(j>=1)s_(n+j)r^(j-1)]/P, r=Q/P,

lies in [-1/P,1/P]. This does not provide integer nearest terms or one
ordinary source. It rules out exclusion from these formal bounds alone.
For the Thue--Morse sequence the origin identity is

    eps_0=-E(r)/P,
    E(r)=[1-(1-r)product_(j>=0)(1-r^(2^j))]/(2r).

The origin identity is not a proof of sup_n |eps_n|<=E(r)/P.
No such all-shift bound is used here, and no external rational-power
theorem is imported as a premise.

Every finite binary word has a positive original CRT lift, but its source
may increase with its length. This does not prohibit a bound excluding
all sources up to X after f(X) steps, or showing that the least positive
surviving source tends to infinity. Finite nonempty levels can have empty
intersection, as the elementary sets {n in N:n>=L} demonstrate.
A residue-class count is not automatically a count of representatives
below X. Source-height-dependent finite estimates remain legitimate.

## Literal repetition retains coefficient height

For a shortcut segment V from time u of length v and o odd steps,

    2^v x_(u+v)=3^o x_u+b_V,
    K=(2^v-3^o)x_u-b_V=2^v(x_u-x_(u+v)).

The inequality v2(K)-log2|K|<=0 for nonzero integer K concerns its
evaluated size, not the height of its coefficient pair pulled back to
x_0. It cannot retire a repeated-window supplier. The original consumer
is 2^nu<=|a z_0+b|<=(z_0+1)max(|a|,|b|), on one primitive nonzero row.

An exact finite witness is the literal macro tape (011)^10, where
0 has shortcut parity 1101110 and 1 has parity 1110110. Its positive
original source is

    z_0=19932305030914535211302413741624076918186732246173601755682116700.

The length-six macro windows at positions 0 and 3 agree. Their complete
positive pair is

    (A,B)=(12251755,16614796), gcd(A,B)=1,
    A z_0+B=128^3(z_3-z_0)>0,
    2^63 divides A z_0+B, A+B<2^25.

Here z_3 is the macro state after three blocks. The conservative
repetition certificate therefore has more than 38 bits of l1 surplus;
its actual valuation is 212. The checker reconstructs the original
residue, all thirty macros and all 210 shortcut steps. This is a finite
positive-source witness, not a fixed infinite source or an unbounded
supplier. It keeps the repetition alternative open at its genuine
occurrence and source-price requirements.

## Whole-domain integer affine commutants

For F(qa+s)=pa+s, s in {0,1}, let g(y)=m y+t be an integer affine
map that maps the entire legal residue domain into itself and commutes
with F there. Comparing the two branches forces t+ms in {0,1}
for s=0,1. The resulting four maps are 0,1,y,1-y. If nonconstancy
is imposed, only identity and involution remain. The involution sends
107 to 9 modulo 115 and a positive growing orbit to a negative one;
it gives no positive original-source descent. This whole-domain result
says nothing against a non-affine or source-dependent map.

## Controls and complete content

The macro filter (P,-P-Q,Q) kills the homogeneous factor P/Q. With
original ternary deposits 172,136 its pair is (0,-36), full content
36 and primitive (0,-1), precision zero. The quinary deposits 564,264
give (0,-300) with the same primitive outcome. The full-digit seed-four
map is a different control: its filter evaluation is 52, raw complete
pair (0,851968), full content 851968, and primitive (0,1), precision zero.
Its retained sourceful filter instead lies on the seed-zero line, has
sixteen zero columns and first defect -256; a zero evaluation is not
consumed. The exact source regressions also retain the index-two,
rank-31 and cyclic target-order obstructions.

Signed positive cycles through 5 and 17 fail DIV. At denominator two
the binary map grows from every integer y>=2, while y=1 is fixed with
xi=0. None of the real phase statements excludes these controls.
The changed quinary multiplier has different clock plateaus and forcing
constants. Full source, full gcd, and nonzero evaluation at the same
precision index are required throughout.

The retained [evidence entry point](../quantitative_banks/coherent_occupancy/evidence/main.py)
reconstructs these finite witnesses and controls without private inputs.
The binary equivalence and quantifier arguments are the displayed
mathematical proofs, not consequences of finite checking.
