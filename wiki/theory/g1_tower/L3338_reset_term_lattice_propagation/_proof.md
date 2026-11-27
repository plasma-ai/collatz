---
name: theory/g1_tower/L3338_reset_term_lattice_propagation/_proof
desc: |
  A cubic cross-ratio criterion, dyadic convergence, and a two-generator homogeneous ideal prove the rank and index bounds.
tags: []
sources: []
created: 2026-10-26T13:00:00Z
updated: 2026-10-26T13:53:16Z
---

# theory/g1_tower/L3338_reset_term_lattice_propagation/_proof

***

Homogenize a degree-at-most-n coefficient vector to a binary form of
degree n. Write

    u_j=E_j/a^S_j,       F_j(X,Y)=X+u_j Y.

The slopes a^S_j are units over R=Z[1/(2a)], so replacing L_j by
F_j does not change the localized lattice. The exact increment is

    u_(j+1)-u_j=eta (2^g_j-1) 2^T_j/a^S_(j+1).             (1)

Thus the u_j are distinct rational numbers, strictly monotone in the
ordinary real order, and form a convergent sequence in Z_2. The dyadic
valuation of the increment in (1) is exactly T_j.

### Cubic rank is a cross-ratio test

For any five distinct rational numbers v_0,...,v_4, the cubic
permutation products have precisely these five distinct forms, up to
the duplicate contributed by the two three-cycles:

    F_0 F_2 F_4,   F_1^2 F_4,   F_0 F_3^2,
    F_2^3,         F_1 F_2 F_3.                             (2)

An affine coordinate change normalizes v_0=0,v_1=1,v_2=x,v_3=y,v_4=z.
It preserves their coefficient rank. Put

    K=x^2 y-x^2 z+x^2-2xy+yz.

The five four-row minors of the coefficient matrix of (2), in the
displayed row order and columns 1,X,X^2,X^3, obtained by deleting
row 0,...,4, are respectively

    -(x-1)(x-y)(y-1)K,
      x(x-y)^2 K,
      (x-1)^2(x-z)K,
    -(y-1)(y-z)K,
    -(x^2 y-x^2 z-x^2+2xz-yz)K.                           (3)

Distinctness makes the second prefactor nonzero. Hence cubic rank is
four exactly when K is nonzero. Also K=0 is exactly

    cr(v_0,v_1;v_2,v_3)=cr(v_1,v_2;v_3,v_4),              (4)

where cr(a,b;c,d)=(a-c)(b-d)/((a-d)(b-c)). For example, in the normalized
coordinates, cancelling y-1 reduces (4) to
x(z-1)(y-x)=y(x-1)(z-x), whose difference is K.

### Failure on every window forces bounded depths

Suppose every cubic window in a tail has deficient rank. By (4), the
unique rational fractional linear map sending three consecutive values
u_j,u_(j+1),u_(j+2) to u_(j+1),u_(j+2),u_(j+3) also sends u_(j+3)
to u_(j+4). The maps for consecutive windows agree on three distinct
points and therefore are the same map. Write this fixed map as

    f(t)=(alpha t+beta)/(gamma t+delta),
    alpha delta-beta gamma != 0.

Then u_(j+1)=f(u_j) throughout the tail. Let u be the dyadic limit.
The denominator gamma u+delta is nonzero. Otherwise its numerator
would be nonzero, since the determinant is nonzero; f(u_j) would be
unbounded in Q_2, whereas it is the convergent sequence u_(j+1).
Consequently v2(gamma u_j+delta) is eventually constant. The identity

    (u_(j+2)-u_(j+1))/(u_(j+1)-u_j)
      =(alpha delta-beta gamma)/
        ((gamma u_(j+1)+delta)(gamma u_j+delta))             (5)

and (1) imply that T_(j+1)-T_j is eventually constant. But this
difference is g_j+d_(j+1), a sum of positive integers. The depths
are then eventually bounded. Its contrapositive proves that unbounded
depths force a full-rank cubic window in every tail.

### One full rational rank propagates

Fix such a window s. The permutation construction, by fixing the last
index or swapping the last two, gives for n>=3

    L_(s+2n) U_n(s)+L_(s+2n-1)^2 U_(n-1)(s)
        contained in U_(n+1)(s).                           (6)

If U_n(s) has full rational rank, the first summand is the entire
codimension-one space of degree n+1 forms divisible by L_(s+2n).
The second contains L_(s+2n-1)^2 L_(s+n-2)^(n-1), using the reverse
permutation in U_(n-1)(s). Distinct roots show that this form is not
divisible by L_(s+2n). It supplies the missing dimension. Starting
at n=3 proves full rank for every later order, including the two
consecutive bases needed below. All forms still use the original X;
this is not a change of bank.

### A squared carry factor suffices at each order

Let A=X+uY and B=X+vY over R, with delta=v-u. Their homogeneous ideal
satisfies

    B^2-A(2B-A)=delta^2 Y^2.

Every degree n form, n>=2, is A times a degree n-1 form plus a scalar
multiple of Y^n. It follows that

    delta^2 Sym^n(R^2)
        contained in A Sym^(n-1)(R^2)+B^2 Sym^(n-2)(R^2). (7)

For A=F_(s+2n-2), B=F_(s+2n-3), equation (1) makes delta a unit of R
times C_(s+2n-3). In particular delta is a unit for unit gaps.

Full rank of the finite base lattices guarantees an annihilator D:
take the least common multiple of their quotient exponents and remove
all prime factors dividing 2a. Put D_(m-1)=D_m=D. The integer D_n in
the statement is a multiple of D_(n-1) and D_(n-2). Inductively,
multiplying (7) by D_(n-1), and using (6) with n replaced by n-1,
proves

    D_n Sym^n(R^2) contained in U_n(s) tensor R.             (8)

The quotient has n+1 invariant factors, each dividing D_n over R.
Therefore its integer order coprime to 2a divides D_n^(n+1). In bits,

    log2(index away from 2a)
       <=(n+1)(log2 D+2 sum_(k=m+1..n) g_(s+2k-3)).         (9)

This proves the stated O(n^2) bound for bounded gaps and the O(n)
bound for unit gaps. No assertion about disappearance of a prime
defect is required.

### Exact two- and three-primary terms on increasing unit-gap tapes

Now take a=3, s=0, g_j=1 and strictly increasing d_j. Both S_j and
T_j are strictly increasing and strictly convex, and the compatible
dyadic bank has v2(L_j(rho))=T_j. The
[[theory/g1_tower/L3337_unweighted_term_jet_index/_index|exact dyadic jet theorem]]
gives the dyadic exponent sum rT_(r-1).

For the ternary exponent put b_0=0 and b_k=kS_(k-1) for k>=1. Every
coefficient of X^k in a permutation product is divisible by 3^b_k:
its k marked rows and columns are distinct, their total index is at
least k(k-1), and convexity minimizes the sum of their S clocks at
kS_(k-1). Equality forces the first k rows and columns paired in
reverse order. A zero unmarked constant cannot invalidate a lower bound.

For each 1<=k<=n reverse those first k indices and fix the rest. Its
coefficient of X^k has valuation exactly b_k, because the minimizing
choice is unique and all its remaining constants E_(2i), i>=k, are
ternary units. Those constants are units by the unit-gap recurrence.
For any other positive column l the same permutation cannot attain
the corresponding minimum: its first value would have to be l-1.
The n-cycle attains the unit constant coefficient and no positive
column minimum when n>=3. After division of column k by 3^b_k the
n+1 witness rows have unit determinant modulo 3. This proves the exact
ternary exponent sum b_k. Combining these two exponents with (8),
using m=4, gives the final covolume formula.

### Controls and the remaining gap

The rank argument and (7) work for a=3,eta=-1 and a=5,eta=1 as well.
Only the explicitly stated ternary formula uses multiplier 3 and unit
gaps. Actual constant-bank cycles have fractional-linear intercept
sequences and deficient rational ranks; they are not excluded.

Conversely, full rational rank does not exclude a positive integer.
The 3x+1 orbit from seed seven has original bank M=1 and reset data
d=(3,1,1,1,...) and g=(1,2,3,1,1,...). At its first cubic window
the normalized intercepts give x=5, y=269/9, z=1319/27, and
K=173056/243 is nonzero. Thus all its term lattices from order three
onward have full rational rank, although its orbit reaches the known
cycle. Its positive-margin polynomials must vanish at M=1. The seed
and bank are distinct: the retained seed-coordinate fixture is
Delta(s)=9(s-7)/4096.

Unit gaps are essential to the constant annihilator conclusion.
For a=3,eta=1,g_j=3, every E_j is divisible by 7. Every constant
coefficient in U_n is then divisible by 7^n. Thus any annihilator
of its ambient quotient must have 7-adic valuation at least n.
For strictly increasing depths these lattices have full rank, so this
is a counterexample to deleting the carry factors in (8).

For g_j=1 the bounded away-prime annihilator can coexist with deficient
rank modulo 7 at every order. The explicit depths
d_j=12j+1+6t_j, where t_j is binary digit-sum parity, have normalized
intercepts alternating 0 and 5 modulo 7. Their degree-n term space
modulo 7 is spanned by X^(n-2k)(X+5Y)^(2k),
0<=k<=floor(n/2), and has dimension floor(n/2)+1. This is consistent
with a bounded annihilator exponent and a growing number of invariant
factors. The finite evidence recomputes that defect.

Finally, neither a full rational span nor its covolume estimates bound
the height of a polynomial in a prescribed nonzero dyadic value class.
The same integer X must realize the full tape before its dyadic
precision yields an integer inequality. That height and nonvanishing
requirement is the remaining supplier problem.
