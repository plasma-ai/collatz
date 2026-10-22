---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/joint_image_and_transport
title: Integer quotients and transport of denominator certificates
desc: |
  An exact normalized integer lattice describes common evaluation
  roots. An elementary joint-image count still has a deficit.
  Integral pair changes cannot increase the outside-prime
  denominator certificate, and a degree-for-height repair has
  the same conductor term in its sufficient price. Constant-span
  saturation can strengthen the certificate at no height cost.
tags: []
sources: []
created: 2026-10-21T01:00:19Z
updated: 2026-10-21T01:00:19Z
---

# Integer quotients and transport of denominator certificates

This author-recorded argument by Plasma AI tests three suppliers for
the [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/_index|arithmetic
cover]]: a joint image count after removing its zero evaluated pairs,
transport to different contact pairs, and polynomial multipliers that
trade coefficient height for degree in an evaluation repair.

The integer quotient and certificate monotonicity below are exact.
The two counting and price conclusions concern specified sufficient
estimates. Neither is a lower bound against all constructions.
Constant integer-span saturation is a priced successor: it
can strengthen the certificate without increasing degree or
height. No uniform supplier, repeated-root price or
logarithmic-family exclusion follows. In particular, the
uncovered balanced, past-compatible profiles remain uncovered.

## 1. The entire normalized zero-evaluation lattice

Let c_0=1 and c_(i+1)=2^(b_i)c_i, with b_i in {0,1}, for a
fixed word of length M-1. Write H_M=sum_(i<M)c_i z^i. For
0<=ell<=M-2 put

```text
t_i=c_(ell+1)/c_(ell+1-i),                 0<=i<=ell,
Q_W=sum_(i=0)^ell t_i W_i z^i,
P_W=the degree-at-most-ell truncation of Q_W H_M,
Lambda_ell={W in Z^(ell+1): Q_W H_M-P_W is divisible by z^M}.
```

Thus Lambda_ell is the true integer kernel of the matrix

```text
(A_ell)_(h,i)=c_(ell+1+h-i)/c_(ell+1-i),
0<=h<M-ell-1, 0<=i<=ell.
```

Each entry lies between 1 and 2^h. Let D be odd, x a positive
integer coprime to D, D>2x, q=x/D and R=Dz-x. For
1<=ell<=M-2 define

```text
(B_ell W')_i=D W'_(i-1)-x 2^(b_(ell-i)) W'_i,
W'_-1=W'_ell=0,                         0<=i<=ell.
```

Then the following is an equality of integer lattices:

```text
{W in Lambda_ell: P_W(q)=Q_W(q)=0}=B_ell Lambda_(ell-1).       (1)
```

Moreover B_ell is injective, and

```text
(D-2x)||W'||_infinity <= ||B_ell W'||_infinity
                       <= (D+2x)||W'||_infinity.             (2)
```

To prove (1), set gamma=2^(b_ell) and let t'_i be the lower-degree
normalizers. The identities t_(i+1)=gamma t'_i and
gamma t'_i/t_i=2^(b_(ell-i)) show directly that

```text
(P_(B_ell W'),Q_(B_ell W'))=gamma R(P_W',Q_W').
```

Conversely, a zero evaluated pair is divisible by the primitive
integer polynomial R. Write Q_W=R S. Starting at the leading
coefficient and descending, D odd and each t_i a power of two
give t_(i+1)|S_i: in the induction step t_(i+2) is itself a
multiple of t_(i+1). Therefore S_i=gamma t'_i W'_i with W'_i
integral. Dividing the formal contact identity by gamma R
shows that the other quotient is the integral truncation of
Q_W' H_M and has contact M. Here deg P_W'<=ell-1<M, so its
coefficients are determined by that truncation. This proves
the converse without replacing an integer image by a modular
kernel. The leading coefficient proves injectivity. For (2),
choose an index where |W'_i| is maximal and use component i+1;
the other term there has absolute value at most 2x||W'||.

This is division of a common root of both entries. It does not
divide a determinant root of two different rows and supplies
no evaluation repair by itself.

## 2. What one elementary joint-image count can pay

Consider W in {0,...,H}^(ell+1), with H a positive integer.
In addition to A_ell W record one literal linear congruence
I_W modulo 3^N. Two inputs with the same image give a contact
row whose literal form satisfies that congruence. Suppose that
every such difference has zero evaluated pair. By (1)-(2), any
image fiber then has at most

```text
(1+2 floor(H/(D-2x)))^t0
```

points, where t0=rank_Z Lambda_(ell-1). Indeed fix one point
in the fiber, divide every difference as in (1), and project
the resulting rank-t0 lattice injectively onto t0 coordinate
positions. No covolume estimate is used here.

There are at most

```text
3^N product_(h=0)^(r-1) ((ell+1)H 2^h+1),
r=M-ell-1,
```

possible images. Consequently the strict inequality

```text
(H+1)^(ell+1) >
  3^N product_(h=0)^(r-1) ((ell+1)H 2^h+1)
      (1+2 floor(H/(D-2x)))^t0                         (3)
```

would select a contact row with nonzero evaluated pair and
the imposed literal congruence. This bound accounts jointly
for the common-root fiber; it does not multiply separate
Hasse-jet moduli.

Even an optimistic version of (3) fails in the fixed-gap
short-window regime. Specialize to D=3^d, x=2^a and
q in (1/8,1/4). Write h=log_2 D, lambda=log_2 H and assume

```text
ell/M -> rho,     E/(Mh) -> e>rho>1/2,
h -> infinity,   lambda=o(Mh),   lambda/h -> infinity,
rank Lambda_(ell-1)=2ell-M.
```

The rank assumption specifies the two-direction, full-contact-rank
case; it is not inferred for every word. Normalize the resulting
row height by C<=(ell+1)c_(ell+1)H, so log_2 C=lambda+O(M+log M).
A sufficient literal modulus, after the available 2-adic precision
aM with a=h+O(1), has logarithmic size

```text
N log_2 3=E+(ell+1)h+log_2 C-aM+omega(1)
          =(e+rho-1+o(1))Mh.                          (4)
```

This is the regime where a nonzero evaluated model would be
smaller than the actual signed seed by a strict height margin.
The positive error omega(1) may be chosen o(Mh); taking a
larger modulus can only make the following deficit worse.
In (3), discard the positive coefficient-size charge in the
product. The logarithmic room left after the root fiber is at
most

```text
(2ell+2-M)lambda-(2ell-M)(lambda-h)+O(M)
  =2lambda+(2ell-M)h+O(M)
  =(2rho-1+o(1))Mh.
```

It is smaller than (4) by (e-rho+o(1))Mh. Thus this elementary
image-box and coordinate-fiber estimate cannot select the
required row, even before its other charges. The conclusion
does not compute the actual joint index. A sharper count may
use the covolume of the lower-degree lattice or correlated
images discarded by (3); such information remains to be proved.
In particular, (1) is not itself the missing index estimate.

## 3. A denominator certificate for a literal polynomial pair

[[theory/g1_tower/L771_literal_denominator_transport/_index|L771]]
proves the following certificate and transport rules without
a contact or height hypothesis.

Use the ring S=Z[1/6], and take any nonzero q in S whose inverse
also belongs to S. Let v=(p,q_1) and w=(u,q_2) be polynomial
rows over S, with nonzero denominator-value vector and

```text
Delta=p q_2-u q_1,       Delta(q)=0,
J=Delta'(q).
```

The symbol q is the evaluation point; q_1,q_2 are the two
denominator polynomials. For each prime l outside {2,3}, put

```text
g_l=min(v_l(q_1(q)),v_l(q_2(q))),
b_l=max(g_l-v_l(J),0),
C(v,w;q)=product_(l not in {2,3}) l^b_l.            (5)
```

Use v_l(0)=infinity; if J=0 all b_l are zero. There are only
finitely many nonzero b_l. The common value, defined using either row with nonzero
denominator value, has reduced denominator divisible by C(v,w;q).

For a proof, fix l and write the reduced model as A/B. If
b=v_l(B)>0, both numerator values have valuations at least
g_l-b; if b=0, they have valuations at least g_l. Every
derivative value is l-integral. Differentiating Delta therefore
gives v_l(J)>=g_l-b, proving b_l<=b. This proof also allows
one denominator value to vanish, since the other is nonzero
and the determinant condition then makes the corresponding
numerator value vanish.

For the standard rows (P,Q),(U,V), use their literal forms

```text
v=(-(D-2^d)P,DQ),   w=(-(D-2^d)U,DV).
```

Formula (5) is exactly the outside-{2,3} part of
[[theory/g1_tower/L770_value_discounted_evaluation_repair/_index|L770's
Bstar]]. Homogenizing by powers of D, multiplying by powers
of x, or using Delta/R at q instead of Delta'(q) changes only
units of S. Thus (5) keeps the literal factor D-2^d and does
not silently replace the literal seed by P(q)/Q(q).

## 4. Pair changes and actual-prefix transport

Let T(z) be a two-by-two matrix over S[z], and replace the
two rows by T(v,w). Assume det T(q)!=0. Then

```text
C(T(v,w);q) divides C(v,w;q).                      (6)
```

If det T(q) is a unit of S, there is equality. To prove (6),
fix a prime l outside {2,3}, and let t=v_l(det T(q))>=0.
The new denominator vector is T(q) times the old one.
Integrality and the adjugate identity give

```text
g_l <= g'_l <= g_l+t.
```

The new determinant derivative is det T(q)J, since Delta(q)=0.
Hence b'_l=max(g'_l-v_l(J)-t,0)<=b_l. If det T(q)=0 and
the new denominator vector is nonzero, its determinant has
derivative zero, so its certificate is one. A zero evaluated
pair instead needs root removal and is not covered by (6).

There are also three exact invariances:

1. Apply the same affine transformation
   `(p,q_i) -> (a(z)p+b(z)q_i,q_i)` to both literal rows,
   with a,b in S[z] and a(q) a unit of S. The denominator
   vector is unchanged and J is multiplied by a(q).
2. Replace z by c z, where c is a unit of S, and replace
   the evaluation point by q/c. The denominator values
   are unchanged and J is multiplied by c.
3. Change the two numerators by `(z-q)h_1(z)` and
   `(z-q)h_2(z)`, with h_1,h_2 in S[z]. The change to J
   is h_1(q)q_2(q)-h_2(q)q_1(q), which has valuation
   at least g_l at each relevant prime.

The actual shifted-seed backward relation is

```text
y_j=alpha_j y_(j+1)+beta_j,
alpha_j=2^(d_j+g_j)/3^d_j,
beta_j=-(3^d_j-2^d_j)/3^d_j.
```

Here alpha_j is a unit of S and beta_j belongs to S.
Thus transporting one literal pair by the actual finite
prefix is covered by the first invariance. A formal
transport may use a(z)=alpha_j z/q instead; it has the
same evaluated unit. Changing plateau points uses the
second invariance, since both points are units of S.
This calculation allows differing depths. It asserts
certificate invariance for that transported pair; it
does not assert a binary formal-contact or height
bound after arbitrary re-expression of the pair.

Consequently integral polynomial combinations of a
transported pair, together with these numerator carries,
cannot grow its certificate. Calling such combinations
fresh pairs supplies no new outside-prime denominator
information. Removing a common integer content involving
other primes, dividing a common polynomial factor, or
adjoining a row outside the generated S[z]-module is a
different operation. Its price and effect on (5) need
their own argument. The monotonicity is not a prohibition
on those operations or on independently supplied pairs.

## 5. Trading repair height for degree

Keep L770's integer contact-M rows v=(P,Q), w=(U,V),
degrees delta<=beta, heights C1,C2, and a simple
determinant root at q=x/D. Put t=beta-delta and
g=gcd(|D^delta Q(q)|,|D^beta V(q)|). Suppose their
common literal model is y!=0.

For any integer r>=0 choose centered integer representatives
A_r,B_r satisfying

```text
deg A_r<=r,       A_r(q)=Qh/(g D^r),
deg B_r<=r+t,     B_r(q)=Vh/(g D^(r+t)).
```

The same descending-residue construction used in L770
gives each representative height at most its absolute
value plus D/2. Then

```text
w_r=(A_r w-B_r v)/R
```

is an integer contact-M row of degree at most beta+r-1.
Its determinant with v is A_r Delta/R, and hence its
evaluation is independent of v's. The integer divisibility
uses R primitive and both evaluated entries of the
numerator zero. Dividing by R preserves formal order M
because R(0)!=0.

With K_r=4(2r+t+2), its coefficient height obeys

```text
||w_r|| <= K_r[(C1+C2)+C1 C2 D^(delta-r-1)/(g|y|)].          (7)
```

Indeed |Q(q)|<=(4/3)C1/|y|, and similarly for V.
Bound the products by (r+1)||A_r||C2 and
(r+t+1)||B_r||C1, then divide by D-x>3D/4.
These estimates give (7) with room in its constant.

For the actual signed seed, H(y)/|y| is bounded by
[[theory/g1_tower/L766_height_adapted_rational_model_exit/_index|L766]].
The resulting literal-form height is bounded, up to a
fixed constant, by

```text
K_r[(C1+C2)2^E D^(beta+r)
       +C1 C2 D^(delta+beta-1)/g].                  (8)
```

The second term is independent of r. Paying extra degree
to make both multipliers small therefore leaves this
conductor term in the sufficient price unchanged, while
increasing the first term. This construction and bound
do not resolve a failed L770 conductor margin. A particular
choice could have a much smaller actual height through
additional cancellation; (8) is not a lower bound denying
that possibility. Repeated roots still require a total
price and are not settled by this one-root construction.

## 6. Constant integer-span saturation is affordable

There is a division operation beyond (6) whose full height
price can be controlled. Given two integer contact rows
v,w with nonzero determinant, put their coefficients through
their common maximum degree beta in Z^(2beta+2). Saturate
their constant integer span:

```text
L=Z v+Z w,       Lsat=(Q v+Q w) intersect Z^(2beta+2).
```

[[theory/g1_tower/L771_literal_denominator_transport/_index|L771]]
supplies a basis v*,w* of Lsat with

```text
maximum degree <= beta,
maximum coefficient height <= max(||v||,||w||),
det(v*,w*)=plus or minus det(v,w)/[Lsat:L].          (9)
```

For the height assertion, take a nontrivial coset point
of Lsat/L and center its two rational coordinates in
[-1/2,1/2]. Its norm is no greater than the larger input
norm. Replacing one generator by it at least halves the
positive integer index. Repetition gives a basis with
the same bound. Constant rational combinations preserve
formal contact, and the resulting coefficients are integers.
This is not division by R or saturation of an S[z]-module.

Let C and C* be the outside-prime literal certificates
before and after (9). The old pair is an integer constant
matrix times the new one. That relation still holds after
the literal clearing `(-(D-2^d)P,DQ)`. Therefore (6) gives

```text
C divides C*.
```

The improvement can be strict even when each input row
has primitive coefficient content. If a primitive
coefficient-lattice basis v,w is replaced by v,v+7w,
both resulting rows can be individually primitive while
their span has index seven. The retained binary-period
control has certificate 10177 before saturation and
71239 after it. Its formal contact and simple determinant
root are preserved; no discovery of a new binary word
or infinite exceptional sequence is involved.

At the ordinary logarithmic windows, degree
beta<=5M/8+o(M) and coefficient logarithm o(Md) remain
valid after (9). Its ordinary literal precision margin
therefore remains valid. A growing saturated certificate
is a sufficient denominator exit by L771 and the actual
fixed-denominator interface, as in L770. Formula (5) allows
one denominator value to vanish; it does not require both
new values to be nonzero. If a saturated row has a zero
evaluated pair and the determinant root is simple, removing
its common R factor preserves contact, decreases degree
and height, and leaves a pair with independent evaluation.
That is also an affordable exit. This
procedure prices constant-span saturation; it does not
force growth. The smaller individual degree and the separate
correction margin need not be preserved. The saturated
certificate can still be one,
including on the retained nonbinary rational-point control.
Repeated roots keep their multiplicity and their empty
first-derivative certificate.

## Consequence for the open supplier

The joint count needs information discarded by its elementary
image and fiber bounds. The denominator route may saturate a
constant two-row integer span without spending degree or
coefficient height. It still needs growth after that operation,
a row outside the transported generated module, or a priced
polynomial division. The degree-for-height construction does
not supply those automatically. These are specific failed
suppliers, an affordable successor and exact remaining
obligations. They leave the uniform arithmetic cover open.
