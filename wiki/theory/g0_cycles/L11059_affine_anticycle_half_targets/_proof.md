---
name: theory/g0_cycles/L11059_affine_anticycle_half_targets/_proof
desc: "A common affine factor turns each literal anticycle and its fixed loops into ordinary legal target words."
tags: []
sources: []
created: 2026-10-29T02:00:00Z
updated: 2026-10-29T02:00:00Z
---

# theory/g0_cycles/L11059_affine_anticycle_half_targets/_proof

***

## The two finite templates

For the sixteen-edge template, take

$$
\begin{aligned}
\alpha&=(1,1,1,1,3,1,1,3,1,1,3,3,3,3,3,3),\\
H&=(4,6,6,8,10,10,10,12,10,10,10,8,6,6,4,2),\\
w&=(1,2,1,2,1,2,2,2,4,2,2,3,1,2,3,2),\\
q&=(0,0,1,1,2,0,1,2,1,4,5,4,4,2,1,1).
\end{aligned}
$$

For the seven-edge template, take

$$
\begin{aligned}
\alpha&=(1,1,1,2,1,3,4),&
H&=(3,5,6,6,5,5,3),\\
w&=(1,1,1,2,4,1,3),&
q&=(0,0,0,0,0,3,1).
\end{aligned}
$$

In both displays append the endpoint q_n=0. Direct subtraction gives
w_i=alpha_i+q_(i+1)-q_i, every w_i>=1, and 0<=q_i<=H_i.
The respective length/clock pairs are (16,32) and (7,13).
For a fixed edge before either template set q=0; its target exponent is 1.
Thus any concatenation has the required legal periodic profile, including
every block boundary and the cyclic seam.

## Shift the S coordinate at a block boundary

Write n,b for the base length and clock, p=3^n, r=2^b, c=r-p,
and sigma=1+2^H_0. One fixed edge is
F(S)=(3S+sigma)/2. Composing the S recurrence along the bare template gives
C(S)=(pS+Q)/r. The exact constants are

| Template | p | r | Q | c | sigma | L=Q+sigma*c |
| --- | --- | --- | --- | --- | --- | --- |
| Sixteen edges | 43046721 | 4294967296 | 66919948177 | 4251920575 | 17 | 139202597952 |
| Seven edges | 2187 | 8192 | 78147 | 6005 | 9 | 132192 |

Put X=S+sigma. The two maps become

$$
F_X(X)=\frac{3X}{2},\qquad
C_X(X)=\frac{pX+L}{r}.
$$

A block with l fixed edges is C composed with F^l, hence

$$
X_{\rm next}=\frac{3^{n+l}X+2^lL}{2^{b+l}}.                 \tag{1}
$$

For any cyclic concatenation, composition gives

$$
D X_0=L T,\qquad D=2^a-3^t,                               \tag{2}
$$

where T is an integer sum of nonnegative products of powers of two and
three. The same identity holds at each block boundary after rotation.
Since D is coprime to six and X_0 is an integer, the full 2,3-smooth
part of L divides X_0. Here

$$
\begin{array}{c|c|c}
 & L & \text{smooth part of }L\\ \hline
16 & 2^6 3^4\cdot26852353 & 2^6 3^4=5184\\
7  & 2^5 3^5\cdot17 & 2^5 3^5=7776 .
\end{array}
$$

This uses ordinary cyclic S. Neither rational full U nor a merely local
S trajectory implies (2) with X_0 an integer.

## The common affine factors

For a positive exponent word w of length n and clock b, define

$$
\rho(w)=\sum_{j=0}^{n-1}3^{n-1-j}2^{w_0+\cdots+w_{j-1}}.
$$

Its ordinary unit affine composition is (p z+rho(w))/r. The displayed
target words satisfy

$$
\begin{array}{c|c|c|c}
 & \rho(w) & \gamma & \gamma L-c\\ \hline
16 &2729691205&65/1296&2729691205\\
7&4603&13/162&4603 .
\end{array}
$$

Set z=gamma X-1=gamma(S+sigma)-1. Direct substitution into (1) shows
that a fixed edge becomes z -> (3z+1)/2 and a bare template becomes
z -> (p z+rho(w))/r. Thus a block with l fixed edges becomes the genuine
positive word consisting of l ones followed by w.

At every ordinary block boundary, (2) gives

$$
\begin{array}{c|c|c}
 & X & z\\ \hline
16&5184 k&260 k-1=(65S-191)/1296\\
7&7776 k&624 k-1=(13S-45)/162 .
\end{array}                                             \tag{3}
$$

Consequently every boundary z is an ordinary odd integer. The factor in
front of k is even; integrality alone would not justify exact valuations.

## Closure, interior phases, and admission

Concatenate the target words. Their length and clock are t and a, since
each target block has the same totals as its source block. The affine
conjugacies give z_t=z_0, so

$$
D z_0=\rho(v)>0.
$$

Because D>0, z_0 is positive. All subsequent rational phases obtained by
the positive target recurrences are positive too.

They are in fact ordinary odd integers. A concise proof keeps both
denominator constraints. Every phase obtained from the integer z_0 by
the recurrences has a denominator that is a power of two. Closure at
that phase also gives z_i=rho(rot_i(v))/D; its denominator is odd.
It therefore has denominator one. Each rotated numerator is odd, because
its first term is odd and every other term is even; D is odd as well.
Hence every z_i is odd, and 2^v_i is exactly the power of two dividing
3z_i+1. No density or 2-adic admission is substituted for this argument.

At the displayed root q_0=0, the prefix sum identity
sum_(j<i)v_j=sum_(j<i)alpha_j+q_i gives rho(v)=N(q).
Thus D divides N(q), proving the requested ordinary boxed admission.
At other roots the same profile rotates, and D divides the rotated
numerator because D is odd; the construction pays every seam.

If the input is the half path of a primitive ordinary source of period
2t, its admitted target has primitive period dividing t. The band a<2t
excludes the fixed positive unit cycle, whose exponents would all be two.
Only now does global leastness in nonfixed primitive period give the
contradiction.

## Scope and controls

The argument is uniform over orders and fixed-loop counts in either
literal language. It does not assert that arbitrary full-U paths have
one of these templates, nor that no ordinary source in a language can
exist without the global leastness hypothesis.

The two concrete constants and target words use multiplier three and
unit forcing. There is also a forcing-covariant identity: replacing each
source forcing by f gives X=S+sigma*f and z=gamma X-f, and the same words
then have forcing f. This explains why the algebra alone is not sign
separation. For odd f the boundary parity argument persists. Native
3x-1 and 5x+1 cycles are not excluded by an absent literal antecedent.

The evidence retains rational cyclic examples with full U but nonordinary
S; their transformed targets remain rational where ordinary admission
fails. It also checks positive ordinary finite windows, to test that the
coordinate and its prescribed valuations agree off the rational cyclic
examples. These windows are not asserted to close.
