---
name: theory/models_computation/pair_trace/L7791_six_weight_rate_equivalence/_proof
desc: "Proof of L7791 with the exact quantifiers and source qualifications retained."
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:20:00Z
---

# theory/models_computation/pair_trace/L7791_six_weight_rate_equivalence/_proof

Put $\alpha=\log_3 6$ and write $x_n=T^n(m)$,
$\lambda_n=3^{o_n}/2^n$, $\theta_n=x_n/\lambda_n$.
Every normalized source term equals
$$
\phi(\lambda_n/U,\theta_n/j),\qquad
\phi(u,t)=u^\alpha(1-ut)_+.
$$
Positive carry gives $\theta_n\ge m$. Maximizing $v^\alpha(1-v)$ gives
$c_\alpha=\alpha^\alpha/(\alpha+1)^{\alpha+1}$ and hence
$$
0\le N_n(h)\le c_\alpha j^\alpha
 \sum_{m\ge1}m^{-\alpha}
 \le \frac{c_\alpha\alpha}{\alpha-1}j^\alpha. \tag{1}
$$
The strict tail constants are proved in
[[theory/models_computation/pair_trace/L7787_six_weight_source_tail/_index|L7787]].

## A divergent source forces the critical profile

A divergent integer orbit is injective. The
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|finite-prefix reciprocal bound]]
gives, on each nonrepeating prefix,
$\sum 1/x_u\le K$, where $K=8/(1-2^{-1/40})$. The exact product identity
$$
\theta_n=m\prod_{\substack{u<n\\x_u\ {\rm odd}}}
 \left(1+\frac1{3x_u}\right)
\le m e^{K/3}
$$
therefore bounds $\theta_n$ on a divergent orbit, while
$\lambda_n=x_n/\theta_n\longrightarrow\infty$.

Choose an integer $C\ge\theta_n$ uniformly on that orbit. Set
$L=\lfloor\log_2\lambda_n\rfloor$ and take $L\ge\max(4,8C)$.
Let $\kappa$ be the largest integer with $3^\kappa\le L/(4C)$,
and put $h=o_n-\kappa$. Since $L\le o_n\log_2 3\le3^{o_n}$,
$\kappa\le o_n$, so this is a permissible height. Its window satisfies
$$
L/2\le j\le L+1,\qquad
3^\kappa\theta_n\le L/4\le j/2,\qquad
3^\kappa>L/(12C)\ge j/(24C).
$$
Here $j\ge L-\log_2 L\ge L/2$, and $U>1$. Thus this one source contributes
$$
N_n(h)\ge \tfrac12 6^\kappa
>\tfrac12\left(\frac{j}{24C}\right)^\alpha. \tag{2}
$$
The associated $j$ tends to infinity. A uniform $o(j^\alpha)$ bound
contradicts (2). This direction uses L6000 at its recorded author standing.

## Bounded orbits give the uniform little-o bound

If an orbit is unbounded, it cannot repeat; an injective sequence of
positive integers eventually leaves every finite set, so tends to infinity.
Consequently no divergence implies boundedness of every orbit.
Write $B_m=\sup_n x_n(m)<\infty$. Then
$\lambda_n(m)\le B_m/m$.

For each fixed $m$, its contribution divided by $j^\alpha$ is bounded by
$c_\alpha m^{-\alpha}$, uniformly in all windows. Its unnormalized
contribution is at most
$(B_m/m)^\alpha 2^{\alpha(1-j)}$, uniformly in the horizon, because
$U>2^{j-1}$. Split the source sum at a fixed integer $M$. The finite part
therefore tends to zero after division by $j^\alpha$, while the remaining
part is at most $c_\alpha\sum_{m>M}m^{-\alpha}$. Let first $j$, then $M$,
tend to infinity. This proves the uniform little-o statement without
assuming L6000 in this direction. A positive function $\omega(j)\to\infty$
with $N_n(h)\le j^\alpha/\omega(j)$ is an equivalent formulation.

## Power budgets imply excursion rates

Assume $N_n(h)\le Cj^\beta$, where $C>0$ and $0\le\beta<\alpha$.
Let $L=\log_2\lambda_n(m)$ and choose $\kappa\ge0$ minimal with
$6^\kappa>2C(L+1)^\beta$. For sufficiently large $L$,
$$
3^\kappa\le3\bigl(2C(L+1)^\beta\bigr)^{1/\alpha}
 \le3\bigl(2^{1+\beta}CL^\beta\bigr)^{1/\alpha},
\qquad \kappa\log_2 3\le L/2. \tag{3}
$$
For $\beta>0$ the possible $\kappa=0$ exception is absorbed by requiring
$2C(L+1)^\beta\ge1/6$. For $\beta=0$, a feasible budget has
$C\ge47/162$ from the literal window $(n,h)=(2,2)$, which also implies
the needed inequality. That value follows by the four endpoint
progressions $(1,1,0),(1,3,1),(2,3,1),(8,9,2)$ at $R=9/2$:
$K_2(R)=47$ and $R6^2=162$.

The height $h=o_n-\kappa$ is nonnegative by (3), and its scale satisfies
$L/2\le j\le L+1$. If $3^\kappa\theta_n\le j/2$, this source alone
contributes at least $6^\kappa/2>C(L+1)^\beta\ge Cj^\beta$, a contradiction.
It follows that
$$
\theta_n>\frac{j}{2\,3^\kappa}
\ge\frac{L^{1-\beta/\alpha}}{
 12(2^{1+\beta}C)^{1/\alpha}}.
$$
This proves the claimed coefficient bound, with a finite threshold
$L_0(C,\beta)$ covering the excluded values of $L$.

At L6000, every distinct prefix has $\theta_n\le m e^{K/3}$.
Multiplying the coefficient bound by $\theta_n$ gives
$x_n(m)\le\exp(Dm^{\alpha/(\alpha-\beta)})$, after increasing $D$
independently of $m$. If the orbit repeats, all later values occur in
its initial nonrepeating segment. Thus the same excursion bound holds
for every time, not just injective prefixes.

## Excursion rates imply power budgets

Assume $x_n(m)\le m2^{Dm^a}$ for $D,a>0$. Then
$\lambda_n(m)\le2^{Dm^a}$. Put
$M=\lfloor(j/(2D))^{1/a}\rfloor$.
When $M\ge1$, the head contributes at most
$$
M 2^{\alpha(1-j/2)},
$$
which is bounded independently of $j$. If $(j/(2D))^{1/a}\ge2$,
then $M\ge\frac12(j/(2D))^{1/a}$; the source tail is consequently at most
a constant times
$j^{\alpha-(\alpha-1)/a}$ by (1) and the decreasing integral comparison.
The remaining bounded range of $j$ is absorbed into $C_1$.
This proves the claimed $C_1+C_2j^{\alpha-(\alpha-1)/a}$ bound.
If the exponent is negative, it is a constant budget.
In particular, the existence of some subcritical power budget is
equivalent, at the stated L6000 premise in the necessary direction,
to the existence of some stretched-exponential excursion law.
An unspecified constant budget is not identified with the numerical
S6 budget $1/2$.

## A fixed finite set of sources

For a finite nonempty $I$, boundedness of its orbits gives
$$
\sup_{\text{windows of scale }j}N_n^I(h)
 \le |I|\bigl(G_I2^{1-j}\bigr)^\alpha\longrightarrow0,
\qquad G_I=\max_{m\in I}B_m/m.
$$
This also bounds all windows, since the right side is bounded for $j\ge1$.
If a source in $I$ diverges, (2) gives an unbounded restricted sum along
a sequence $j\to\infty$. This proves the fixed-source equivalence at
L6000.

Positive carry also holds for positive rational prescribed paths; it is
not by itself the integrality input. The ordinary integer source lattice,
the integer bounded-or-injective dichotomy, and L6000 on one injective
integer orbit are the integrality used here. No typicality or moving
realizer replaces a fixed source.
