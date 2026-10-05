---
name: research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/positive_walk_toolkit
desc: |
  A direct translated-lattice ballot bound and a uniform endpoint renewal
  expansion. Minimum splitting controls shifted survival; three independent
  blocks give the local bound, and the coefficient recurrence gives its
  renewal constant with a polynomial error in the endpoint height.
tags: []
sources: []
created: 2026-09-15T08:47:00Z
updated: 2026-09-15T08:47:00Z
---

# research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/positive_walk_toolkit

***

Let $1/2<\beta<1$ be irrational, put $v=1-\beta$ and
$\sigma^2=\beta v$, and let $S_n=\sum_{i=1}^n(V_i-\beta)$ for
independent Bernoulli($\beta$) letters. Write

$$
\mathcal C_n=\{S_1>0,\ldots,S_n>0\},\qquad
Q_n(y)=\mathbb P(\mathcal C_n,S_n=y),\qquad Q_0(0)=1.
$$

At time $n$, heights belong to $\mathbb Z-\beta n$. A point in this
translated lattice is assigned probability zero if its binary weight is
outside $0,\ldots,n$. All constants below depend only on $\beta$.

**Author theorem.** There are finite $M,A,B$ such that, for every $n\ge1$
and every $y>0$ in that translated lattice,

$$
Q_n(y)\le M(1+y)n^{-3/2}.                                  \tag{1}
$$

Define the strict height potential

$$
V_+(y)=\sum_{s\ge0}\mathbb P(\mathcal C_s,0\le S_s<y),
\qquad y>0,
$$

where the empty path contributes one. Then, with
$g=(2\pi\beta v)^{-1/2}$, for $n\ge2$,

$$
\left|n^{3/2}Q_n(y)-gV_+(y)\right|
\le A\frac{(1+y)^2}{\sqrt n}+B\frac{(1+y)^3}{n}.            \tag{2}
$$

In particular the local remainder is $O_Y(n^{-2})$ before normalization,
uniformly over accessible $0<y\le Y$. No distance from height zero or
from a renewal atom is required. The strict inequality inside $V_+$
is part of the conclusion.

The proof is self-contained using the
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/_index|minimum-factorization generating identity]]
and elementary binomial estimates. This is author-recorded mathematics,
without independent examination or Lean admission. The
[[../library/caravenna_2005_positive_local_limit/theorem_2|source comparison]]
explains the applicable lattice convention and the limitation of the
conditioned local-limit error at bounded heights; no conditioned local-limit
theorem is imported here.

## Two binomial estimates

Put $p_n=\mathbb P(S_n>0)$ and $\mu_n(u)=\mathbb P(S_n=u)$.
There are finite $C,J,D$ with

$$
|p_n-1/2|\le Cn^{-1/6},\quad
\sup_u\mu_n(u)\le Jn^{-1/2},                               \tag{3}
$$

$$
\left|\sqrt n\,\mu_n(u)-g\right|
\le D\frac{1+u^2}{n}\quad
(u>0,\ u\in\mathbb Z-\beta n).                            \tag{4}
$$

Here are sufficient derivations rather than an appeal to a quantitative
central limit theorem. Uniform Stirling estimates on a compact interval
around $\beta$, for $u=a-\beta n$, give

$$
\mu_n(u)=\frac{e^{-u^2/(2\sigma^2n)}}{\sqrt{2\pi\sigma^2n}}
\exp\!\left(O\!\left(n^{-1}+|u|/n+|u|^3/n^2\right)\right).
                                                                    \tag{5}
$$

On $|u|\le n^{7/12}$ the last exponent is $O(n^{-1/4})$.
Summing the Gaussian over the positive half of this unit-spaced lattice
differs from its half-line integral by $O(n^{-1/2})$ after normalization.
This follows, for example, by bounding each rectangle's error by the
integral of the absolute derivative; the first partial rectangle has the
same order. Outside the central window, Chebyshev gives probability at
most $\sigma^2n^{-1/6}$; the Gaussian tail is smaller. This proves
the first estimate in (3). The binomial mode is at
$\lfloor(n+1)\beta\rfloor$, so Stirling there proves the second.

For (4), first take $0<u\le\sqrt n$. The Gaussian factor differs
from one by at most a constant times $u^2/n$, and (5)'s remaining
exponent is bounded by a constant times $(1+u^2)/n$. This yields
(4), enlarging the constant to cover the bounded exponential factor.
For $u>\sqrt n$, (3) bounds the left side by $J+g$, which is
absorbed by $(1+u^2)/n$. Finitely many small $n$ are absorbed in
the constants, including inaccessible weights. This proves all of (3)--(4).
The same facts hold for the reflected walk $-S$.

## Survival from a specified height

Let $q_n^+=\mathbb P(\mathcal C_n)$, $q_0^+=1$, and define $q_n^-$
for strict positivity of $-S$. The minimum factorization, weighted by
the Bernoulli probabilities, gives

$$
\sum_{n\ge0}q_n^+z^n
=\exp\left(\sum_{n\ge1}\frac{p_n}{n}z^n\right).
$$

There are no zero positive-length sums, so the negative version uses
$1-p_n$. Consequently, if

$$
K=\exp\left(\sum_{n\ge1}\frac{|p_n-1/2|}{n}\right)<\infty,
$$

then both generating functions are at most $K(1-z)^{-1/2}$ for
$0\le z<1$. Finiteness follows from (3); no numerical value of $K$
is asserted.

For either walk $Z=S$ or $Z=-S$, let
$F_n(y)=\mathbb P(\min_{0\le j\le n}Z_j\ge-y)$, $y\ge0$.
Let $U_y(t)$ be the probability that $t$ is a strict descending record
time and $-Z_t\le y$, including $U_y(0)=1$.
Splitting a word at its unique minimum, with the reversed negative
part and positive suffix, gives the exact identity

$$
F_n(y)=\sum_{t=0}^n U_y(t)q^Z_{n-t}.                       \tag{6}
$$

Reversal identifies a negative prefix endpoint with a descending record;
it preserves its height and Bernoulli weight. The inequality $\le y$
in the record part is essential for a shifted weak boundary.

Suppose the negative step of $Z$ has magnitude $b$ and probability $p$.
Successive descending ladder heights have independent increments, possibly
killed if the next record never occurs. Every finite increment is at most
$b$, and with probability at least $p$ it is at least $b$, by taking
the negative step immediately. One may assign value $+\infty$ to a killed
increment. Before total height exceeds $y$, at most $\lfloor y/b\rfloor$
such increments can occur. Comparison with the waiting time for
$\lfloor y/b\rfloor+1$ successes of independent Bernoulli($p$) trials
therefore gives

$$
\sum_{t\ge0}U_y(t)\le\frac{\lfloor y/b\rfloor+1}{p}.     \tag{7}
$$

This argument does not assume in advance that records occur forever.
The strong Markov property here is just independence of unused letters
after each finite record time.

The sequence $F_n(y)$ decreases in $n$. Set $z=e^{-1/n}$ for $n\ge1$.
Equations (6)--(7), $1-e^{-1/n}\ge1/(2n)$, and
$\sum_{j=0}^nF_j(y)z^j\ge(n+1)e^{-1}F_n(y)$ give

$$
F_n(y)\le\frac{\sqrt2 eK}{\sqrt n}
\frac{\lfloor y/b\rfloor+1}{p}.                           \tag{8}
$$

At $y=0$ the record mass is exactly one, so more precisely
$q_n^\pm\le\sqrt2 eK/\sqrt n$. The two parameter pairs in
(8) are $(b,p)=(\beta,v)$ for $S$ and $(v,\beta)$ for $-S$.
The bound retains the actual starting height; it does not average over
initial states or assert decay of an unrestricted ladder norm.

### The leading persistence constant

The same identity determines more than the upper bound. Put

$$
\kappa=\sum_{n\ge1}\frac{p_n-1/2}{n}.
$$

The series converges absolutely by (3), and

$$
\sqrt n\,q_n^+=\frac{e^\kappa}{\sqrt\pi}+O(n^{-1/6}),
\qquad
\sqrt n\,q_n^-=\frac{e^{-\kappa}}{\sqrt\pi}+O(n^{-1/6}).    \tag{8a}
$$

Here is a coefficient proof that does not require a Tauberian theorem.
Let $D(z)=\sum_{n\ge1}(p_n-1/2)z^n/n$ and
$e^{D(z)}=\sum_{s\ge0}b_sz^s$. Write $\alpha=7/6$ and
$S=\sum_{n\ge1}|p_n-1/2|/n$. The coefficient magnitudes of $D$
are at most $C n^{-\alpha}$. In a convolution of $m$ positive
indices summing to $n$, one index is at least $n/m$. Selecting it
in at most $m$ ways and summing the other indices gives

$$
\big|[z^n]D(z)^m\big|
\le C m^{\alpha+1}S^{m-1}n^{-\alpha}.
$$

Summation with $1/m!$ proves $|b_s|=O(s^{-\alpha})$ for $s\ge1$,
$\sum_s|b_s|<\infty$, and $\sum_sb_s=e^\kappa$.
Now let $h_j=\binom{2j}{j}/4^j$, with $h_0=1$. Stirling gives
$h_j=(\pi j)^{-1/2}(1+O(j^{-1}))$ and
$h_j=O((j+1)^{-1/2})$. The factorization says
$q_n^+=\sum_{s=0}^n b_sh_{n-s}$.

For $s\le n/2$,
$\sqrt n h_{n-s}=\pi^{-1/2}+O((1+s)/n)$.
Its summed error is $O(n^{1-\alpha})$, because
$\sum_{s\le n/2}(1+s)|b_s|=O(n^{2-\alpha})$.
For $s>n/2$, the original convolution is bounded after multiplying
by $\sqrt n$ by
$O(\sqrt n\,n^{-\alpha}\sum_{j\le n/2}h_j)
=O(n^{1-\alpha})$. The omitted tail of $\sum_sb_s$ has the
same order. This proves the first part of (8a). Replace $D$ by
$-D$ for the reflected walk to prove the second.
The exponent $1/6$ is sufficient here; no optimal remainder is claimed.

## Three blocks prove the endpoint upper bound

For $n\ge3$ put $\ell=\lfloor n/3\rfloor$ and $m=n-2\ell$.
The first and last blocks have length $\ell$. On
$\mathcal C_n\cap\{S_n=y\}$, the first block stays positive.
Reverse the last block: its partial sums $R_j$ obey
$R_j=y-S_{n-j}<y$ for $1\le j\le\ell$.
Thus the reflected last block stays above $-y$.

After fixing these disjoint outer blocks, the endpoint fixes one value
of the independent middle-block sum. Its probability is at most
$J/\sqrt m$. The conditions on the outer blocks depend on disjoint
letters, hence

$$
Q_n(y)\le\frac J{\sqrt m}\,q_\ell^+F_\ell^{-S}(y)
\le\frac{2e^2K^2J}{\beta\ell\sqrt m}
\left(\lfloor y/v\rfloor+1\right).                       \tag{9}
$$

Since $\ell\ge n/5$ and $m\ge n/3$, one possible constant in
(1) is
$M=\max\{2\sqrt2,10\sqrt3e^2K^2J/(\beta v)\}$.
The first entry covers $n=1,2$. There is no assumption that a bridge
ends at height zero, and no nonlattice limit is used.

### Two specified endpoint heights

The same argument gives a useful bound from an arbitrary specified height.
For $x\ge0$ and $y>0$, define the strict killed transition probability

$$
K_n(x,y)=\mathbb P(x+S_j>0\ (1\le j\le n),\ x+S_n=y).
$$

Here $y\in x+\mathbb Z-\beta n$; inaccessible weights have mass zero.
There is a finite $M_*$, depending only on $\beta$, such that

$$
K_n(x,y)\le M_*(1+x)(1+y)n^{-3/2},\qquad n\ge1.          \tag{9a}
$$

In the three-block decomposition, replace the first factor $q_\ell^+$
in (9) by $F_\ell^S(x)$; the reflected last factor is
$F_\ell^{-S}(y)$. Each is at most
$D_*(1+\text{height})/\sqrt\ell$, where
$D_*=\sqrt2 eK/(\beta v)$ follows directly from (8).
The independent middle atom is still at most $J/\sqrt m$.
Thus one may take
$M_*=\max\{2\sqrt2,5\sqrt3 J D_*^2\}$.
The first entry covers $n=1,2$. Using a weak outer event only enlarges
the bound, so strict contact with zero causes no omitted case.
This does not assert a two-height renewal expansion; (2) retains its
specified start at zero.

There is a corresponding fair-letter continuation bound. Put
$\theta=\log(\beta/v)>0$, $q=e^{-\theta}$ and
$\rho=\beta^{-\beta}v^{-v}/2=r/2$.
Exponential tilting gives, exactly,

$$
\mathbb P_{1/2}(x+S_j>0\ (1\le j\le n))
=\rho^n e^{\theta x}\sum_{y>0}e^{-\theta y}K_n(x,y).
$$

The positive points of the translated lattice have the form
$\delta+e$, $e\ge0$, with $0<\delta\le1$. Hence
$\sum_{y>0}(1+y)q^y\le2/(1-q)+q/(1-q)^2$, uniformly in its phase.
Equation (9a) proves, for a finite $C_\beta$,

$$
\mathbb P_{1/2}(x+S_j>0\ (1\le j\le n))
\le\min\{1,C_\beta(1+x)e^{\theta x}n^{-3/2}\rho^n\}.
                                                                    \tag{9b}
$$

Starting at $x\ge0$ includes every word positive from zero, so the
sharp aggregate lower bound gives the same $n^{-3/2}\rho^n$ order
for each fixed $x$, with constants allowed to depend on $x$.
The estimate is uniform on every bounded interval of starting heights.
Its explicit height dependence is essential: high starts can permit
every continuation through a given horizon. The
[conditional residue law](residual_life.md) explains both the resulting
bound within a residue cylinder and that failure of unrestricted uniformity.

## The endpoint renewal function

Time reversal identifies
$\mathbb P(\mathcal C_s,S_s\in A)$ with the probability that $s$
is a strict ascending record time with height in $A$.
Let $H_0=0,H_1,H_2,\ldots$ be the ascending record heights. Then

$$
V_+(y)=\sum_{j\ge0}\mathbb P(H_j<y),\qquad
U_+(y)=\sum_{j\ge0}\mathbb P(H_j\le y)\quad(y\ge0).        \tag{10}
$$

Both are finite. In particular
$U_+(y)\le(\lfloor y/v\rfloor+1)/\beta$ by (7) for the
reflected walk. The strict potential $V_+$ is left-continuous on
$(0,\infty)$; $U_+$ is right-continuous and $U_+(0)=1$.

The bound $q_n^-\to0$ shows that a first ascending record occurs
almost surely. Independence after it gives infinitely many finite
records. Their height increments are iid in $(0,v]$. Write their mean
as $\mu_+$. The immediate positive step has probability $\beta$, so

$$
\beta v\le\mu_+\le v.
$$

For $T_y=\min\{j:H_j\ge y\}$, $V_+(y)=\mathbb E T_y$.
Equation (7) supplies integrability, and
$y\le H_{T_y}\le y+v$. Summing the bounded independent increments
up to $T_y$ gives Wald's identity
$\mathbb E H_{T_y}=\mu_+\mathbb E T_y$; it also follows directly
by summing expectations of the increments times $1_{\{T_y\ge j\}}$.
Thus

$$
\frac y{\mu_+}\le V_+(y)\le\frac{y+v}{\mu_+},\qquad
V_+(y)\ge1.                                               \tag{11}
$$

These bounds are uniform, including at atoms.

## The recurrence proves the local expansion

The Bernoulli-weighted coefficient recurrence of the bivariate
generating identity is

$$
nQ_n(y)=\sum_{s=0}^{n-1}\ \sum_{0\le z<y}
Q_s(z)\mu_{n-s}(y-z).                                     \tag{12}
$$

The inner sum uses $z\in\mathbb Z-\beta s$ and the empty atom at
$(s,z)=(0,0)$. The cutoff is strict because the other positive
factor must have endpoint $y-z>0$.
For $s\ge1$, (1) and unit lattice spacing give

$$
\sum_{0\le z<y}Q_s(z)\le M(1+y)^2s^{-3/2}.                \tag{13}
$$

Multiply (12) by $\sqrt n$. For $s\le n/2$, (4) replaces
$\sqrt n\mu_{n-s}(y-z)$ by
$g\sqrt{n/(n-s)}$, with total error at most
$3D(1+y^2)V_+(y)/n$. Replacing the square-root factor by one
costs at most $2gM(1+y)^2/\sqrt n$, using
$|\sqrt{n/(n-s)}-1|\le\sqrt2s/n$ and (13).

For $n/2<s<n$, (3) and (13) bound the original recurrence terms
by $4JM(1+y)^2/\sqrt n$. The tail of the full potential after
$s>n/2$ is at most $4M(1+y)^2/\sqrt n$; this uses
$\lfloor n/2\rfloor\ge n/3$ and the integral bound for
$\sum s^{-3/2}$. Consequently

$$
\left|n^{3/2}Q_n(y)-gV_+(y)\right|
\le\frac{(6g+4J)M(1+y)^2}{\sqrt n}
+\frac{3D(1+y^2)V_+(y)}n.                                 \tag{14}
$$

Use $V_+(y)\le(1+y)/(\beta v)$ to obtain (2), with
$A=(6g+4J)M$ and $B=3D/(\beta v)$. This derivation is uniform
in the translated-lattice phase and uses no regularity of $V_+$ at
its jumps.

## Consequences and evidence

The [renewal profiles](renewal_profiles.md) sum (2) with the exact
endpoint tilt. They identify the complete phase-dependent excess law,
give its sharp geometric tail, and relate the length and weight profiles
through strict and non-strict versions of the same potential.

The local bound (1), summed after tilting, is a second route to the
sharp aggregate upper bound. It does not replace the separately certified
numerical constants in [effective_bounds.md](effective_bounds.md).
The constants $C,J,D,K,M$ here are proved finite; their numerical
optimization or certification has not been performed.

The common `evidence/main.py` checks the finite record/positive-word
duality, shifted minimum factorization, outer-block bound, and strict
height cutoff by exact arithmetic. The infinite probability estimates
and renewal expansion rest on the arguments above.
