---
name: research/g1_tower/sqrt_recycling_cost_l426/doors/c_pin_and_join
desc: |
  A proposed proof of L426 using the strict product bound and
  retaining the exact drift. Counting the initial even departures
  separately sharpens the SQ estimate at floor 2^88.
tags: []
sources: []
status: open
created: 2026-07-24T05:30:00Z
updated: 2026-12-16T02:15:24Z
---

# research/g1_tower/sqrt_recycling_cost_l426/doors/c_pin_and_join

[[research/g1_tower/sqrt_recycling_cost_l426/doors/_index|..]]

***

The target is the joined statement of
[[theory/g1_tower/L426_sqrt_recycling_cost/_index|L426]].
The following argument uses the E-form of
[[theory/g1_tower/L376_no_u1_return_pw/_proof|L376's product bound]]
and the exact drift and depth identities in
[[theory/g1_tower/L377_u1_residual_collapse/_proof|L377, sections 1 to 5]].
A second reader checked the combined inequalities and recomputed
the numerical comparisons. The covering argument below uses the
exact drift at each odd count.

## The constant and the equality case

Use the positive shortcut map. The endpoints are odd, with the same
odd part of $x+1$. All values, including the endpoints, are at least
$X_f\ge1$. Write $Y=X_f+1$, $\theta=\log_2 3$, $d_A,d_B$ for the
depths of $x+1$ at the endpoints and $O,E$ for the odd and even departure counts.
Take $1\le O<q_{217}$. Put $C=\lceil O\theta\rceil$,
$\gamma=C-O\theta$ and $s=N+d_B-d_A-C$. By L376 and L377,
$$
 \gamma>1/(57O),\quad s\ge0,\quad
 \Lambda=(\gamma+s)\ln2
 =\sum_{i<N,\ x_i\ {\rm even}}\ln(1+1/(x_i+1))<E/Y .
$$
Thus $OE>Y\ln2/57$. Since $N^2-4OE=(O-E)^2$,
$$
 N\ge2\sqrt{OE}>2\sqrt{\ln2/57}\sqrt Y>0.22\sqrt{X_f}.
$$
The first comparison is an equality exactly when $O=E$.
The window $1\to2\to1$ attains equality with $O=E=1$.
The coefficient of $\sqrt Y$ lies between $0.220549$ and $0.220550$.

For the covering split, L377 gives $E\le C+s-1$. If
$Y\ge(C-1)/(\gamma\ln2)$, then
$$
 E>Y(\gamma+s)\ln2\ge(C-1)(1+s/\gamma)\ge C+s-1,
$$
since $C\ge2$ and $0<\gamma<1$. Replacing $\gamma$ too early by
$1/(57O)$ loses this contradiction. For example at $O=1$, $s=0$
and $Y=50$, the coarse lower bound permits $E=1$.

## A sharper bound for the even departures

After the first $d=d_A$ odd departures, $x_d+1$ is at least
$M=\max(3^d,(3/2)^dY)$. Indeed $x_0+1$ is both a multiple of
$2^d$ and at least $Y$. An odd step multiplies $x+1$ by $3/2$.
An even step leaves at least half. At the even departure with
zero-based index $i$, therefore, $x+1\ge M/2^i$.

Put $L=\log_2Y$ and $K=1+\lfloor\log_2(M/Y)\rfloor$.
The first $\min(E,K)$ terms of $\Lambda$ sum to less than
$2^K/M\le2/Y$. Each remaining term is less than $1/Y$.
Also $d-K<(2-\theta)L$, by using $(3/2)^dY$ for $d\le L$
and $3^d$ for $d\ge L$. Since $E=C-O+s+d-d_B$ and $d_B\ge1$,
$$
 Y\Lambda<\max(2,E-K+2)
 \le C-O+s+(2-\theta)L+1 .
$$
Here $C-O\ge1$. Substitute $C=O\theta+\gamma$ and divide by
$(\gamma+s)\ln2$, using $\gamma+s>1/(57O)$, to get
$$
 Y<\frac{57\ln(3/2)}{(\ln2)^2}O^2+
 \frac{57((2-\theta)L+1)}{\ln2}O+\frac1{\ln2}.                 \tag{1}
$$

## Rounding and the floor

The original SQ bound is $Y<Q(O)$, where
$$
 Q(O)=\frac{57\ln3}{(\ln2)^2}O^2-\frac{57}{\ln2}O+\frac1{\ln2}.
$$
It does not alone justify the denominator $11.4165$. For example,
$Q(113034)>11.4165^2\cdot113034^2+1.443$.
The covering condition above holds whenever $Y\ge Q(O)$, since
$$
 (C-1)/\gamma=1+(O\theta-1)/\gamma<1+57O(O\theta-1).
$$

For $1\le O<64$, $Q(O)<131O^2-82O+1.443<130O^2+1.443$.
For $O\ge64$, $Q(O)<132O^2$, so $L<8+2\log_2 O\le8+O/4$.
The last inequality follows at 64 and then by differentiation.
By (1),
$$
 Y<49O^2+83(9+O/4)O+1.443<130O^2+1.443 .
$$
Both ranges give the required strict bound since $130<11.4165^2$.

At $Y=2^{88}+1$ the original polynomial crosses $Y$ between
$1\,540\,939\,600\,246$ and the next integer. For (1), use
$L<88+2^{-88}/\ln2$. With $D=2\,536\,477\,993\,502$,
$$
 48.1035824370959 D^2+3086D+2<2^{88}+1 .
$$
These coefficients bound those of (1) from above at this floor.
Thus $O>D$ is necessary. This exclusion uses the refined estimate.

For the rational comparisons use $l/10^{20}<\ln x<(l+1)/10^{20}$.
For $x=2,3$ respectively take
$$
 69314718055994530941,\qquad 109861228866810969139 .
$$
For $x=2,3$ sum $2z^j/j$ over odd $1\le j\le79$ with
$z=(x-1)/(x+1)$. The positive remainder is at most
$2z^{81}/(81(1-z^2))$. These bounds suffice for each comparison.
