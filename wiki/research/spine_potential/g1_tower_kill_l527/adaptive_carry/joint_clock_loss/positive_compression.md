---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/positive_compression
desc: Exact terminal-source margin ceiling, the remaining phase price, and tested source splitting and moving-bank repairs.
tags: []
sources: []
created: 2026-10-27T11:20:00Z
updated: 2026-10-27T13:00:01Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/positive_compression

***

The [whole-target sketch](_index.md) still needs an arithmetic supplier.
These arguments have author standing. They restrict specified compressions;
they do not refute the supplier or prove L527.

## Exact source-phase account

Use [[theory/g1_tower/L3780_original_source_normal_form/_index|L3780's paid
normalization and bounded original-prefix absorption]]:

```text
X=2^N m=tau_0+...+tau_t,
tau_0=3^p_0 C_0, tau_i=2^b_i 3^p_i C_i (i>=1),
p_0>...>p_t>=0, 0=b_1<...<b_t<N.
```

Every C_i is positive and prime to 6. Every proper complete prefix
Pi_j=tau_0+...+tau_(j-1) has v2(Pi_j)=b_j. Set B=out(m), so the
unique least ternary phase gives v3(m)=p_t.

Partition the terms into R>=2 positive groups Y_r. The source group
contains tau_0; let j be the first toll outside it and ell its last term
index. Put g=gcd_r Y_r, q=v2(g), g*=out(g), c_r=out(Y_r/g), and

```text
Phi=N-q-sum_r log2(c_r),          lambda=log2(X/tau_0).
```

The prefix identity and distinct later binary phases give q=b_j and
v2(Y_source)=q. Strict ternary order gives v3(Y_source)=p_ell and
v3(g)=p_t. Also g* divides B. Factoring the source group gives
c_source=Y_source/(2^q 3^p_ell g*), hence the exact identity

```text
Phi = log2(X/Y_source)+log2(3)(p_ell-p_t)
      -log2(B/g*)-sum_(r!=source)log2(c_r).             (1)
```

Positivity gives Y_source>=tau_0, and every subtracted term is
nonnegative. Therefore, if the source group contains the last toll,

```text
Phi <= lambda.                                       (2)
```

There is no common-gcd exception. Equivalently, put
I=gcd_(r!=source) out(Y_r). The primitive zero-sum relation
(-X,Y_1,...,Y_R)/g has height H=X/g and outside-factor product
W=out(X/g) product c_r, with H/W=2^Phi exactly. The same positivity
comparison gives

```text
2^Phi <= (X/tau_0) (g*)^R/(B product_(r!=source)out(Y_r))
       <= (X/tau_0) (g*)^2/(B I) <= X/tau_0.          (3)
```

The last step uses both g*|B and g*|I.

On a fixed divergent integer orbit, lambda=o(N): before the bounded
absorption it sums log2(1+1/y) over the even steps, each tending to zero,
over at most N+d_0 steps. Absorption decreases the full-sum/source ratio.
Under H1, [[theory/g1_tower/L3195_h1_subpolynomial_carry/_index|L3195's
complete-gap carry estimate]] strengthens this to lambda=o(log k), where
k counts the complete pd resets. A bounded carry ratio would make Phi
bounded. The sublinear ceiling excludes a positive linear clock margin,
not every unbounded margin at a smaller scale.

For an earlier-ending source group, (1) leaves the exact price
p_ell-p_t. A positive linear margin requires a linear amount of this
remaining phase after the endpoint cofactor and the other primitive
coefficients have been paid. With two groups and ell<t the primitive
smooth point is exactly (3^(p_ell-p_t),1). Small coefficients on a useful
cofinal sequence remain an unproved arithmetic construction. Finite
negative partition tests do not rule out that supplier.

There is also a binary span restriction. Let G_2 be the sum of the
largest R-2 gaps of the mesh b_j,...,b_t, with an empty sum equal
to zero. Then

```text
Phi <= N-b_t+G_2+R log2(g*).                         (3a)
```

Replace the complete source prefix before j by its single sum,
whose binary valuation is b_j. The source group and the group
containing tau_j both have minimum binary phase b_j. Their binary
span intervals overlap, so the R intervals have at most R-1
connected components. They leave at most R-2 mesh gaps uncovered.
For each group, its unique minimum valuations and its positive
largest-index summand give log2 out(Y_r) at least its binary span.
Thus the total outside height is at least b_t-b_j-G_2. Substituting
q=b_j and out(Y_r/g)=out(Y_r)/g* proves (3a). For R=2, a short
terminal gap N-b_t=o(N) makes a positive linear Phi require an
exponentially large g*. This is a necessary condition, not a supply
of such content or a refutation of its supply.

The corresponding ternary mesh is p_t,...,p_(j-1). If G_3
is the sum of its largest R-1 gaps, the same interval argument gives

```text
Phi <= N-b_j-log2(3)(p_(j-1)-p_t-G_3)+R log2(g*).    (3b)
```

Here the pseudo-term has ternary phase p_(j-1), distinct from all
remaining phases. There is no forced interval overlap. Positivity
and the smallest-index summand give log2 out(Y_r) at least
log2(3) times its ternary span, which proves (3b). These two span
bounds do not remove the endpoint-cofactor and carry prices in (1).

## Positive source splitting

Clear an integer denominator L, split L tau_0 into a tau_0 and
(L-a)tau_0, 0<a<L, and assign each whole L tau_i to one of these two
groups. Assume 3^(p_0-p_t)>L. The last-toll group has ternary valuation
p_t+v3(L). If the residual binary clock is positive, both group valuations
equal the common minimum; otherwise its margin is already nonpositive.
Using its source fraction in the proof of (2) gives

```text
Phi <= lambda+log2(L/min(a,L-a)).                     (4)
```

Here the total clock is N+v2(L). Subexponential L cannot supply a positive
linear margin through this construction, under the phase hypothesis.

More generally split the source into R positive integer weights a_r with
sum a_r=L, and assign whole tolls to groups. Suppose also t>=2 and
L<2^b_2. Then

```text
Y_r-a_r X=sum_(i>=1)(L 1_(i assigned r)-a_r)tau_i.
```

The first coefficient is nonzero and its 2-valuation is at most log2 L;
all later summands have valuation at least b_2>log2 L. Since N>b_2,
v2(Y_r) equals this first coefficient's valuation. In particular, the
last-toll group's excess above the common binary minimum is at most
log2 L. Keeping that excess in the proof of (2) gives
Phi<=lambda+2log2 L. These particular bounds do not exclude general
fractional toll mixing or denominators outside their hypotheses; the
next argument covers two or three outputs with every source share positive.

## Arbitrary fractional mixing into two or three groups

There is a bound without the preceding phase or gap hypotheses. For
positive integers Y_1,...,Y_R let g be their full gcd, y_r=Y_r/g,
H=sum y_r, W=out(H) product out(y_r), m=min y_r and kappa=H/m.
Then

```text
R=2:  W >= m,                 H/W <= kappa;
R=3:  m^2 <= W(H-m),          H/W <= kappa(kappa-1).   (5)
```

For R=2, the three integers y_1,y_2,H are pairwise coprime. At
least one is prime to 6, since only two primes are available. Its
outside part is its whole value, which is at least m. This proves
the first bound.

For R=3, if any y_r is prime to 6 then W>=m; if H is prime to 6,
then W>=H. Both imply the assertion. Otherwise select p in {2,3}
dividing H and write q for the other prime. Primitivity gives a
positive coordinate prime to p. There must be at least two such
coordinates, since their sum is zero modulo p. They are divisible by
q. Since the total gcd is one, the third coordinate is prime to q
and divisible by p; H is therefore prime to q. Relabel these as
y_1,y_2 and y_3 respectively.

Put c_r=out(y_r), h=out(gcd(y_1,y_2)), alpha=v_p(H), beta=v_p(y_3),
and s=v_p(y_1+y_2)>=min(alpha,beta). Applying the two-term result
to this pair, after its own full gcd division, gives

```text
p^s <= ((y_1+y_2)/min(y_1,y_2)) c_1 c_2/h^2
     <= ((H-y_3)/m) c_1 c_2/h^2.                    (6)
```

The possible residual q-power in the pair's total only strengthens
this inequality. If alpha<=beta, then H/out(H)=p^alpha and (6)
gives H/W<=(H-y_3)/m<=kappa-1. If beta<alpha, then
y_3=p^beta c_3 and (6) gives

```text
H/W <= H(H-y_3)/(m y_3 out(H) h^2)
     <= H(H-m)/m^2.
```

This proves (5), including all outside common factors.

Now use integer column weights w_(r,i)>=0, sum_r w_(r,i)=L, on
the complete normalized row. Suppose every source weight w_(r,0)
is positive. With Y_r=sum_i w_(r,i) tau_i, every Y_r>=tau_0 and
kappa=LX/min Y_r<=LX/tau_0. Thus the full primitive margin obeys

```text
R=2: log2(H/W) <= lambda+log2 L;
R=3: log2(H/W) <= 2lambda+2log2 L.                  (7)
```

This includes arbitrary fractional toll mixing and all denominators.
Under H1, lambda=o(log k), so subexponential L cannot supply a
positive linear clock margin in these two classes. The original
three-copy bound can be sharper when its extra hypotheses hold.

The exponent-one bound for three outputs is false: (3,4,9) has
H=16,W=1 and kappa=16/3. Extending the quadratic bound in (5)
unchanged to four outputs is also false: (6,8,9,9) has H=32,W=1
and m^2=36>H-m=26. No general higher-arity bound is claimed.
An output with zero source share remains outside (7). Signed
coefficients can also destroy Y_r>=tau_0, even when every final
output is positive; the [signed carry image](signed_carry_image.md)
constructs and tests precisely that repair.

## Signed changes and moving-bank forms

No classification of all signed compressions as bank recursions is proved.
For a primitive integer matrix A in GL_R(Q), set h(A)=log2 max|A_ij|.
If u'=Au and c'=c A^(-1), multiplication and the cofactor formula give

```text
h(c)<=h(c')+h(A)+log2 R,
h(u')<=h(u)+h(A)+log2 R,
h(u)<=h(u')+(R-1)h(A)+O_R(1).
```

At 2 the proximity changes by at most
log2(||A||_2 ||A^(-1)||_2)<=R h(A)+log2(R!). Thus a change of height
o(h(u)) cannot remove a coefficient height comparable to h(u), or restore
a positive clock-to-height ratio from zero. A large change can do so
formally: the matrix with rows (c_0,c_1-1),(0,1) changes c to (1,1).
Its point (c_0u_0+(c_1-1)u_1,u_1) is generally no longer smooth, and
its outside factors must be paid. This is a failed specific repair,
not an obstruction to every large signed transformation.

A fixed window of late banks gives the point (1,m_i,...,m_(i+r)) and
r exact moving relations

```text
2^K_h X_(h+2)-3^D_h X_(h+1)-A_h X_0=0.
```

Their matrix has rank r by a triangular minor. Over their coefficient
field all point coordinates lie in the span of 1 and m_i, even when
local coefficient heights are small relative to the bank height. Thus
this point is coherently degenerate in the sense of
[[../library/ru_vojta_1997_subspace_moving_targets/_index|Ru--Vojta's moving
target framework]], Definitions 1.2--1.3 and Theorem 1.1. Theorem 3.1's
degenerate variant still requires nonincidence with each target, so the
displayed zero forms cannot be counted as proximity gain.

Restricting to the moving line leaves (1,m_i). The full original-source
joining relation is 2^beta_i m_i=3^delta_i M+E_i. Once the fixed M is
evaluated, its primitive coefficient vector is (-m_i,1), with height
exactly log2 m_i. This particular repair restores the bank cost. A
different small nonzero form on the line remains an unproved input;
no Ru--Vojta conclusion is consumed here.

There is a further repair: omit the constant toll coefficient and use
F_h=3^D_h X_(h+1)-2^K_h X_(h+2), whose value is -A_h rather than zero.
Let H=log2 max m_h tend to infinity in a fixed r-reset window, and
assume all its K_h,D_h,log2 A_h are o(H). All bank logarithms then equal
H+o(H). At infinity the r reset forms and the coordinate 1 contribute
at most (r+1)H+o(H); bank coordinate proximities are o(H). At 2 all
these values are odd, so their proximities are zero.

At 3 at most one bank can contribute order H. Indeed composing any
subwindow gives 2^K m_b=3^D m_a+E with E>0 and log2 E=o(H).
It follows that min(v3(m_a),v3(m_b))<=v3(E)=o(H). Consequently the
sum of the bank coordinate proximities at 3 is at most H+o(H); the
reset forms contribute only o(H). Every independent local choice from
these natural forms therefore has total proximity at most
(r+2)H+o(H), exactly the threshold for a point in projective dimension
r+1. There is no fixed positive excess. This proves a limitation of
these particular nonzero forms, not of every additional moving form.
The evidence also realizes a fixed three-reset word with increasing
ternary divisibility of its source, approaching the threshold 5 from
finite height. Those different sources are finite sharpness controls.

## Two auxiliary-point tests

Counting regroupings does not by itself give many independent points.
For n positive terms totaling X, every partition into R groups has a
group of size at most floor(n/R). If it has label r and term set S,
put A_S=sum_(i in S)tau_i. Its point lies in the proper homogeneous
hyperplane X Z_r-A_S sum_h Z_h=0. All partition points are therefore
covered by at most

```text
R sum_(j=1..floor(n/R)) binomial(n,j)
```

explicit hyperplanes. When R is a fixed positive fraction of n, this
cover is polynomial in n. A source-singleton cloud is already contained
in (X-tau_0)Z_0-tau_0 sum_(r>0)Z_r=0. The coefficients can be large;
the construction provides no control across different endpoints.

Likewise, one nested residue sequence is not a supply of distinct points
for a polynomial auxiliary construction. If r_K=M modulo 2^K for the
one ordinary integer M, an integer polynomial F of degree at most d and
coefficient bound H satisfies

```text
2^K divides F(r_K) implies 2^K divides F(M),
|F(M)|<=H sum_(j=0..d) M^j.
```

Below the modulus this forces F(M)=0, and multiples of X-M supply
exactly such small root polynomials. More prefixes of the same integer
do not remove this root. A useful application needs a separately
proved nonzero evaluation or distinct points with the required shared
equations. This does not exclude every determinant method.

## Finite evidence and controls

The [shared evidence](evidence/_index.md) checks 14,207 partitions into
two, three or four groups, including 3,634 last-toll source groups. It
also checks 45,540 two-copy splittings, 229,635 three-copy splittings
satisfying their hypotheses, and 3,944 signed invertible two-dimensional
changes. The regular ramp, both complete shallow-burst ramps, seeds 7,
27 and 2^64-1, seed 45 and the interleaved bank-one example retain one
source per complete finite word. These are finite controls, not an
infinite realizer or a small-target asymptotic.

Seed seven remains admissible, with some positive finite margins. For
negative tolls Y_source>=tau_0 can fail; (1)'s valuation hypotheses also
need checking. For multiplier five the separate whole-target closing
coefficient has the wrong sign. The gcd algebra alone does not distinguish
the multipliers.
