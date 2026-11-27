---
name: theory/g0_cycles/L11648_bounded_offset_product_code/_proof
desc: "Valuation and resonance reduction to a finite ordinary convergence input."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11648_bounded_offset_product_code/_proof

***

## Exact row identity

Use the cyclic sequences on the [claim card](_index.md). Suppress the row
index; write A=T(a), B=T(b), c'=c_(j+1), S=e+f=u+v. Expanding the two
literal source rows and multiplying the two factor rows gives

    3(a+b)=9c+2+2^e-2^S c',
    2^u A+2^v B=R-2^S c',     R=9c+4+2^e.              (1)

Every valuation is positive. In particular e<=S-1. The proof uses these
literal identities and positivity, not just formal word totals.

## A small factor successor in every closed code

First suppose R!=0, and interchange a,b so u<=v. If u<v, valuation in
(1) gives u=v2(R). If u=v, its left side is divisible by 2^(u+1),
while S=2u>=u+1; hence u<=v2(R) again.

For every even c in [-32,32] and every e>=1 with R!=0, v2(R)<=9.
This has a complete finite check and an explicit infinite tail. For
e>=10, |9c+4|<=292<2^e and 9c+4 is nonzero, so
v2(R)=v2(9c+4)<=8. Enumerating e=1,...,9 and the 33 even offsets
has maximum nine, at c=28,e=8. The only zero R is c=-4,e=5.

Because A>0, division of (1) by 2^v, the bounds |c|,|c'|<=32 and
e<=u+v-1 imply

    B < 292/2^u + (32+1/2)2^u
      <= 16640+73/128 < 16641,       1<=u<=9.

The middle bound is checked for these nine integers; all entries are
exact rationals. Thus the odd positive integer B is at most 16639.

For the resonance R=0, equation (1) forces c'<0. Unequal u,v would
give valuation min(u,v) on its left side and at least S+1 on its
right side, since c' is even. Thus u=v; since S=e+f>=6, u>=3.
Dividing gives A+B=-2^u c', which is divisible by 16. Odd A and B
are therefore opposite modulo four, so their next valuations v2(3A+1)
and v2(3B+1) are unequal. The next code row cannot be resonant. A
closed code has at least one nonresonant row and hence a small factor
successor.

Both special arithmetic cases occur in literal positive rows:

| a | b | c | x=ab+c | (e,f) | (u,v) | (A,B) | c' |
| ---: | ---: | ---: | ---: | --- | --- | --- | ---: |
| 13 | 29 | -4 | 373 | (5,1) | (3,3) | (5,11) | -2 |
| 1046357 | 2389 | 28 | 2499746901 | (8,11) | (9,10) | (6131,7) | -6 |

These witnesses include resonant rows and input phases above the finite
convergence bound. No factor-height search bound is part of the reduction.

## Finite convergence input

Every odd positive integer at most 16639 reaches 1 under T. The retained
program checks all 8320 starts with unbounded integers, beginning with
only the known fixed point 1. For each new start it follows literal
steps until an already certified phase is reached, then certifies that
finite path. Encountering an unaccounted cycle fails the check; no
iteration cap or cached success is used. The largest accelerated length
among the starts is 101 at 13255, and the largest visited odd integer
is 9038141. The local proof only needs convergence, not those maxima.

The program is `source_admission/evidence/util/offset_obstruction.py`,
relative to the nonaffine_words research directory. The full entry point
on the claim card reruns it. The mathematical reduction and this finite
input are author-recorded, not independently reviewed.

A small factor successor in a cyclic factor sequence must consequently
belong to the fixed cycle 1. Following that factor around the finite
code shows that it is 1 at every row.

## Incompatibility with a nontrivial ordinary source

If the source cycle is nontrivial, all its odd phases are integers at
least 3. Over L cyclic code rows the 2L source edges telescope to

    2^(sum S) = product_j (3+1/x_j)(3+1/z_j)
             <= (10/3)^(2L) = (100/9)^L < 12^L.

The factor fixed at 1 contributes 4 at every row. The other positive
cyclic factor sequence contributes product_j(3+1/b_j)>3^L after
telescoping. Its equal-clock total would therefore give

    2^(sum S) > 4^L 3^L = 12^L,

a contradiction. A positive ordinary source cycle containing 1 is the
fixed point, proving the statement.

## Controls and scope

Positive integer admission is used in the small odd successor and its
finite convergence, and in the bound x_j,z_j>=3 for a nontrivial source.
The proof uses precisely the unit additive forcing, the multiplier 3,
and the exponent 2 at the fixed point 1. The formulas change for 3x-1
and 5x+1; the negative unit cycles fail positivity. At changed positive
forcing the finite convergence input and the final clock comparison do
not apply. No exclusion transfers unchanged to those controls.

In particular this is no proof of L526: existence of the displayed code
has not been shown for a hypothetical nontrivial ordinary source. The
source-relative unequal-clock repair is expressly outside the statement.
