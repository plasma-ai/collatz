---
name: theory/g1_tower/L3909_deep_block_odd_budget_barrier/_proof
desc: Proof with exact source, conductor and scope qualifications.
tags: []
sources: []
created: 2026-10-27T23:03:38Z
updated: 2026-10-27T23:03:38Z
---

# theory/g1_tower/L3909_deep_block_odd_budget_barrier/_proof

***

Let w be any finite concatenation of A_D=1^D0, D>=3, and
B_D=1^D010, D>=4. Write t=|w|, s=s(w), q=v3(n).
The proof consumes [[theory/g1_tower/L3904_equal_odd_bank_prefix_transport/_index|L3904's complete matching-odd transport]],
whose rules are restated below. All sources are ordinary positive integers.

If w is empty, s=0. For q=0 the only allowed heads are doublings
of n. For q>0 no inverse odd can follow any number of doublings of
n, since 3 divides n. Thus the empty-word case also gives u>=n.
Assume below that at least one block is present.

## The complete equal-odd state

Put Y=x+1. The shifted branches are 3Y/2 and (Y+1)/2. After matching the
same number of original and inverse odd steps the inverse source is

    B=2^j Y+b.

The exact full-prefix rules are

    PE: (j,b) -> (j-1,b+2^(j-1));
    PO(a): (j,b) -> (j+a,[2^(a+1)(b-1)+2]/3),  a>=0.

PO corresponds to a inverse evens and then one inverse odd. Retain it iff
the new b has no ternary denominator. Starting from the empty head (0,0),
these rules enumerate all heads ending at an inverse odd step. This follows
by cutting a head after each successive inverse odd. At each matching cut,
the actual source and original Y are integers, so b is dyadic. Conversely,
dyadic final b and integral endpoint force every intermediate reverse guard
by Z[1/2] intersect Z[1/3]=Z. No odd-count or padding branch is omitted.

Once j>=0, dyadic b is an integer: the affine row formula for b has only
a possible ternary denominator at such a j.

## 2. A cone invariant

For 0<c<1 define K_c by

    j>=0,  b integer,  1-2^j <= b < c*2^j.

Its j=0 state is necessarily (0,0). Let eta=b/2^j.

For j>=1, PE preserves the lower bound: its new b is at least
1-2^(j-1). It changes eta to 2*eta+1. For j>=0, PO preserves the lower
bound, because

    b'-(1-2^(j+a))
       =[2^(a+1)(b-1)+3*2^(j+a)-1]/3
       >=(2^(j+a)-1)/3 >=0.

It also satisfies

    eta'=(2/3)*eta-(2/3)*2^(-j)*(1-2^(-a)) <=(2/3)*eta.

The only PE exception is (0,0)->(-1,1/2). Its first legal PO has odd
a>=1, and gives j'=a-1>=0, b'=(2-2^a)/3. This satisfies the lower
bound and eta'<=0. Subsequent PO steps obey the ordinary inequalities.

Therefore a reverse A_D block sends K_c into states with the same lower
bound and eta<(2/3)^D*(2*c+1). For c=8/11 and D>=3 this is at most c.
It also works for c=112/115 and D>=3.

For B_D first reverse its final shallow 10. The intermediate bound is
eta<(2/3)*(2*c+1). Crucially, its j=0 state is still (0,0), although this
upper bound may exceed one. To check this, either the input was (0,0)
and the first padding was a=1, or it had j=1 and the padding was a=0.
In the latter case the input integer b is in {-1,0,1}, since c<1;
the new b=2*(b+1)/3 is integral only when b=-1, giving b'=0.
An input j>=2 cannot give j'=0.

Now reverse the other even and the D deep odds. The exceptional j=0
case is therefore still the one already handled. The final upper bound is

    eta < (2/3)^D * ((8/3)*c+7/3).

For D>=4 and c=112/115 this is at most c, since
(16/81)*((8/3)*(112/115)+7/3)=112/115.
Thus K_(112/115) is invariant under arbitrary mixtures of A_D and B_D;
K_(8/11) suffices for pure A blocks. This proof has no cost cap on j or a.

## 3. Every head with S<=s

At every complete-block cut K_c holds, starting from (0,0). At an
intermediate cut after at least one matched odd in the current run,
j>=0 and b>=1-2^j. Consequently

    B>=2^j*(Y-1)+1>=Y,      since Y>=2.

Just before that first odd, an input j>=1 has the same lower bound after
PE. The exceptional input (0,0) instead gives B=(Y+1)/2. This is exactly
the original value after that even step. All such original positions in
A_D and B_D are larger than their block's starting value: the smallest
homogeneous factors after an even are respectively
3^D/2^(D+1)>1 and 3^(D+1)/2^(D+3)>1. All affine constants are positive.
Positions inside an odd run are also larger than the block start.

The original complete-block starts strictly increase. Hence every
intermediate matched head is at least the original n in unshifted values.
A head starting with even steps may have those steps deleted to obtain a
smaller odd-starting predecessor with the same odd count; thus ruling out
the odd-starting heads suffices. An all-even head is at least the endpoint,
which exceeds n. This proves the statement for S<=s.

## 4. The additional v3(n) odd steps

Cut a head with S=s+k at its first s inverse odds. At the full original
cut its state belongs to K_c. In unshifted coordinates write it

    x_B=2^j*n+C,   C=2^j+b-1,   0<=C<2^(j+1).

If j=0, then C=0 and x_B=n. Suppose 1<=k<=q=v3(n). Applying the
remaining inverse word to x_B gives

    u=rho*n+z,   rho=2^(j+ell)/3^k,

where ell is the length of that remaining word. Since 3^k divides n,
every intermediate homogeneous term is an integer, so all the corresponding
offset states starting at C are integers. Their unshifted inverse rules are
E(C)=2C and O(C)=(2C-1)/3.

If C=0, no first odd offset step is integral, so this case cannot occur.
If C>0, its legal inverse trajectory stays positive, and z is a positive
integer. The forward relation for this offset trajectory gives

    lambda*C>z,   lambda=2^ell/3^k,

because there is at least one odd forward step and its +1 contribution is
strictly positive. If z>=2, the bound C<2^(j+1) gives
rho=2^j*lambda>2^j*z/C>1. Thus u=rho*n+z>n.

If z=1, then the offset's forward trajectory lies in the cycle 1,2, so
C is 1 or 2 and lambda>=2/3. Since C>0 implies j>=1,
rho>=4/3 and again u>n. This proves the stated S<=s+v3(n) barrier.

The use of the positive ordinary offset trajectory is essential. A rational
offset need not remain an integer or positive after the original ternary
valuation is exhausted. That is precisely where this argument stops.

## 5. Controls and scope

The formulas are for +1 and ordinary positive integers. In the native
3x-1 chart Y=x-1 the affine offsets change sign, and the last positive-offset
argument cannot be transplanted. In the 5x+1 chart Z=3x+1, keep Z=1 mod 3;
the odd inverse divisor becomes five and the displayed constants/cones do
not apply. Neither signed nor quinary cycles are excluded by a supplier.

The seed-seven admissible zero remains zero. Positive-seed bank failures
do not exclude negative-offset banks. The explicit bank 8Y-2 after any
two runs 1^D0 1^E0, followed by six inverse odds when 729 divides 8n+6,
gives a smaller source (512n-345)/729. Its ordinary n has v3(n)=1,
so its excess six lies outside this barrier. Such a residue family supplies
no cofinal occurrence for an arbitrary fixed H1 n.
