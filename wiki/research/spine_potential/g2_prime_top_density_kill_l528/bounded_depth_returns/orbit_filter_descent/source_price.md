---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/source_price
title: "Original-source inverse price and completion descent"
desc: "A fixed ordinary zero-tail counterexample, exact inverse prices, and a finite-source extraction consumer leave the affordable literal-source supplier open."
tags: []
sources: []
created: 2026-10-26T22:40:00Z
updated: 2026-10-26T22:40:00Z
---

# Original-source inverse price and completion descent

***

## Scope and standing

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/_index|whole-target sketch]]
needs an ordinary divergent H2 output descending from one original input.
The identities and the counterexample below are author-recorded. They
repair a proposed termination argument; they do not supply the output.
All computational witnesses are generated and checked from exact
integer constants by the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/evidence/_index|shared evidence]].

## A fixed ordinary zero ternary tail need not terminate

Consider the original input and transformed target

$$
n=1339440543,\qquad T^9(n)=5721399355,\qquad
z=B(T^9(n))=3039493405.
$$

Set $n_0=n$, $M=729\cdot2^{64}$ and
$c=(17/32)P_n(9)M$. The affine target at $n_0+Mu$ is $z+cu$;
$c$ is integral, $M>n$, $z>n$ and $3\nmid z$.
For every positive $z$ prime to three there is $k\in\{3,4,5,6\}$
for which $z'=(2^kz-1)/3$ is integral and prime to three. Choose the
parity of $k$ to obtain divisibility by three. Among two such exponents
spaced by two, at most one also gives $2^kz\equiv1\pmod9$.
The new ancestor is reached by $k-1$ inverse even steps and one inverse
odd step, and $z'>z>n$.

Each block multiplies $c/M$ by $2^k/3>1$. An odd inverse is uniform
while $3\mid c$, removing one factor of three. Once $3\nmid c$, the
ternary refinement digit is

$$
u=(2-z_{\rm even})c_{\rm even}^{-1}\pmod3=0,
$$

because the actual endpoint is already $2\pmod3$. Then $M$ triples
and $n_0$ remains exactly the same ordinary $n$. All later selected
original ternary digits are zero, while the inverse branch continues
forever and its source price grows. Thus raw fixed-zero-tail
well-foundedness is false. The construction works for any positive
target prime to three. An inverse chain above this convergent finite
fixture is not a divergent forward orbit.

The evidence checks eighty literal blocks, including sixty-seven zero
refinements after the initial thirteen factors of three. The infinite
construction above, not that finite count, supplies nontermination.

## Price and the carry credit

For an input $x_t=T^t(n)$, let $P_n(t)=3^{O_n(t)}/2^t$ and
$\kappa_t=x_t/P_n(t)$. Suppose $K=\sup_t\kappa_t<\infty$.
At an integral $B$ target put
$z_t=(17x_t-c_d)/32$, with $c_2=75,c_3=55$.
If an ordinary positive ancestor $m$ reaches $z_t$ by a word of length
$\ell$ and odd count $a$, the inverse formula is

$$
m=Rz_t-D,\qquad R=2^\ell/3^a,\quad D\ge0.
$$

The nonnegative $D$ is the positive forward carry divided by $3^a$.
Hence, with $\lambda=(17/32)P_n(t)R$ and
$J=Rc_d/32+D>0$,

$$
m=\lambda\kappa_t-J<\lambda K.
$$

Thus $\lambda\le n/K$ suffices for ordinary descent. The exact
criterion is $\lambda\kappa_t<n+J$; discarding $J$ can lose a
successful ancestor. For example $B(59)=29=T(58)$ and
$58=(17/16)59-75/16<59$, although its price is $17/16>1$.
This is a finite arithmetic counterexample to necessity, not an entire
D23 input or a counterexample to a least-seed theorem.

On an **entire** unit-gap D23 future,
[[theory/g2_divergence/L4500_restricted_return_phase_descent/_index|the literal B recoding]]
has slope $17/32$, bounded phase offsets, and the same cumulative
lengths and odd counts at return boundaries. Its output has finite
completion and

$$
\kappa(z_t)=\frac{17}{32}P_n(t)\kappa(n),\qquad
\lambda=\frac{\kappa(m)}{\kappa(n)}.
$$

The price of one ancestor does not fall when it is read at later targets
on the same transformed orbit. Later targets can reveal new ancestors.
The whole-tail hypothesis is essential to the completed-coordinate
identity. The ten exact later-target checks retain the same original
integer and the same source
$m=(139264n-270459)/177147$; they prove only the corresponding finite
multiplier and shifted-coordinate identities.

## Expensive excursions cannot be discarded

[[theory/g2_divergence/L4515_inverse_price_telescope/_index|The inverse-price theorem]]
provides the exact all-step potential
$\Phi(z,\lambda)=(4z+1)/\lambda$. Its sum of reciprocal prices
bounds the number of affordable vertices along a branch, even when the
branch leaves and returns to the affordable region. It gives no bound
on the duration of those excursions and no existence of a cheap branch.

The actual paid pair $n=1339440543$, $m=1053000319$ illustrates why
a small pathwise cutoff is not lossless. The inverse of its literal
twenty-seven-bit word starts at price $37179/16384$, peaks at $51/2$
at integer $34155733832$, and ends at $139264/177147<1$.
Both this word and the zero-digit branch are replayed in the evidence.
Neither is a certificate of arbitrary-prefix coverage.

## Choosing a minimum completed height

For a positive orbit the shifted coordinate
$K_n(t)=(T^t(n)+1)/P_n(t)$ is nondecreasing and starts at $n+1$.
For an ordinary divergent orbit with finite completion it converges to
the same $\kappa(n)$ as $T^t(n)/P_n(t)$.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/real_completion|ordinary finite-completion argument]]
uses the retained tier-0 reciprocal-floor conclusion of
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683]]; no new
standing for that premise is asserted here.

If divergent H2 sources exist and have finite completion, their
$\kappa$ values have a global minimum: below the value of any member,
there are finitely many possible ordinary integers since
$n+1\le\kappa(n)$. For such a minimum source, an actual predecessor
of an entire B tail with **any** $\lambda<1$ gives a contradiction,
without needing $m<n$. Also every forward multiplier of a minimum
completion source is at least one, because a forward iterate is another
member and $\kappa(T^t(n))=P_n(t)\kappa(n)$.

A useful finite-source consumer does not require choosing $m$ in advance.
Suppose $t_j\to\infty$ are input cuts, $y_j$ are positive integer
local endpoints with slopes $a_j>0$ and initial gaps
$y_j+1-a_j(x_{t_j}+1)\le0$. Let an actual ancestor $m_j$ reach $y_j$
at an output clock $r_j\to\infty$. Assume

$$
C_j=\frac{a_jP_n(t_j)}{P_{m_j}(r_j)}\le\theta<1
$$

and, separately, that the **full future depth envelope** of the actual
output at each cut is bounded by a common $W$:
$D_{m_j}(r_j)=\max_{h\ge0}(3d_{r_j+h}-2h)\le W$.
Then L4515 gives

$$
m_j+1\le K_{m_j}(r_j)\le C_jK_n(t_j)\le\theta\kappa(n).
$$

The ordinary sources belong to a finite set. One $m$ occurs on an
infinite subsequence, with output clocks still cofinal. Monotonicity
bounds its whole shifted completion, which excludes an eventual positive
cycle: such a cycle has multiplier below one, from its positive affine
carry, and would make $K_m$ unbounded. A bounded subsequence in an
ordinary integer orbit would force a repeated state, so the output
diverges. The cofinal envelope bound gives H2 by
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|the depth-envelope characterization]].
Finally $\kappa(m)\le\theta\kappa(n)$ contradicts minimum completion.

This consumer assumes a bound on the full envelopes. A finite local
window supplies that bound only through a separate valid horizon
theorem. Merely observing a long finite output prefix is insufficient.

An affine fit is not necessary for this extraction. Equivalently, it
suffices to supply actual integer endpoints $y_j=T^{r_j}(m_j)$ with
$D(y_j)\le W$ and

$$
\frac{y_j+1}{P_{m_j}(r_j)}\le\theta K_n(t_j),\qquad\theta<1.
$$

The same ordinary finite set and monotonicity argument applies. One may
require $r_j\to\infty$ directly, or require $y_j\to\infty$;
after extracting a fixed source, growing endpoints force cofinal output
times. This direct full-depth interface is separate from any sufficient
criterion using gap ratios. Formally choosing
$a_j=(y_j+1)/(x_{t_j}+1)$ gives starting gap zero and recovers the
earlier scalar payment, but imposes no condition on later affine gaps.

At a local endpoint the inverse bank begins at
$\lambda_0=a_jP_n(t_j)$, its final price is exactly $C_j$, and
$\Phi(y_j,\lambda_0)<4K_n(t_j)$. Hence fewer than
$4\theta\kappa(n)$ new vertices on any one inverse branch can be
affordable. The count does not supply one of them.

## Finite test and the remaining supplier

The evidence tests whether dropping $m<n$ immediately adds a finite
B-prefix witness. For odd $n<100000$ with $n\not\equiv2\pmod3$,
inspect at most the first 300 input steps, stopping before the first
$P_n(t)<1$, and retain entries with three literal D23 returns.
There are 1515 target instances. If $\lambda<1$, the exact carry
identity confines any candidate with $m\ge n$ to
$n\le m<x_t/P_n(t)$. The resulting 1590 candidate instances are
followed until a repeated state, with no exhausted orbit limit. No
candidate has price below one. This covers all inverse depths for these
selected finite targets; it does not classify other inputs or general
local windows. Later occurrences of a target on a positive cycle have
higher inverse price than its first occurrence.

**Open link.** At cofinally many actual input pd cuts, jointly supply
ordinary local endpoints with full future envelope control and an
actual inverse branch with final price below one fixed $\theta<1$.
Varying the source is permitted under the finite-set bound. The
alternative ordinary-minimum route still asks for the exact inequality
$\lambda\kappa_t-J<n$. The raw ternary tail, a branchwise visit
budget, and unrestricted delay of input cuts do not supply either one.
The next constructive test keeps the exact carries and ordinary source
sublevel while allowing excursions and later targets; its basic finite
candidate and paid-excursion tests above are already available.

The positive carry sign fails for $3x-1$: its positive cycle has inverse
identity $5=(8/9)5+5/9$. For $5x+1$ a positive inverse-price potential
still exists, but the B recoding does not have the positive contracting
leading component used here. These conditional bounds alone exclude
neither cousin's behavior.
