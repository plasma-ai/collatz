---
name: research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/prefix_preserving_lifts
title: Prefix-preserving source lifts with their complete anchor index
desc: An odd anchor supplies a positive source value when its late correction is small; both its integral image index and correction price remain payable at the same normal orders.
created: 2026-10-29T04:48:12Z
updated: 2026-10-29T07:46:42Z
---

# Prefix-preserving source lifts with their complete anchor index

The target is the full tending-pd statement
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]]. The
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/selected_source_characters|selected-source construction]]
leaves the coefficient price open. The construction here gives a concrete
inhomogeneous sufficient condition for an escaping form. Its algebra and
the displayed obstruction and repair are author-recorded; no cofinal
bound or target solution is asserted.

Keep one unchanged positive integer source, $C=x_0+1$, and its literal
series $F=\sum c_lz^l$, with $F(2/3)=-C$ in $\mathbb Q_2$. Put
$\rho=2/3$, $\alpha=\log_2 3$, $\beta=\alpha-1$ and
$\gamma=2-\alpha$. At order $n$, use exactly
$N=2n-2$, $d=n-1$, and the normal degree bounds
$\deg Q_0\leq d$, $\deg Q_j\leq n-2$ for $1\leq j\leq4$.
The norm $\|q\|_1$ counts the coefficients of $Q_1,\ldots,Q_4$;
the determined $Q_0$ is paid by the finite prefix envelope below.

## A prescribed low prefix and the whole integral index

Choose $1\leq T\leq n-2$ and an odd anchor degree $s\in\{1,3\}$.
Define the constant coefficients $a_j$ by

$$
 A_s(X)=(c_0-X)^s-c_0^s=\sum_{j=1}^4a_jX^j.
$$

For $s=1$ this is $-X$; for $s=3$ it is
$-3c_0^2X+3c_0X^2-X^3$. Seek

$$
 Q_j=t a_j+R_j,\qquad
 R_j=\sum_{a=T}^{n-2}x_{j,a}z^a,\qquad
 Q_0=-\left[\sum_{j=1}^4Q_jF^j\right]_{<n}.             \tag{1}
$$

Write $M_{l,(j,a)}=[F^j]_{l-a}$ for $n\leq l<N$ and
$b_l=[(F-c_0)^s]_l$. Exact normal contact is equivalent to

$$
 Mx=tb.                                                \tag{2}
$$

This is an equation in integers. Let $\chi_{n,T,s}$ be the nonnegative
generator of

$$
 \{t\in\mathbb Z:tb\in M\mathbb Z^{4(n-1-T)}\}.
$$

The value zero means that no nonzero rational anchor is feasible in
this box. A positive value is the least integral anchor multiplier.
It is distinct from the complete evaluation-image gcd of the full
normal kernel. Neither index can be replaced by the index of a
saturated rational span. Computing the full kernel of $(M,-b)$ and its
projection onto the final coordinate retains every divisor of $\chi$.

For a solution with $t=\chi>0$, put

$$
 e_n=\frac{\sum_{j,a}|x_{j,a}|\rho^a}{\chi},\qquad
 H_s=\sum_{j=1}^4|a_j|.
$$

Here $H_1=1$ and $H_3=3c_0^2+3c_0+1$ are fixed with the source.
The complete unweighted coefficient norm obeys

$$
 \|q\|_1\leq\chi\left(H_s+\rho^{-(n-2)}e_n\right).      \tag{3}
$$

This includes the anchor itself. A small correction relative to a large
anchor is not an inexpensive form.

## Positivity and the same-order closure

Set $S_n=\sum_{l<n}c_l\rho^l$ and
$M_C(n)=C^4+\max(1,S_n)^4$. Positivity of the coefficients gives

$$
 \frac{I_C}{3^d}
 =\chi\left((C+c_0)^s+[(F-c_0)^s]_{<n}(\rho)\right)+E_n,
 \qquad |E_n|\leq\chi e_n M_C(n),                       \tag{4}
$$

where $I_C=3^d\sum Q_j(\rho)(-C)^j$. To check the sign, use
$A_s(F)=-(F-c_0)^s-c_0^s$ and
$A_s(-C)=(C+c_0)^s-c_0^s$. The correction bound follows separately
for each $R_jF^j$ by its entire positive truncated convolution.
Thus $e_nM_C(n)<(C+c_0)^s$ guarantees $I_C>0$.

L10454 makes $M_C(n)$ polynomial in $n$ for one divergent positive
integer orbit. Suppose one unbounded sequence of these **same normal
orders** has feasible lifts satisfying

$$
 \log_2\chi\leq\nu n+o(n),\qquad
 e_n\leq2^{-\eta n+o(n)},
$$

for constants

$$
 0\leq\nu<\gamma,
 \qquad \eta>\nu+2\alpha-3.                            \tag{5}
$$

The second inequality implies $\eta>0$, so (4) gives escape eventually.
By (3), the coefficient exponent is at most
$\max(\nu,\nu+\beta-\eta)<\gamma$. This is the requested
unweighted normal-order saving. The nonzero integer $I_C$ is divisible
by $2^N$, while its size is at most
$3^d\operatorname{poly}_C(n)\|q\|_1$, a contradiction.

No separate cofinal sets are intersected: the lifts must supply their
feasibility, complete indices, correction bounds and escape on one
sequence. The construction supplies no such sequence or rate. With
$\nu=0$, the sufficient correction exponent is
$\eta>2\log_2 3-3$, approximately $0.169925$.

The unweighted conclusion (5) is one sufficient interface. The
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/one_sided_source_lifts|one-sided affine consumer]]
instead retains the exact signed source contribution of every correction.
L10463 makes the real source mass finite, and L10464 proves that
$H_C<tB$ forces $tB+P_C\geq2^N/3^d$. An integral selection below
that floor at the same cofinal orders would also close, without the
unweighted conversion in (3). Its complete anchor index, harmful sign
cost and helpful size cost are all still payable; none has a cofinal
bound here. The weighted alternative does not establish (5).

## A forced anchor cost and a cubic repair

Consider the literal finite prefix with even-block lengths $1,r,1$ and
intervening odd-run lengths $2,8$, followed by at least twenty odd
letters. Here $r\geq2$ is even. Through the required coefficients,

$$
 F=1+Az^2+Bz^{10}+O(z^{30}),\qquad
 A=2(2^r-1),\qquad B=2^{r+1}.
$$

Use $n=8$, $N=14$, $T=3$ and the linear anchor. In row $l=10$, every
available entry is divisible by $A^2$; the entry for $(j,a)=(2,6)$
is exactly $A^2$. Thus $A^2\mid tB$, forcing

$$
 (2^r-1)^2\mid t.                                      \tag{6}
$$

This is the complete index. Put $u=B/4=2^{r-1}$ and
$t=(2^r-1)^2$. The integral form

$$
 Q_0=t(1+Az^2)+uz^6,\quad Q_1=-t-2uz^6,
 \quad Q_2=uz^6,\quad Q_3=Q_4=0
$$

has

$$
 Q(z,F)=t(1+Az^2-F)+uz^6(F-1)^2=O(z^{18}),
$$

because $uA^2=tB$. It has the required normal degrees and hence proves
$\chi=(2^r-1)^2$. Its coefficients have gcd one, since $t$ is odd
and $u$ is a power of two. The factor $\chi$ cannot be divided away.
Its relative correction is $3u\rho^6/t=O(2^{-r})$, while its anchor
grows as $2^{2r}$. For $r=6$, the index is $63^2$, retaining both
the ternary factor and the factor $7^2$.

The cubic anchor repairs this same example:

$$
 Q_0=1+A^3z^6,\qquad Q_1=-3,\quad Q_2=3,\quad Q_3=-1,
 \quad Q_4=0.
$$

Now $Q(z,F)=A^3z^6-(F-1)^3=O(z^{14})$. The anchor index is one,
the late correction is zero, and $\|q\|_1=7$. Its positive source
value is $(C+1)^3+A^3\rho^6$. The possibly large $Q_0$ and the source
constant remain paid by (4); this finite example is not an integer-size
contradiction. It repairs the displayed anchor failure, not a cofinal
bound for arbitrary H1 words.

## Finite witnesses and cutoff feasibility

The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/prefix/_index|exact witness replay]]
retains the full forms, complete anchor indices and unchanged finite
sources for these first tests. The unit word has even-block length one
and odd gaps $4+i+t_i$, where $t_i$ is the parity of the binary digit
sum of $i\geq1$. The primitive word has block pairs
$(2\cdot3^{\lfloor\log_3(i+1)\rfloor},(i+5)^2)$, $i\geq0$.
Every displayed positive index is one. The correction bounds are
upper bounds for the retained representatives, not minima or rates.

| Word | $n$ | $T$ | $s$ | $\|q\|_1$ | Relative correction $e_n$ |
|---|---:|---:|---:|---:|---:|
| Unit | 32 | 12 | 1 | 157 | $<2^{-7}$ |
| Unit | 48 | 19 | 1 | 1447 | $<2^{-12}$ |
| Unit | 32 | 12 | 3 | 527 | $<2^{-5}$ |
| Unit | 48 | 19 | 3 | 5066 | $<2^{-10}$ |
| Primitive | 32 | 11 | 1 | 27 | $<2^{-1}$ |
| Primitive | 48 | 19 | 1 | 19 | $<2^{-16}$ |
| Primitive | 32 | 12 | 3 | 37 | $0$ |

Fixed-cutoff linear feasibility itself can fail. For the primitive
word, $F=3+12z^{25}+1008z^{61}+\cdots$. At $n=32$, $T=12$
and $s=1$, row $61$ of every correction column is zero: its indices
lie between $31$ and $49$, where all $F^j$, $1\leq j\leq4$, have
zero coefficient. The right side is $1008t$, so $t=0$ and
$\chi_{32,12,1}=0$. Decreasing the cutoff to $11$ repairs feasibility
with full index one. Keeping the same cutoff and using $s=3$ also
repairs it: $(F-3)^3$ starts at degree $75$, beyond the normal contact
$62$, so the cubic anchor needs no correction.

All orders of a given family use one retained positive finite source.
Neither that finite realization nor the displayed correction sizes
establishes an infinite H1 orbit, cofinal feasibility, or the joint
estimate (5). In particular, the source-dependent constant cannot be
discarded when comparing these finite coefficient prices with the
normal allowance.

## Controls and the remaining estimate

For the native rational cycle $F=1/(1-2z)$ and $C=3$, the exact
linear correction $R_1=2^Tz^T$ gives relative weighted size
$(4/3)^T$, not decay. For the signed negative-three cycle
$F=1/(1-2z^2)$ and $C=-9$, an even $T$ permits
$R_1=2^{T/2}z^T$, with weighted size $(8/9)^{T/2}$.
Here the positive-source lower bound in (4) is lost: the negative
source cancels the positive real sum. At multiplier five the normal
allowance becomes $2-\log_2 5<0$. The native seed-seven calibration
remains $\Delta(s)=9(s-7)/4096$, with original exit $26$ and $C=27$.

The unresolved construction is an adaptive choice of cutoff and odd
anchor whose complete integral index and signed correction satisfy
(5) on one cofinal normal sequence of every actual H1 word. Homogeneous
box counting does not place a point in the affine class (2). Neither a
small relative correction nor rational feasibility pays its integral
index. The cubic repair makes this a live option, but no claimed rate
or arbitrary-H1 acquisition follows from it.
