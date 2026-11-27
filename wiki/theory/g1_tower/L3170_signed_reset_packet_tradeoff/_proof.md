---
name: theory/g1_tower/L3170_signed_reset_packet_tradeoff/_proof
desc: |
  Exact signed splitting, all-order content and valuation accounting,
  a uniform binary-sweep obstruction, and selective splitting formulas.
tags: []
sources: []
created: 2026-10-26T06:44:28Z
updated: 2026-10-26T06:44:28Z
---

# theory/g1_tower/L3170_signed_reset_packet_tradeoff/_proof

***

All identities below are rational affine identities before evaluation.
Only the clock assertion uses actual integral realization. Put
alpha=log2(3), and use the notation of the claim. In particular
D=3q(q+3)/2 and K=3q(q+5)/2.

## The exact two-pole operation

Write c_d=3^d/h_d. The original signed vector is

```text
X_0 = Delta*3^D*(Y+9),
X_i = -Delta*2^(K_i+d_i+1)*3^(D-D_i+d_i)/(h_(d_i)h_(d_i+1)),  i<q,
X_q = -Delta*2^K*c_(q+1).
```

It follows by substituting the exact identity
f_d^3(z)=r_d^3(z+c_d)-c_d, where r_d=3^d/2^(d+1).
Adjacent h's are coprime: h_(d+1)-3h_d=2^(d+1), while both are
odd. Thus these coordinates are integral affine polynomials.

For an interior coordinate X_i, d=d_i, use

```text
h_(d+1)-2h_d = 3^d,
h_(d+1)-3h_d = 2^(d+1).
```

There are two exact splits:

```text
X_i = (h_(d+1)/3^d) X_i + (-2h_d/3^d) X_i
    = (h_(d+1)/2^(d+1)) X_i + (-3h_d/2^(d+1)) X_i.       (1)
```

Each of the four output coordinates is an integer. The displayed
smooth denominators divide X_i exactly. More explicitly the second
line assigns

```text
-Delta*2^K_i*3^(D-D_i)*c_d,
+Delta*2^K_i*3^(D-D_i)*c_(d+1)
```

to the two neighboring poles. Replacing that line by the first line
adds Delta*M_i to the first output and subtracts Delta*M_i from the
second. This is a signed sum-preserving transfer, not a cancellation
of an endpoint term.

The splits are integral on these rows, but their matrices on an
arbitrary integer vector are only over Z[1/6]. If an integer matrix
presentation is wanted, multiply the whole operation by the common
smooth denominator first and divide that common factor afterward.
The extra 2-valuation then added to the sum and to all coordinates
is identical. It creates no precision. Equivalently, divide each
known divisible row by its smooth divisor and use the integer
coefficients in (1). This qualification matters when comparing classes
of transformations.

Split X_0 into Delta*3^D*Y and 9*Delta*3^D, retaining both pieces.
Collect all contributions at pole c_(d_i). The second-line choices
give the packet

```text
Delta*U_i*(A_i^3-B_i^3)*c_(d_i)
  = Delta*U_i*A_i*(A_i^2+A_i B_i+B_i^2)
  = Delta*C_i.                                          (2)
```

Here (A_i^3-B_i^3)/(A_i-B_i) is an exact polynomial quotient.
This q-plateau sweep is the iterated pole elimination: every original
pole disappears. Choosing the first line of (1) at selected boundaries
gives precisely C_i+t_i M_i-t_(i-1)M_(i-1) with binary t_i.
Arbitrary integer multiples of the same transfers give the general
integer t_i identity. Summing telescopes, so the sum always equals
the original Delta*2^K*Y_q.

## Complete normalization

Every packet and every used boundary monomial M_i, i<q, is
divisible by 3^(q+1).
The last packet has exact 3-valuation q+1, since

```text
C_q = 2^K_(q-1)*3^(q+1)*P_(q+1),
P_d = 3^(2d)+3^d*2^(d+1)+2^(2d+2),
P_d = 1 mod 3.
```

The boundary M_(q-1) has 3-valuation 3(q+1), so no integer
t_(q-1) changes this minimum. The leading coefficient is 3^D and
has no outside prime or factor 2. Hence the full polynomial content
of the Delta-scaled vector is exactly Delta*3^(q+1), for every
integer transfer vector.

After dividing that content, the first correction is odd: C_1 is
odd before its odd 3-factor is removed, whereas M_1 is even. The
last correction is prime to 3. Thus the evaluated gcd g has no
factor 2 or 3. Its divisibility into the leading coordinate
3^(D-q-1)*Y gives g | out(Y). This is an evaluated gcd statement,
not merely coefficient primitivity.

Without transfers, all corrections have outside part P_d. In
particular

```text
P_2=217=7*31,   P_3=1417=13*109,   gcd(P_2,P_3)=1.
```

Thus their common outside divisor is one when q>=2, and the
evaluated gcd is exactly one for every Y. Splitting any final
packet into its three monomials also gives a correction with
outside part one. Its last monomial still has the minimum
3-valuation q+1, while an initial correction remains odd.
Therefore the full coefficient content and evaluated gcd for
every selectively split vector are exactly those in the claim.

## Binary choices still cost too much

Expand the carry into its 3q positive monomials in chronological
order, before multiplying by Delta:

```text
U_i A_i^3,   U_i A_i^2 B_i,   U_i A_i B_i^2,   i=1,...,q.   (3)
```

A binary transfer at boundary i moves the first monomial of plateau
i+1 into the preceding packet. Consequently the correction packets
are a partition of (3) into q consecutive groups, each of length
two, three or four. This proves positivity and excludes every
nonempty zero subsum, with the positive leading term retained.

The monomials' 2-valuations strictly increase, and their 3-valuations
strictly decrease. Their ordinary sizes strictly decrease; the ratio
at a step of depth d is B/A<=8/9. For a consecutive group with first
3-valuation b and last 3-valuation b', its sum has the exact first
2-valuation and exact last 3-valuation. Its outside part therefore
satisfies

```text
3^(b-b') <= out(group sum) <= 9*3^(b-b').                (4)
```

The spread from the first to the last monomial of the entire list
is D-(q+1). Each cut after plateau i removes a jump d_i; moving it
one monomial later removes d_i+1 instead. Therefore the sum of the
within-group spreads is exactly

```text
2 sum_i d_i - sum_(i<q)t_i = q(q+3)-sum_(i<q)t_i.        (5)
```

Let C be the product of the correction outside parts before evaluation
gcd division. Equations (4)-(5) give, uniformly over binary choices,

```text
log2 C = alpha*q^2 + O(q).
W = C*out(Y)/g^(q+1),   g | out(Y).                    (6)
```

For a fixed Y, the gcd dividend in (6) is O_Y(q) bits. Thus
log2 W/q^2 tends uniformly to alpha. Since alpha>3/2, while
K/q^2 tends to 3/2, W exceeds even the full clock 2^K eventually.
The sharper unswitched formula is

```text
W = out(Y) product_(d=2)^(q+1) P_d,
log2 W = alpha*q(q+3)+O_Y(1).                          (7)
```

To see the bounded error, write x_d=2(2/3)^d. Then
P_d=3^(2d)(1+x_d+x_d^2), and sum_d log2(1+x_d+x_d^2)
converges by comparison with sum_d x_d. Neither this proof nor (6)
classifies unbounded integer transfer choices.

## Splitting pays with dimension

Expand the last t packets in (2) into the three monomials (3),
and leave the first q-t packets whole. All monomials are smooth
over {2,3}, so the exact normalization already proved gives

```text
n = q+2t+1,
W = out(Y) product_(d=2)^(q-t+1) P_d.                   (8)
```

The empty product is one. There is no signed cancellation or zero
subsum in this repair. Splitting every plateau instead into
U_i A_i^2(A_i+B_i) and U_i A_i B_i^2 gives another useful exact
tradeoff, with 2q+1 terms and

```text
W = out(Y) product_(d=2)^(q+1) (3^d+2^(d+1)).           (9)
```

Again its evaluated gcd is one, since it contains a smooth
correction. Formula (9) has logarithm alpha*q(q+3)/2+O_Y(1).

For every positive partition of (3), including the binary and split
families, the primitive height H satisfies

```text
3^(D-q-1)*Y/g <= H <= 3^(D-q-1)*(Y+9)/g.               (10)
```

Indeed the sum of all normalized carry monomials before removing
3^(q+1) is at most 9*3^D, by the ratio bound 8/9. The leading
coordinate supplies the lower bound. For the split vectors g=1.
Combining (7)-(8) and (10), for fixed Y and (q-t)/q -> lambda,
gives the two claimed quadratic limits.

If Y realizes the specified prefix, its terminal exit is
Y_q=3^(q+1)*m_q with m_q odd. Before coefficient division the sum
has exact 2-valuation K. The common coefficient content is odd,
and a correction remains odd, so no dyadic precision is consumed.
The primitive sum is exactly 2^K*m_q in the split case, and is
2^K*m_q/g in the binary case, with g odd. Thus the surviving clock
is exactly K. An arbitrary fixed Y has its actual, possibly much
smaller, valuation instead; assigning it K without the realization
hypothesis is invalid.

The obstruction and construction are elementary and independent of
the source S-unit theorem. The arithmetic use of (8) requires the
additional estimate stated in the linked research account.
