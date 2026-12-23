---
name: theory/g2_divergence/div/L14342_frequency_of_large_rational_heights/_proof
desc: |
  Compare the first disagreement dates for two rational
  representatives. A nonzero determinant bounds the change
  by a multiple of the number of intervening dates.
tags: []
sources: []
created: 2026-12-23T00:44:45Z
updated: 2026-12-23T00:49:11Z
---

# theory/g2_divergence/div/L14342_frequency_of_large_rational_heights/_proof

***

We prove [[theory/g2_divergence/div/L14342_frequency_of_large_rational_heights/_index|the frequency bounds of L14342]]
by divisibility and summation. Use the notation of the statement.

## 1. The first disagreement

For $d/c$ with $c$ positive odd, keep denominator $c$ and update
the signed numerator to $d/2$ when even and $(3d+c)/2$ when odd.
Its parity agrees with that of $x_i$ exactly when $c x_i-d$ is
even. Each common step divides the residual by two and multiplies
it by one or three. Thus a nonzero residual gives exactly
$v_2(c x_i-d)$ common parities. A zero residual gives agreement
forever. Cancelling a common factor preserves the test because
that factor is odd.

Take $N>0$ as in (1). At each date $i<N$ outside the count $E_N$,
choose a minimizing pair $c_i,d_i$ and set
$$
 e_i=c_i x_i-d_i,\qquad w_i=v_2(e_i),\qquad F_i=i+w_i .
$$
Here $e_i>0$ since $x_i\ge2^{m_i}>2^{m_i/4}$. As
$e_i\le2^{m_i/4}(x_i+1)\le2^{5m_i/4+1}$,
$$
             m_i\le w_i\le5m_i/4+1 .                        \tag{2}
$$
The date $F_i$ of first disagreement may exceed the horizon.

## 2. Two consecutive dates outside the count

Let $i<j=i+l$ be two such dates, with all $l-1$ intervening
dates counted. Write $m=m_i$, $n=m_j$. For $s$ odd departures
between the two dates,
$$
 2^l x_j=3^s x_i+A,\qquad 0\le A\le3^l-2^l.
$$
Indeed appending an even step leaves the offset unchanged and
appending an odd step replaces it by $3A+2^l$. It follows that
$x_j\ge2^{-l}x_i$ and $x_j+1\le(3/2)^l(x_i+1)$. Since
$3^5<2^8$ and $x_i+1\le2^{m+1}$,
$$
                  m-l\le n\le m+3l/5+1 .                   \tag{3}
$$
The affine relation and these size bounds hold between any two
dates.

Consider
$$
 D=3^s c_j e_i-2^l c_i e_j
  =2^l c_i d_j-c_j(3^s d_i+A c_i).
$$
If $D=0$, oddness of the denominators gives $w_i=l+w_j$,
so $F_j=F_i$. Otherwise (2) and (3) give $2^m\mid D$ and
$$
 2^m\le |D|
 \le (2^l+3^s+A)2^{(m+n)/4}
 \le 2\cdot3^l 2^{(m+n)/4}.
$$
Taking binary logs and inserting (3) gives
$m\le1+8l/5+(m+n)/4$, hence $m\le7l/2+5/2$. Therefore
$$
 F_j-F_i\le l+n-m+n/4+1\le 21l/8+23/8.                     \tag{4}
$$
For $m\ge800$ the nonzero case forces $l\ge228$, so the right side
of (4) is at most $8(l-1)/3$. For $m\ge71$ it forces $l\ge20$,
and (4) is at most $3(l-1)$. In either case, including $D=0$,
$$
                   3(F_j-F_i)\le R(l-1).
$$

## 3. Endpoints and repetition

If all $N$ dates count, (1) holds immediately. Otherwise let $t,u$
be the first and last dates outside the count. From (2) and (3)
applied from date zero for the size bound,
$$
 F_t\le 7t/4+5m_0/4+9/4,\qquad 3F_t\le Rt+A(x).
$$
The $t$ initial dates all count. Sum the gap bounds through $u$
and include the $N-1-u$ counted dates after $u$. Since $w_u\ge1$,
$$
 3N\le3F_u+3(N-1-u)\le R E_N+A(x).
$$
This also covers a single date outside the count. The empty interval
is immediate.

On escape take $a$ with $x_i\ge2^{800}$ for all $i\ge a$. Applying
(1) from $x_a$ gives $C_x=3a+A(x_a)$ for $N\ge a$, which also
works for smaller $N$. For a period with all sites at least
$2^{71}$, apply (1) to $k$ laps. Then
$3kP\le9kE_P+A(x)$. Divide by $3k$ and let $k$ tend to infinity.
