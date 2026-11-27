---
name: theory/models_computation/pair_trace/L10697_anchored_character_cascade/_proof
desc: "Characters combine the two ordered mixed branches and retain exact masks at the fixed original source."
tags: []
sources: []
created: 2026-10-28T19:10:00Z
updated: 2026-10-28T19:10:00Z
---

# theory/models_computation/pair_trace/L10697_anchored_character_cascade/_proof

***

This is an author-recorded proof, in the notation of L10696. Put
$p=a/(a+b)$ and $v=1-p$, and let $Qf=vf\circ e+pf\circ o$.
For integer frequency $k$ and $j\ge0$, define

$$
\chi_{j,k}(r,q)=\exp(2\pi i k(2^{-j}\bmod q)r/q),\quad
\xi_{j,k}(q)=\exp(2\pi i k(2^{-j}\bmod3q)/(3q)).
$$

## Character transport and ordered coalescence

Expanding the two child residues, for any function $g$ of the modulus,

$$
Q[g(q)\chi_{j-1,k}(r,q)]
=\chi_{j,k}(r,q)[vg(q)+p\xi_{j,k}(q)g(3q)].             \tag{1}
$$

In the odd term, $(3r+1)2^{-j}/(3q)$ separates into the common $r$ part and
the displayed constant phase. Thus if $g_0(k,q)=1$ and

$$
g_j(k,q)=vg_{j-1}(k,q)+p\xi_{j,k}(q)g_{j-1}(k,3q),     \tag{2}
$$

the normalized canonical phase law has exact moment

$$
M_n(k)=\sum_{m\in\mathcal M_n}\frac{w_n(m)}{(a+b)^n}
 e^{2\pi i k\theta_n(m)/L_n}=\chi_{n,k}(2,3)g_n(k,3).   \tag{3}
$$

The modular tree reaches $(x_n(m),3^{o_n(m)+1})$ for the unique ordinary
canonical representative of each word; the canonical phase bound makes the
terminal residue its actual positive endpoint. This is the finite-source law,
not an assertion about one infinite random word. One frequency through depth
$H$ needs $O(H^2)$ arithmetic entries in the triangular clock/modulus array.

Collecting the two mixed orders before taking a norm gives

$$
g_j(q)=v^2g_{j-2}(q)+vp(\xi_{j-1}(q)+\xi_j(q))g_{j-2}(3q)
 +p^2\xi_j(q)\xi_{j-1}(3q)g_{j-2}(9q).                \tag{4}
$$

Here $k$ is suppressed, and $\xi_{j-1}=\xi_j^2$. For
$t_j(q)=(k2^{-j}\bmod3q)/(3q)$, the middle coefficient has modulus
$2vp|\cos(\pi t_j(q))|$. Hence $|g_j(q)|\le U_j(q)$, where $U_0=U_1=1$ and

$$
U_j(q)=v^2U_{j-2}(q)+2vp|\cos(\pi t_j(q))|U_{j-2}(3q)
 +p^2U_{j-2}(9q).                                    \tag{5}
$$

This majorant retains cancellation between the two mixed orders. It is the
expectation of the product of these cosine factors at the one-odd-letter
outcomes of independent Binomial$(2,p)$ block increments of $\log_3q$.
The clock decreases by two, so the arithmetic phases are not independent.

A finite rational enclosure replaces $|\cos(\pi t)|$ by
$1-4\operatorname{dist}(t,\mathbb Z)^2$: for $0\le d\le1/2$, concavity
gives $\sin(\pi d/2)\ge\sqrt2d$, and $\cos(\pi d)=1-2\sin^2(\pi d/2)$.
With outward 80-bit bounds on $p$, the evidence certifies at $n=128$ that
$|M_n(k)|<0.000012$ for $k=1,2,3,9,27$. This finite statement is not a
spectral estimate. There is no uniform one-block contraction over all clock
states: for $q=3^h$, $k=1$, $j=2\cdot3^h$, successive cubing from
$4\equiv1\pmod3$ gives $t_j(q)=1/(3q)$, and the row sum tends to one.
Root trajectory bounds remain open.

## Sectors and the exact endpoint mask

Let $P_{n,o}(X)=\sum_r c_{n,o}(r)X^r$ count terminal endpoints of ordinary
canonical words with $o$ odd letters, modulo $q_o=3^{o+1}$. Its recurrence is

$$
P_{n+1,o}(X)=P_{n,o}(X^{2^{-1}\bmod q_o})
 +X^{2^{-1}\bmod q_o}P_{n,o-1}(X^{3(2^{-1}\bmod q_o)}), \tag{6}
$$

with $P_{0,0}=X^2$ and absent sectors zero. The second polynomial has modulus
$q_o/3$, so its lift is well defined. Total multiplicity is $\binom no$,
and $0<r<q_o$ with $3\nmid r$. Marking the odd term of (2) by $y$ gives

$$
[y^o](\chi_{n,k}(2,3)g_n(k,3;y))
=p^ov^{n-o}\sum_r c_{n,o}(r)e^{2\pi i kr/q_o}.         \tag{7}
$$

This retains the exact original weights, since multiplication by $(a+b)^n$
recovers $a^ob^{n-o}$. Put $\widehat P_{n,o}(k)=\sum_r c_{n,o}(r)e^{2\pi i kr/q_o}$.
For $0\le u<1$, let $R_o=\lfloor q_ou\rfloor$ and
$D_R(k;q)=\sum_{\ell=1}^R e^{-2\pi i k\ell/q}$. Finite geometric sums give

$$
A_n(L_nu)=\sum_{o=0}^n\frac{a^ob^{n-o}}{q_o}
 \sum_{k=0}^{q_o-1}\widehat P_{n,o}(k)D_{R_o}(k;q_o).   \tag{8}
$$

Indeed, the average of $e^{2\pi ik(r-\ell)/q_o}$ over all $k$ is one
exactly when $r=\ell$ modulo $q_o$, and zero otherwise. The mask includes
its zero mode and every floor remainder. For $z=L_n(K+u)$ with integer
$K\ge0$, add $K(a+b)^n$. The kernel completion and terminal corrections
remain those of L10696; no periodic norm replaces the positive boundary.

## The fixed ordinary source supplies nested cuts

For a fixed ordinary canonical $m$, at every horizon after it is born in its
first copy, query $z=\theta_n(m)<L_n$. Then

$$
u=\frac{x_n(m)}{3^{o_n(m)+1}},\qquad
R_o=\left\lfloor x_n(m)3^{o-o_n(m)}\right\rfloor.       \tag{9}
$$

The finitely many earlier horizons use the full-period formula. For
$o\ge o_n(m)$, (9) is an integer ternary dilation; below it, retain the floor.
With $D_R(X)=X+\cdots+X^R$,

$$
D_{3R}(X)=(1+X^{-1}+X^{-2})D_R(X^3),                  \tag{10}
$$

because the exponents $3j,3j-1,3j-2$ partition $1,\ldots,3R$. The negative
exponents preserve the terminal convention; positive exponents would shift it.
If $o>o_n(m)$ and $q_m=3^{o_n(m)+1}$, (10) implies
$D_{R_o}(k;q_o)=0$ for every nonzero multiple $k$ of $q_m$ below $q_o$.
Equivalently the geometric ratio has order dividing $3^{o-o_n(m)}$, which
divides the window length, and is not one.

These cancellations happen at the actual original source's terminal phase.
They do not bound the remaining nonresonant frequencies or the low sectors.
The open step is to transfer these signed masks through (4), preserving the
floors, and bound their combined value at fixed-source queries. No all-depth
bound or source-independent rate is inferred from the finite tests.
