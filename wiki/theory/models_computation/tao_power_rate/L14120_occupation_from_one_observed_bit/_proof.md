---
name: theory/models_computation/tao_power_rate/L14120_occupation_from_one_observed_bit/_proof
desc: |
  Compare local times along short routes and use
  alternating bits to identify a single edge.
tags: []
sources: []
created: 2026-12-19T13:26:55Z
updated: 2026-12-19T13:26:55Z
---

# theory/models_computation/tao_power_rate/L14120_occupation_from_one_observed_bit/_proof

[[theory/models_computation/tao_power_rate/L14120_occupation_from_one_observed_bit/_index|..]]

***

## 1. Occupation of a fixed site

Write $C$ for a weak component of the shortcut map on all
positive integers and $C_0$ for the component of $X_0$. Put
$\tau(x)$ equal to the first date minimizing $2^{j/128}T^j x$
over $j\ge0$ and $P(x)=T^{\tau(x)}x$. Since $P(x)$ belongs
to the component of $x$, the limiting head law of
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]]
gives natural densities $p_C$ with $\sum_C p_C=1$.

Every $C$ contains an odd $z$ prime to three. Take an odd
departure and remove all factors of two from its image.
The strict arrivals at $z$ belong to $C$ and have positive
density by
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]]
with no digits prescribed beyond oddness. Thus $p_C>0$.
Since two generates the units modulo nine, choose $n\ge1$
with $2^n z\equiv1\pmod9$. Then $(2^n z-1)/3$ is a positive
odd multiple of three reaching $z$. Hence
$$
               d_C=\min\{y\in C:y\equiv3\pmod6\}
$$
exists, and distinct components have distinct minima of this kind.

Let $K$ be the reflected transition matrix, $H=H_{2J}$ and
$\pi_x=1/(Hx)$. We use $\pi(C)$ for the mass of all box
vertices in $C$, even when they lie in different connected
pieces of the box. By partial summation $\pi(C)\to p_C$.
For $L_m(y)=m^{-1}\sum_{i=0}^{m-1}\mathbf1_{\{X_i=y\}}$
and every fixed $d\in C$ we prove under stationarity that
$$
 \frac{L_m(d)}{\pi_d}-\frac{\mathbf1_{\{C_0=C\}}}{p_C}
          \longrightarrow 0\quad\text{in mean square}
 \qquad\left(\liminf_{J\to\infty}\frac{\ln m}{\ln J}\ge1\right).
 \tag{1}
$$

Suppose $x,d$ are joined inside the box by a simple path of
resistance $R$, counting $8y$ per retained arrow $y\to Ty$
in either direction. On vertices put
$f=\mathbf1_{\{d\}}/\pi_d-\mathbf1_{\{x\}}/\pi_x$.
Reversibility gives
$$
 \langle g,(I-K)g\rangle_\pi
   =\frac1H\sum_{y,Ty\le2J}\frac{(g(y)-g(Ty))^2}{8y}.
$$
The off-diagonal row sum is at most $(1+1/2+2)/8$ from
the outgoing arrow and the even and odd predecessors.
Thus $2K-I$ is stochastic and $K$ has spectrum in $[0,1]$.
The kernel of $I-K$ consists of functions constant on each
box piece, so $f$ is orthogonal to it. Write $g$ for the
solution of $(I-K)g=f$ in that orthogonal complement.
At eigenvalue $t<1$ the stationary second moment of a
time average has factor
$m^{-2}\sum_{0\le i,j<m}t^{|i-j|}\le2/(m(1-t))$.
Consequently
$$
 \mathbb E_\pi\left(\frac{L_m(d)}{\pi_d}-\frac{L_m(x)}{\pi_x}\right)^2
 \le \frac2m\langle f,g\rangle_\pi\le\frac{2HR}{m}.
$$
Indeed $\langle f,g\rangle_\pi=g(d)-g(x)$, whose square
is at most $HR\langle g,(I-K)g\rangle_\pi$ by Cauchy
along the path.

Fix $0<\epsilon<p_C/4$. Choose finitely many heads missing
at most $\epsilon$ of the limiting head mass. Keep the
$x\in C$ through $J^{1-\epsilon}$ with a chosen head.
We use the route estimate from
[[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_index|L14115]],
specifically
[[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_proof|§1, (2) of its proof]].
On each octave $(U/2,U]$ with $U$ a power of two from
$1$ to $2J^{1-\epsilon}$, discard starts with $T^j x>U2^{-j/8}$ for some
$k\le j\le\tau(x)$. The cost is $O(Ue^{-ck})$ starts for
an absolute $c>0$, hence $O(e^{-ck})$ in total stationary
mass after summing the octaves. Choose $k$ fixed so this
cost is at most $\epsilon$.

Until the head, the first $k$ labels sum to at most $2^k U$
since $Ty\le2y$, and the remaining labels sum to $O(U)$.
Each chosen head in $C$ joins $d$ by a fixed finite path.
Thus for large $J$ the routes lie inside the box and,
after deleting loops, have resistance $O_{\epsilon,C,d}(J^{1-\epsilon})$.
For the retained set $V$ we have
$\pi(C\setminus V)\le3\epsilon+o(1)$ by partial summation
for the chosen heads and the harmonic mass above $J^{1-\epsilon}$.

Now $HR/m=o(1)$ uniformly on $V$. Averaging the second
moment estimate with weights $\pi_x/\pi(V)$ and using
convexity gives
$$
 \left\|\frac{L_m(d)}{\pi_d}
      -\frac{\sum_{x\in V}L_m(x)}{\pi(V)}\right\|_2=o(1).
$$
The walk stays in its full component. Hence
$\mathbf1_{\{C_0=C\}}-\sum_{x\in V}L_m(x)$ lies in $[0,1]$
and has expectation $\pi(C\setminus V)$ by stationarity.
Its second moment is no larger. Since
$|\pi(V)-p_C|\le3\epsilon+o(1)$, letting $\epsilon$ decrease
proves (1). Conditional on $C_0=C$, which has probability
tending to $p_C>0$, this gives $H L_m(d)\to1/(d p_C)$
in mean square.

## 2. Recovery from alternating words

Keep the length condition of (1). It also holds for
every $n\sim m$ used below. Write $C(x)$ for the full
component of $x$, so $C_0=C(X_0)$.

At the current site $x$ emit zero if $3\mid x$ and one
otherwise. The unordered arithmetic inverse tree through
depth two suffices. A multiple of three has only the
doubling chain, a residue two branches at the root and
a residue one branches at its even child. Read this
tree before restricting the walk to the box.

Put
$$
 \mathcal Y=\{y\ge1:y\equiv3\pmod6\},\qquad
 \mathcal Y_J=\{y\in\mathcal Y:Ty\le2J\}.
$$
By §1 each $C$ has its own $d_C=\min(C\cap\mathcal Y)$.

The only edges across the two output classes are
$y\to z=(3y+1)/2$ for $y\in\mathcal Y_J$. They form
a matching since doubling preserves the bit and $z$
has only one odd predecessor. Thus a word $0(10)^j$,
$j\ge1$, traverses one edge back and forth. With
conductance $1/(8y)$ the probability of one round is
$$
      r_y=K(y,z)K(z,y)=\frac18\frac{z}{8y}
          =\frac{3+1/y}{128},\qquad r_\infty=\frac3{128}.
$$
Given the starting site $y$, the probabilities of $01$
and $0(10)^j$ are $1/8$ and $r_y^j$ on $\mathcal Y_J$,
both zero elsewhere.

Take $q=\lfloor\sqrt{\log_2 J}\rfloor$ and use the same
$n=m-2(q+1)$ starting dates $0\le i<n$ for both words
of orders $j=q,q+1$. Let $A_j$ be the fraction of these
dates starting $0(10)^j$. With $L_n(y)$ the empirical
fraction at $y$ through these dates,
$$
 A_j=\sum_{y\in\mathcal Y_J}r_y^j L_n(y)
                       +O_{L^2}\big(\sqrt{(j+1)/n}\big).
$$
Indeed subtract from each word indicator its conditional
mean given the walk through its starting date. At a
separation of at least $2j$ the first residual is known
by the second starting date, so the two are orthogonal.
Only $O(n(j+1))$ ordered pairs remain and the residuals
are bounded by one.

Condition on $C_0=C$ for a fixed $C$. Its probability
tends to $p_C>0$ by §1, so conditioning costs a bounded
factor in the error. Write $d=d_C$. Eventually $d$ is in
$\mathcal Y_J$. After multiplication by $H/r_d^j$ the
error tends to zero in mean square since $r_d^{-j}=J^{o(1)}$
and $H=O(\ln J)$. The contribution from $y>d$ is at most
$H(r_{d+6}/r_d)^j=o(1)$. The occupation estimate (1)
at $d$ therefore gives, in conditional mean square,
$$
              \frac{H A_j}{r_d^j}\longrightarrow
                       \frac1{d p_C}\qquad(j=q,q+1).
$$

Hence $A_{q+1}/A_q$ tends in probability to $r_d$.
Choose $\widehat d$ minimizing the distance of $r_y$
to this ratio over $y\in\mathcal Y_J$, breaking ties by
the smaller $y$. Each fixed $r_d$ is isolated in the
sequence, so $\widehat d=d$ with conditional probability
tending to one. Use this discrete choice before taking
the power in
$$
             \widehat p=\min\left(1,
                \frac{r_{\widehat d}^q}{\widehat d\,H A_q}
                                    \right).
$$
If $A_q=0$ take $\widehat d=3$ and $\widehat p=0$.
This event has vanishing conditional probability.
Thus $\widehat p$ tends in probability to $p_C$ under
the same conditioning.

Take any finite family of components of total density
at least $1-\epsilon$, possible since $\sum_Cp_C=1$.
The probability of starting outside it is at most
$\epsilon+o(1)$. Summing the conditional conclusions
inside the family and then sending $\epsilon$ to zero
gives
$$
 \Pr(\widehat d\ne d_{C_0})\longrightarrow0,\qquad
 \mathbb E|\widehat p-p_{C_0}|^2\longrightarrow0,
$$
using boundedness for the second assertion.

## 3. A sign test from three short words

Now use $n=m-4$ starting dates $0\le i<n$. Let $F_0$
be eight times the frequency of $01$, and $F_1,F_2$
the frequencies of $010,01010$ on these dates. Set
$$
 \begin{aligned}
 D_i&=F_{i+1}-r_\infty F_i\qquad(i=0,1),\\
 W&=128^2 H\left(D_1-(r_\infty+1/768)D_0\right).
 \end{aligned}
$$
The conditional mean subtraction of §2 gives
$$
 F_i=\sum_{y\in\mathcal Y_J}r_y^i L_n(y)
                        +O_{L^2}(n^{-1/2})\qquad(0\le i\le2).
$$
The factor eight makes this valid also at $i=0$. Since
$r_y-r_\infty=1/(128y)$ and $H/\sqrt n=o(1)$, we obtain
$$
 \begin{aligned}
 H D_i&=\frac H{128}\sum_{y\in\mathcal Y_J}
                  \frac{r_y^i}{y}L_n(y)+o_{L^2}(1),\\
 W&=H\sum_{y\in\mathcal Y_J}
                  \frac{1/y-1/6}{y}L_n(y)+o_{L^2}(1).
 \end{aligned}
$$
At each fixed $y$ use (1). In each sum the terms $y>R$
have total expected absolute contribution at most
$\sum_{y>R}y^{-2}$ by stationarity, since
$H\mathbb E L_n(y)=1/y$ in the box. Conditioning on
any fixed $C_0=C$ again costs a bounded factor. Thus in
conditional $L^1$,
$$
 \begin{aligned}
 H D_i&\longrightarrow\frac1{128p_C}
           \sum_{y\in C\cap\mathcal Y}\frac{r_y^i}{y^2},\\
 W&\longrightarrow w_C=\frac1{p_C}
           \sum_{y\in C\cap\mathcal Y}\frac{1/y-1/6}{y^2}.
 \end{aligned}
$$

The component $C(1)$ contains three since $3$ leads
to five and then eight. Its sum of reciprocal cubes on
$\mathcal Y$ is at least $1/27$, while its sum of
reciprocal squares there is at most
$\sum_{l\ge1}(3l)^{-2}<2/9$. Hence $w_{C(1)}>0$.
In every other component the sum is nonempty and all
its sites satisfy $y\ge9$, so $w_C<0$. Declaring
$C(1)$ precisely when
$$
                  D_1>(r_\infty+1/768)D_0
$$
therefore has error probability tending to zero, first
on each fixed component and then by the finite exhaustion
of §2. The probability of declaring $C(1)$ tends to
$p_{C(1)}$.

For the negative part keep the finite family consisting
of $C(1)$ and the components meeting $\mathcal Y$ through
$R$. Outside this family every nonzero summand for $W$
has $y>R$. Thus the unconditional contribution there to
$\mathbb E\max(0,-W)$ is at most
$\sum_{y>R}y^{-2}+o(1)$ by the same stationary bound.
Inside the family each component contributes in the
limit $p_C\max(0,-w_C)$ by conditional $L^1$ convergence.
Reaching one is constant across each arrow, so it holds
exactly on $C(1)$. Letting $R$ tend to infinity yields
$$
 \lim_{J\to\infty}\mathbb E\max(0,-W)
       =\sum_{\substack{y\in\mathcal Y\\
                        T^i y\ne1\text{ for all }i\ge0}}
                         \frac{1/6-1/y}{y^2}.
$$
This vanishes exactly when every positive site reaches
one, since every other full component would contribute
a strictly positive term.

## 4. Estimating the scalar overlap

Assume the two discovery estimates in the statement.
Stationarity and invariance of $C_0$ along every path
give the same estimate for the second block as for the
first. Add the two fractions and subtract the fraction
for their union. The common fraction therefore differs
in mean square by $o(1)$ from $U_a(p_{C_0})$, where
$$
 U_a(p)=p\left(2G(1/(ap))-G(2/(ap))\right)
       =p\,\mathbb E\left[\mathbf1_{\{vM<2\}}
                         (1-e^{-1/(apvR)})^2\right].
$$
The sum defining $R$ is finite almost surely by the
negative mean log factor. The function is continuous
for positive $p$ by dominated convergence and lies
between zero and $p$. Set $U_a(0)=0$. By uniform
continuity and boundedness on $[0,1]$, replacing the
density by $\widehat p$ from §2 changes this quantity
by $o(1)$ in mean square. Thus $J U_a(\widehat p)$
has expected absolute error $o(J)$ for the count
at each fixed $a$. The rescaled bias tends to zero
with $J$ first and then $a$. No rate uniform in an
increasing $a$ is asserted.
