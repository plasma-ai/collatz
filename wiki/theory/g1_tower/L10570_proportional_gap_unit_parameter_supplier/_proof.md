---
name: theory/g1_tower/L10570_proportional_gap_unit_parameter_supplier/_proof
desc: Evaluation at one retains the original normalization and isolates a sufficient affine coefficient bound from homogeneous short-input counting.
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: '2026-10-29T00:00:00Z'
---

# theory/g1_tower/L10570_proportional_gap_unit_parameter_supplier/_proof

The bank polynomials are affine. The degree d below is the degree in
the auxiliary parameter, whose normalization and coefficient cost must
still be paid before obtaining those affine bank polynomials.

Let x0=2^13/a^10, with a=3 or 5. Take the actual grouped source
polynomials P_delta^x(x), C_delta^x(x) of L10562 and set

    P_delta^1(y)=P_delta^x(x0 y),
    C_delta^1(y)=C_delta^x(x0 y).

At y=1 these are exactly F_delta times the original field sources.
Choose integral V_delta(y), put U_delta=t^e_delta V_delta, and impose
the five coefficientwise descent equations on sum U_delta P_delta^1.
The original, integral inputs are

    v_delta=a^(Emax-E_delta) V_delta(1).                 (U1)

Thus the complete original-input bound is

    log2 ||v||_W <= s h^2+log2 H(V)+O(h+log(d+1)),
    s=(37/120)log2(a),

where H may be the coefficient 1-norm. Polynomial coefficients carry
the cost of the variable change. There is no extra a^(10d) in (U1),
and no discarded even normalizer. The construction uses exact source
polynomial evaluation and descent; it requires no formal theta
functional identity in y.

## Uniform homogeneous estimate and the missing affine statement

The coefficient of y^k in a source matrix has the geometric factor
x0^k. After this is removed, a source term selects at most 2h roots;
its remaining q exponent is between 0 and 9. Its denominator divides
a^(22h+9), its dyadic exponent is at most 30h+O(1), and there are at
most 2^(2h) root selections. A multiplier shift s contributes
x0^(-s)=a^(10s)/2^(13s). Hence a degree-d coefficient equation, after
an explicit row scaling, has integer entries bounded by

    2^(32h+13d+C) a^(22h+9+10d),

for a fixed constant C. Rephasing changes C only by a constant.

On the two progressions, N=2D+2=h/3+2. Source degree is at most
floor(31h^2/50). At d=h the unknown count n=20N(h+1) and equation
count R<=5(floor(31h^2/50)+h+1) satisfy

    n-2R >= (7/15)h^2+(110/3)h+30 >0.

The same box argument as L10563 therefore supplies a nonzero integral
homogeneous tuple of coefficient log height O(h). Taking a tuple of
least sum 2^s|coefficient_s| removes a common y-1 factor, so its
evaluated input is nonzero. This does not force the specified parity
character, or a nonzero scalar output.

The live AFFINE statement is: for unbounded h in either progression,
find a tuple of degree O(h) in this exact integer kernel such that

    ell_h(V_delta*(1))=1,
    log2 H(V)=o(h^2).

The parity lemma then supplies an exact nonzero bank value. Its full
margin is at least gamma h^2-log2 H(V)-O(h+log(d+1)), with gamma>0
as in L10567. This is a complete conditional route to the
fixed-tape exclusion. Its affine hypothesis remains unproved.

## Cofinal membership at a larger, fully charged degree

The adjugate argument in L10568 also applies to this model.
The least nonconstant q exponent is at least m-D-1>=40, so the
grouped source still has constant term 1. Its coefficientwise dyadic
stability and the same constant five-column minor persist. Its degree
is at most floor(L/10), where L=2hm-h^2-(D+1)^2. Thus it gives an
odd integral polynomial tuple of degree at most 5 floor(L/10).

The complete denominator a^(5(L+22h)) and the ordinary estimate remain
the ones in L10568. The quadratic height cost is not reduced
by regrouping. At y=1 the cofactor inputs are exactly the adjugate inputs. This proves cofinal polynomial membership,
but neither the linear-degree nor the useful-price requirement.

## Exact integer-kernel transport

For a fixed degree d, let B_x be a full integer basis of the rephased
x-model kernel. The same rational kernel in the y coordinate contains
the integer row lattice

    B_initial = B_x diag(2^(13s) a^(10(d-s))),

with s the polynomial degree of each coordinate. This is the change
V_s=x0^s W_s with its entire a^(10d) denominator paid first.
The full new kernel is obtained by saturating this lattice at 2 and a.

For every other prime the diagonal map and scalar normalizer are units,
so saturation there is already inherited from B_x. Conversely, if V
is any integral tuple in the new rational kernel, then
2^(13d) V_s/x0^s is an integral tuple in the old kernel. Therefore

    2^(13d) a^(10d) V belongs to B_initial.

This proves both prime support and bounds of 13d and 10d on the
numbers of saturation rounds. In one p-round, row relations modulo p
give exactly (1/p)B intersect Z^n: keep the pivot rows and divide each
free-row relation by p. Every division is checked coefficientwise.
When the row rank modulo p equals the rational row rank, p-saturation
is complete. No output-content conjecture enters this operation.


## Scope of the finite repair

L10569 supplies a degree-four odd tuple in this model at h=12,a=3,
with every original cost paid. The retained full rephased x kernel can
be transported by the exact saturation algorithm above; at degree 4
the removed index is 2^297 3^261, in 13 and 10 rounds respectively.
Neither this index nor the explicit tuple yields the unbounded-order
affine height estimate. The coefficient bill changes with the variable;
it is not erased by evaluation at 1.

**Verification.** Author-recorded argument. The finite replay verifies
the full x kernel by exact equations and coprime maximal minors, checks
the saturation divisions and index, and verifies the retained unit tuple
coefficientwise and at the original bank. No all-prime output-content
estimate or independent tier is used.
