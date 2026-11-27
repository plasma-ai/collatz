---
name: theory/g2_divergence/L4925_deep_graph_original_budget/_proof
title: "Proof of L4925"
desc: "A paid graph crosses any deep unit gap with an explicit relative cost; original present domination restores a weaker power bound but not a uniform full-depth exit."
tags: []
sources: []
created: 2026-10-28T20:50:00Z
updated: 2026-10-28T20:50:00Z
---

# Proof of L4925

***

## The literal tile and its cost

Retain the actual source of
[[theory/g2_divergence/L4924_guarded_original_graph_acquisition/_index|L4924]].
Writing $F_w$ for its word maps, direct affine multiplication gives

$$
\Gamma_d F_{R_d}=F_{v_d}G,\qquad
v_d=00101\,0^{d-7},\quad d\ge7. \tag{1}
$$

At the beginning of the input burst, $X=2^du$ with $u$ positive odd.
The endpoints in (1) are

$$
X_e=(3^du+1)/2,\qquad Y_e=17u+1.
$$

The prior $G(X)$ is an actual integer, and the displayed integer endpoint
certifies the whole source word by its binary cylinder. Its length is
$d-2$, its odd count is two, and its map is $g(Y+A)$ with

$$
g=\frac9{2^{d-2}},\qquad A=\frac{2^{d-2}+19}{9}.
$$

Since $G(2^du)=(17\cdot2^{d-2}u-19)/9$,

$$
\alpha=\frac A{G(2^du)}
 =\frac{2^{d-2}+19}{17\cdot2^{d-2}u-19}
 \le\frac{17}{175u}. \tag{2}
$$

For $x=2^{d-2}\ge32$, cross multiplication reduces the inequality to
$(114x-3325)u\ge323$, true for $u\ge1$.

## The original-pd repair

Let $X_b=F_{UR_3}(n+1)$. Direct multiplication gives
$v_3(X_b+4)=2$. As $F_I(X)+4=(9/8)(X+4)$, the burst after $I^r$ has

$$
v_3(X+4)=2r+2,\qquad X+4\ge9^{r+1}.
$$

The original has depth two. The complete condition $D(n)=6$, evaluated
at the burst clock $23+3r$, gives

$$
3d-2(23+3r)\le6,\qquad d\le2r+17. \tag{3}
$$

Since $X\ge128$ and $X/(X+4)\ge32/33$, equations (3) imply

$$
u=\frac X{2^d}\ge
\frac{32}{33}\frac{3^{d-15}}{2^d}
=c(3/2)^d,\qquad c=\frac{32}{33\cdot3^{15}}.
$$

Now $Y_e\ge17u$ and $X_e\le3^du$, so

$$
\frac{Y_e^4}{X_e}\ge17^4\frac{u^3}{3^d}
 \ge17^4c^3(9/8)^d\ge17^4c^3.
$$

This bound and (2) are conditioned on the original, not on a refreshed
positive realization. They concern this one deep tile; they are not a
renewing envelope for all later states.

## An exact return obstruction

For $d\ge7$,

$$
\Gamma_d(-4)=1-\frac{153}{3^d}>0.
$$

Every input return $R_e$, $e\ge2$, sends $(-\infty,-4]$ into itself.
Every positive ternary source branch preserves $(0,\infty)$.
If a suffix identity were $H F_w=F_v\Gamma_d$ with $w$ a concatenation
of these returns and $H$ a positive-slope affine map fixing $-4$, evaluation
at $-4$ would make the left side at most $-4$ and the right side positive.
This is impossible for every finite output word $v$, regardless of its
length or odd count. Other centres and extra even input steps are outside
this obstruction.

## Complete-depth counterfamily

For every $k\ge3$, choose even $d\ge7$ with $v_2(3^d-153)=k$.
Such choices exist: $9$ generates all residues congruent to one modulo
eight modulo every power of two, and its successive binary lifts allow
one to prescribe the next digit as well. Equivalently use
$v_2(3^{2^{k-2}}-1)=k$ to lift the congruence to exact valuation.
Set $r=2d$, $\ell=k+8$ and

$$
w=UR_3 I^r R_d I^\ell,\qquad H=|w|.
$$

Choose the least positive $z=N$ in the binary cylinder $w0^{2H}$ with
$N-1\equiv0\pmod3$. Its existence follows from coprimality of $3$ and
$2^{3H}$, and $N<3\cdot2^{3H}$. This is one fixed positive original for
each choice of $k$. At the deep exit, the following $I^\ell$ implies

$$
3^du+9\equiv0\pmod {2^{3\ell+1}}.
$$

Thus

$$
Y_e=17u+1\equiv(3^d-153)3^{-d}\pmod {2^{3\ell+1}},
\qquad d(Y_e-1)=k.
$$

In particular $D(Y_e-1)\ge3k$.

Here the input full-depth statements include the entire unprescribed
future. Before the terminal zeros all odd runs have length two, except
the early depth-three return and the delayed depth $d$. Their discounted
contributions are at most six, both at the original and at the deep
exit; $r=2d$ more than pays the deep burst's discount.
Let $O$ be the number of odd letters in $w$. Direct counting gives
$O\le3H/4$.

For any word of length $H$ with $O$ odd letters, induction on the two
branches gives
$F_w(N)\le(3^O/2^H)(N+2^H-1)$. After $2H$ zero letters the endpoint
is therefore less than $4\cdot3^O$. From either cut there are at least
$2H$ steps to that endpoint. A positive orbit satisfies
$z_{t+s}\le(3/2)^sz_t$, so its remaining full-depth contribution is
bounded by $3\log_2 z_t-2t$, since $3\log_2(3/2)-2<0$.
Here it is less than

$$
6+3(3H/4)(8/5)-4H=6-2H/5<6.
$$

The depths at the original and deep-exit cuts are both two, so both
complete envelopes are exactly six. The original source remains paid by
L4924, yet its exit full depth is unbounded across the family.

The retained exact samples $(k,d)=(4,10),(6,38),(8,118),(10,182),(12,438)$
have source exit full depths $12,18,24,30,36$. These computations check
the formulas; the all-parameter construction supplies the unboundedness.

## Controls and scope

The local inequalities use the positive integer $u$ and the literal
ternary guard $v_3(X+4)=2r+2$. Neither is a theorem for a rational shadow
or the signed and quinary controls. The sign obstruction is an obstruction
to a representation, not a cycle exclusion. The counterfamily changes
the original with $k$ and proves neither divergence of those originals
nor failure of cofinal H2 for one fixed source.
