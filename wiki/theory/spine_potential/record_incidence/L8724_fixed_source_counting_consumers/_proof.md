---
name: theory/spine_potential/record_incidence/L8724_fixed_source_counting_consumers/_proof
title: "Proof of the fixed-source counting consumers"
desc: "Exact pullback with cutoff and a branch-count logarithmic excess."
tags: []
sources: []
created: 2026-10-28T03:04:11Z
updated: 2026-10-28T03:04:11Z
---

# Proof of the fixed-source counting consumers

***

The partial map F acts on positive ordinary integers by

$$F_A(k)=3k/2\quad(k\text{ even}),\qquad
F_B(k)=(9k+1)/8\quad(k\equiv7\pmod8).$$

All logarithms without a subscript are natural. An infinite path below
always starts at one fixed positive integer $k_0$.

## Exact domains and cutoff

The branch images are the disjoint classes $0\pmod3$ and $8\pmod9$.
The inverse is therefore the partial function

$$G_A(k)=2k/3\quad(3\mid k),\qquad
G_B(k)=(8k-1)/9\quad(k\equiv8\pmod9).$$

Each legal inverse value is a positive integer, and

$$\frac23k\le G(k)<\frac89k<k,\qquad
\frac98k<F(k)\le\frac32k.$$

For the B inverse the domain has $k\ge8$, so its lower comparison is
valid. These are inequalities along a legal branch, not a claim that F is
globally monotone on its disconnected domain: $F(6)=9>8=F(7)$.

Let $E_t$ and $R_t$ be the domains of $F^t$ and $G^t$. Injectivity gives

$$E_t\cap R_t=F^t(E_{2t}),\qquad
J_t(X)=\#\{y\in E_{2t}:F^t(y)\le X\}.$$

Consequently

$$C_{2t}(\lfloor(2/3)^tX\rfloor)\le J_t(X)
\le C_{2t}((8/9)^tX).$$

Every positive integer has one finite inverse chain, ending at a unique
source $s\notin R_1$. If $D(s)$ is its forward duration, possibly infinite,
the exact decomposition is

$$J_t(X)=\sum_s\#\{i:t\le i\le D(s)-t,\ F^i(s)\le X\}.$$

The cutoff is indispensable. At an intermediate prefix P of length $j\le t$,
$F_P(y)\le X(8/9)^{t-j}$ is only necessary. For $t=1,X=9,y=8$, the
source passes $y\le8$ and lies in $E_2$, but $F(y)=12>9$.

A word with a A letters and b B letters has an affine expression
$(a_Wy+b_W)/d_W$, where $a_W=3^{a+2b}$, $d_W=2^{a+3b}$,
and $0\le b_W\le a_W-d_W$. Each word gives one binary source residue
modulo $d_W$; distinct words give disjoint cylinders. It follows that
$E_t$ has density $(5/8)^t$, while the inverse word cylinders give
$R_t$ density $(4/9)^t$. These are periodic modulo $8^t$ and $9^t$.
CRT gives joint density $(5/18)^t$, but supplies no small endpoint error.

## Branch-sensitive growth and the number of B letters

Let $B_n$ count B letters in the first n steps. The branch inequalities
$F_A(k)+1\le(3/2)(k+1)$ and $F_B(k)+1=(9/8)(k+1)$ give

$$k_n+1\le(k_0+1)(3/2)^n(3/4)^{B_n}.\tag{1}$$

Put $H=\log_2 k_0$ and $\lambda=\log_2 3>1$. A run of a consecutive A
letters beginning at time s requires $2^a\mid k_s$, because its
numerator is multiplied only by three. Thus

$$a\le\log_2 k_s\le H+(\lambda-1)s.$$

An infinite positive path cannot have a final all-A tail, and so has
infinitely many B letters. If $q_j$ is the time just after its j-th B,
with $q_0=0$, the displayed A-run bound yields

$$q_{j+1}\le\lambda q_j+H+1.$$

Solving this recurrence and applying the same bound to a trailing A run
in any length-n prefix gives

$$n+1\le(H+1)\frac{\lambda^{B_n+1}-1}{\lambda-1},
\qquad B_n\ge\frac{\log n}{\log\lambda}-O_{k_0}(1).\tag{2}$$

This uses divisibility of one positive integer at each actual state; it is
not a constraint satisfied by every formal code.

## Two-sided consumer

Put $\theta=\log(4/3)/\log(3/2)$ and

$$h_t=\left\lfloor\theta B_{2t}
-\log_{3/2}\frac{k_0+1}{K}\right\rfloor.$$

For all sufficiently large t, $h_t\ge0$. Since $B_{2t+h_t}\ge B_{2t}$,
(1) gives $k_{2t+h_t}+1\le K(9/4)^t$. Every state in
$k_t,\ldots,k_{2t+h_t}$ has t actual predecessors and t further steps.
They are distinct because each legal forward step increases the positive
integer. Hence

$$J_t(K(9/4)^t)\ge t+h_t+1
\ge t+\beta\log t-O_{k_0,K}(1),
\quad\beta=\frac{\log(4/3)}{\log(3/2)\log(\log_2 3)}.$$

In particular a bound $J_t(K(9/4)^t)\le t+C$ at arbitrarily large t,
for just one fixed $K>0,C$, would exclude every infinite positive path.
More generally, a limit inferior of $(J_t(K(9/4)^t)-t)/\log t$
strictly below beta is sufficient. Neither upper bound is proved here.

## One-sided consumer

Fix $\rho>1$, put $\gamma=\log\rho/\log(3/2)$ and
$m=\lfloor\gamma n\rfloor$. Set

$$h=\left\lfloor\theta B_m
-\log_{3/2}\frac{k_0+1}{K}\right\rfloor.$$

Eventually $h\ge0$ and (1) gives $k_{m+h}+1\le K(3/2)^m\le K\rho^n$.
Every distinct state $k_0,\ldots,k_{m+h}$ has n further steps. Equation
(2) therefore gives

$$C_n(K\rho^n)\ge m+h+1
\ge\gamma n+\beta\log n-O_{k_0,K,\rho}(1).$$

At $\rho=3/2$, an upper bound $n+O(1)$ along an unbounded sequence of
n suffices. At $\rho=8/5$, the density main term is exactly K, whereas
$\gamma>1$. This is room for an endpoint estimate, not such an estimate.

## Quantitative comparisons with lifetime

These related implications help specify the strength of the proposed count.
If, for one $K>0$ and $0<\varepsilon<1$,
$J_t(K(9/4)^t)\le\varepsilon t$ for all $t\ge t_0$, then

$$D(y)\le\frac{2+\varepsilon}{1-\varepsilon}\log_{3/2}y
+O_{K,\varepsilon,t_0}(1).$$

Indeed, the consumer first excludes infinite duration. Write
$l=\log_{3/2}(y/K)$ and $t=\lceil(D(y)+l)/3\rceil$. If $t\ge t_0$,
the actual indices $t\le i\le\min(D(y)-t,\lfloor2t-l\rfloor)$
lie in the joint window and supply at least $(D(y)-2l)/3-2$ points.
Comparison with $\varepsilon t$ gives the claimed bound, with rounding
absorbed in the constant. If $t<t_0$, then
$D(y)<3t_0+\log_{3/2}K$, also covered by that constant.
Conversely, $D(y)\le c\log_2 y+C$ for some $c<2$ implies eventual
$J_t(K(9/4)^t)=0$ for every fixed K: a counted pullback satisfies
$y\le K2^t$ and $D(y)\ge2t$, contradicting
$2t\le c(t+\log_2K)+C$ at large t. These are different quantitative
implications, not a converse from mere termination.

## Controls and verification record

The native minus branches are $3k/2$ on even k and $(9k-1)/8$ on
$k\equiv1\pmod8$. They have the positive B fixed point 1, so the
sequence of distinct states used above does not exist there. Its B inverse
has $G^-_B(1)=1>8/9$: at $t=1,X=1$, the plus-map upper sandwich would
incorrectly assert $1=J^-_1(1)\le C^-_2(8/9)=0$.

Native five uses $(5k-1)/2$ on odd k and $5k/4$ on $k\equiv0\pmod4$.
Its joint density is $(3/10)^t$ and its maximal two-sided growth window is
$(25/4)^t$; their product grows as $(15/8)^t$. The constants in this proof
are not sign-erased or transplanted into that control.

This is an author-recorded proof. The exact finite evidence checks literal
domains, both retained joint windows, branch-sensitive growth on 770 states,
and finite versions of both consumers. The universal implications follow
from the displayed inequalities, not from finite survival statistics.
