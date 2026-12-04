---
name: research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/cyclic_selection/source_boundaries/aligned_charts
desc: "Exact eventual transport, finite all-letter components with a sheet switch, and the necessary strict-return condition."
created: 2026-10-29T19:22:28Z
updated: 2026-12-04T02:12:50Z
---

# research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/cyclic_selection/source_boundaries/aligned_charts

***

This page uses the [complete source](_index.md) and aligned transport
$\tau_a$, with exactly $a+8$ binary target steps per canonical block.
Charts have coefficients in $\mathbb Z[1/3]$. Claims here do not classify
arbitrary binary clocks or all $\mathbb Z[1/6]$ charts.

## Exact eventual transition

For a nonconstant chart $H(X)=\lambda X+\mu$, put $u=H(-1)$.
The set $\{\tau_a(H):a\ge0\}$ is finite if and only if the literal unit
shortcut orbit of $u$ reaches $-1$. If it does so after $p$ steps containing
$z$ zero bits, every $a\ge\max(0,p-1)$ has the same output chart.

Indeed the canonical $a$ cylinder satisfies $X\equiv-1\pmod {2^{a+1}}$.
Because both coefficients are 2-adic integers, the first $a+1$ target bits
agree with those of $u$. If the full target word has $l$ ones, its output
slope is $\lambda3^{l-a-4}$. Finitely many output slopes bound the number
$a+8-l$ of zero bits. Hence all initial pieces of the itinerary of $u$ have
a common bound on their zero counts. After the last zero every bit is one.
The all-one 2-adic itinerary is uniquely $-1$: each odd step multiplies
$x+1$ by $3/2$, so indefinite integrality forces $x+1=0$.

Conversely, once $a+1\ge p$, the first $a+1$ target steps send a variable
$X$ to

$$
-1+\frac{\lambda3^{a+1-z}}{2^{a+1}}(X+1).
$$

Writing $Y=P_a(X)$ converts this to

$$
R_H(Y)=\frac{128\lambda}{3^{z+3}}Y-1-\frac\lambda{3^{z+3}}.
$$

Its slope is divisible by 128 in the 2-adic integers. Its next seven bits
are independent of integral $Y$; read them at $Y=0$, and call this word
$S$, with $b$ ones and numerator $C_S$. The exact eventual output is

$$
L(H)=\left(\lambda3^{b-z-3},
\frac{-3^b-3^b\lambda/3^{z+3}+C_S}{128}\right).
$$

Thus an all-letter finite component must have $H(-1)$ in the inverse basin
of $-1$ at every state. At each such state its whole outgoing edge set is
the finite exceptional letters $0,\ldots,p-2$ and the one eventual edge.
This is an infinite-letter reduction, not a finite-padding extrapolation.

For example $H=(59X+20)/27$ reaches $-1$ from $H(-1)=-13/9$ with
bits 110, and $L(H)=H$. But its zero output is $(59X+2)/9$, whose value
at $-1$ follows

$$
-19/3,-9,-13,-19,-28,-14,-7,-10,-5,-7.
$$

Its one output is $(59X-7)/27$ and reaches zero from $-22/9$.
Neither output can belong to a finite aligned all-letter component. The
replay checks the same obstruction for the zero and one outputs of all nine
retained locks. It does not exclude partial components or new seeds.

## Finite closure does not give descent

Let $F(X)=2X$ and $G(X)=2X+1$. Define temporal binary words

$$
b_F(a)=0\,1^a1001101,\qquad b_G(a)=1^a11011000.
$$

Both have $a+8$ bits and $a+4$ ones. For
$C_a=3^{a+4}+2^{a+1}$, composition gives

$$
C_{b_F}=2C_a+2^{a+8},\qquad C_{b_G}=2C_a-3^{a+4}.
$$

These are exactly the coefficient identities
$GP_a=T_{b_F}F$ and $FP_a=T_{b_G}G$. The binary words are literal on
the source cylinder. Every letter swaps the two positive integral charts.
For odd $N$, a source lap swaps them and two laps return. The target has
$2K$ ones, reproducing the original physical period rather than decreasing
it. On the complete coprime 61-block calibration, $K=417$, $E=661$ and
the source denominator has 652 bits. Starting at $2X$, the target is
$2X+1$ after 661 steps and returns after 1322 steps, all 1322 values
distinct. This rational calibration retains its forcing and denominator.

For a finite set and a source word $w$, let $f_w$ be the transport action.
A periodic state may require $r$ source laps. Slope comparison then gives
target totals $rK,rE$, which alone supply no strict decrease. A fixed
state $f_w(H)=H$, with positive nontrivial admitted target, does give the
one-lap descent. A multiple-lap construction instead needs an admitted
strict primitive target. If $g_0=\gcd(K,E)$, its possible strict primitive
totals are

$$
(m,n)=d(K/g_0,E/g_0),\qquad 1\le d<2g_0.
$$

For $g_0=1$ the sole strict clock is already $(K,E)$. The primitive target's
own denominator must be paid; finiteness does not pay it.

## Complete finite tests and their scope

The specified seed family uses

$$
u=-1-\sum_{j=0}^{z-1}2^j(2/3)^{n_j},\quad
0\le z\le6,\quad 0\le n_0\le\cdots\le n_{z-1}\le8.
$$

For each of the 65 values $s=C_S-3^{\#1(S)}$ over seven-bit suffixes,
form $\lambda=(s-128u)/129$, $\mu=\lambda+u$; retain coefficients
in $\mathbb Z[1/3]$, positive slope and $H(131)>2$. There are 7646
seeds. Their exact eventual transitions produce 115 distinct cycles:
100 fixed charts and 15 two-cycles. There are 7493 seeds whose path exits
the inverse basin and none unresolved. Every fixed chart fails an immediate
zero/one basin test.

The 15 two-cycles generate complete all-letter components with sizes
$12,10,8,6,2,2,2,4,2,2,3,2,2,2,2$. Every exceptional and eventual edge
reverses a consistent two-coloring. Thus no odd source word has a one-lap
fixed chart in these components. The replay constructs the closures and
colorings rather than trusting cached graphs. No theorem that all finite
components are bipartite is asserted.

A separate actual-source test takes all 100 fixed charts at every canonical
phase and requires return after exactly $E$ steps with exactly $K$ ones.
There are no hits in 6100 tests on the coprime 61-block word, 17900 on
the square-free 179-block word, and 6100 on the late-defect word. The
retained five-state $U$ component repairs the last source outside this seed
family. The [whole-source companions](run_targets.md) repair all seven
calibrations with coefficients depending on the full $C,D$.

Finally, letterwise uniqueness must stay letterwise. If two fixed charts
conjugate two distinct individual source maps to the same two target maps,
their relative affine map centralizes both. An affine map commuting with a
nonidentity homothety fixes its fixed point. The two source maps have
different fixed points, so the relative map is the identity. For one whole
word, however, $H_t(X)=H(X)+t(DX-C)$ has the same companion equation as
$H$ for every integer $t$. These charts agree at $C/D$ and can differ at
other anchors. The replay checks this with $U$ on the word $3^{51}2^8 04$.
It yields no new target value, but rules out extending that uniqueness
argument to all adaptive whole-word charts.

Standing: author-recorded proofs and exact finite tests, with the stated
clock and coefficient scopes. The [replay](evidence/main.py) is not an
independent review or a proof of a uniform ordinary-source supplier.
