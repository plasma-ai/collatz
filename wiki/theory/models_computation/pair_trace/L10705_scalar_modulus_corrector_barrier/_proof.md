---
name: theory/models_computation/pair_trace/L10705_scalar_modulus_corrector_barrier/_proof
desc: "No additive modulus function repairs the softened power certificate for the sharp reached-state density seed."
tags: []
sources: []
created: 2026-10-28T20:15:39Z
updated: 2026-10-28T20:15:39Z
---

# theory/models_computation/pair_trace/L10705_scalar_modulus_corrector_barrier/_proof

***

This is a barrier for a specified family of certificates, not a refutation
of the uniform density conjecture or the fixed-source supplier.

Put $s=1/4$, $\alpha=1+s$, $a=(3/2)^s$, $b=2^{-s}$ and
$\kappa=(a+b)/2<487/500$. At a state with $q=3^h$, $h\ge1$,
and $1\le r<q$, $3\nmid r$, define the principal-residue branches

$$
e(r,q)=(2^{-1}r\bmod q,q),\qquad
o(r,q)=(2^{-1}(3r+1)\bmod3q,3q),
$$
$$
\mathcal K W(r,q)=\tfrac b2 W(e(r,q))+\tfrac a2 W(o(r,q)).
$$

The sharp initial density seed is $g(r,q)=q/r$.
Indeed, the positive lattice is $r,r+q,\ldots$; at its $k$th point the
ratio is $kq/(r+(k-1)q)\le q/r$, with equality at the first point.
Between points it decreases. The exact residue and scale recursion of
L10696 shows that $W\ge g$ and $\mathcal K W\le W$ on all states reached
from $(2,3)$ would imply $A_n(z)\le W(2,3)z/3$ for every $n,z>0$.
This is a sufficient certificate class, not a necessary one.

## The softened power and its missing seed

Set $V(r,q)=q/r^{5/4}$ and $\epsilon=r\bmod2$. Keeping both wraps gives

$$
\mathcal K V(r,q)=
\frac{q}{(r+q\epsilon)^{5/4}}
+\frac{q}{(r+1/3+q(1-\epsilon))^{5/4}}.                       \tag{1}
$$

The unwrapped term is at most $V$, and the wrapped term is at most $q^{-s}$.
Thus $V+C$ is superharmonic if $(1-\kappa)C\ge3^{-s}$; $C=50$ works.
It fails to dominate $g$: at the reached state $(17,2187)$,
$V<70$ and $g>120$, so $50+V<g$. Six odd branches followed by $696$
even branches reach this state. The evidence also checks its explicit
ordinary canonical source through all $702$ steps.

## Arbitrary additive modulus credit still fails

Suppose a finite real function $\Psi$ on $\{3,9,27,\ldots\}$ and
a constant $K\ge0$ make

$$
W(r,q)=\Psi(q)+Kq/r^{5/4}                                   \tag{2}
$$

dominate $g$ and be superharmonic at every reached state.
First, $(2,3^h)$ is reached by repeating the even-odd pair $h-1$ times.
At $(2,q)$, (1) gives
$\mathcal K V-V=q/(q+7/3)^{5/4}>0$.
Superharmonicity of (2) implies

$$
\Psi(3q)\le\gamma\Psi(q),\qquad
\gamma=(2-b)/a,qquad 1<\gamma<2<3.                           \tag{3}
$$

Here $a+b<2$ gives the lower bound on $\gamma$ and $a>1,b>0$ the
upper bound. Iteration bounds $\Psi(3^h)/3^h$ above by a quantity tending
to zero, regardless of the sign of the finite initial value $\Psi(3)$.

Second, every unit residue modulo $q=3^h$ is reached. The word of $h-1$
odd branches reaches $(q-1,q)$; even branches multiply its residue by
$2^{-1}$. The order of $2$ modulo $3^h$ is $2\,3^{h-1}$.
For completeness, cubing induction gives
$v_3(4^{3^j}-1)=j+1$: if $u=1+3^{j+1}v$ with $3\nmid v$,
then $u^3-1=3^{j+2}v(1+3^{j+1}v+3^{2j+1}v^2)$, whose last factor
is a unit. The order of $4$ divides the unit-group size $2\,3^{h-1}$
and also divides $3^{h-1}$ by this computation; the preceding power does
not suffice. Its order is therefore $3^{h-1}$, and reduction of $2$
modulo $3$ supplies the remaining factor $2$.

These reached states have finite ordinary realizers, not just formal words.
Given a unit $r$, choose $e\ge0$ with $2^e r\equiv-1\pmod q$ and set
$t=(2^e r+1)/q$. Then $1\le t\le2^e$ and

$$
m=3\,2^{h-1}t-1
$$

is an ordinary canonical source below $3\,2^{h-1+e}$.
Its first $h-1$ odd steps reach $qt-1=2^e r$, and the next $e$ even steps
reach $r$. These sources vary with the state; no infinite realizer is used.

Finally choose a fixed positive integer $R$, not divisible by $3$, with
$R^s>K$. For all sufficiently large $q=3^h$, $(R,q)$ is reached and
seed dominance forces

$$
\Psi(q)\ge q\left(\frac1R-\frac K{R^{5/4}}\right)=c_R q,
\qquad c_R>0.
$$

This contradicts (3), proving the declared-class impossibility.

## Exact scope of the softened moment

The same word weights give the diagnostic identity

$$
\mathcal K^nV(2,3)
 =3\sum_{j\in\{2,5,\ldots,3\,2^n-1\}}\theta_n(j)^{-5/4}.
$$

For a word with $o$ odd letters and terminal residue $r$, its contribution
on the left is $2^{-n}a^ob^{n-o}3^{o+1}/r^{5/4}$, which equals
$3\theta^{-5/4}$ because $\theta=2^n r/3^o$.
The sum is already bounded by $3\sum_{j\equiv2\ (3),j>0}j^{-5/4}$.
It lacks the additional weight $w_n(j)$ required by the sharp density.
No additive function of $q$ repairs that missing seed within (2).
Joint dependence on an anchor, a window or the horizon is outside this theorem,
as is a bound required only along one fixed source. The target L529 and the
uniform root estimate L10700 remain open.
