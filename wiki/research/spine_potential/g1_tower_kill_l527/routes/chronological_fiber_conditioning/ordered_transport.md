---
name: research/spine_potential/g1_tower_kill_l527/routes/chronological_fiber_conditioning/ordered_transport
desc: |
  Affordable chronological rows have zero coefficient sum on every
  DIV* word. Extreme columns exclude one-sided supports; equal-count
  suffix swaps and ternary carries describe the surviving mixed case.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/routes/chronological_fiber_conditioning/ordered_transport

This is an author-recorded argument within the open
[[research/spine_potential/g1_tower_kill_l527/routes/chronological_fiber_conditioning/_index|chronological
selection sketch]]. Use its U,V,K,X,S and price notation. The asymptotic
mass statement needs DIV* only. Natural integrality and injectivity enter
the separate repeated-window exclusion. No whole-H1 selector is proved.

## Zero total coefficient at the supplied price

For each column, summing the unscaled contact entries gives

```text
sum_(h<r) U_(h,b) = sum_(j=1)^K_(b,r) 3^(-j)
                 = (1-3^[-K_(b,r)])/2.
```

Therefore every contact row satisfies the exact identity

```text
sum_b W_b = sum_b W_b 3^[-K_(b,r)].                    (1)
```

The prescribed affine orbit gives

```text
3^K_(b,r) X_b
  = 2^r X_(b+r) (1+S_b)/(1+S_(b+r)).
```

Let M_N=min_(r+1<=t<=N)X_t. Since S is nondecreasing,

```text
|sum_b W_b| <= price(W) 2^(-r)(1+S_N)/M_N.             (2)
```

On a DIV* word, the elementary identity in L849's proof gives

```text
log_2(1+S_N)
 = sum_(i<N,eps_i=1) log_2(1+1/(3X_i)) = o(N).         (3)
```

Indeed X_i tends to infinity, so the nonnegative summands tend to zero.
At the supplied widths r>=5N/29-O(1), M_N tends to infinity. If
price(W)<=2^(r-N/400), the right side of (2) is less than one for all
sufficiently large supplied N, uniformly over W. Its left side is an
integer. Thus

```text
sum_b W_b=0.                                         (4)
```

This is not a consequence of reciprocal summability or a natural seed.
It also rules out a proposed conic escape with positive total mass at
this price. At every intermediate h, summing the first h contact rows
likewise gives sum_b W_b3^[-K_(b,h)]=sum_b W_b=0.

## The column polytope

For a binary word e of length r let c(e) be its unscaled column,
c_h=e_h3^[-sum_(i<=h)e_i]. Its prefix sums satisfy

```text
sum_(k<h)c_k=(1-3^[-sum_(i<h)e_i])/2.
```

Consequently c(e) is a vertex of

```text
P_r={c: c_h>=0, 3c_h+2 sum_(k<h)c_k<=1, 0<=h<r}.      (5)
```

To see the vertices exactly, build this polytope one coordinate at a
time. The upper bound for a new coordinate is strictly positive
everywhere in the preceding polytope: its prefix sum is at most
(1-3^(-h))/2. A vertex must project to a vertex and lie at one endpoint
of the new interval. If the projection were a nontrivial convex
combination, either endpoint would lift that combination because the
upper bound is affine. Induction gives precisely the 2^r endpoint
choices c(e).

Alternatively, in a convex expression for a column, its first coordinate
is either 0 or 1/3, forcing all contributing first bits to agree. The
next coordinate is either 0 or the common next reciprocal power of 3;
continue inductively. Every column is therefore extreme even in the
convex hull of any selected distinct columns.

If (4) holds and W has just one positive position, the corresponding
column is a convex combination of its negative columns. They must all
be identical. The same holds with signs reversed. Since all coefficients
are integral, each supporting X_b is at most price(W). On a fixed
natural seed n, identical columns give

```text
2^r divides x_b-x_c,
|x_b-x_c| <= n(X_b+X_c) <= 2n price(W) < 2^r
```

eventually. Thus x_b=x_c, impossible in a divergent natural orbit.
Every nonzero affordable row remaining under that hypothesis has at
least two positions of each sign. This is a restriction on a
hypothetical orbit, not an assertion that such an orbit exists.

## Four columns can cancel without being equal

Consider a relation with weights +1,+1,-1,-1. Summing its first h rows
gives equality of the sums of 3^(-K_h) on the two sides. Each side has
two terms. Finite base-3 expansions have digits at most 2, so uniqueness
forces equality of the two multisets of counts at every h. Equivalently,
the two cumulative-count paths can exchange their continuations only
when they meet. Away from a meeting the matching of the two different
counts is forced. Conversely such exchanges preserve the count
multisets at every time, hence all contact rows.

The simplest construction takes equal-length prefixes A,B with the
same number of ones and arbitrary equal-length suffixes C,D. Then

```text
c(AC)+c(BD)=c(AD)+c(BC).                              (6)
```

Chronological overlap does not forbid this phenomenon. In the word
0011001010, use N=10,u=6,r=4 and columns b=1,3,5,6. Their windows
are respectively 0110,1001,0101,1010, all distinct, and

```text
W=e_1+e_3-e_5-e_6,
UW=0,          sum W=0,
sum a_bW_b=29/64,             sum a_b|W_b|=83/64,
price(W)=175/64,
sum W_b x_b=(29n-28)/64.                              (7)
```

Thus this row has a positive literal value for every n>=1 in the
prescribed affine orbit. The parity word is actually realized by n=460:

```text
460,230,115,173,260,130,65,98,49,74,37.
```

Here sum W_bx_b=208 is divisible by 16. The required seed-adjusted
price does not hold: 460*(175/64)>16. This finite example is no
counterexample to the height argument. It shows both that mixed
dependence occurs on genuine prefixes and that some mixed rows admit
a separate positivity certificate. Their cofinal availability at the
global height budget is open.

The equal-count description does not cover arbitrary integer weights.
Already at length two,

```text
c(00)-c(01)-3c(10)+3c(11)=0.                          (8)
```

Its two sign sides have different count multisets. The arithmetic
3*3^(-j)=3^(-(j-1)) permits carries. A general transport decomposition
must retain these coefficients and the actual support of columns; a
decomposition using absent windows is not an affordable chronological
row construction.

## Shifting and zero angle do not fill the gap

Let M=U and d_i=eps_i2^i/3^O_(i+1). Then

```text
M_(h,b)/a_b=2^(-h)d_(b+h),
M_(h,b+1)=3^eps_b M_(h+1,b).                          (9)
```

The natural weighted shift transports a contact through this Hankel
structure. At the polynomial level it only multiplies P,Q by a scalar
monomial, with the new width, order and price accounted for. It does not
turn a zero literal evaluation into a nonzero one.

There are also actual chronological zero-angle rows. For
001101111, N=9,u=5,r=4, take W=(-9,-9,-3,8,12). Direct reconstruction gives

```text
Q=-9(z-2)(z^3+3z^2+7z+6),
P=36z^2+36z^3+5z^4,
Q(2)=0,                    P(2)=512,
price(W)=139/4 > 2^r.                                (10)
```

The same matrix and row occur after changing the first letter to 1.
This row has zero real angle and nonzero literal evaluation, but it is
too expensive. It is a finite diagnostic, not a counterexample to the
eventual affordable selector.

## A recurrence needs uniform order and norm

The normalization (9) also makes the real dual obstruction explicit.
If a fit to the constant vector has

```text
sum_(h<r) gamma_h d_(b+h)=1+e_b,       |e_b|<=eta<1,
```

differencing adjacent b produces a finite approximate recurrence of
order r, with coefficients summing to zero. Its order and coefficients
may change with the scale; it need not hold beyond the contact window.
On the natural H1 class the real tail E_b=sum_(i>=b)d_i is finite, and
nonnegativity gives

```text
sum_h |gamma_h| >= (1-eta)/E_b.                        (11)
```

The shrinking tail forces a large dual norm, rather than contradicting
the existence of the fit. No bound for that norm follows from a small
real angle or the rectangular count.

There is a finite inverse statement when the rational order is fixed.
Let R=P/Q be reduced over Q and regular at zero, with deg P,deg Q<=D,
D>=1. Suppose its coefficients equal
c_i=eps_i/3^O_(i+1) through i=N-1, where

```text
N>=D+1+2^D.                                          (12)
```

Then this prefix has an eventually periodic parity continuation whose
chronological series is exactly R. In particular Q(2) is nonzero.

To prove this, for n>=D+1 the coefficient recurrence of R is
q_0 c_n+sum_(j=1)^D q_jc_(n-j)=0, with q_0 nonzero. Multiply by
3^O_n. The next normalized term is eps_n/3^eps_n, either 0 or 1/3;
every preceding normalized term depends only on the previous D bits.
Thus a state of D bits has at most one valid next bit. The states at
positions D+1 through D+1+2^D include a repetition. All intervening
transitions are valid from the matched prefix, including a terminal
state at N when equality holds in (12). Repeating that valid cycle
defines an infinite parity word. Uniqueness of the rational recurrence
keeps its coefficients equal to R forever.

An eventually periodic chronological series has possible denominator
1-z^p/3^k. Its reduced denominator cannot vanish at 2, since 2^p!=3^k
for p>=1; an all-zero tail is polynomial. This proves the last assertion.
It is not a usable bound at the supplied contacts: their prospective
recurrence order is proportional to N, whereas (12) asks for a contact
exponentially longer than that order. A successor inverse theorem must
control order, norm and interval of validity together; merely reporting
a finite recurrence leaves the gap unchanged.

## Consequence for the open proof

The one-sided convex attempt fails at the integer price because (4)
forces a convex relation, and extremality reduces it to repetitions.
That reduction is useful: repetitions are directly excluded for a
fixed divergent natural orbit. The attempted repair by general mixed
transport reaches (6)--(8), where positivity is no longer automatic.
Neither independent fiber directions nor the shift (9) settles it.

The remaining task is to use actual chronology, fixed-seed integrality
and H1 to select a mixed transport at the L849 price with an independent
nonzero literal value, or enough real angle to beat the whole-future
tail. The finite certificate (7) is a test of that interface, not a
supplier for all H1 words.
