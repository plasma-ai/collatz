---
name: theory/g2_divergence/L883_bounded_lift_mechanical_powers/_proof
desc: |
  Primitive-root lift factorization, the lift sign after two copies,
  an expanding carry bound, and a finite factor-collision argument
  combined with L328 for contracting one-copy mechanical returns.
tags: []
sources: []
created: 2026-10-20T23:51:08Z
updated: 2026-10-20T23:51:08Z
---

# theory/g2_divergence/L883_bounded_lift_mechanical_powers/_proof

## Exact lifts and primitive roots

For a word `w` of length `A`, weight `K`, and carry `c`, put
`delta=2^A-3^K`. Literal affine iteration gives

\[
 y=\frac{\delta x-c}{2^{rA}}
   =\frac{x-T^A(x)}{2^{(r-1)A}}.                    \tag{1}
\]

The lift is an integer. Indeed, expanding `F_w^r` and multiplying its
numerator by the odd integer `delta` gives, modulo `2^(rA)`,
`3^(rK)(delta*x-c)`. The actual endpoint is integral, so this expression
vanishes modulo `2^(rA)` and the odd factor is invertible. In particular,
at `r=1`, `y` is the actual additive difference `x-T^A(x)`.
On a divergent orbit it is nonzero, since equality of these two values
would make the future periodic.

Suppose `w=v^k`, where `v` has length `a`, weight `b`, carry `c_v`,
and conductor `delta_v`. The geometric sum

\[
 H=\sum_{j=0}^{k-1}2^{a(k-1-j)}3^{bj}
\]

satisfies `delta=H*delta_v` and `c=H*c_v`. Since the same actual prefix
is `v^(kr)`, its nonzero integer lift `y_v` exists and `y=H*y_v`.
Consequently

\[
 C\ge |y|\ge H\ge2^{a(k-1)}.
\]

For `k>=2`, `A=ka<=2a(k-1)<=2 log_2 C`. This proves clause (a).
It does not assert that maximal repetition bounds the odd part of a lift.

## The sign after two actual copies

For arbitrary `w` with positive weight and one positions `a_j`,

\[
 c=\sum_{j=0}^{K-1}2^{a_j}3^{K-1-j}<2^A3^K.
\]

If `delta<0`, then `delta*x-c<0`, so `y<0` for every repetition
count. If `delta>0`, the carry bound gives `c<2^(2A)`. For
`r>=2` and a negative integer `y`, the identity
`delta*x=c+2^(rA)*y` would have a positive left side and a negative
right side. Thus a nonzero lift has `y>0`. This proves clause (c),
without a mechanical hypothesis or an upper bound on the lift.

The actual one-copy prefix `10101` at `x=1` has
`(A,K,c,delta)=(5,3,37,5)` and `y=(5-37)/32=-1`.
Hence the repetition hypothesis cannot be removed from the general
sign assertion. This finite control uses the trivial cycle; it makes
no claim about a divergent orbit.

## Two elementary mechanical-word facts

Set `alpha=K/A`, `1<=K<=A`. The word with ones at
`floor(jA/K)`, `0<=j<K`, has bits

\[
 w_i=\lceil(i+1)\alpha\rceil-\lceil i\alpha\rceil,
 \qquad 0\le i<A.                                  \tag{2}
\]

To see this, the number of positions `floor(jA/K)` strictly below
an integer `i` is the number of integers `j` with `j<iK/A`, namely
`ceil(iK/A)`. Subtraction gives (2). The same formula defines the
periodic extension. Any interval of length `h` in that extension has
at most `alpha*h+1` ones, since its count is the difference of two
ceilings.

For every `L>=0`, the periodic extension has at most `L+1` different
length-`L` factors. For `L=0` there is one empty factor. For `L>0`,
a starting phase determines the `L` successive ceiling differences.
They change only at the circle points `-j*alpha mod 1`, `0<=j<=L`.
There are at most `L+1` such points and the same number of half-open
intervals between them. The ceiling convention assigns each boundary
to its left interval; it introduces no additional word. Thus there
are at most `L+1` codes. This argument also covers coincident boundaries
at rational angles and the constant word at `alpha=1`.

## The expanding one-copy case

Write `s=3^K/2^A` and `gamma=c/2^A`. The one positions give

\[
 \gamma=\frac{s}{3}\sum_{j=0}^{K-1}
                 \frac{2^{\lfloor jA/K\rfloor}}{3^j}
 \ge\frac16\sum_{j=0}^{K-1}s^{1-j/K}.              \tag{3}
\]

Here `floor(u)>=u-1` was used term by term. If `s>1`, every term
on the right is at least one, so `gamma>=K/6`. By (1) at `r=1`,

\[
 |y|=(s-1)x+\gamma\ge K/6.
\]

It follows that `K<=6C`. Since `2^A<3^K<2^(2K)`, one has
`A<2K<=12C`. No upper bound on `s` is needed.

## The contracting height bound

Suppose `s<1`. Every suffix interval of length `h<=A` has multiplier

\[
 3^{O(h)}/2^h\le3s^{h/A}\le3.
\]

In the normalized carry of a prefix of length `i`, each odd step
contributes one half of the multiplier of the suffix after it. Thus
`c_i/2^i<=3i/2`, and its leading multiplier is at most three.
Every actual value in the first copy satisfies

\[
 x_i\le3x+3i/2\quad(0\le i\le A),\qquad
 0<\gamma\le3A/2.                                  \tag{4}
\]

Let `lambda=A ln 2-K ln 3>0`. The consumed part of L328 gives

\[
 \lambda>\frac{\ln2}{360K^{133/10}}
          >\frac1{720A^{14}},                     \tag{5}
\]

using `ln2>1/2`, `K<=A`, and `133/10<14`. The logarithm inequality
follows directly by integrating `1/t>1/2` on `1<=t<2`.
For `0<lambda<=1`, the elementary inequality
`1-exp(-lambda)>=lambda/2` follows from
`exp(-lambda)<=1-lambda+lambda^2/2`. For `lambda>=1`,
`1-exp(-lambda)>1/2`, since `exp(1)>2`. Hence in both cases

\[
 1-s>\frac1{1440A^{14}}.                            \tag{6}
\]

Equation (1) at `r=1` reads `y=(1-s)x-gamma`. With `|y|<=C`,
(4) and (6) imply

\[
 x=\frac{\gamma+y}{1-s}
  <1440A^{14}(3A/2+C)
  \le2160A^{14}(A+C).                              \tag{7}
\]

This estimate uses an actual bounded return, not a valuation bound.

## The finite collision

Set `L=floor((A-1)/2)`, so `2L+1<=A`. The length-`L` factors
beginning at positions `0,...,L+1` all lie in the available first copy.
There are `L+2` of them and at most `L+1` distinct mechanical factors,
so two, at `i<j<=L+1`, agree.

Equality of the first `L` actual shortcut parities implies
`x_i=x_j mod 2^L`. This follows by induction: equal first parity `b`
makes the first image difference `3^b(x_i-x_j)/2`; use the induction
hypothesis for the remaining parities and invert the odd factor.
At `L=0` the congruence is automatic. Distinctness of the actual values
therefore gives `2^L<=|x_i-x_j|`.

Both values are positive. By (4), (7), and `i,j<=A`,

\[
 2^L\le|x_i-x_j|<3(x+A)
       <6480A^{14}(A+C)+3A.                       \tag{8}
\]

This proves the contracting assertion. For fixed `C` the exponential
left side eventually exceeds the polynomial right side, so only
finitely many `A` satisfy it.

The ceiling is effective using integer comparisons alone. Put
`R_C(A)=6480A^14(A+C)+3A`. For `A>=128` and `C>=1`,

\[
 R_C(A+2)\le(65/64)^{15}R_C(A)<2R_C(A),             \tag{9}
\]

because each of the fifteen polynomial factors grows by at most
`1+2/A<=65/64`, and `65^15<2*64^15`. Search for an `A_0>=128`
where (8) fails at both `A_0` and `A_0+1`. The search terminates;
(9) then proves failure for every `A>=A_0`, separately in both
parities. No monotonicity between consecutive integers is presumed.

## The event consequence and its limit

On a fixed divergent positive orbit every finite stretch has pairwise
distinct values. If its actual mechanical events have one common lift
bound `C` and `A` tends to infinity, clauses (a) and (b) leave only
primitive `w` and `r>=2` after finitely many events. In particular the
event contains an actual square `w^2` with growing primitive period.

The remaining events have `sign(y)=sign(delta)` by clause (c).
In the global transport notation this makes the sign of the positive
representative `-sign(delta)*sigma`. The three-power shift and the
unreduced address must still come from the same actual event.

No recurrence is supplied by this implication. A growing maximal odd run
has primitive word `1`; regrouping it into larger words cannot satisfy a
fixed nonzero lift bound by clause (a). The sign restriction supplies
neither the three-power shift nor the unreduced physical address required
by a window consumer. Those remain obligations on the same events.
