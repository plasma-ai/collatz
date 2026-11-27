---
name: theory/g0_cycles/L2114_seed_macro_spread/_proof
desc: "Sparse block counting, ordinary context divisibility, and a polynomial minimum bound force large relative spread."
tags: []
sources: []
created: 2026-10-26T14:55:50Z
updated: 2026-10-26T14:55:50Z
---

# theory/g0_cycles/L2114_seed_macro_spread/_proof

***

Write p=3^12, q=2^17, s=3^10, r=2^16 and K=111031013.
Let m and n count A and B in the primitive macro word, and put
N=m+n, u=17m+16n and v=12m+10n. All boundaries in this proof
belong to the same closed orbit.

## Ordinary values and the count floor

First use the W maps. Their mixed composite has positive offset, so
positive closure forces D=2^u-3^v>0. Set
alpha=log(p/q)>0 and beta=log(r/s)>0. The exact comparison
3^142>2^225 gives alpha>13 beta. Hence

$$n>13m,\qquad m<N/14,\qquad v=10N+2m<11N. \tag{1}$$

Immediately before A the value W is odd, since pW+K is divisible by
q and K is odd. Immediately after A it is a ternary unit, since
pW+K is a ternary unit. Each B adds ten to its ternary valuation.
Writing l_i for the B-run after A_i therefore gives

$$v_3(W_i)=10l_{i-1},\qquad
 W_{i+1}=\frac{s^{l_i}(pW_i+K)}{qr^{l_i}}. \tag{2}$$

Here W_i denotes pre-A boundaries only. Both exact valuations use
ordinary integers at all boundaries. A increases every positive W,
and B decreases it, so the global minimum is a pre-A value. Every
block with l_i<=13 increases it. A minimum must consequently follow
at least fourteen Bs, and

$$W_{\min}\ge3^{140}. \tag{3}$$

Multiplication of (2) gives

$$0<\delta:=n\beta-m\alpha
 =\sum_i\log\left(1+\frac{K}{pW_i}\right)
 <\frac{mK}{pW_{\min}}. \tag{4}$$

Equations (2)-(4), and beta>1/10, are precisely the inputs to the
Farey certificate in L2112. That certificate depends on the displayed
slope interval, not on reconstructing Y. Its proof therefore gives
for this W system too

$$m\ge m_0:=52993280844451350647418443999010. \tag{5}$$

For the original Y maps the affine change
W=(6487Y-70025)/288 conjugates them to these W maps. Every cyclic
Y boundary is an integer by its odd closing conductor and its dyadic
forward equation. Every W boundary has reduced denominator dividing
both 288 and D; gcd(288,D)=1, so it is an integer. Its cyclic numerator
is a positive sum of K contributions, so W>0. Thus (1)-(5) apply.
The affine change is increasing and, by (3), Y_min<W_min.

## A polynomial upper bound on the minimum

Use L328 only here, with its source qualification. Its estimate implies

$$\delta=u\log2-v\log3>\frac1{720v^{14}}. \tag{6}$$

Indeed its bound on u/v-log_2(3) is 1/(360v^(143/10)); multiplying
by v log 2, using log 2>1/2 and v>=1, gives (6). Combining
(1), (4) and (6) yields

$$W_{\min}<\frac{720K\,11^{14}}{14p}N^{15}<2^{64}N^{15}. \tag{7}$$

The second inequality is an exact integer comparison. The same upper
bound holds for Y_min in an ordinary Y orbit, since Y_min<W_min.

## Equal past blocks force large spacing

The primitive ordinary cycle has distinct boundary values. For W,
an A input is odd whereas an ordinary B input is divisible by 2^16.
Thus the next letter is determined by the value. Equal values would
force the entire future to repeat, contrary to the primitive word.
For Y the two ordinary input congruences are

$$Y\equiv703\pmod{2^{17}}\quad(A),\qquad
Y\equiv31\pmod{2^{16}}\quad(B),$$

which are disjoint, giving the same conclusion.

Let X stand for either W or, in its ordinary case, Y. If boundaries
i,j have the same preceding block R, subtraction of its two actual
affine equations gives

$$2^{u(R)}(X_i-X_j)=3^{v(R)}(X_{i-|R|}-X_{j-|R|}).$$

All four values are ordinary integers and the coefficients are coprime.
Consequently the nonzero difference X_i-X_j is divisible by
3^(v(R)). If R has length 7k, then v(R)>=70k, and

$$|X_i-X_j|\ge3^{70k}. \tag{8}$$

This is an ordinary divisibility-to-size inference. Rational values
with a common odd denominator do not satisfy (8) in general.

Count cyclic past blocks of length 7k, retaining multiplicity. The total
number of A occurrences in them is 7km. The number of blocks with more
than k As is at most 7km/(k+1)<N/2 by (1). More than N/2 blocks
therefore have at most k As. Their number of possible words is at most

$$\sum_{j=0}^k\binom{7k}{j}
 \le6^k(7/6)^{7k}
 =\left(\frac{7^7}{6^6}\right)^k<18^k. \tag{9}$$

The middle inequality follows by weighting the binomial expansion with
(1/6)^j, which is at least (1/6)^k for j<=k. If N>2·18^k,
two distinct boundaries have the same such past block. Equation (8)
then proves

$$X_{\max}-X_{\min}\ge3^{70k}. \tag{10}$$

## Uniform conclusion

Take the largest integer k with 2·18^k<N. By (1), (5) and the exact
comparison 14m_0>2·18^25, one has k>=25; also N<=2·18^(k+1).
The two exact comparisons

$$3^{1750}>2^{64}(2\cdot18^{26})^{24},\qquad
3^{70}>18^{24}$$

give, by induction on k,

$$3^{70k}>2^{64}(2\cdot18^{k+1})^{24}\ge2^{64}N^{24}.$$

Combining this with (7) and (10) proves

$$\frac{X_{\max}-X_{\min}}{X_{\min}}>N^9.$$

This is the asserted ratio bound. It uses the actual primitive period;
repeating a presentation never increases N in this assertion.

## The cyclic quotient system

Suppose positive ordinary V_i solve the stated Q equations. Reduction
modulo two and three shows respectively that every V_i is odd and is a
ternary unit. Put W_i=s^(l_(i-1))V_i. After A the value is
r^(l_i)V_(i+1), and after j of its l_i Bs it is
s^j r^(l_i-j)V_(i+1). All these values are positive ordinary integers;
the last is W_(i+1). Hence expansion gives a closed ordinary W word.
There must be at least one B, since A alone expands positive values.
Reduce to the primitive word and apply the result just proved. No claim
that Y=(288W+70025)/6487 is automatically an integer is needed.

The proof supplies a necessary large excursion, not a contradiction for
all positive Q cycles. Neither the logarithm bound nor the context
count gives an upper bound on their maximum.
