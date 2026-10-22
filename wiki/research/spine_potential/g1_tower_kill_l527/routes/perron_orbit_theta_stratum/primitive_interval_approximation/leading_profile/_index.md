---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/leading_profile
title: A large leading valuation and its periodic escape
desc: |
  Binomial crossing counts force every nonzero top numerator
  coefficient above the available 3-adic depth on explicit windows.
  A positive periodic rational function supplies a different small
  certificate on those same windows.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T14:44:55Z
---

# A large leading valuation and its periodic escape

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/leading_profile/evidence/_index|evidence/]]: Exact binomial walks, Gaussian values, saturated leading ideals,
degree-band controls, periodic errors and actual window margins.

***

This is an author-recorded construction by Plasma AI, without
independent review. It tests the arithmetic selection proposed in
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|the
normalized window construction]]. A nonzero top-coefficient functional
need not attain a 3-adic valuation below the plateau depth. The
obstruction persists even when its image on the integer kernel is
nonzero and regardless of the permitted coefficient height.

The same words admit a small periodic rational approximant with a
nonvanishing comparison. Thus this is a failure of that proposed
universal leading-coefficient selector, together with a replacement
certificate for its witnesses. It is not a counterexample to realizer
exclusion, an obstruction to every arithmetic selector, or a proof
of the arbitrary-choice residual or L527.

## 1. The integer functional being tested

For M>=3 choices b_i in {0,1}, set c_0=1,
c_i=2^(sum_(j<i)b_j), H_M(z)=sum_(i<M)c_i z^i, and
L=floor(5M/8). The normalized kernel has

```text
u=L+1,   r=M-L-1,
A_(h,j)=c_(L+1+h-j)/c_(L+1-j),
0<=h<r, 0<=j<=L.
```

For an integer vector W with AW=0, reconstruct

```text
Q_j=[c_(L+1)/c_(L+1-j)]W_j,
P=(QH_M)_(<=L).
```

The first row of A is all ones. Therefore the integer functional
f(W)=sum_(j=0)^L b_(L-j)W_j satisfies

```text
P_L=-(c_(L+1)/2) f(W).                              (1)
```

This uses 2^(-b)=1-b/2 and sum W_j=0. The dyadic factor
is a unit at 3. If it is fractional, all the relevant bits are
zero and f vanishes; the displayed identity is still exact.

Write f(ker_Z A)=g Z, with g>=0. When g>0, v_3(g) is the least
valuation of a nonzero top coefficient in this normalized kernel.
It does not by itself bound the size of a row attaining it.

For reference, if rho=rank_Q A and appending f raises the rank,

```text
g=Delta_(rho+1)([A;f])/Delta_rho(A),                 (2)
```

where Delta_j is the positive gcd of the j by j minors and
Delta_0=1. In Smith coordinates the integer kernel consists of the
coordinates after the rho nonzero diagonal entries. The gcd of f
on those coordinates is its image ideal; the augmented maximal
minors are their products with the original nonzero diagonal
entries. This proves (2). A raw kernel over F_3 is not a substitute
for the integer kernel in this calculation.

The hoped-for arithmetic shortcut was to obtain g>0 and v_3(g)<d,
then find a short representative. The following construction
defeats that valuation assertion on explicit admissible windows.
The qualifier g>0 does not remove the examples.

## 2. A binary word from binomial crossing counts

Fix integers m>=1 and e>=0. Construct a closed nearest-neighbor
walk on the levels 0,...,m+1, starting at 0, with exactly

```text
N_h=binom(m,h-1)
```

upward crossings of the edge (h-1,h) and the same number of downward
crossings, for h=1,...,m+1. Such a walk exists: the directed
multigraph with these edge multiplicities is connected and has
equal indegree and outdegree at each vertex, so an Euler circuit
uses every edge. Record an upward step as 1 and a downward step
as 0. Its length and number of ones are

```text
p_0=2^(m+1),       s_0=2^m.
```

The edge between 0 and 1 is traversed once in each direction.
Consequently every internal walk height is strictly positive.
The particular order of the other excursions will not matter.
Examples are 1100 for m=1 and 11100100 for m=2.

Replace each bit by T equal bits, where

```text
T=4*3^e,   p=p_0 T,   s=p/2,
Y=2^(T/2),   M=floor(8p/3),   L=M-p.
```

Checking the three residues of p modulo 3 gives
L=floor(5M/8), and M-L=p. Repeat the
stretched choice word periodically, and take its first M bits.
It is an allowed arbitrary-order choice word for a plateau.

Let A_p(z)=sum_(n<p)c_n z^n for one period. Its infinite generating
function is exactly

```text
F(z)=A_p(z)/B_p(z),       B_p(z)=1-2^s z^p.          (3)
```

The period numerator and denominator are coprime over Q. Indeed,
at any algebraic root z of B_p, every extension of the 2-adic
valuation gives v_2(z)=-1/2. The n-th numerator summand then
has valuation

```text
v_2(c_n z^n)=sum_(j<n)b_j-n/2.
```

It is zero at n=0 and strictly positive at every 0<n<p,
by the strict positivity of the stretched walk's internal heights.
The unique term of least valuation cannot cancel. This proves
coprimality and the exact denominator degree p.

## 3. The Gaussian evaluation

Work in the ring of Gaussian rationals whose denominators are
powers of two. Put i^2=-1 and

```text
z_0=(1+i)/2.
```

Then z_0^4=-1/4, so z_0^T=-1/Y and B_p(z_0)=0.
The elements z_0, 1-z_0 and 1-2z_0 are units at 3.
Here divisibility by 3 means divisibility of both Gaussian
coordinates; 3 remains prime because -1 is not a square modulo 3.

Let beta_t be the unstretched bits, S_t their prefix one-count,
and h_t=2S_t-t their walk heights. Write X=2^T and Z=z^T, and put

```text
A_0(Z)=sum_(beta_t=0) X^S_t Z^t,
A_1(Z)=sum_(beta_t=1) X^S_t Z^t.
```

The blockwise geometric sums and the finite telescope give

```text
A_p(z)=[(1-Z)/(1-z)]A_0(Z)
       +[(1-XZ)/(1-2z)]A_1(Z),

(1-Z)A_0(Z)+(1-XZ)A_1(Z)=1-X^s_0 Z^p_0=B_p(z).
```

At z_0, each downward step at height h contributes (-Y)^h
to A_0, since h_t and t have the same parity. Hence

```text
A_0(-1/Y)=sum_(h=1)^(m+1) binom(m,h-1)(-Y)^h
         =-Y(1-Y)^m.
```

Eliminating A_1 and using
(1-z_0)(1-2z_0)=-z_0 now yields the exact value

```text
A_p(z_0)=-(Y+1)(1-Y)^m.                             (4)
```

Since Y=4^(3^e), v_3(Y-1)=e+1 and v_3(Y+1)=0.
The first equality follows by cubing 1+3u successively: each
cubing raises the valuation of the difference from 1 by exactly
one. Therefore

```text
v_3(A_p(z_0))=m(e+1).                               (5)
```

This evaluation is an elementary identity in Q(i), not a source
theorem or a numerical root calculation.

## 4. Every top numerator coefficient inherits the loss

Take any P,Q in Z[z] with degrees at most L and
QH_M-P divisible by z^M. Since F and H_M agree through order M,

```text
QA_p-PB_p=0 mod z^M.
```

The left side has degree at most L+p=M. Its degree-M coefficient
is 2^s P_L, because deg A_p=p-1. Thus the full polynomial
identity is

```text
QA_p-PB_p=2^s P_L z^M.                              (6)
```

Evaluate at z_0. Both 2 and z_0 are units at 3, and Q(z_0)
has no denominator divisible by 3. Equations (5)-(6) imply

```text
P_L != 0  ==>  v_3(P_L)>=m(e+1).                   (7)
```

No coefficient-size assumption was used. Primitive integer
normalization cannot evade (7), because the normalized row is
another integer row satisfying the same hypotheses.

The image in (1) is nevertheless nonzero. Coprimality in Section 2
allows a rational Q of degree below p with
QA_p congruent to z^M modulo B_p. Set
P=(QA_p-z^M)/B_p. Then deg P=L and P_L=2^(-s).
Clear rational denominators, and multiply by a further power of
two if necessary so that
W_j=Q_j c_(L+1-j)/c_(L+1) is integral. This gives an actual
integer-kernel vector with f(W) nonzero. Accordingly

```text
g>0,                 v_3(g)>=m(e+1).               (8)
```

The construction of that vector is only an existence proof;
no small-height estimate for this Bezout representative is claimed.
The periodic row in Section 6 supplies the small certificate instead.

The loss also persists through a degree interval. If
0<=delta<T, any order-M integer row of degrees at most L+delta
satisfies

```text
P_(L+delta) != 0  ==>  v_3(P_(L+delta))>=m(e+1).    (8a)
```

To see this without evaluating an algebraic root, work in the free
Z_(3)-module

```text
R=Z_(3)[z]/(z^T+1/Y),
```

with basis 1,z,...,z^(T-1). Here Z_(3) consists of rationals
whose denominators are not divisible by 3. In R, z is a unit
and B_p=0. The elements 1-z and 1-2z are units as well:
their finite geometric products are 1+1/Y and 1+Y,
respectively, both units in Z_(3). The same block calculation
as in Section 3 therefore gives

```text
A_p=z(Y+1)(1-Y)^m/[(1-z)(1-2z)] in R.
```

In particular A_p is divisible by 3^(m(e+1)) in R.
For the larger row, polynomial contact gives

```text
QA_p-PB_p=z^M E(z),   deg E<=delta,
E_delta=2^s P_(L+delta).
```

Reduction in R and the invertibility of z imply that E belongs
to 3^(m(e+1))R. Since deg E<T, every coefficient of E is
divisible by 3^(m(e+1)) in Z_(3). This proves (8a).

For fixed m, T is a fixed positive fraction of M up to rounding.
Consequently a bounded or O(d) increase of the allowed degree
does not repair the top-coefficient test on the cofinal windows
below. This statement does not exclude a lower-degree row with
another nonvanishing certificate; the periodic row is precisely
such an exit.

## 5. Composition with actual logarithmic-depth windows

The obstruction is not confined to an incompatible depth scale.
For fixed m=4 and e tending to infinity, let

```text
n=ceil(log_2 M),   d=n+6,   k=2^n-1.
```

The depth-d plateau has 2^n runs. Since M<=2^n, this window
fits at its start. Moreover

```text
d=e log_2(3)+O(1),       m(e+1)=4e+4>d
```

eventually. Every nonzero top coefficient then fails the
leading-term nonvanishing test, while the image ideal is nonzero.
The existing one-row coefficient bound is O(M) in logarithmic
height. Its precision advantage here is

```text
aM-(L+1)d log_2(3)
  =(3/8)d log_2(3) M-O(M+d),
```

where a=floor(d log_2(3))-2. It beats B_k<3k+2=O(M)
and the O(M) coefficient cost as d grows. Thus the counterfamily
occupies a regime where height and precision succeed.
The window length here is a fixed fraction of a whole plateau;
it is an explicitly repriced replacement for M=ceil(8k/d).

There is also an exact window with the latter length rule:

```text
m=4, e=6, T=2916, p=93312,
d=25, k=777600, M=248832, L=155520.
```

Here floor(log_2(k+1))+6=25, M=ceil(8k/d), and the entire
window lies in the depth-25 plateau. Equation (8) gives
v_3(g)>=28>25. This k is inside the plateau, not its first run.
The construction does not claim a counterfamily for the rigid
rule that simultaneously fixes k at the plateau start and
M=ceil(8k/d).

Every displayed choice prefix may be extended by arbitrary choices
on the rest of the logarithmic-depth schedule.
[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_proof|L824's
Section 6]] gives DIV*, literal TENDING and strict subcriticality
for all such extensions, at its author standing.
No realizability of these words is asserted.

## 6. A different small certificate on the same windows

The periodic row P=A_p, Q=B_p has degrees p-1,p,
coefficient height C=2^s, and formal order at least M.
At the actual q=2^a/3^d in (1/8,1/4),

```text
A_p(q)>0,    B_p(q)=1-(sqrt(2)q)^p>0.
```

Consequently xi=-(1-u)A_p(q)/B_p(q)<0, where
u=2^d/3^d. It cannot equal a positive integer realizer.
The literal cleared integer form has

```text
v_2(I)>=aM,
|I|<=2H(y)(p+1)2^s 3^(d(p+1)).
```

The sufficient margin against the moving-height bound is

```text
aM-(p+1)d log_2(3)-s-log_2(2(p+1))-B_k.              (9)
```

For the cofinal windows in Section 5, p=3M/8+O(1), k=O(M),
and s=p/2. Thus (9) tends to positive infinity, with leading
term (5/8)d log_2(3) M. The fixed constant belonging to a
hypothetical rational original seed is absorbed eventually.
This is a complete height, error and nonvanishing package
for these repeated windows.

For a signed rational seed, equality with xi is also impossible
in the logarithmic-depth family: xi is the seed of the genuinely
periodic parity tail obtained by repeating these p run blocks
at fixed depth d. Equal 2-adic seeds have equal parity words,
whereas the actual residual tail has depths tending to infinity.
Thus any residual word containing the Section 5 windows cofinally
has irrational seed. The choices outside those windows remain
arbitrary. This is a restricted exclusion, not the full family.

## 7. Denominators and the next selection problem

One denominator interface simplifies for every hypothetical
rational seed nu=A/B, with B odd. At a run start after a total
of O ones, the literal moved seed has reduced denominator dividing

```text
B/3^min(O,v_3(B)).
```

Indeed its pre-reduction numerator is A 3^O+B C, over B 2^r;
the rational-seed identity cancels 2^r, and both numerator terms
are divisible by 3^min(O,v_3(B)). Thus, eventually, every moved
seed is 3-integral. After a run of depth d and gap G+b, the
inverse block identity then gives, in the localized rational ring,

```text
y_next == -2^(-G-b) mod 3^d.
```

The preceding-run test therefore extends to rational original
seeds once their finite 3-denominator has disappeared. A preceding
run of a different depth supplies its own depth as the modulus.
This does not select a row and does not erase the ordinary height
constant or the cost of moving the interval.

The failed attempt is now precise: a universal bound v_3(g)<d
for the chosen top functional is false, even with g>0 and a
comfortable height margin. Bounding the height of a representative
of that ideal cannot repair this family. Merely weakening
“3-adic unit” to “valuation below depth” is insufficient.

The replacement construction first retains or recovers a small
proper rational model when the leading profile is obstructed.
On the exhibited family it is the explicit period row (3),
with its coefficient height, positive value and literal equality
exclusion all proved above. For arbitrary words, the open
discrimination is whether a large leading profile permits such
a small model, or whether a change of degree outside the
obstructed interval supplies a low-valuation row within the
remaining height margin. Equation (8a) prevents treating a
bounded or O(d) degree adjustment as an automatic repair.
A model must come with a sign or another evaluated nonvanishing
certificate; finite dyadic contact alone does not provide one,
as the retained contact controls show.

This is a concrete successor to arithmetic-only selection, but
neither alternative is proved for every word. The difficult open
link is their uniform, height-controlled coverage. The full
DIV*/TENDING extension remains separate. No source premise,
L765 repair, L699 input or standing promotion is involved.

## Evidence and standing

The sibling evidence recomputes the walk and its crossing counts,
the exact Gaussian evaluation, finite local Smith profiles, the
literal periodic row, its cleared error and an interior-window
height calculation. Its finite profiles test the proof's scale;
they are not the proof of (7)-(8) or of a universal selector.
The universal arguments are Sections 2-7. All conclusions here
are author-recorded and have not received independent review.
