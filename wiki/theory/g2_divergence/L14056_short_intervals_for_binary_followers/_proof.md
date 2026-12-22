---
name: theory/g2_divergence/L14056_short_intervals_for_binary_followers/_proof
desc: |
  Many short jump strings independently identify the same
  frequency. Encode it by one with few nonzero entries.
tags: []
sources: []
created: 2026-12-17T12:57:23Z
updated: 2026-12-17T12:57:23Z
---

# theory/g2_divergence/L14056_short_intervals_for_binary_followers/_proof

[[theory/g2_divergence/L14056_short_intervals_for_binary_followers/_index|..]]

***

## Residues and phases

Write $M_i=S^i(M)$ and $e_i=M_i\bmod8$. Iterating
$8M_{i+1}=9M_i-e_i$ gives
$$
 M\equiv\sum_{i=0}^{L-1} e_i8^i9^{-1-i}\pmod{8^L}.
$$
All negative powers of nine in residue formulas mean modular inverses.
Conversely this congruence forces the prescribed digits. Reduction
modulo eight gives $e_0$, and applying $(9M-e_0)/8$ gives the same
formula with the first digit deleted and modulus $8^{L-1}$. Thus
the condition is well defined on residues. Distinct words give
distinct residues, so $|O_L|=2^L$ and its uniform law uses independent
fair digits.

For $0\le j<L$ let $y_j(k)\in[-1/2,1/2)$ be the representative
modulo one of
$$
 \frac{k(9^{j-L}\bmod 8^{j+1})}{8^{j+1}} .
$$
Reversing the digit order in the product of the Fourier factors gives
$$
 |\widehat\nu_L(k)|=\prod_{j=0}^{L-1}|\cos(\pi y_j(k))|.
$$
The inverses agree on reduction to the smaller modulus, so
$$
 d_j(k)=8y_{j+1}(k)-9y_j(k)\in\{-8,\ldots,8\}
                    \qquad(0\le j<L-1).
$$
Call $j$ a jump if $d_j(k)\ne0$.

## Blocks that determine the frequency

Use $K,B,d$ from (1). Write $f_k=B+dk$ and set
$$
 m=\left\lceil\frac{4\ln(2K)}{\ln(9/8)}\right\rceil,\qquad
 \theta=(8/9)^m,\qquad y_i=y_i(d).
$$
Call a position $i$ good if $\|q y_i\|>\theta$ for every integer
$1\le q\le K$, where the norm is distance to the nearest integer.
If $i+m<L$ and $i$ is good, the string of $m$ digits
$d_i(f_k),\ldots,d_{i+m-1}(f_k)$ determines $k$ among $0,\ldots,K$.
Indeed equal strings would imply
$$
 |y_i(f_k)-y_i(f_{k'})|=(8/9)^m|y_{i+m}(f_k)-y_{i+m}(f_{k'})|\le\theta .
$$
Modulo one the difference on the left before taking absolute
values is $(k-k')y_i$. Apply the definition to $|k-k'|$.

Fix $b<\delta<1$ and an integer $D\ge1$. We claim that for
all large $L$ every window $[a,22a)$ of integer phases with
$L^\delta\le a$ and $22a\le L$ contains $D$ disjoint closed
blocks $[i,i+m]$ starting at good positions.

Suppose otherwise along a sequence. Take a maximal disjoint
family of fewer than $D$ such blocks. Every good start in
$[a,22a-1-m]$ is within $m$ of a selected start. The union of
these neighborhoods has at most $D-1$ components and length
$O_D(m)=o(a)$. Remove this union. The least and greatest
remaining positions $u,v$ are bad, with
$u=a+o(a)$ and $v=22a+o(a)$. Treat every remaining position
between them as bad. For each such $i$ choose
$r_i=p_i/q_i$ with $1\le q_i\le K$ and $|y_i-r_i|\le\theta$.

Two successive integer positions retained in this manner satisfy
$$
 8r_{i+1}-9r_i=d_i(d).
$$
The error is at most $17\theta<K^{-2}$ for large $L$ and has
denominator at most $K^2$. Consequently
$A_i=8^{i+1}(y_i-r_i)$ satisfies $A_{i+1}=9A_i$ at such a step.
Moreover $v_2(A_i)=0$ since $d$ and $8^{i+1}y_i$ are odd
and $v_2(q_i)\le\log_2 K=o(a)$.

## Clearing denominators at the gaps

For each deleted component between $u,v$, write $l,h$ for the
retained positions just before and after it, and $g=h-l$.
Then
$$
 \begin{aligned}
 A_h &=9^g A_l+8^{l+1}N_{lh},\\
 N_{lh}&=\sum_{i=l}^{h-1}8^{i-l}9^{h-1-i}d_i(d)
                      -8^g r_h+9^g r_l .
 \end{aligned}
$$
Thus $|N_{lh}|\ll9^g$ and $q_l q_h N_{lh}$ is integral.
Let $M$ be the product of the denominators at $u,v$ and
the two endpoints of each gap. Then
$M\le K^{2D}=\exp(o(a))$. The intervening rational denominators
do not occur. Unrolling gives a sum of integers
$$
 M A_v=T_0+\sum_{l,h}T_{lh},\qquad
 T_0=9^{v-u} M A_u,\qquad
 T_{lh}=8^{l+1}9^{v-h}M N_{lh}.
$$
Here $v_2(T_0)=v_2(M)=o(a)$ and every nonzero gap term has
valuation at least $3(l+1)$. Thus no vanishing subsum includes
$T_0$. Delete vanishing nonempty subsums until none remains.
The sum is unchanged and $T_0$ remains.

For this list of at most $D$ integers use
[[../library/evertse_1984_sums_of_s_units/theorem_2|Evertse (1984), Theorem 2]],
display (14) with the usual positive constant, over the rationals
with $S=\{\infty,2,3\}$, $T=\{\infty\}$ and $\epsilon=1/1000$.
For the surviving terms $t$ this says
$$
 |MA_v|\prod_t(|t|\,|t|_2\,|t|_3)
      \gg_D (\max_t |t|)^{1-\epsilon}.
$$
For one term this is immediate. Take the minimum of the constants
over the finitely many list lengths. Since the sum of the gap
lengths is $o(a)$, the product on the left is at most
$|MA_u|\exp(o(a))$. The maximum is at least
$9^{v-u}|MA_u|$. Therefore
$$
 9^{(1-\epsilon)(v-u)}\le
 8^{v+1}|MA_u|^\epsilon\exp(o(a))
 \le 8^{v+1+\epsilon(u+1)}\exp(o(a)).
$$
This is impossible since $21(1-\epsilon)>(22+\epsilon)\log_9 8$.
The claim follows.

## Counting on progressions

Starting at $a=\lceil L^\delta\rceil$, multiply $a$ by 22
until the windows no longer fit. Their number is
$W=((1-\delta)/\ln22)\ln L+O(1)$. Choose $D$ disjoint blocks
per window as above, for a total of $P=DW$. The choice is
independent of $k$. Write $j_s(k)$ for the number of jumps in
block $s$ at $f_k$, counting only edges internal to the block.
The triangle inequality for the Euclidean norm gives
$$
 \sum_s j_s(k)\le \sum_i d_i(f_k)^2\le17^2\sum_i y_i(f_k)^2 .
$$
Since $|\cos(\pi t)|\le\exp(-\pi^2 t^2/2)$ for $|t|\le1/2$,
the Fourier magnitude is at most $\exp(-\sum_s j_s(k)/60)$.

In each block at most one $k$ has the zero string. Hence at
most one $k$ has zero strings on more than half the blocks.
Discard that index if present. Each remaining index has at
least $P/2$ jumps in total. Keep half the exponent for this
bound and apply Hölder to the other half. The remaining sum
is at most
$$
 e^{-P/240}
 \prod_{s=1}^P \left(\sum_{k=0}^K e^{-P j_s(k)/120}\right)^{1/P}
 \le e^{-P/240}(1+16e^{-P/120})^m .
$$
Indeed the digit strings in a given block are distinct and
the digit alphabet has sixteen nonzero values. Removing a
largest Fourier magnitude can only improve this bound.
Choose $D$ fixed so large that $P\ge240(A+1)\ln L$ eventually.
As $m=O(L^b)$, the last power stays bounded. This proves (1).

## Cyclic intervals

Multiply the residues by the inverse of the odd step modulo
$8^L$. This sends the progression to a cyclic interval.
Write $\mu$ for the image of $\nu_L$ under this multiplication.
Its Fourier coefficients are those of $\nu_L$ at multiples of
that inverse. Use (1) with $B=0$, $d$ the inverse and cutoff
$K=\lfloor\exp(3C L^b)\rfloor$. Put
$$
 F_K(x)=\frac1K\left|\sum_{r=0}^{K-1}e^{2\pi i r x}\right|^2
       =\sum_{|k|<K}(1-|k|/K)e^{2\pi i kx}.
$$
The expansion gives integral one and
$\|\mu*F_K-1\|_\infty\le2\sum_{k=1}^K|\widehat\mu(k)|=O_{A,b,C}(L^{-A})$.
For $0<|x|\le1/2$ the geometric sum and $|\sin(\pi x)|\ge2|x|$
give $F_K(x)\le1/(4Kx^2)$. With $\eta=K^{-1/2}$ the mass at
circular distance at least $\eta$ from zero is at most
$1/(2K\eta)=:\delta$ for large $L$.

For the transformed progression starting at $a$, let $I$ be the half-open arc from $(a-1/2)/8^L$ of length
$\ell=X/8^L$, read in the positive direction modulo one. Its
endpoints miss the residue grid. Enlarge and contract it by $\eta$
at each end to obtain $I^+$ and $I^-$, taking the full circle or
the empty set when the new length reaches or passes one or zero. For $\ell=1$
take both arcs to be the full circle. A displacement of magnitude
less than $\eta$ sends points of $I$ into $I^+$ and cannot send
points outside $I$ into $I^-$. Hence
$$
 \int_{I^-}(\mu*F_K)(x)\,dx-\delta\le \mu(I)
       \le\int_{I^+}(\mu*F_K)(x)\,dx+\delta.
$$
As $\big||I^\pm|-\ell\big|\le2\eta$, this gives
$\mu(I)=\ell+O_{A,b,C}(L^{-A})\ell+O(K^{-1/2})$ uniformly. In the stated
range $K^{-1/2}=o(L^{-A}\ell)$. Multiplication by $2^L$ proves (2).
