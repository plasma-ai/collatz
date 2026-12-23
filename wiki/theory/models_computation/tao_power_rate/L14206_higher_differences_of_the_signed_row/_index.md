---
name: theory/models_computation/tao_power_rate/L14206_higher_differences_of_the_signed_row
desc: |
  On the full balanced row, sign each reciprocal by the last
  pair of shortcut departures. A mixture over tilted minima
  approximates the sum with error O(N^(-k-1/2)) after any
  fixed k forward differences. The mixture retains the mass
  of starts missing one. No upper sign bound follows.
tags: []
sources: []
id: L14206
statement: |
  On positive integers put T(2u)=u, T(2u+1)=3u+2. Let J_t(x)
  count odd departures before t, Z_t(x)=2J_t(x)-t, and tau(x)
  be the first t>=0 with T^t x=1, infinite on a miss. For
  integers N>=1 sum (J_(2N)(x)-J_(2N-2)(x)-1)/x over all
  1<=x<=4^N with J_(2N)(x)=N to get D_N. Let P(x) be the site
  at the first minimum of 2^(t/128) T^t x over t>=0. Write rho
  for its limiting law on uniform starts through X as X tends
  to infinity. Put b_z=Z_(tau(z))(z) on hits and infinity on
  misses, c=ln(4/3)/2, H_N=c E_rho erf(b_z/(2 sqrt N)), with
  erf(infinity)=1. For Delta f_N=f_(N+1)-f_N and each fixed
  integer k>=0, Delta^k(D_N-H_N)=O_k(N^(-k-1/2)). Both H_N and
  D_N tend to c times the natural density of misses, which is
  positive if any start misses. The sequence H_N is nonincreasing.
  With mu the miss density, D_N>=c mu-O(N^(-1/2)).
  The positive part of Delta D_N is O(N^(-3/2)) and its sum
  from N onwards is O(N^(-1/2)). The liminf of sqrt(N) D_N
  is finite iff E_rho tau is finite, in which case every start
  hits and tau(x)=o(x) as x tends to infinity. For fixed
  0<p<1, the sum over N>=1 of
  N^(p/2-1) abs(D_N) is finite iff E_rho tau^p is finite.
  Let a(y) be the first minimizing date, F(y)=Z_(a(y))(y)+[y even],
  h(y)=3[y=2 mod 3]/(2y-1)-1/(2y), s_2(y)=J_2(y)-1 and
  beta=sum_(j>=0)(1/(4j+3)-1/(4j+4))-ln(3)/2. In increasing
  order, C=beta+sum_(y>=1) h(y)F(y)
  -sum_(z>=1,P(z)=z)(s_2(z)+F(Tz))/z converges. The limit
  of sqrt(pi N) D_N equals C+c E_rho b, allowing +infinity.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13897]
created: 2026-12-22T23:05:04Z
updated: 2026-12-22T23:13:04Z
---

# theory/models_computation/tao_power_rate/L14206_higher_differences_of_the_signed_row

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14206_higher_differences_of_the_signed_row/_proof|_proof]]: Split the first departure at a finite cutoff. Apply a
differenced fair walk kernel along each orbit and telescope
its Gaussian primitive. Use cancellation modulo three on a
clipped residual to replace starts by tilted minima.

[[theory/models_computation/tao_power_rate/L14206_higher_differences_of_the_signed_row/evidence/_index|evidence/]]: Exact checks of both period means, the last-pair identity
and its two cutoff terms through 16 departures. Coefficient
checks for the walk multiplier through five differences.

***

**The signed reciprocal sum on the full balanced row has a
nonincreasing main term. Each application of the forward
difference gains one power of the row index in the error bound.**

## Statement

On positive integers use $T(2u)=u$, $T(2u+1)=3u+2$. Let
$J_t(x)$ count odd departures at dates $0,\ldots,t-1$,
$Z_t(x)=2J_t(x)-t$ and $s_t(x)=(Z_t(x)-Z_{t-2}(x))/2$
for $t\ge2$. For integers $N\ge1$ put
$$
 \sigma_N(x)=[Z_{2N}(x)=0]s_{2N}(x),\qquad
 D_N=\sum_{1\le x\le4^N}\frac{\sigma_N(x)}x .
$$
On balanced words the last two departures give $+1$ for
$11$, $-1$ for $00$ and zero for either mixed pair.

Let $P(x)$ be the site at the first minimum of $2^{t/128}T^t x$
over integers $t\ge0$. A head is a site $z$ with $P(z)=z$.
Let $\rho$ be the limiting law of $P(x)$ for uniform starts
through $X$ as $X\to\infty$, with mass $\rho_z$ at $z$.
Use $\tau(y)=\inf\{t\ge0\mid T^t y=1\}$,
including time zero. Put $b_y=Z_{\tau(y)}(y)$ when this time
is finite. If $y$ misses one, put $\tau(y)=b_y=+\infty$.
Write
$$
 c=\tfrac12\ln(4/3),\qquad
 \Psi_N(v)=\operatorname{erf}\left(\frac{v}{2\sqrt N}\right),
 \qquad H_N=c\,\mathbb E_{z\sim\rho}\Psi_N(b_z),
$$
where $\Psi_N(+\infty)=1$.

**(1)** For $\Delta f_N=f_{N+1}-f_N$ and each fixed integer
$k\ge0$, as $N\to\infty$,
$$
                  \Delta^k(D_N-H_N)=O_k(N^{-k-1/2}).
$$

**(2)** Let $\mu$ be the natural density of starts missing one.
Then $H_N$ is nonincreasing, $H_N\to c\mu$, $D_N\to c\mu$ and
$\mu>0$ if any start misses. In particular
$$
 D_N\ge c\mu-O(N^{-1/2}),\qquad
 (\Delta D_N)_+=O(N^{-3/2}),\qquad
 \sum_{j\ge N}(\Delta D_j)_+=O(N^{-1/2}).
$$
Here $a_+=\max(a,0)$.

**(3)** The following tests use the law of the head, including
misses in the moments.
$$
 \liminf_{N\to\infty}\sqrt N\,D_N<\infty
             \quad\Longleftrightarrow\quad
                  \mathbb E_\rho\tau<\infty .
$$
Finite mean implies that every start hits and $\tau(x)=o(x)$
as $x\to\infty$. For each fixed real $0<p<1$,
$$
 \sum_{N\ge1}N^{p/2-1}|D_N|<\infty
              \quad\Longleftrightarrow\quad
                   \mathbb E_\rho\tau^p<\infty .
$$

**Scaled limit.** Write $a(y)$ for the first minimizing date
and $\mathcal H$ for the set of all heads. Put
$$
 F(y)=Z_{a(y)}(y)+[y\text{ even}],\qquad
 h(y)=\frac{3[y\equiv2\bmod3]}{2y-1}-\frac1{2y},
$$
$$
 \beta=\sum_{j\ge0}\left(\frac1{4j+3}-\frac1{4j+4}\right)
                    -\frac{\ln3}{2},\qquad
 C=\beta+\sum_{y\ge1}h(y)F(y)
       -\sum_{z\in\mathcal H}\frac{s_2(z)+F(Tz)}z .
$$
The sums defining $C$ converge in increasing order, and
$$
 \lim_{N\to\infty}\sqrt{\pi N}\,D_N
        = C+c\,\mathbb E_{z\sim\rho} b_z
          \qquad\text{in }\mathbb R\cup\{+\infty\}.
$$

## What it says

The $11$ and $00$ classes have equal cardinality by parity
coding. The weights $1/x$ retain the order of their starting
addresses. Each missed head contributes its mass times $c$
to the main term at every $N$.
A late hit contributes on a scale set by the square of the
odd excess at first hit, measured from a tilted minimum.
Even a subsequence with $D_N\le0$ would force finite mean
in (3).

## What it does not give

The estimate concerns the whole row. It gives no corresponding
rate on a subinterval of addresses or for $k$ growing with $N$.
The bound on increments in (2) controls increases only.
A positive limiting mass of misses is consistent with (1).

## Comparison

[[theory/models_computation/tao_power_rate/L13783_one_more_parity_bit/_index|L13783]]
tests the next parity after a prescribed count on odd starts.
[[theory/g2_divergence/L14039_signed_sources_and_odd_count_jumps/_index|L14039]]
uses a next parity at two count slopes. Its
[[theory/g2_divergence/L14039_signed_sources_and_odd_count_jumps/_proof|signed source calculation]]
motivates the branch split below. The proof here derives that
split with a last pair inside the balanced word, retaining the
two cutoff terms. It estimates differences of every fixed order
after subtracting the head mixture.
[[theory/g2_divergence/L14054_summable_errors_of_cycle_profiles/_index|L14054]]
also tests head moments, using first crossings of moving product
levels. The passage from a head moment to an individual time
in [[theory/g2_divergence/L14054_summable_errors_of_cycle_profiles/_proof|L14054, Section 6]]
is given here for finite mean using the vanishing of individual
terms of the convergent sum. The tests in (3) use a single
signed row at each $N$.

## Standing

Proved, tier 0, recorded by Plasma AI. The statement and argument
come from a working calculation of the signed balanced row.
A separate reader (Astra), independent of the original writer
and the author of this card, checked the cutoff identity, the
differenced kernel and the passage to heads. The author derives
those steps and the moment tests in the
[[theory/models_computation/tao_power_rate/L14206_higher_differences_of_the_signed_row/_proof|proof]]
from the two inputs below, taken at tier 0 without rederiving
them. No independent verification record or formal proof is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a,b)]]
gives the head law, its mass on heads prime to three and the
density of invariant sets.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1),(2)]]
at modulus three and step one removes the residue constraint
on an odd restart and bounds the signed source on intervals
after the early terms have been removed.

## How to verify

Check the means and the two different image cutoffs in the
proof of (5). In (9) check the walk length changes by two.
In the transfer to heads check where the residual is clipped
before applying the residue estimate. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14206_higher_differences_of_the_signed_row/evidence/main.py
~~~

The [[theory/models_computation/tao_power_rate/L14206_higher_differences_of_the_signed_row/evidence/_index|finite checks]]
cover the identities, period means and multiplier coefficients.
The asymptotic estimates require the proof.

## Roadmap

The missing estimate is $\liminf_N D_N\le0$. By (2) it is
equivalent to every positive start reaching one.
