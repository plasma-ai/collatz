---
name: theory/g1_tower/L12237_modular_value_dual_price/_proof
desc: "Complete author proof and exact scope of L12237."
created: 2026-10-29T20:50:00Z
updated: 2026-10-29T20:50:00Z
---

# theory/g1_tower/L12237_modular_value_dual_price/_proof

***

## The entire value-residue fiber

Let $\Lambda$ have rank $r\ge1$ in its Euclidean span $V$ and let
$f(v)=\langle\ell,v\rangle$ with $f(\Lambda)=\delta\mathbb Z$,
$\delta>0$. The covector $\ell$ is taken in $V$. Choose $u\in\Lambda$
with $f(u)=\delta$. For $m\ge2$ set

$$
\Lambda_m=\{v\in\Lambda:f(v)\in m\delta\mathbb Z\},\qquad
\lambda=\ell/(m\delta),\qquad\Gamma=\Lambda^*.
$$

The map $f/\delta$ modulo $m$ is onto, so $[\Lambda:\Lambda_m]=m$.
Every vector in $\Gamma+\mathbb Z\lambda$ pairs integrally with
$\Lambda_m$. Also $\lambda$ has exact order $m$ modulo $\Gamma$,
as follows by pairing with $u$. The index equality for dual lattices
therefore proves

$$
\Lambda_m^*=\Gamma+\mathbb Z\lambda.
$$

The coset $au+\Lambda_m$, $1\le a<m$, is precisely the full fiber
$f\equiv a\delta\pmod {m\delta}$. It allows every head and every
original polynomial in that residue. Its phase order is
$m/\gcd(a,m)$, and its perpendicular part is zero because
$\Lambda_m$ has the same real span as $\Lambda$.

For $y=\gamma+t\lambda$ the phase on $au$ is $ta/m$ modulo one.
Within that dual coset the least norm is
$\operatorname{dist}(t\lambda,\Gamma)$. Hence its complete pointwise
price, with zero numerator terms interpreted as zero, is

$$
\nu_a=\max_{1\le t<m}
 \frac{\operatorname{dist}(ta/m,\mathbb Z)}
      {\operatorname{dist}(t\lambda,\Gamma)}.
$$

All nonzero residues $t$ have positive denominator. Applying
[[theory/g1_tower/L11763_pointwise_dual_price/_index|L11763, proved pointwise Gaussian transference]]
to this full-rank affine fiber gives

$$
\nu_a\le\min_{v\in au+\Lambda_m}\|v\|_2
       <\sqrt{2\pi}\,r\nu_a.
$$

For parity, $m=2,a=1$, only one nontrivial dual coset remains:

$$
\nu_1=\frac1{2d},\qquad
 d=\operatorname{dist}(\ell/(2\delta),\Gamma).
$$

A weighted coefficient lattice uses $\Lambda=WK_N$, where the positive
diagonal entries of $W$ are the complete coefficient weights. Its
$\ell^1$ price is between the Euclidean price and $\sqrt M$ times that
price, with $M$ ambient coefficient coordinates. A binary phase has
removed an odd phase denominator, not its metric price.

## Whole-block dual projection

Use common final caps and common weights, and let
$K_1=\ker(r|K_0)$ be the complete new contact kernel.
Its inclusion in $K_0$ is primitive: $K_0/K_1$ is isomorphic to a
subgroup of a torsion-free row group. The same holds after weighting.
Let $P:V_0\to V_1$ be orthogonal projection.

A primitive sublattice is a direct summand as an abelian group, so every
integer functional on $\Lambda_1$ extends to $\Lambda_0$. Projection
realizes restriction of Euclidean covectors, proving

$$
\Gamma_1=P\Gamma_0,\qquad \ell_1=P\ell_0.
$$

If $f(\Lambda_i)=\delta_i\mathbb Z\ne0$, write
$h=\delta_1/\delta_0\in\mathbb Z_{>0}$. The parity covectors obey

$$
\lambda_1=h^{-1}P\lambda_0,\qquad
 d_1=\operatorname{dist}(\lambda_0/h,
                   \Gamma_0+(V_0\cap V_1^\perp)).
$$

This retains the full incoming dual lattice and the complete discarded
real subspace. It cannot be reconstructed from $h$ alone.
When $h$ is even, the old parity character restricts to zero on
$\Lambda_1$, whereas the newly normalized parity is nonzero. Thus the
formula handles a genuinely changed selected character.

## Exact C63 price jump

For the literal start $x=62$, let $C=63$ and
$G=(1+F)/(1-z)$. Take degree six, caps $6+j$, and

$$
E(S)(X)=\sum_{j=0}^6 3^{6+j}S_j(2/3)(1-X)^j,\qquad
w_{j,h}=2^h3^{6+j-h}64^j.
$$

At orders $63$ and $64$, the full value generator is $\delta=2^{87}$.
At each cut allow **every** coefficient vector with odd
$f(S)/\delta$. The retained incoming vector has weighted $\ell^1$
price $U<2^{128}$. The outgoing dual witness $y$ is given as a rational
vector in the evidence inputs. Reconstructing every outgoing kernel
basis vector $v$ checks exactly

$$
\langle y,Wv\rangle-f(v)/(2\delta)\in\mathbb Z.
$$

Consequently every outgoing odd-value vector has
$|\langle y,Wv\rangle|\ge1/2$ and price at least
$L=1/(2\|y\|_2)$. The retained rational inequalities are

$$
L^2>2^{276},\qquad L^2>2^{22}U^2.
$$

The after minimum is therefore more than $2^{11}$ times the before
minimum. This is a lower bound for the entire changed parity class,
not just a prescribed head or polynomial. It requires only one checked
dual witness, not an assertion of optimal CVP enumeration.

The source is an ordinary positive integer in its eventual cycle, not
an H1 orbit. The example refutes control of this price by unchanged
value conductor and phase order alone. It supplies no counterexample
to an estimate that additionally uses the full H1 literal-source law.

The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/blocked_phases/evidence/_index|exact evidence entry point]] reconstructs every finite
input used above and checks the retained witness coordinates.
