---
name: theory/models_computation/tao_power_rate/L14172_rigidity_of_first_visit_counts/_proof
desc: |
  Cut the paths at a finite set to make all marks constant
  on disjoint branches. Gap endpoints distinguish branches
  and date shifts. Gaussian widths separate clocks even when
  their frequencies agree on a progression.
tags: []
sources: []
created: 2026-12-22T06:14:09Z
updated: 2026-12-22T06:14:09Z
---

# theory/models_computation/tao_power_rate/L14172_rigidity_of_first_visit_counts/_proof

***

For [[theory/models_computation/tao_power_rate/L14172_rigidity_of_first_visit_counts/_index|L14172]]
we use the finite partition of
`paper/parts/p04_backward_tree/conditional_starts.tex`.
Write $P(y)=\{x\ge1:t_y(x)<\infty\}$, including $y$ itself.

## One partition for the whole list

Let $B$ contain exactly the targets and all defects of the marks.
Put
$$
 D=\{T^j z:z\in B,\ j\ge0\}\cap\bigcup_i P(y_i).
$$
In particular $D$ contains every target. On each orbit from $B$
there is either no target, a last visit to the targets, or a
repeated target. In the last case the orbit is finite. Thus $D$
is finite even if some targets are periodic.

Take $\mathcal U=\{u\notin D:Tu\in D\}$. Each site has at most
two predecessors, so $\mathcal U$ is finite. No site of $D$
can reach such a $u$, since $u$ itself reaches a target and
would then belong to $D$. Thus every $x\in P(u)$ first enters
$D$ from $u$.
Conversely any start outside $D$ reaching a target has a last
site before first entry. This gives disjoint sets $P(u)$ covering
exactly these starts. Before entry every site can reach a target,
so no such site is a defect or target. Hence $f_i(x)=f_i(u)$
on $P(u)$ for every $i$.

By [[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
(`theorem_b_densities` (1) in `paper/parts/front_matter/introduction.tex`),
if $3\mid u$ then $P(u)=\{2^k u:k\ge0\}$. If $3\nmid u$,
the natural density $d(u)$ of $P(u)$ exists and is at least
$c_*/u$ for an absolute $c_*>0$. Set aside $D$ and the branches
with $3\mid u$. Together they contain only finitely many sites
prime to three and $O(1+\ln X)$ starts through $X$.

On each remaining branch the cost to $y_i$ when reached is
the cost to $u$ plus $C^c_{y_i}(u)$. Thus for $x\in P(u)$,
$$
 A_{c,N}(x)=\sum_{h\in\mathbb Z}\alpha_{c,u,h}
                      \mathbf1_{\{C^c_u(x)=N+h\}},\qquad
 \alpha_{c,u,h}=
   \sum_{\substack{i:c_i=c,\ u\in P(y_i)\\h_i-C^c_{y_i}(u)=h}}f_i(u).
$$
Only finitely many terms occur. The grouping includes ties
from steps of zero cost. If all coefficients vanish we have
(1), since starts reaching no target contribute zero. Otherwise
keep the clocks with at least one nonzero coefficient.

## Corrections at a branch

Fix $u$ prime to three. For $x\in P(u)$ put $t=t_u(x)$,
$j=J_t(x)$ and
$$
 D_x^{(u)}=\frac{x3^j}{2^tu}
    =\prod_{\substack{0\le i<t\\T^ix\ {\rm odd}}}
            \frac{3T^ix}{3T^ix+1}.
$$
We use the measure assertion of
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]].
As real $X\to\infty$,
$$
 \frac1X\sum_{\substack{x\le X\\x\in P(u)}}\delta_{D_x^{(u)}}
       \ \Longrightarrow\ \mu_u .
$$
The limit is atomless of mass $d(u)$. The closure of all these
corrections is compact and null in $(0,1]$, so for fixed $u$
they all lie in some $[D_*,1]$ with $D_*>0$.

We need the support description for even as well as odd $u$.
As in `arrival_support` (a) of
`paper/parts/p04_backward_tree/arrival_profiles.tex`, we claim
$$
 \operatorname{supp}\mu_u
   =\overline{\{D_x^{(u)}:x\in P(u),\ x\ge u,\ 3\nmid x\}} .
 \tag{3}
$$
For this use `strict_bands_measure` and `strict_size_law` in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.
A strict path to $x$ has $T^\ell n=x$ and $T^{\ell-i}n>2^{i/16}x$
for $1\le i\le\ell$. Its offset is $U=x-3^{J_\ell(n)}2^{-\ell}n$.
For each fixed $3\nmid x$ and $0<\delta\le1/4$, starts of such
paths with $0<U<\delta$ have natural density
$$
 \int_{(0,\delta)}\frac{dB_x(U)}{\kappa(x-U)}>0,\qquad
 \kappa=\gamma\ln2 .
$$
Indeed the strict size law gives this integral for the offset
interval, and the atomless offset measure satisfies
$B_x((0,\delta))\gg\delta$.

Prepend these paths to the visit from a generator $x$ on the
right of (3). All earlier sites exceed $x\ge u$, so this is
still a first visit. The product gives correction
$D_x^{(u)}(1-U/x)$. By weak convergence the closed interval
$[D_x^{(u)}(1-\delta/x),D_x^{(u)}]$ has positive limiting mass.
Letting $\delta$ decrease proves inclusion in the support.

Conversely, apart from the finitely many starts below $u$,
only multiples of three need attention. Write such a visitor as
$2^k n$ with $n$ odd. All sites through $n$ are divisible by
three. The next site $Tn$ is prime to three and visits $u$.
We have
$$
 D_{2^kn}^{(u)}=\frac{3n}{3n+1}D_{Tn}^{(u)} .
$$
For large $n$, $Tn\ge u$, and the distance to the right side
of (3) is at most $1/(3n+1)$. At any fixed positive distance
only bounded $n$ remain, giving $O(1+\ln X)$ starts through
$X$. By weak convergence each open set at distance greater
than a fixed $\epsilon>0$ from that closure has zero limiting
mass. This proves (3).

## The date estimate for a general clock

We derive the uniform estimate needed from `arrival_profile`
in `paper/parts/p04_backward_tree/arrival_profiles.tex`.
Write $\theta=\log_2 3$ and let $\varphi$ be the standard
normal density. For $c=(a,b)$ choose integers $p,q$ with
$ap+bq=1$ and put
$$
 P=b+a(\theta-1),\quad Q=2^P,\quad \omega=p-(\theta-1)q,\quad
 A=\frac{a+b}{2\gamma},\quad \beta=\frac{P}{2\gamma^{3/2}}.
$$
Here $P>0$. Also $\omega/P$ is irrational. Indeed $\theta$
is irrational by unique factorization. If $\omega/P=l$ were
rational, comparing coefficients of $1,\theta-1$ would give
$p=lb$, $q=-la$, contradicting $ap+bq=1$.

For each integer $M\ge0$, the integer solutions of $ae+bj=M$ are
$$
 e=pM-bk,\qquad j=qM+ak,\qquad k\in\mathbb Z .
$$
The inverse coordinate is $k=pj-qe$. As in `profile_lattice`,
$$
 w=e-(\theta-1)j=\omega M-Pk,\qquad
 \frac{M-Aw}{\beta\sqrt w}=\frac{j-e}{\sqrt{w/\gamma}}
 \quad(w>0).
$$
Define $[z]_P=z-P\lfloor z/P\rfloor$ and
$$
 f_P(z)=\frac{P\ln2}{Q-1}2^{[z]_P},\qquad
 \Omega_{u,P}(z)=\int f_P(z+\log_2 d)\,\frac{d\mu_u(d)}{d(u)} .
$$
The profile is bounded, periodic and continuous, since the
finitely many cuts on $[D_*,1]$ have zero mass.

At $e,j\ge0$ let $F_G(e,j)$ sum $G(D_x^{(u)})/x$ over all
first visits to $u$ with these counts, without a size cutoff.
The input `first_arrivals_uniform_row` of
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`
gives, for fixed $u$ as $w\to\infty$,
$$
 \sqrt w\,F_G(e,j)
  =2\kappa\sqrt\gamma\,\varphi\left(\frac{j-e}{\sqrt{w/\gamma}}\right)
       \int G\,d\mu_u+o(1)
$$
uniformly in the counts and tests on $[0,1]$ with a common
bound on supremum norm plus variation. Set inadmissible rows
to zero. When $w>0$ and $M\ge0$, an inadmissible pair has
$j<0$ and $e\ge0$, since $e<0$ would force $j<0$ and $M<0$.
Then $e-j\ge w$ so the estimate still holds.

Put $v=\log_2(X/u)$ and $G_z(d)=d\,\mathbf1_{\{d\le z\}}$.
These tests have uniformly bounded norm. Since
$x/X=2^{w-v}D_x^{(u)}$, exactly
$$
 \frac{\#\{1\le x\le X:C^c_u(x)=M\}}{X}
     =\sum_{k\in\mathbb Z}2^{w-v} F_{G_{2^{v-w}}}(e,j).
$$
There are no contributions for $w>v-\log_2D_*$. Those with
$w<v/2$ total at most $2^{-v/2}$ by the bound on $x/X$.
On the remaining range apply the row estimate and replace
$w^{-1/2}\varphi((M-Aw)/(\beta\sqrt w))$ by its value at $v$.
The derivative in $w$ is $O(1/v)$ there, uniformly in $M$,
since $\varphi(z),\varphi'(z),z\varphi'(z)$ are bounded.
The sum of $2^{w-v}(1+|w-v|)$ over this range is bounded
independently of the lattice translate. Thus the errors total
$o(v^{-1/2})$. Extending the main term below $v/2$ costs
$O(2^{-v/2}/\sqrt v)$.

For fixed $d$ in the integral put $\xi=\omega M-v+\log_2 d$.
The resulting sum is
$$
 \sum_{k\ge\xi/P}2^{\xi-Pk}
   =\begin{cases}
      2^{[\xi]_P}/(Q-1)&\xi\notin P\mathbb Z,\\
      Q/(Q-1)&\xi\in P\mathbb Z .
    \end{cases}
$$
The second case keeps equality at the cutoff and is null in
the integral. Since $2\kappa\sqrt\gamma=P\ln2/\beta$, we have
uniformly over $M\ge0$
$$
 \frac{\#\{1\le x\le X:C^c_u(x)=M\}}X
   =\frac{d(u)}{\beta\sqrt v}
      \varphi\left(\frac{M-Av}{\beta\sqrt v}\right)
         \Omega_{u,P}(\omega M-v)+o(v^{-1/2}).
 \tag{4}
$$

## Distinguishing branches and shifts

Fix the clock and let $u$ range over the remaining branch
roots. We need the independence of the profiles for distinct
pairs $(u,h)$ with $h$ integral. We derive this part of
`conditional_disjoint` in
`paper/parts/p04_backward_tree/conditional_starts.tex`.
On $\mathbb R/P\mathbb Z$ let $\nu_u$ be the law of
$[-\log_2 d]_P$ under $\mu_u/d(u)$. Its support is compact
and null since the logarithm is Lipschitz on $[D_*,1]$.
The profile is the convolution of $f_P$ with $\nu_u$.
The kernel has ordinary derivative $(\ln2)f_P$ away from
zero and a downward jump of size $P\ln2$ there. Thus as
measures on the circle, as in `arrival_support` (c),
$$
 d\Omega_{u,P}=(\ln2)\Omega_{u,P}(z)\,dz-(P\ln2)\,d\nu_u(z).
 \tag{5}
$$

Put $\ell_u(x)=-\log_2D_x^{(u)}$. By (3) the lift of the
support of $\nu_u$ to the line is
$$
 S_u=\overline{\{\ell_u(x)+kP:x\in P(u),\ x\ge u,\ 3\nmid x,\ k\in\mathbb Z\}} .
$$
Indeed the circle support is the continuous image of a compact
support, and a short arc lifts around any representative.

As in `conditional_least_period`, every gap $(r-\delta,r)$
of $S_u$ ends at an actual generator. For $0<\epsilon<\delta$,
choose a generator in $[r,r+\epsilon)$ minimizing $t_u(x)$.
There is one by closure and the gap to the left. If $x\ge2u$
then $Tx\ge u$ is prime to three and reaches $u$ one step
sooner. Also $\ell_u(Tx)\le\ell_u(x)$. Minimality therefore
puts $\ell_u(Tx)+kP$ below $r$, hence at most $r-\delta$.
It follows that
$$
 \delta\le\ell_u(x)-\ell_u(Tx)\le\log_2(1+1/(3x)).
$$
This bounds $x$ independently of $\epsilon$, as does $x<2u$
in the other case. Only finitely many lifts of these starts
meet $[r,r+\delta]$. Letting $\epsilon$ decrease proves attainment.

For a pair $(u,h)$ put $s_{u,h}=\log_2u+\omega h$.
Translating the profile to $\Omega_{u,P}(z+s_{u,h})$
translates the measure in (5) by $-s_{u,h}$. At a right gap
endpoint $r$ of $S_u-s_{u,h}$ there is a start $x\ge u$
prime to three with
$$
 2^r=\frac{2^{t_u(x)}}{3^{J_{t_u(x)}(x)}x}\,
           Q^k 2^{-\omega h}.
$$
Both $Q=2^{b-a}3^a$ and $2^\omega=2^{p+q}3^{-q}$ involve
only powers of two and three. Removing these prime factors
from $2^r$ leaves the reciprocal odd part of $x$. Thus two
representations give starts related by initial halvings.
The larger belongs to both branches, forcing the same $u$.
The halvings before the smaller start stay strictly above $u$,
so the two corrections agree. Then $\omega(h-h')\in P\mathbb Z$
forces $h=h'$ by irrationality.

Consequently
$$
 H_c(z)=\sum_{u,h}\alpha_{c,u,h}\,d(u)\,
                 \Omega_{u,P}(z+\log_2 u+\omega h)
$$
is nonzero for each retained clock. Otherwise (5) would give
a zero combination of the translated probability measures
with the same coefficients $\alpha_{c,u,h}d(u)$. The union
of supports for nonzero coefficients is nonempty, closed
and null. Take a gap in its lift. Its right endpoint ends
a gap in every participating support containing it, hence
belongs to exactly one by the preceding argument. A small
arc there misses the other supports and has positive mass
for this one, contradicting the relation.

## Distinguishing the clocks

Write $P_c,\omega_c,A_c,\beta_c$ for the clock parameters
and put
$$
 L=\log_2 X,\quad G_c(t)=\frac1{\beta_c}\varphi(t/\beta_c),
 \qquad R_X(N)=\frac{\sqrt L}{X}\sum_{1\le x\le X}A_N(x).
$$
Apply (4) on each branch with $v=L-\log_2u$, $M=N+h$.
For $N$ between any two fixed positive multiples of $L$,
$M\ge0$ eventually and
$$
 \frac{M-A_cv}{\sqrt v}=\frac{N-A_cL}{\sqrt L}+O(L^{-1/2}).
$$
The scale ratio tends to one. Both shifts remain in the phase
$\omega_c N-L+\log_2u+\omega_c h$. The discarded starts cost
$O((1+\ln X)\sqrt L/X)$ by boundedness of the marks. Summing
the finitely many estimates gives uniformly in this range
$$
 R_X(N)=\sum_c G_c\left(\frac{N-A_cL}{\sqrt L}\right)
                       H_c(\omega_c N-L)+o(1).
 \tag{6}
$$

Choose one retained clock $c_0=(a_0,b_0)$ and set $s=a_0+b_0$,
$A=s/(2\gamma)$, $t_N=(N-AL)/\sqrt L$. Now fix $I$ and
$r\bmod m$ as in (2). Since $A>0$ and $I$ is bounded, (6)
applies throughout $t_N\in I$ for all large $X$. The terms
with $A_c\ne A$ tend uniformly to zero by Gaussian decay. Among
clocks with $A_c=A$ the widths $\beta_c$ are distinct by
irrationality of $\theta$. Their $G_c$ are independent on $I$.
On a subinterval avoiding zero, change variables to $t^2$.
The exponentials have distinct rates, so successive derivatives
at an interior point give an invertible Vandermonde system.

Take a smooth nonnegative function $\chi$ supported on a
compact subset of $I$ and positive on a subinterval. For
the clocks with $A_c=A$ the matrix with entries
$\int\chi G_cG_{c'}$ is positive definite by this independence.
Thus we can multiply a real linear combination of the $G_c$
by $\chi$ to obtain $\psi$ with
$$
 \int\psi(t)G_c(t)\,dt=\mathbf1_{\{c=c_0\}}\qquad(A_c=A).
$$

Write $P_0=P_{c_0}$ and $\omega_0=\omega_{c_0}$. We show
$$
 \frac m{\sqrt L}\sum_{N\equiv r\pmod m}
      \psi(t_N)H_{c_0}(\omega_0 N-L)R_X(N)
   \ \longrightarrow\ \frac1{P_0}\int_0^{P_0}H_{c_0}(z)^2\,dz>0 .
 \tag{7}
$$
The strict inequality holds because $H_{c_0}$ is continuous,
real and nonzero. Insert (6) and uniformly approximate the
periodic functions by trigonometric polynomials. The total
approximation error can be made arbitrarily small since the
weights are bounded and only $O(\sqrt L)$ dates occur.

For a product of modes $k,l\in\mathbb Z$ the frequency in $N$
is $\xi=k\omega_0/P_0+l\omega_c/P_c$. If $m\xi\notin\mathbb Z$,
the geometric sums along the progression are bounded independently
of the initial phase. Summation by parts against $\psi(t_N)G_c(t_N)$,
of bounded variation uniformly in $L$, gives $O(1/\sqrt L)$
after scaling. If $m\xi\in\mathbb Z$ the character is constant
on the progression. Its factor of modulus one multiplies a
Riemann sum of mesh $m/\sqrt L$ tending to $\int\psi G_c$.
This vanishes for $c\ne c_0$ even if the factor varies with $X$.
For $c=c_0$ irrationality gives $k+l=0$, so the phases cancel
exactly. The surviving terms give the mean square in (7) on
passing to the uniform limit. These estimates hold for all
initial phases and all translates of the mesh.

By (6), $|R_X(N)|$ is uniformly bounded on $t_N\in I$.
By (7) and boundedness of $\psi H_{c_0}$ the sum of $|R_X(N)|$
there in the chosen class is at least $c_1\sqrt L$ for some
$c_1>0$ and every sufficiently large real $X$. There are at
most $c_2\sqrt L$ dates in that range for a fixed $c_2>0$.
Dates with $|R_X(N)|<c_1/(2c_2)$ supply at most half this
lower bound. The uniform upper bound therefore leaves
$\gg\sqrt L$ dates above or at that threshold. Since
$L=\ln X/\ln2$, this is (2).

Finally (1) bounds every unscaled sum by $O(1+\ln X)$
uniformly in $N$, since each exceptional start contributes
at most $\sum_i\|f_i\|_\infty$ in absolute value. This excludes
(2), proving the dichotomy.
