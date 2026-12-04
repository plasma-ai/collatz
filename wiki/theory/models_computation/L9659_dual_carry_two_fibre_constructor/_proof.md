---
name: theory/models_computation/L9659_dual_carry_two_fibre_constructor/_proof
desc: "Source-coupled carry recurrence, exact fibre subtraction, finite literal costs and the integral collision."
tags: []
sources: []
created: 2026-10-28T17:15:00Z
updated: 2026-10-28T17:15:00Z
---

# theory/models_computation/L9659_dual_carry_two_fibre_constructor/_proof

***

## Integral dual recurrence

Retain one complete exponent word e, original D=2^A-3^K>0 and rotations
x_a=rho_a/D satisfying 2^e_a x_(a+1)=3x_a+1. All indices are cyclic.
For any integer carry vector C satisfying the divisibilities

    2^e_(a-1) C_a-3 C_(a+1)=D v_a,

v is an integer vector on the rotations. Source recurrence gives

    D sum v_a x_a
      =sum C_a(2^e_(a-1)x_a-3x_(a-1))
      =sum C_a.

Also sum v_a is congruent to sum C_a modulo two. Hence the trace of C
is exactly the original numerator of the literal image and its parity
is the literal coefficient-sum parity. Quotient coefficients can all
be zero, so this is a vector on the permitted complete list.

Define the cyclic residues modulo the original D by

    b_0=1,
    b_(a+1)=2^e_(a-1) 3^(-1)b_a,
    tau=sum_(a=0)^(K-1) b_a.

The inverse exists because D is prime to three. The recurrence closes
since 2^A=3^K modulo D. All b_a are units when D>1; the construction
also makes sense for D=1 in its single residue class.

For each r modulo D choose the centered integer representatives
C_a^0 of r b_a, in [-(D-1)/2,(D-1)/2], and put S=sum C_a^0. Let N be
the unique even representative of S modulo D in (-D,D). Choose j with
e_(j-1)=m=min e_i, put t=(N-S)/D and set

    C_j=C_j^0+D t,  C_a=C_a^0 for a!=j,
    v_a=(2^e_(a-1) C_a-3C_(a+1))/D.

All divisions are exact, sum v_a is even, and v.x=N/D has magnitude
less than one. This conclusion permits N=0; its exact count follows
below and is essential.

## Finite coefficient costs

Since |S|<=K(D-1)/2 and |N|<D, we have |t|<1+K/2, so
|t|<=B=ceil(K/2). Before correction, summing the absolute-value bounds
on the coefficients gives a mass strictly below
(sum 2^e_i+3K)/2. The correction changes only coefficients j and j-1,
by 2^m t and -3t, respectively. Therefore

    mass(v)<(sum 2^e_i+3K)/2+B(2^m+3),
    height(v)<(2^E+3)/2+B max(2^m,3),
    support(v)<=K,  E=max e_i.

For K=1 the two affected coefficients coincide; the same bounds hold
because |2^m-3|<=max(2^m,3). Thus every cost remains explicit, including
the cost of a large exponent. No coefficient bound independent of the
word is asserted.

## Exact zero fibre and distinct vectors

The trace multiplier is coupled to the actual source numerator:

    2^(A-e_(K-1)) tau=rho_0 (mod D).

To prove this, the carry solution for the literal vector E_0 is

    C_0=2^(A-e_(K-1)),
    C_a=3^(K-a)2^(e_0+...+e_(a-2)),  1<=a<K.

Its trace is the original numerator rho_0. Modulo D its entries are
C_0 b_a, and C_0 is a unit. Hence

    gcd(D,tau)=gcd(D,rho_0)=g.

The map r -> r tau modulo D has kernel of size g and image of size
D/g. Exactly g of the constructed even traces are zero; all other
D-g traces have 0<|N|<D. There are D/g-1 distinct nonzero image values,
each attained g times.

The constructed vectors themselves are distinct. If two were equal,
their carry difference would satisfy the homogeneous cyclic recurrence
2^e_(a-1) Delta C_a=3 Delta C_(a+1). One complete turn implies
(2^A-3^K)Delta C_0=0, so every Delta C_a is zero. Their residues at
zero then give the same r modulo D. The count concerns actual finite
coefficient vectors, not independent residue assignments.

In particular r=1 is nonzero exactly when tau is nonzero modulo D,
or equivalently g<D. Integrality of one rotation is equivalent to
D dividing rho_0 and hence g=D. The recurrence propagates this
integrality around the word: each next quotient has odd numerator
divided by odd D, so its rational denominator is prime to two; if it
also divides 2^e_i, it must be one. The rotations are then odd, and
the maximal-block quotients are integers by their analogous dyadic
formula. Conversely an ordinary integral source plainly has g=D.

Thus on an ordinary source all D even images constructed here are
zero. This is the exact failure of a universal nonzero supplier.

## Odd trace and changing lifts

Instead choose the unique odd representative N in [-D,D). The same
construction has odd coefficient sum and the same stated cost bounds:
the estimate |t|<1+K/2 still holds. The g colliding classes now all
have N=-D and image -1; the other D-g images lie strictly inside
(-1,1). The zero fibre becomes a unit boundary fibre.

The even and odd representatives of each residue differ by D, so the
two vectors differ by one signed edge vector
2^m E_j-3 E_(j-1), whose image is one and mass is at most 2^m+3.
When m=1 the extra mass is at most five.

Changing any integer lifts leaves N modulo D unchanged. If that
residue is zero and the coefficient sum is even, the trace is an even
multiple of the odd D. Every nonzero such trace has magnitude at least
2D. Thus a different lift, including one using positive height, cannot
create a forbidden even image below two inside this collision class.
One must first supply a reason that this ordinary class cannot occur.

## One block and two coupled blocks

For e=(1^(K-1),e), the same recurrence gives

    tau=2^e-2 (mod D),
    g=gcd(D,2^(e-1)-1),  D=2^(K-1+e)-3^K.

Indeed b_a=2^(e-1)(2/3)^a for 1<=a<K; summing this geometric
progression and using 2^(K-1+e)=3^K modulo D gives the trace formula.
The K=1 case follows directly. The factor two is a unit modulo D,
giving the displayed gcd. The exceptional divisibility is retained;
the count alone does not exclude it.

For e=(1^(k-1),e,1^(l-1),f), direct composition gives

    rho_0=3^l(3^k-2^k)+2^(k-1+e)(3^l-2^l),
    D=2^(k+l-2+e+f)-3^(k+l),
    2^(k+l-2+e) tau=rho_0 (mod D).

These are coupled through the actual original numerator. Arbitrary
block interleavings use the same cyclic carry recurrence; there is
no independence or CRT hypothesis.

## Dilute shadow and a linear mass bound

Let the word be (1,2)^n with final exponent 2+t, where n,t>=1 and
D=2^(3n+t)-3^(2n)>0. Put R=8/9 modulo D. Its even-position residues
other than b_0 are 2^t R^j; its odd-position residues are
(4/3)2^t R^j. Since 2^t R^n=1, summing gives

    tau=20(2^t-1) (mod D),
    g=gcd(D,5(2^t-1)).

If D>20(2^t-1), the r=1 even trace is exactly 20(2^t-1). Its
literal residual is therefore positive and below one.

In this case C_0^0=1 and D>2^(t+2)+3. The large carry weight at index
zero contributes (2^(t+2)+3)/D<1 to the base mass bound. All other
weights sum to 12n-7. The base mass is an integer less than
(12n-7)/2+1, hence at most 6n-3. Choose j=1 for the correction;
|t_correction|<=n and its mass increment is at most 5n. Therefore

    mass<=11n-3,  height<=3n+2,  support<=2n.

For the height bound, the two base coefficients affected by correction
have absolute value at most two: the one involving the large exponent
has bound below 1+3/2, and the next has bound below (2+3)/2. Every
other base coefficient has absolute value at most three. The two
increments have magnitude at most 3n and 2n. This includes n=1.

For the [[theory/models_computation/L9654_odd_triple_shadow_counterexample/_index|fixed large source]], n=2119641 and t=360180, the held
bound D/2^(3n+t)>1/200000 implies D>20(2^t-1), since
2^(3n)>4000000 already for n>=8. The residual above has mass at
most 23316048, height at most 6358925 and support at most 4239282.
This uses the cited author-recorded conductor bound at its existing
standing; it is not a fresh independent verification. It does not
contradict any fixed-mass barrier, since the permitted mass grows.

## Complete finite tests and controls

The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/evidence/_index|replay]] reconstructs coefficients and original numerators for
every reported vector. The r=1 even witnesses have these exact costs:

| Source | Mass | Height | Support |
| --- | ---: | ---: | ---: |
| Complete 41-letter locality source | 46 | 8 | 27 |
| Complete 971-letter crude-size counterexample | 1226 | 29 | 720 |
| Shadow n=20,t=4 | 40 | 5 | 29 |
| (1,1,2,2,2) | 8 | 4 | 4 |
| (1,2,2) | 10 | 5 | 3 |
| (1,1,3) | 6 | 4 | 3 |

The last three images are respectively -10/13, -4/5 and -4/5.
The finite parameter checks include 287 positive one-block cases,
1363 two-block cases, 808 shadow cases, and 641 residue classes on
small one-block sources. Complete fibre enumerations also run on the
calibrations, five-edge word, four native cycles and terminal controls.

Replacing 3 by the native multiplier p in the carry recurrence gives
literal image c sum C_a/D for the map px+c, taking D=|2^A-p^K|.
For every tested native integer cycle the even images are zero and
the odd images have norm one. Terminal repetitions behave the same
way. The recurrence, parity and positive coefficient bounds therefore
do not distinguish a forbidden ordinary 3x+1 cycle from these controls.
No noncollision assumption has been proved by the construction.
