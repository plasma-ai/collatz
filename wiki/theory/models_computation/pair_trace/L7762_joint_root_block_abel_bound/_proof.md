---
name: theory/models_computation/pair_trace/L7762_joint_root_block_abel_bound/_proof
desc: "A joint root sum, integer evaluations at plus and minus one, ordered telescoping and geometric Jensen prove the conditional bound, with a diagonal compactness passage."
tags: []
sources: []
created: 2026-10-27T14:25:00Z
updated: 2026-10-27T14:44:16Z
---

# theory/models_computation/pair_trace/L7762_joint_root_block_abel_bound/_proof

***

Use the conventions of the [statement](_index.md). Every $B_x$ is a
monic binary polynomial with constant term one. All logarithms other than
$\log_2$ are natural.

## One joint root budget

For any such binary polynomial $B$ and $0<R<1$, factor it over the
complex numbers with constant term one. For each nonzero root $\alpha$,
averaging $\log|1-Re^{it}/\alpha|$ over the circle gives
$\log^+(R/|\alpha|)$. To obtain this identity, expand the logarithm
when $R<|\alpha|$ and integrate its nonconstant Fourier terms. When
$R>|\alpha|$, factor out $R/|\alpha|$ and apply the first case.
The boundary case follows by continuity of the logarithmic integral;
the integral over a shrinking neighborhood of its single logarithmic
singularity tends to zero. Adding these identities yields

$$
\sum_{\alpha:B(\alpha)=0}\log^+(R/|\alpha|)
=\frac1{2\pi}\int_0^{2\pi}\log|B(Re^{it})|\,dt
\le\log\frac1{1-R}.
\tag{J}
$$

The last inequality uses $|B(Re^{it})|\le\sum_{j\ge0}R^j$.
Roots are counted with multiplicity. For each $P\in J$ dividing $B$,
select $\nu_P(B)$ copies of its specified root. Pairwise coprimality
makes the roots selected for distinct $P$ distinct. Hence (J) gives

$$
\log2\sum_{P\in J}w_P\nu_P(B)
\le\log\frac1{1-R}.
\tag{J*}
$$

This is one sum inside one identity. Summing separate upper bounds would
introduce an unnecessary factor-count cost. Only finitely many terms are
nonzero at any $B$, even for a countable bank.

For the finite witnesses, a rational disk with center $z_0$ and radius
$r$ certifies the chosen root by

$$
|P'(z_0)|r>|P(z_0)|+
\sum_{j\ge2}\left|\frac{P^{(j)}(z_0)}{j!}\right|r^j,
\qquad |z_0|+r\le\rho_P<R.
\tag{RD}
$$

On the boundary, the linear term dominates the remaining terms. The
homotopy from the linear polynomial to $P$ never crosses zero there, so
the number of enclosed zeros stays one. Rational upper and lower bounds
for the displayed moduli suffice. A rational weight $w=A/D>0$ is checked
without logarithms by $2^A\le(R/\rho_P)^D$.

## Integer budgets on the unit circle

Let $L=\deg B+1$. By pairwise coprimality, the product
$\prod_{P\in U_+}P^{\nu_P(B)}$ divides $B$ in $\mathbb Z[t]$.
Monicity ensures integer quotients. Evaluation at one shows that the
nonzero integer $B(1)$ is divisible by the selected product of values.
Thus

$$
\sum_{P\in U_+}\nu_P(B)\log|P(1)|
\le\log B(1)\le\log L.
\tag{U+}
$$

Put $e=\nu_{1+t}(B)$ and $C=B/(1+t)^e$. The zero must be removed
before evaluating at minus one:

$$
C(-1)=\frac{B^{(e)}(-1)}{e!}
=\sum_{j=e}^{L-1} b_j\binom je(-1)^{j-e}\ne0.
\tag{D}
$$

Every $P\in U_-$ has $P(-1)\ne0$, so the selected product of its
powers divides $C$. Its nonzero integer evaluation divides $C(-1)$.
Meanwhile
$|C(-1)|\le\sum_j b_j\binom je\le L^{e+1}$. Consequently

$$
\sum_{P\in U_-}\frac{\nu_P(B)\log|P(-1)|}{e+1}
\le\log L.
\tag{U-}
$$

There is no claim with the denominator $e+1$ omitted.

All features are nonnegative. The nonnegative height and valuation
terms can be discarded for a lower bound. The coefficient restrictions,
(J*), (U+) and (U-) therefore imply

$$
F(x)\ge-M\log\frac1{1-R}-\gamma\log L(x)
\qquad(x\in\mathbb Z_{>0}).
\tag{LB}
$$

## Ordered blocks and the Abel bound

For $y_u=x_u+1$, the actual shifted recurrence is

$$
y_{u+1}=\begin{cases}3y_u/2,&x_u\text{ odd},\\
(y_u+1)/2,&x_u\text{ even}.
\end{cases}
$$

In particular $y_u\le(m+1)(3/2)^u$. With
$D_m=1+\log_2(m+1)$ this implies

$$
L(x_u)\le1+\log_2 y_u\le D_m(u+1).
\tag{L}
$$

At a live block endpoint $v=jp<\sigma$, sum the assumed block
inequalities from time zero to $v$. Since $s_0=0$,

$$
s_v+F(x_v)-F(m)\le(1-\gamma)\log(v+1).
$$

Using (LB) and (L), the logarithmic loss pays back exactly $\gamma$:

$$
s_v\le\log(v+1)+F(m)+M\log\frac1{1-R}+\gamma\log D_m.
\tag{E}
$$

For any live time $u$, its preceding block endpoint is live. The at most
$p-1$ remaining edges increase $s$ by at most $(p-1)\log(3/2)$.
Enlarging the resulting constant to the stated nonnegative $C_m$ gives

$$
\mathbf1_{\sigma>u}s_u\le\log(u+1)+C_m
\qquad(u\ge0).
$$

For killed times the left side is zero. No endpoint phase is discarded
in this argument: it starts from $F(m)$ and uses the lower bound on the
actual endpoint potential. Applying concavity of the logarithm to the
geometric weights $(1-z)z^u$ yields

$$
B_m(z)\le(1-z)\sum_{u\ge0}z^u\log(u+1)+C_m
\le\log\left((1-z)\sum_{u\ge0}z^u(u+1)\right)+C_m
=\log\frac1{1-z}+C_m.
$$

## A common bound on finite certificates suffices

Fix the same bank, partition, $R$, root witnesses, weights and $p$ at
every horizon. Suppose coefficients exist for each finite horizon with
one common finite $M$. Extend each finite coefficient list by zero on
unused bank elements. Every scalar coordinate lies in a fixed compact
interval; for a root coordinate this interval is $[-Mw_P,M]$.
A diagonal subsequence over this countable collection converges in
every coordinate.

At a fixed integer only finitely many features are nonzero. Thus every
fixed block inequality passes to the limit, including its two endpoint
values and $\gamma$. All coefficient restrictions are closed. The
limit has (LB) at every positive integer and one potential satisfying
every live block inequality. The preceding argument applies to that
potential.

This passage changes no source, parity word, radius or block length.
A bound $M(H)$ growing with the horizon, or a radius tending to one,
does not satisfy its hypotheses. The proof supplies no such common
bound; that is the missing arithmetic input.

This is an author-recorded proof of the conditional statement. It uses
no external Collatz theorem and establishes no unconditional supplier.
