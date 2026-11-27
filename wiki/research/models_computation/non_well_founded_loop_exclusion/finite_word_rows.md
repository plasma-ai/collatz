---
name: research/models_computation/non_well_founded_loop_exclusion/finite_word_rows
desc: "Finite integer row comparisons, exact negative-cycle tails, and a control that defeats the row-only relaxation."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/models_computation/non_well_founded_loop_exclusion/finite_word_rows

***

The [[research/models_computation/non_well_founded_loop_exclusion/reducible_couplings|coefficient construction]]
can be filtered by finite words before its leading-unit column is chosen.
This is a necessary-condition tool. Its row comparisons do not by themselves
supply a context-compatible interpretation.

## Exact finite offsets

For 0<=l<2^k and h>=1, the shortcut map Phi satisfies

    Phi^k(2^k h+l)=3^o h+c,  0<=c<3^o,             (1)

where o and c depend only on k,l. Park each new ternary digit immediately
to the right of the untouched high numeral h, by pushing it through the
remaining low binary digits. Each dynamic step consumes one low binary
digit; an odd step adds one ternary digit. After k steps there are exactly
o ternary digits and no remaining low binary digits. Their value gives
(1), including the range of c. No leading-unit rule is used in this part.
If o>0, the last odd step and subsequent divisions by two give c!=0 mod 3.

Let M_l denote the product of the k binary digit matrices, read from the
least significant digit as row factors, and let N_c similarly use exactly
o ternary digits, allowing leading zero digits. A valid coefficient system
then gives the row comparison

    r M_l >= r N_c.                                 (2)

The difference is a sum of dynamic and carry defects multiplied by
nonnegative context matrices. Closing the comparison on an arbitrary
high numeral still uses the normalization inequalities
X(3n+d)<=N_d X(n). The three leading-unit inequalities alone have not
been shown here to recover all of those comparisons from (2).

There is an exact size-error bound. If t_1<...<t_o are the one-based
positions of the odd steps, then

    c/3^o-l/2^k = sum_(j=1)^o 1/(2^(k-t_j+1) 3^j)
                 <=2^(-o)-3^(-o).                  (3)

Indeed k-t_j>=o-j, and the resulting geometric sum is the displayed
bound. For l=2^k-1 all steps are odd, and equality holds in (3).
The error divided by 3^(-o) is then (3/2)^k-1, which is unbounded.
Thus a uniform O(3^(-o)) estimate is false. Any probabilistic meaning
of a typical-word estimate needs separate hypotheses and proof.

## Negative cycles give two different rows

Suppose -m is a negative integer cycle point for Phi, with period p and
o odd steps. Direct iteration of the affine branch maps gives, for
every j with 2^(jp)>m,

    Phi^(jp)(2^(jp)h-m)=3^(jo)h-m,
    l=2^(jp)-m, c=3^(jo)-m.                         (4)

All inputs in (4) are actual positive integers when h>=1. The offset
is 3^(jo)-m, not 3^(jo)-1 unless m=1. In particular, -5 has p=3,o=2
and c=4 for j=1; -17 has p=11,o=7 and c=2170.

Choose fixed a,b with 2^a>m and 3^b>m. Put

    u_m=r M_(2^a-m), v_m=r N_(3^b-m),

where these products have exactly a and b digits. For sufficiently large j,
(2) becomes

    u_m T^(jp-a) >= v_m C^(jo-b).                  (5)

The initial rows u_m and v_m are different in general. Equation (5)
does not give a one-period comparison w T^p>=w C^o for one common row.
Such an identification would be an additional unproved input.

## A row-only filter admits the sign control

Let P and Q be the permutation matrices for j -> 2j and j -> 2j+1
on residues modulo 3, acting on columns. Put N_d=e_d 1^t, where
e_d is the d-th coordinate vector, with indices 0,1,2. Define

    F=((P,e_0),(0,1)), T=((Q,0),(0,1)),
    A=diag(N_0,1), B=diag(N_1,1), C=diag(N_2,1),
    r=(2,1,1,0).

These are nonnegative matrices and the binary rows are nonzero. Exactly,

    rF-r=(0,0,0,2),
    rT-rC=rT-rB=(0,1,0,0),
    rC=(1,1,1,0).

Nevertheless (2) holds at every depth both for 3x+1 and for the native
3x-1 rule tR -> 1R. On the phase, the binary row is a permutation of
(2,1,1). When an odd step occurs, the ternary row is (1,1,1), since
its offset is nonzero modulo 3. With no odd step, both rows agree.
The binary off-column is nonnegative and the ternary off-column is zero.

This example has a nonzero even row and a positive observed C row.
Its full interpretation fails: at leading column (1,1,1,1)^t the A
boundary difference is (2,-1,-1,0)^t, and CF-FB has off-column
(-1,0,1)^t. It therefore gives no descent along a native control loop.

The counterexample separates the row filter from its missing supplier.
An exact phase algebra and arbitrarily deep row comparisons can both
pass while the full carry-and-boundary completion fails. The construction
task remains to satisfy that full completion, or to replace it by a
different contextual proof. The negative control cannot be required
to fail a relaxation from which the loop's contextual inequalities
have been omitted.
