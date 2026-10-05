---
name: research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/renewal_profiles
desc: |
  The complete excess law through the ascending-height renewal potential,
  with a weighted total-variation error and an optimal e*q^e tail.
  Exact formulas identify the length and weight phase profiles, including
  their different one-sided height conventions and the critical moment.
tags: []
sources: []
created: 2026-09-15T08:47:00Z
updated: 2026-09-15T08:47:00Z
---

# research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/renewal_profiles

***

Use the notation of the [positive-walk toolkit](positive_walk_toolkit.md):
$v=1-\beta$, $g=(2\pi\beta v)^{-1/2}$, and the strict and non-strict
ascending-height potentials $V_+(y)$ and $U_+(y)$. Put
$q=v/\beta$, $r=2^{H(\beta)}$, $R=r^{1/\beta}$ and
$\lambda=1/\beta$. The two counts and the empty coefficients
$N_\beta(0)=W_\beta(0)=1$ are those of the
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/_index|sharp-survival argument]].
All conclusions on this page are author-recorded.

The common renewal measure gives exact expressions for the two
[previously constructed phase profiles](fluctuations.md):

$$
\boxed{\displaystyle
\Phi_N(t)=g\sum_{e\ge0}q^{1-t+e}V_+(1-t+e),\qquad 0\le t<1.}
                                                                    \tag{1}
$$

$$
\boxed{\displaystyle
\Phi_W(t)=R\beta^{3/2}g\,v^{\varepsilon}U_+(\beta\varepsilon),
\qquad \varepsilon=\{t+\lambda\}.}                         \tag{2}
$$

These are identities of the specified right-continuous profiles, not
identifications merely away from their jumps. In (1) the height cutoff
is strict. In (2) it includes the endpoint and $U_+(0)=1$.
That distinction cannot be discarded even though positive-length
walks never end at height zero.
The [exact first-crossing phase transform](phase_transfer.md) composes
these two representations directly, retaining both the reversed phase
orientation and the exceptional empty-seed mass.

## An exact first-crossing dictionary

For $d\ge1$ put
$n_d=\lfloor\lambda d\rfloor$ and $\varepsilon_d=\{\lambda d\}$.
A word that first fails positivity with weight $d$ ends in zero at
length $n_d+1$. Its last positive prefix has height
$y_d=\beta\varepsilon_d\in(0,\beta)$.

Given a positive word of weight $d-1$, append 1 and then zeros until
that first failure. Deleting the terminal zero block and its preceding
1 is the inverse operation. For $d=1$ the domain is the empty word
and the image is 10. Thus, with the formal empty convention,

$$
G_\beta(n_d,d)=W_\beta(d-1),\qquad d\ge1.                  \tag{3}
$$

Every positive path ending at a height in $(0,\beta)$ occurs in
exactly one of these rows. There is no positive-length endpoint of
height $\beta$: that equality would make $\beta$ rational.
The elementary dictionary (3) concerns weight totals and boundary
counts; it does not assert $W_\beta(d)=N_\beta(n_d)$.

The loss at the next step under Bernoulli($\beta$) letters is

$$
q_n^+-q_{n+1}^+
=v\,\mathbb P(\mathcal C_n,0\le S_n<\beta).
$$

The empty path is included at $n=0$. Since $q_n^+\to0$ by the
toolkit's persistence bound, telescoping gives the exact mass identity

$$
U_+(\beta)=V_+(\beta)=\frac1v.                              \tag{4}
$$

This is a total renewal mass, not a numerical limiting fit.

## Direct identification of the length profile

Write $c_s=N_\beta(s)/r^s$. For $\delta=1-t\in(0,1]$, expand
$V_+(\delta+e)$ by its positive-path definition and interchange
nonnegative terms. A fixed endpoint $z\ge0$ contributes

$$
\sum_{e\ge0:\ z<\delta+e}q^{\delta+e}
=\frac{q^{z+1-\{t-\beta s\}}}{1-q}
\quad\text{when }z\in\mathbb Z-\beta s.                   \tag{5}
$$

Indeed the least allowed integer is $e=\lfloor z-\delta\rfloor+1$,
which is nonnegative since $z\ge0$ and $\delta\le1$.
The same formula holds for the empty atom. At an equality
$z=\delta+e$, the next integer is required; this is exactly the
right-continuous value $q$ of the phase factor at an integer.

The exact endpoint tilt says
$\sum_zq^zQ_s(z)=c_s$. Equation (5) therefore turns the right
side of (1) into

$$
\frac g{1-q}\sum_{s\ge0}c_sq^{1-\{t-\beta s\}},
$$

which is precisely the defining series for $\Phi_N$.
Finiteness follows either from that series or from the linear bound
on $V_+$. This proves (1) at every displayed phase, with no appeal
to continuity across a dense set of renewal atoms.

## Direct identification of the weight profile

Write $w_s=W_\beta(s)/R^s$ and
$A_s=w_sv^{-\varepsilon_{s+1}}$. At the boundary row in (3),
the Bernoulli probability is

$$
Q_{n_{s+1}}(\beta\varepsilon_{s+1})=R^{-1}A_s.              \tag{6}
$$

For example, this follows by multiplying $W_\beta(s)$ by
$\beta^{s+1}v^{n_{s+1}-s-1}$ and using
$R=\beta^{-1}v^{-v/\beta}$. Consequently, for $0\le\varepsilon<1$,

$$
U_+(\beta\varepsilon)
=1+R^{-1}\sum_{\varepsilon_{s+1}\le\varepsilon}A_s,
\qquad \sum_{s\ge0}A_s=\frac{R\beta}{v}.                  \tag{7}
$$

The second equality is (4). All series converge absolutely.
Let $A_W=(2\pi v)^{-1/2}$, as in the original weight profile.
Since $\{t-s\lambda\}=\{\varepsilon-\varepsilon_{s+1}\}$,
its defining series becomes

$$
\begin{aligned}
\Phi_W(t)
&=A_Wv^\varepsilon
\left(\sum_{\varepsilon_{s+1}\le\varepsilon}A_s
+v\sum_{\varepsilon_{s+1}>\varepsilon}A_s\right)\\
&=A_Wv^\varepsilon
\left(v\sum_sA_s+\beta\sum_{\varepsilon_{s+1}\le\varepsilon}A_s\right)\\
&=R\beta A_Wv^\varepsilon U_+(\beta\varepsilon).
\end{aligned}
$$

Since $\beta A_W=\beta^{3/2}g$, this proves (2).
At $\varepsilon=0$ its value uses $U_+(0)=1$.
The limit from $\varepsilon\uparrow1$ agrees, because
$vU_+(\beta)=1$ and there is no atom at $\beta$.
Thus the fractional-part reset creates no spurious jump.

At $t=\{s\lambda\}$ the included boundary atom in (7) gives
the jump $\beta A_Ww_s$, agreeing with the original weight profile.
The strict potential in (1) instead gives the length profile's downward
jumps. Existence of a unique minimum does not identify these two
one-sided conventions.

## The complete excess law

For $0\le t<1$, put $\delta=1-t$ and define, for integers $e\ge0$,

$$
\pi_e(t)=\frac{gq^{\delta+e}V_+(\delta+e)}{\Phi_N(t)}.     \tag{8}
$$

Equation (1) proves that these are positive probabilities summing to
one. They give a phase-indexed family of laws on the nonnegative
integers, with the convention at every jump specified.

Let $E_n=a_n-\lceil\beta n\rceil$ under a uniformly chosen
positive word, and put $t_n=\{\beta n\}$. For every fixed
$0<x<1/q$ there is a finite $C_x$ such that

$$
\boxed{\displaystyle
\sum_{e\ge0}x^e
\left|\mathbb P(E_n=e)-\pi_e(t_n)\right|
\le\frac{C_x}{\sqrt n}\quad(n\ge1).}                     \tag{9}
$$

At $x=1$ this is an error bound for the entire probability law
(twice the usual total-variation distance). Values $x>1$ control
an exponential weight on the same error.

To prove it, use
$G_\beta(n,a)=r^nq^{a-\beta n}Q_n(a-\beta n)$ and multiply
the toolkit's error (2) by $q^{\delta+e}$. Its endpoint dependence
has degree at most three. All weighted sums of these errors are
$O_x(n^{-1/2})$, uniformly in $0<\delta<1$, since $qx<1$.
This also includes impossible endpoints, to which $Q_n$ assigns zero.
Summing without the weight gives
$n^{3/2}N_\beta(n)/r^n=\Phi_N(t_n)+O(n^{-1/2})$.
The sharp lower bound keeps that denominator uniformly positive;
division gives (9). Finitely many small lengths are absorbed in $C_x$.

The [moment profile](endpoint_profile.md) is therefore the generating
function of (8), with the same integer-excess translation and a stronger
error statement for all its coefficients together.

## Optimal tail and the critical moment

Let $\mu_+$ be the mean ascending ladder-height increment.
The toolkit proves
$y/\mu_+\le V_+(y)\le(y+v)/\mu_+$.
Hence, uniformly in $0\le t<1$, as $e\to\infty$,

$$
\pi_e(t)=\frac{gq^{1-t}}{\mu_+\Phi_N(t)}\,
e q^e\left(1+O(e^{-1})\right).                             \tag{10}
$$

The corresponding tail, uniformly as $h\to\infty$, is

$$
\sum_{e\ge h}\pi_e(t)
=\frac{gq^{1-t}}{\mu_+\Phi_N(t)(1-q)}\,
h q^h\left(1+O(h^{-1})\right).                            \tag{11}
$$

The coefficients in front are bounded above and away from zero.
Thus the limiting generating functions have exact convergence radius
$1/q$ and diverge at that positive endpoint. In particular an upper
bound with an exponential base smaller than $q$ cannot hold uniformly
for this phase family.

There are also constants $c_1,c_2,\eta>0$ and $n_0$ such that

$$
\mathbb P(E_n=e)\le c_2(1+e)q^e\quad(n\ge1,e\ge0),        \tag{12}
$$

$$
\mathbb P(E_n=e)\ge c_1(1+e)q^e
\quad(n\ge n_0,\ e+1\le\eta\sqrt n).                     \tag{13}
$$

The upper bound follows from the local bound (1) of the toolkit and
the sharp aggregate lower bound. For the lower bound, (11) of that
page and $\mu_+\le v$ give
$V_+(y)\ge\max(1,y/v)\ge(1+y)/(1+v)$.
Choose $\eta$ sufficiently small and then $n_0$ sufficiently large
so that its error (2) is at most half of this leading term for
$1+y\le2\eta\sqrt n$. Divide by the aggregate upper bound and
use $q\le q^\delta\le1$. This proves (13), after decreasing
$\eta$ if necessary. The growing endpoint window is stated explicitly;
a lower bound at every excess would contradict the finite support.

At the critical value $x=1/q$ the finite-word moments satisfy

$$
\mathbb E[q^{-E_n}]=\Theta(n).                             \tag{14}
$$

More precisely, with the absolutely convergent constant
$\kappa=\sum_{j\ge1}(\mathbb P(S_j>0)-1/2)/j$ from the toolkit,

$$
\frac{\mathbb E[q^{-E_n}]}n
=\frac{q^{1-t_n}e^\kappa}{\sqrt\pi\,\Phi_N(t_n)}
+O(n^{-1/6}).                                             \tag{15}
$$

The exact critical tilt gives

$$
\mathbb E[q^{-E_n}]
=q^{\delta_n}\frac{q_n^+}{N_\beta(n)/r^n},\qquad
\delta_n=\lceil\beta n\rceil-\beta n.
$$

Use the toolkit's persistence expansion (8a) in the numerator and the
$O(n^{-1/2})$ normalized length profile in the denominator. The latter
stays bounded away from zero, proving (15) and then (14). The lower
order in (14) also follows directly from (13): sum after multiplying
by $q^{-e}$ over $0\le e+1\le\eta\sqrt n$. This explains why
the uniform exponential-moment interval stops strictly before $1/q$.

## Arithmetic scope and remaining precision

These profiles concern coefficient-surviving parity words. They retain
endpoint height and the boundary seed, but still omit the affine carry
and each word's residue. The
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/arithmetic|exact affine/descent interface and positive 3n-1 controls]]
remain necessary for interpreting positive integer trajectories.

The error constants and $\mu_+$ are defined and bounded by the proof;
no numerical certification or optimization of them is asserted.
The common finite evidence checks the boundary bijection, height atoms,
and renewal bookkeeping with exact comparisons. The uniform expansion,
total-variation bound, and infinite tail conclusions are analytic proofs.
