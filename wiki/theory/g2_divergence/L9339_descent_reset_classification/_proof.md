---
name: theory/g2_divergence/L9339_descent_reset_classification/_proof
desc: "Repeated-block divisibility bounds the expansion count; positivity bounds the descent and contraction counts, leaving a complete exact box."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T11:33:01Z
---

# theory/g2_divergence/L9339_descent_reset_classification/_proof

***

Put $a=2^r$, $u=(9z-1)/a$, $\mu=(9/8)^p$, $\nu=(3/4)^q$,
and $H=u+5$. All intermediate states are positive integers. The first
two odd steps take $4z-1$ to $9z-1$. The repeated blocks have maps

$$
V(u)=\frac98(u+5)-5,\qquad W(u)=\frac34(u-1)+1.
$$

For a word $F(v)=(Av+C)/D$, with $A$ odd and $D$ a power of two,
its shadow $J(v)=(A-D)v+C$ satisfies $J(F(v))=(A/D)J(v)$.
An integral endpoint after $p$ repetitions therefore gives
$D^p\mid J(v)$. Applied to the initial $V^p$, this gives $8^p\mid H$.
It also follows directly from $V^p(u)=9^pH/8^p-5$.

The required endpoint is
$z-1=\nu[\mu H-6]+1$. Substituting $z=(a(H-5)+1)/9$ gives

$$
(a-9\mu\nu)H=5a+17-54\nu. \tag{1}
$$

For $\delta=1-9\mu\nu/a$, we have

$$
|\delta|\le\frac{76}{H}\le\frac{76}{8^p}. \tag{2}
$$

Here $a\ge1$, $0<\nu\le1$, and $H$ is positive. The loose constant
76 follows by bounding $|5+17/a-54\nu/a|$ termwise.

## Bounding the expansion count

Assume $p\ge100$. Then $|\delta|<1/2$, and
$-1<\log_2(9\mu\nu/a)<1$. Write $L=\log_2 3<8/5$.
The lower bound $-1$ and the upper comparison

$$
\log_2(9\mu\nu/a)
=(2p+q+2)L-(3p+2q+r)
<p/5-2q/5+16/5-r
$$

give $q<p/2+21/2$. Thus $b=2p+q+2<3p$.
The power of three in the numerator is nontrivial, so the unit
$9\mu\nu/a$ is not one. The strict measure in
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] is

$$
\left|L-\frac AB\right|>\frac1{360B^{143/10}}
\quad(A\in\mathbb Z,\ B\ge1).
$$

Multiplying by $b\log2$ and using $\log2>1/2$ gives

$$
|\log(9\mu\nu/a)|>\frac1{720b^{133/10}}.
$$

But $|\log(1-\delta)|\le2|\delta|\le152/8^p$. Consequently

$$
8^p<109440(3p)^{133/10}. \tag{3}
$$

At $p=100$ its reverse follows from the exact integer comparison
$8^{1000}>109440^{10}300^{133}$. The reverse persists thereafter:
the polynomial's successive ratio is at most
$(101/100)^{133/10}<(101/100)^{14}<2<8$.
The last strict inequality is checked as $101^{14}<2\,100^{14}$.
Therefore $p\le99$.

## Bounding the other counts

Since $u\ge1$, $H\ge6$. Dividing (1) by $H$ gives

$$
a(1-5/H)=9\mu\nu+(17-54\nu)/H\le9\mu+17/6.
$$

Hence $a\le54\mu+17\le71\mu$. Since $71<2^7$ and
$\log_2(9/8)<1/5$, we get $r<7+p/5\le134/5$, so $r\le26$.

The case $z=2$ is impossible. Integrality of $u=17/2^r$ forces $r=0$;
then $z-2=\nu[\mu(u+5)-6]$ has a strictly positive right side.
Thus $z\ge3$. The same equation and $u\le9z-1$ give

$$
\nu=\frac{z-2}{\mu(u+5)-6}
>\frac{z-2}{\mu(9z+4)}\ge\frac1{31\mu}.
$$

Using $\log_2 31<5$, $\log_2(4/3)>2/5$, and
$\log_2(9/8)<1/5$, we obtain
$q<(25+p)/2\le62$, hence $q\le61$.
The logarithmic bounds follow from the elementary comparisons
$3^5<2^8$ and $31<32$.

Every actual positive reset lies in
$0\le r\le26$, $0\le p\le99$, $0\le q\le61$.

## The complete finite box

The direct incidence equation is

$$
\begin{aligned}
[2^{r+3p+2q}-3^{2p+q+2}]z
={}&(5\,2^r-1)3^{2p+q}\\
&-6\,2^{r+3p}3^q+2^{r+3p+2q+1}.
\end{aligned} \tag{4}
$$

The coefficient of $z$ never vanishes. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/evidence/_index|evidence driver]]
runs `util/descent_resets.py`, using both affine-word composition and
the direct integer formula (4) on all $27\cdot100\cdot62=167400$ triples.
The only integer roots are:

| $r$ | $p$ | $q$ | $z$ |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |
| 2 | 0 | 3 | 29 |
| 3 | 0 | 0 | $-7$ |

Only $z=29$ has $z-1>0$. Its legal paths, extended to the subsequent
merger, are

$$
116,58,29,44,22,11
$$

and

$$
115,173,260,130,65,98,49,74,37,56,28,14,7,11.
$$

The reset uses the first two input steps and first ten output steps.
The remaining words are `100` and `001`. This proves existence as well
as uniqueness. The finite reduction, not a numerical cutoff by itself,
justifies the universal classification.

## Integrality and scope

The same integral state $u$ must pay the divisibility $8^p\mid u+5$.
A sequence of unrelated finite lifts or real branch points cannot replace
it. This proof excludes precisely the stated word family. Arbitrary
interleavings, other input words, and other endpoint rows are outside it.
The signed reflection realizes the negative root as a positive signed
ternary reset; the associated controls and original-price tests are in
the linked research account. No sign-insensitive coasting exclusion or
proof of L528 follows.
