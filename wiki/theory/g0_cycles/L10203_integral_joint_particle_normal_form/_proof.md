---
name: theory/g0_cycles/L10203_integral_joint_particle_normal_form/_proof
desc: "Argument, exact inputs and scope for L10203."
tags: []
sources: []
created: 2026-10-28T05:30:00Z
updated: 2026-10-28T05:30:00Z
---

# theory/g0_cycles/L10203_integral_joint_particle_normal_form/_proof

***

## One ordinary source and the joint lattice

Let one positive odd integer cycle of $x\mapsto(3x+1)/2^{v_2(3x+1)}$
have the constant-height half-pair description: half length $t$, half
exponent total $a$, height $H\ge1$, positive normalized letters
$\alpha_i$, an odd set of flagged columns, and $\alpha_i>H$ at each
flag. Write $B=2^H$, $C=B+1$, $c=B-1$, $N=B^2-1$,
$X=2^a$, $Y=3^t$, $D=X-Y>0$, $M=X+Y$.
For each oriented ordinary pair $(l,\sigma)$ put

$$
T=l-\sigma,\quad S=l+B\sigma,\quad W=l-B\sigma,
\quad y=S/C,\quad z=W/c,\quad p=(y+z)/2,\quad q=(y-z)/2.
$$

The normalized recurrences are

$$2^{\alpha_i}S_{i+1}=3S_i+C,\qquad
2^{\alpha_i}W_{i+1}=\epsilon_i(3W_i-c),$$

with $\epsilon_i=-1$ at a flag and $+1$ otherwise. Direct subtraction gives

$$y=\sigma+T/C,\quad z=T/c-\sigma,\quad
p=BT/N,\quad q=\sigma-T/N.$$

Since $\gcd(C,c)=1$, the actual reduced denominators satisfy

$$\delta=C/\gcd(C,T),\quad d=c/\gcd(c,T),\quad
\Delta=\delta d=N/\gcd(N,T).$$

Full closure gives $\delta\mid D$ and $d\mid M$. These denominators
are phase independent: multiplying by 3 and adding an integer cannot
lose a factor of a denominator prime to 3, and powers of 2 are units.
In particular $\gcd(\Delta,6)=1$. A finite prefix need not have this
property; its sum denominator can lose a factor of 3.

Put $g=\gcd(N,T)$. The integral coordinates and their inverse are

$$
P=\Delta p=BT/g,\quad Q=\Delta q=\Delta\sigma-T/g,
\qquad l=(BP+Q)/\Delta,\quad \sigma=(Q+P/B)/\Delta.
$$

They satisfy $2^{H+1}\mid P$, $Q$ odd,
$\gcd(P,\Delta)=\gcd(Q,\Delta)=1$, and $Q\equiv-BP\pmod\Delta$.
Here $T$ is even, $g$ is odd, and $T/g$ is coprime to $\Delta$.

Positivity of both particles is a closed-source deduction. At every
rotation the unsigned and signed numerators $R,K$ obey $|K|\le R$,
so $|z|\le(D/M)y<y$. Thus $p,q>0$. Positive arbitrary inverse pairs
alone would not imply $q>0$. No strict band $|z|<(D/M)y$ is needed.

## Exact dynamics and converse

Adding and subtracting the normalized recurrences gives

$$
(P',Q')=\begin{cases}
(3P,3Q+\Delta)/2^\alpha&\text{at a normal column},\\
(3Q+\Delta,3P)/2^\alpha&\text{at a flag}.
\end{cases}
$$

Because $Q'$ is odd and $2^{H+1}\mid P'$, if
$u=v_2(P)$ and $v=v_2(3Q+\Delta)$, then

$$\alpha=\min(u,v),\qquad\text{flag}\iff v>u,\qquad |u-v|\ge H+1.$$

Conversely suppose a periodic positive integral sequence $(P_i,Q_i)$
has $2^{H+1}\mid P_i$, $Q_i$ odd, a fixed odd
$\Delta\mid B^2-1$, $\gcd(P_i,\Delta)=1$, the displayed congruence,
and these normal or swapped steps with positive letters and an odd
number of flags, all at letters greater than $H$. Both inverse numerators
are divisible by $\Delta$, since $B^{-1}\equiv B\pmod\Delta$.
They give positive odd integers. A normal column gives literal exponents
$(\alpha,\alpha)$; a flagged column gives $(\alpha+H,\alpha-H)$
and reverses the orientation. Odd outputs make those valuations exact.
After an odd number of orientation changes, the two half paths join to
one ordinary return of length $2t$ and total $2a$. Its primitive period
must still be computed; the construction does not assert primitiveness.
Splitting $\Delta$ between the coprime factors $C,c$ and using
$\gcd(P_i,\Delta)=1$ gives exactly the stated reduced denominators.

## Run clocks and the seed chain

Number the flags cyclically. Let $r_k$ be flag $k$'s letter, and let
$n_k,A_k$ be the length and exponent total of the normal run AFTER flag
$k$ and BEFORE flag $k+1$. Let $X_k$ be the incoming $Q$ at flag $k$,
$v_k=v_2(3X_k+\Delta)$ and $O_k=(3X_k+\Delta)/2^{v_k}$.
The silent particle loses precisely $A_k$ binary powers before the next
flag, where its valuation is $r_{k+1}$. Hence

$$v_k=r_k+A_k+r_{k+1}\ge2H+2+A_k.$$

Immediately after flag $k$ the pair is

$$
(P,Q)=\left(2^{A_k+r_{k+1}}O_k,\,3^{n_{k-1}+1}O_{k-1}\right).
$$

Each $O_k$ is prime to 3, since $\Delta$ is. A normal $Q$ run begins
at a multiple of 3 with exact valuation $n_{k-1}+1$. Such a multiple
has no predecessor under the odd-part $3Q+\Delta$ map. This says nothing
about its size or membership in the small crossing-seed set.

If $R_k$ is the unsigned numerator of the intervening normal run,
unrolling that run and its next flip gives

$$
2^{A_k+r_{k+1}+A_{k+1}+r_{k+2}}O_{k+1}
=3^{n_k+n_{k-1}+2}O_{k-1}+\Delta(3R_k+2^{A_k}).
$$

The number of flags is odd, so stepping by two follows one cyclic chain.
Neither this chain nor the start property bounds the $O_k$.

## Both full numerators and the drift identity

Follow the label initially attached to $Q$. It is loud on a set $J$ of
first-half columns; a flag toggles its status for subsequent columns.
Put $A_i=\sum_{r<i}\alpha_r$, $w_i=3^{t-1-i}2^{A_i}$,
$N_J=\sum_{i\in J}w_i$ and $N_C=\sum_{i\notin J}w_i$.
The label swaps roles over the half period, so

$$
XP_0=YQ_0+\Delta N_J,\quad XQ_0=YP_0+\Delta N_C,
\quad Q_0DM=\Delta(Y N_J+X N_C).
$$

Here $R=N_J+N_C$ and $K=N_J-N_C$. Reduction modulo $D$ gives
$Y N_J+X N_C\equiv XR$, and modulo $M$ gives $-XK$.
Since $\gcd(D,M)=1$ and $X$ is a unit at both,

$$
(DM/\Delta)\mid(Y N_J+X N_C)
\iff (D/\delta)\mid R\ \text{and}\ (M/d)\mid K.
$$

The exact-denominator gcd conditions are additional. This is an
equivalent encoding of both conductors, not their exclusion.
The labelled trajectory has even silent phases: it is NOT an ordinary
odd-only Collatz cycle to which an odd-cycle theorem can be applied.

Put $\lambda=\log(X/Y)$. Multiplying the product and sum recurrences
over the whole source gives

$$
\sum_i\log(1+\Delta/(3Q_i))=2\lambda,\qquad
\sum_i\log(1+\Delta/(3(P_i+Q_i)))=\lambda.
$$

Their dependence is exact. For $V_i=\log(4P_iQ_i/(P_i+Q_i)^2)$,

$$
V_{i+1}-V_i=\log(1+\Delta/(3Q_i))
-2\log(1+\Delta/(3(P_i+Q_i))).
$$

Normal and swapped steps have the same product and sum. Thus this
potential telescopes; it supplies no extra strict loss. The flip floor
$Q_k\ge(2^{2H+2+A_k}-\Delta)/3$ bounds its harmonic contribution above,
not below.

## Scope and changed forcing

At a positive odd forcing $f$, use the actual denominators of the
physical pairs and replace the additive constant by $f\Delta$ in the
particle, seed-chain and drift identities. The assertion that each
$O_k$ is prime to 3, and the associated exact ternary start valuation,
additionally require $3\nmid f$. The literal source remains one cycle
at that same $f$. In particular its rescaled forcing-one denominators
must not be replaced by the physical denominators after multiplication.
For an odd multiplier $p$, replace 3 by $p$ and $Y$ by $p^t$; these
identities alone separate neither multiplier five nor negative controls.
Negative forcing changes positivity and the signs of the drift. No
cycle exclusion or strict-weaker classification is claimed.
