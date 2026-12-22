---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/tangent
title: "A single cutoff charge for a sweep"
desc: |
  A convex variational estimate survives mixing histories. The
  modified deficits telescope, leaving a single loss at the first endpoint.
tags: []
sources: []
created: 2026-12-20T04:37:24Z
updated: 2026-12-20T04:37:24Z
---

# A single cutoff charge for a sweep

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

Use [the variable row inequality](sweep.md) with the
[schedule starting with five doublings](opening.md). Denote the
initial smoothing width by $b$ and the cutoff gap by $a$. Write
$\delta$ for the deficit after the doublings. For a proposed
$D\le K-a$ put $\tau=2^{-a}$, or zero if $K\ge d-h$.
With $g=\beta(d-h)/d$ the desired inequality is
$$
 (1-g)\delta\ge H_*-gP_b-e_h-g\tau/\ln 2.                  (1)
$$
Here $e_h$ covers the endpoint, carry and terminal errors in
[the smoothing estimate](opening.md). The last term is paid
only once, regardless of the number of active rows.

## A variational inequality

Use natural logarithms in this section. On a finite space with uniform
probability let $x$ be nonnegative, not necessarily of mean one. For
$A>1$ define
$$
     \mathcal V_A(x)
       =\sup\{\mathbb E x\ln u:0\le u\le A,\ \mathbb E u\le1\},
$$
using $0\ln0=0$. This is convex, positively homogeneous, and invariant
under permutations. Put $\phi(x)=x\ln x$ and let $\Phi_\tau$ agree with
$\phi$ above $\tau>0$ and with its tangent at $\tau$ below. Both
$\Phi_\tau$ and $\phi-\Phi_\tau$ are convex, and
$0\le\phi-\Phi_\tau\le\tau$.

**Lemma.** If $0\le x\le A\tau$, then
$$
             \mathcal V_A(x)\ge
               \mathbb E\Phi_\tau(x)-\Phi_\tau(\mathbb E x).         \tag{2}
$$

For $\lambda>0$ write $u_\lambda(x)=\min(A,x/\lambda)$ and
$$
     e_\lambda(x)=x\ln u_\lambda(x)-\lambda u_\lambda(x)+\lambda .
$$
This is the maximum of $x\ln u-\lambda u+\lambda$ over $0\le u\le A$,
so it is nonnegative by testing $u=1$. Moreover
$\mathcal V_A(x)=\inf_{\lambda>0}\mathbb E e_\lambda(x)$.
Indeed the upper bound on $\mathcal V_A$ follows from the mean
constraint. For equality choose $\lambda$ with $\mathbb E u_\lambda=1$
when $A\Pr(x>0)>1$, and otherwise take $u=A$ on the support of $x$,
zero elsewhere, and let $\lambda$ decrease to zero.

If $\lambda\ge\tau$, the cap is inactive and $e_\lambda$ is $\phi$
minus its tangent at $\lambda$. Thus
$\mathbb E e_\lambda(x)\ge\mathbb E\phi(x)-\phi(\mathbb E x)$,
which suffices by convexity of $\phi-\Phi_\tau$.

If $\lambda<\tau$, we claim $e_\lambda(x)$ dominates $\Phi_\tau(x)$
minus its tangent at $\tau$. Below $\tau$ this just uses nonnegativity.
For $\tau\le x\le A\lambda$ it follows because
$x\ln(x/\lambda)-x+\lambda$ decreases as $\lambda$ increases to $\tau$.
For $x\ge\tau$ and $x>A\lambda$ use
$$
 e_\lambda(x)=x\ln A-\lambda(A-1)\ge x\ln A-x+x/A .
$$
The difference of the last expression and $x\ln(x/\tau)-x+\tau$
is $x\ln(A\tau/x)-\tau+x/A$. This is concave and nonnegative at
both ends of $[\tau,A\tau]$. Averaging gives (2) since the tangent
at $\tau$ lies below $\Phi_\tau$.

In the uncapped case use $\Phi_0=\phi$ and
$\mathcal V_\infty(x)=\mathbb E\phi(x)-\phi(\mathbb E x)$ by
normalizing $x$ by its mean.

## A row with a variational gain

We keep the notation $p,f,S,f_z,I_z,P,L,B$ from
[the row inequality](sweep.md).
The symbol $A$ here means $2^K$, or $\infty$ in the uncapped case.
Fix a history $\eta$ and set $x_{z}(j)=Sp(z+j)$.
Use uniform probability on $z$ in its group and $j\in[B]$.
For each $z$ choose any test $u_z$ allowed in $\mathcal V_A$.
On a subset of the $j$-space of measure $s$, Hölder and the cap
give
$$
              \int_{\rm subset} u_z^\beta\,d\mu
                  \le\min(s^{1-\beta},sA^\beta).
$$
Integrating over superlevel sets of $f_z$ and using (4) of the
variable sweep yields
$$
     \mathbb E_{z,j} f_z(j)u_z(j)^\beta
         \le\mathbb E_z I_z\le 1+2P/L.
$$
If $K\ge d-h$, every nonempty set above has $s\ge 2^{-(d-h)}$,
so the first Hölder bound alone applies.

Apply the log-sum inequality to the averaging operator $S$ as in
that proof, then Jensen with density $x_z(j)$ on $(z,j)$. This gives
$$
 \begin{aligned}
   \mathbb E_p\ln(f/p)+\beta\,\mathbb E_{z,j}x_z(j)\ln u_z(j)
    &\le \mathbb E_{z,j}x_z(j)
                 \ln\frac{f_z(j)u_z(j)^\beta}{x_z(j)}\\
    &\le \ln(1+2P/L).
 \end{aligned}
$$
Taking the supremum in each $z$ gives a gain
$\beta\mathbb E_z\mathcal V_A(x_z)/\ln2$ in bits in place of
$\beta\Delta$ in (5), with **no cutoff charge at this step**.
The output weights, log terms and carry charge in (5) are unchanged.

## Lifting before averaging histories

Here $X$ is the current free coordinate and $B=2^{d'-h}$ for actual
row duration $d'$. In the density $x_z(j)$ above, the joint variables
can be written, up to a translation in $z$ and a permutation in $j$,
as
$$
       R=2^h X+U_L,\qquad z=B R+j,\qquad j\ \text{uniform on }[B]
       \text{ independently of }R .
$$
Indeed the original formula takes $z=2^{d'}X-B U_L-j$.
Replace both uniform indices by their complements and translate $z$.
This leaves $\mathbb E_z\mathcal V_A(x_z)$ unchanged.

To lift from the current group into the starting group of $Z$ let
$M=3^r$ with $r$ the number of odd inversions already used since $Z$.
Choose an independent uniform $v\in[M]$, take $z'=M z+v$ in the
starting group, and write
$$
             M j+v=B u+j',\qquad j'\in[B].
$$
For fixed $v$, $j\mapsto j'$ is a permutation because $M$ is odd.
The map $(z,v)\mapsto z'$ is a bijection. Therefore the lifted joint
density has the same average $\mathcal V_A$ on the $j'$ fibers.
Also $(u,j')$ is a uniform pair on $[M]\times[B]$ independent of $R$,
so the lifted law has exactly the form
$$
             z'=B R'+j',\qquad R'=M R+u .
$$
We may translate $R'$ by any constant fixed on this history and
translate $z'$ by $B$ times that constant.

Do this lift and alignment separately on each history at the same
position of a fixed phase. As in
[the common coordinate argument](sweep.md),
remove the deterministic part of the displacement. Average the joint
densities using the actual history probabilities $w_\eta$.
The resulting joint law is still of the form $z'=B R'+j'$ with
$j'$ independent and uniform, now with $R'$ the mixture of the
aligned shorter variables. Write $\bar x_{z'}(j')$ for its density.
By convexity the mean variational gain dominates
$\mathbb E_{z'}\mathcal V_A(\bar x_{z'})$.

The [normalized cap](sweep.md)
on a history is $2^D r_\eta/w_\eta$. Averaging on the group,
permutations, and the lift with the independent uniform $v$ preserve
this upper bound. Thus $\bar x_{z'}(j')\le 2^D$ since
$\sum_\eta r_\eta\le1$. In (2) we can now use $A\tau\ge 2^D$.

For a random variable $W$ with density $p_W$ relative to uniform,
put $\mathcal D_\tau(W)=\mathbb E_{\rm unif}\Phi_\tau(p_W)/\ln2$.
By (2) the averaged row gain in bits is at least
$$
         \beta\big(\mathcal D_\tau(R')-\mathcal D_\tau(BR'+j')\big).
$$
For the first term use that $(R',j')\mapsto(z',j')$ is bijective.
For the second use the marginal density of $z'$.
We only used convexity of $\mathcal V_A$ when removing the history.
The difference of the two $\mathcal D_\tau$ terms need not itself
be convex in the starting law.

## Comparing endpoints

Put $Q_s=2^sZ+U_{2^s}$. Replace $R'$ and $BR'+j'$ above by
$Q_{a+h}$ and $Q_{a+d'}$, respectively, where $a$ in this comparison denotes elapsed
duration at entry to the row. The cutoff gap remains fixed.

For any label $E$, the difference
$$
  \mathbb E_E\mathcal D_\tau(W\mid E)-\mathcal D_\tau(W)
$$
is between zero and $I(W;E)\le H(E)$ bits, by convexity of both
$\Phi_\tau$ and $\phi-\Phi_\tau$. A translation costs nothing.
Also $0\le\mathcal D_\tau(W)\le\log_2|G|$ on the common group $G$.
Here the lower bound uses $\Phi_\tau(1)=0$ for $\tau\le1$.

First correct the two uniform interval lengths on every history.
These are $ML$ and $BML$ before correction. The relative length
errors are at most $2^{-65}$. This is also an upper bound on
the total variation after mixing. Couple by a common part and
condition on a mismatch indicator. By the bounds just given this
costs at most $h_2(2^{-65})+2^{-65}\log_2|G|$ per endpoint.

After this correction, use the displacement comparison in the
variable sweep. Suppose the aligned displacement of $MX$ from
$2^a Z$ has representatives in $[0,2^{a-p_h}]$ on every history.
With the uniform noise at the shorter endpoint, subtract the scaled
displacement from the noise modulo its length. The new noise is
uniform even conditionally on the coupled inputs. The endpoint
variables agree up to $2^{a+h}$ times a binary wrap indicator of
probability at most $2^{-p_h}$. Multiply by $B$ and add a common
independent $j'$ for the longer endpoint. Conditional on this
indicator the laws at each endpoint agree up to translation.
Thus the error is at most $h_2(2^{-p_h})$ at **each** endpoint.
This comparison is on the mixture, after aligning the origins
on each history.

Average the phases as in the variable sweep. The coefficient is
$g$ on every difference
$\mathcal D_\tau(Q_s)-\mathcal D_\tau(Q_{s+1})$ from $s=b$
to $T_n-1$. It telescopes. At the first and last endpoints,
$$
 \mathcal D_\tau(Q_b)\ge \delta-P_b-\tau/\ln 2,
 \qquad
 \mathcal D_\tau(Q_{T_n})\le\operatorname{def}(Q_{T_n})
       \le 1/(65536\ln 2).
$$
The final noise covers at least 128 periods. Substituting this
gain in (6) of the variable sweep proves (1). In particular the
only loss from the tangent replacement is $g\tau/\ln 2$.
