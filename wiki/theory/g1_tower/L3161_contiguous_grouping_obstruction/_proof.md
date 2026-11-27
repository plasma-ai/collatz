---
name: theory/g1_tower/L3161_contiguous_grouping_obstruction/_proof
desc: |
  Exact boundary-pole cancellation, a uniform primitive-cost lower bound,
  and the price and arithmetic limitation of moving the first group.
tags: []
sources: []
created: 2026-10-26T05:32:07Z
updated: 2026-10-26T05:32:07Z
---

# theory/g1_tower/L3161_contiguous_grouping_obstruction/_proof

***

For destination depth d>=2 define

```
r_d=3^d/2^(d+1), c_d=3^d/(3^d-2^(d+1)),
f_d(Y)=r_d(Y+1)=r_d(Y+c_d)-c_d.
```

Repeated substitution on three resets at each depth 2,3,... gives the
coordinates below. The coordinate and composition formulas are identities
of rational affine polynomials. Define out(z) as in the card.

## Boundary denominator identity

Use q destination plateaus d_i=i+1, each of length three, i=1,...,q.
Write

```
D_i=3 sum_(j<=i) d_j,   K_i=3 sum_(j<=i)(d_j+1),
D=D_q=3q(q+3)/2,       K=K_q=3q(q+5)/2,
h_d=3^d-2^(d+1),       Delta=lcm(h_2,...,h_(q+1)).
```

Let X_0=Delta*3^D*(Y+9), followed by the negative correction
coordinates X_1,...,X_q of the compressed identity. For i<q,

```
X_i=-Delta * 2^(K_i+d_i+1) * 3^(D-D_i+d_i)
              /(h_(d_i) h_(d_i+1)),
X_q=-Delta * 2^K * 3^(q+1)/h_(q+1).              (1)
```

With Y_0=Y, Y_i=f_(d_i)^3(Y_(i-1)), and D_0=K_0=0,
their sum is Delta*2^K*Y_q. These identities do not assume the
intermediate values are integers.

Both denominators in each interior coordinate divide Delta together,
since h_(d+1)=3h_d+2^(d+1) and oddness of h_d make adjacent h's
coprime. If a contiguous partition retains a cut
after X_(j-1), its prefix sum, before division by polynomial content, is

```
Delta * 2^(K_(j-1)) * 3^(D-D_(j-1))
               * (Y_(j-1)+c_(d_j)),             (2)
```

where Y_(j-1) is the exit after the first j-1 entire plateaus. It is an
affine rational function of the ORIGINAL Y, with denominator a power
of two and coefficients integral away from two. Thus (2), viewed as
an affine polynomial in Y, has exactly h_(d_j) as its required
outside-{2,3} denominator before multiplication by Delta: the pole
cannot cancel against Y_(j-1), since its numerator at a prime dividing
h_(d_j) is a unit times 3^(d_j).

Let J be the set of retained cuts and

```
delta_J=lcm_(j in J) h_(d_j).
```

Replacing grouped rows by their cumulative prefix rows is an integral
unimodular operation. Consequently the outside part of their full
integer polynomial coefficient gcd is exactly Delta/delta_J. Internal
fixed-point poles cancel;
all retained boundary poles remain. Dividing the complete coefficient
gcd, including powers of 3, makes the rows primitive. This is an exact
coefficient statement, not a conclusion about the gcd after evaluation.

## Uniform obstruction for every contiguous grouping with X_0 isolated

Fix any positive integer Y. Partition X_1,...,X_q into m nonempty
contiguous groups and keep X_0 separate. Divide the grouped affine
polynomials by their full coefficient gcd, evaluate them at this same
Y, and then divide their integer value gcd. Let W(q,partition,Y) be
the product of the outside-{2,3} parts of the resulting q-dependent
primitive integer coordinates. Then

```
lim_(q->infinity) (1/q^2) min_partition log2 W
                    = (3/2) log2 3.              (3)
```

In particular, uniformly over every such partition, W>2^K for all
sufficiently large q (the threshold may depend on the fixed Y). Thus
Evertse's inequality on these vectors is eventually noncontradictory
already at its outside-product term. The available dyadic precision
is at most K. No estimate on its dimension-dependent constant repairs
this class.

Proof. Put alpha=log2 3. Let a_i=v2(X_i) and b_i=v3(X_i) for the
negative correction coordinates in (1). They satisfy

```
a_1<...<a_q,   b_1>...>b_q,
b_1=D-4,      b_q=q+1,
b_i-b_(i+1)=3i+5.
```

Every interval sum has exactly its first coordinate's 2-valuation and
its last coordinate's 3-valuation, because both minima are unique.
There is no real cancellation: all corrections are negative. If an
interval starts at i<q and ends at j, its outside part after the
coefficient normalization is at least

```
delta_J * 3^(b_i-b_j) / (h_(d_i) h_(d_i+1)).
```

For the final singleton it is delta_J/h_(q+1). Powers of 3 removed
by coefficient normalization do not change an outside part. The
leading affine polynomial is U*(Y+9), with out(U)=delta_J.

Let C be out(U) times the outside parts of the m normalized correction
coefficients, before evaluation of Y+9. Since log_3 h_d<d, summing
the preceding inequalities gives two bounds:

```
log_3 C >= D+2q-3-m(5q+4),                       (4)
log_3 C >= (m+1)log_3(delta_J)-2m(q+1).          (5)
```

For (4), the sum of the interval valuation spreads is at least
D-q-5-(m-1)(3q+2); all m initial denominators together cost at most
2m(q+1). In (5) just discard the nonnegative valuation spreads.

The evaluated outside gcd g divides out(Y+9). Indeed coefficient
primitivity and V_0=9U imply gcd outside {2,3} of U and all correction
coefficients is one. A prime dividing U cannot divide every evaluated
coordinate; at every other outside prime the common valuation is at
most that of Y+9. Therefore the exact primitive product is

```
W = C * out(Y+9) / g^(m+1).                      (6)
```

Keeping one fixed integer and its original leading coordinate is essential
here. The evaluation dividend costs only O_Y(m).

If m=o(q), (4)-(6) give

```
log2 W >= (3/2)alpha*q^2-o(q^2).
```

For the complementary case a lower bound on delta_J is needed; it is
not replaced by the full product of the retained h's. For d<e,

```
gcd(h_d,h_e) divides 3^(e-d)-2^(e-d) < 3^(e-d),
h_d>=3^(d-2).                                    (7)
```

For any b distinct retained boundary depths in {2,...,q+1}, with
b>=max(16,8sqrt(q)), these elementary facts imply

```
log_3 lcm(h_d : retained d) >= b^2/(32sqrt(q)).    (8)
```

To see this, take the largest half of the retained depths, all at
least b/2. Put r=floor(b/(4sqrt(q))). Divide these points into
disjoint consecutive sets of r. At least b/(4r) full sets exist, so
one has span at most 4qr/b. The lcm of its r integers is at least
their product divided by all their pairwise gcds. Equations (7)
therefore give a logarithmic lower bound

```
r(b/2-2)-2qr^3/b >= rb/4 >= b^2/(32sqrt(q)).
```

For m>=eta*q, with any fixed eta>0, there are b=m-1 nontrivial
boundary depths. Equations (5),(6),(8) imply log2 W/q^2 tends to
infinity, uniformly in this range. Along any sequence of minimizing
partitions, a subsequence of m/q has a limit. Limit zero is covered
by (4); a positive limit is covered by (8). This proves the lower
limit asserted in (3), without an unproved lcm asymptotic.

For its matching upper bound, merge all correction coordinates into
one group and keep X_0 separate. Then delta_J=h_2=1. The summed
correction has exact valuations 12 and q+1. Its magnitude after
removing Delta is between the first correction's magnitude
2^12*3^(D-4)/11 and 9*3^D, since the full affine carry is positive.
Consequently log2 C=alpha D+O(q). Its evaluated outside gcd divides
the fixed number out(Y+9), so log2 W=alpha D+O_Y(q). This proves
(3).

All these vectors have no nonempty zero subsum on Y>0: the leading
coordinate is positive, the corrections negative, and the full sum
is positive. If Y realized every prefix, their sum would have exact
2-valuation K before primitive normalization. Evertse's logarithmic
error and epsilon log height are nonnegative after choosing its
constant at most one. Since (3/2)alpha>3/2=lim K/q^2, (3) blocks
this direct inequality. This is a barrier for the tested regrouping
route, not a refutation of h=3 integrality or of L527.

## Merging the leading coordinate: exact restart and remaining gap

Allowing the first group to absorb X_1,...,X_(j-1) escapes (6):
its original factor Y+9 has been replaced by the moving value in
(2). The right way to price it is the exact restart identity, not
an uncharged cancellation dividend.

At the boundary immediately before plateau depth d, an actual h=3
chain satisfies

```
v2(Y_before+c_d)=4(d+1),                         (9)
```

provided the following depth d+1 is also realized. Indeed after the
three depth-d resets,
Y_after+c_d=r_d^3(Y_before+c_d). The following reset has
v2(Y_after+1)=d+2, whereas v2(c_d-1)=d+1, so
v2(Y_after+c_d)=d+1. This proves (9).

If the first retained cut is j<q, the exact common 2-power of all
evaluated grouped coordinates before coefficient normalization is
K_(j-1)+4(d_j+1). The first correction after the cut has exactly
this valuation and all later corrections have larger valuations.
If j=q, with only the terminal correction remaining, the common
2-power is K itself, leaving no dyadic clock. Thus the apparently
cheap terminal grouping in a denominator-only search was spurious:
it had consumed the clock whose gain it appeared to supply.

For moving cuts with a substantial remaining tail there is still no
all-order bound on the evaluated outside gcd, or on the outside part
of the restarted bank plus c_d, strong enough for an exclusion. The
coefficient statement (2) does not supply one. This is the exact
remaining arithmetic failure, consistent with L1463's distinction
between finite realizers and the same integer across prefixes. It
must be treated through an orbit-specific estimate, not by replacing
the moving bank with a new independent finite realizer.

## Finite-realizer flexibility

The exact moving-start calculation permits a finite-realizer flexibility
test. For a two-group partition whose first cut
is j>1, write its coefficient-primitive rows as UY+V and W, with
W<0. Put I=out(W). Here gcd(U,I)=1: primes dividing a retained pole
cannot divide W, as follows directly by subtracting the leading prefix
from the total; the remaining prime factors of U are 2 and 3. All
finite legal h=3 realizers are in one odd bank residue class modulo a
power of two, and Y is three times that bank. Its increment is therefore
invertible modulo I after multiplication by U. For every divisor b of I,
CRT chooses a positive finite realizer with

```
UY+V == b mod I,    gcd(out(UY+V),I)=b.            (10)
```

This is the signed boundary version of the finite-realizer flexibility
in L1463, not an all-prefix theorem.

## Controls and remaining scope

The increasing-depth and strict valuation hypotheses do not hold on a
bounded-depth cycle. For 3x-1 the leading factor is Y-9, which vanishes
at its depth-2 bank-1 cycle; no nonzero-value claim transports to it.
The corresponding 3x+1 factor Y+9 has a negative root. The 5x+1
bank-1 depth-2 gap-3 cycle satisfies 32=25+7 and remains outside the
one-even-gap staircase. The theorem is an obstruction to an estimate,
not an assertion that these control maps have no cycles or divergence.

All coefficient content and all evaluation content are separated. Finite
CRT choices do not construct one positive integer realizing an infinite
tape. The source-inequality interpretation uses its usual nonnegative
logarithmic error after choosing its constant at most one; the asymptotic
formula itself is independent of that source theorem.
