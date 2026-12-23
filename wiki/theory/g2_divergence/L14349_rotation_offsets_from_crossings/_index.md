---
name: theory/g2_divergence/L14349_rotation_offsets_from_crossings
desc: |
  Under sublinear upward variation on a fixed escape the counts of
  upward crossings at all translated binary log cuts recover the
  joint law of phases, odd gaps and fixed residues. Every offset
  law occurs after sparse swaps of outputs at odd inputs. These
  swaps change the exact odd landing.
tags: []
sources: []
id: L14349
statement: |
  Use T(x)=x/2 for even x and (3x+1)/2 for odd x on positive
  integers. On one escape from an odd start let x_i be successive
  odd sites, g_i the intervening shortcut durations, A_i their
  partial sums from A_0=0, H_i=log_2 x_i, phi_i=H_i mod 1,
  theta=log_2 3, b=2-theta. Let P_t maximize the sum of
  (J-h/theta-1)_+ over disjoint intervals in the first t
  departures, with J odd inputs in h steps. Let C_N^+(a), C_N^-(a)
  sum the positive and negative parts of the increments of
  floor(H_i-a) over i<N. Then theta P_(A_N)<=C_N^+(a) for every a.
  Along any N tending to infinity, P_(A_N)=o(N) iff the N returns
  split into o(N) consecutive blocks with a cut per block and o(N)
  total upward crossings at those cuts. In this regime every
  subsequential joint limit at a uniform odd departure i<N has
  independent circle variables U,D with U uniform and D of law mu.
  At relative date j in Z the phase is U+D+j theta mod 1 and the
  gap is floor(U+(j+1)theta)-floor(U+j theta). For fixed k,l>=0
  future gaps give residues mod 2^k by reversing the odd steps.
  Past gaps give residues mod 3^l by running them forward.
  Both C_N^+(a)/N and C_N^-(a)/N tend uniformly along this
  subsequence to the convolution of mu with K(u)=min(dist(u,Z),b),
  which determines mu. So does the conditional mean gap given
  phase. For each probability mu a single positive map obtained
  by disjoint swaps of outputs at odd inputs of T preserves every
  odd gap, each one-step parent count by parity and the cycle 1,2. It
  changes O((ln ln X)^4) inputs through X, by x^o(1) at changed
  x tending to infinity, eventually by multiples of every fixed
  modulus. For some c>0 the first floor(c ln x/ln ln x) bits
  agree at all large inputs. From 3 it escapes with the full
  prescribed law and crossing limits, P_t of order t/(ln t)^2,
  eventually only rotation words of each fixed gap length, and
  H_j=H_0+j theta-A_j+sum_(i<j) log_2(1+1/(3x_i)) up to an
  error O(x_j^(-1+o(1))).
  [map: positive shortcut T and sparse modifications]
status: proved
tier: 0
depends_on: [L874, L6000, L14074]
created: 2026-12-23T00:39:27Z
updated: 2026-12-23T02:37:06Z
---

# theory/g2_divergence/L14349_rotation_offsets_from_crossings

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14349_rotation_offsets_from_crossings/_proof|_proof]]: Condition the rotation coding on odd departures and recover the
invariant phase difference by Fourier inversion. A delayed choice
of gaps and congruences across successive blocks permits a sparse
exchange of odd outputs with any prescribed offset distribution.

***

**The crossing counts at translated cuts determine how two
rotations are related on a fixed escape with sublinear variation.**
A sparse permutation of odd outputs can realize any such relation
from a single start.

## Statement

Let $T$ halve positive even integers and send positive odd $x$ to
$(3x+1)/2$. Start at an odd integer $x_0$ and suppose the orbit
tends to infinity. Write $x_i$ for its odd sites in order and put
$$
 g_i=v_2(3x_i+1),\quad A_j=\sum_{i<j}g_i,\quad
 H_i=\log_2 x_i,\quad \phi_i=H_i\bmod1,\quad
 \theta=\log_2 3,\quad b=2-\theta .
$$
Thus $x_j=T^{A_j}x_0$. In the first $t$ shortcut departures
maximize the sum of $(J-h/\theta-1)_+$ over disjoint intervals
to obtain $P_t$. Here $J$ counts the odd inputs in an interval
of length $h$. For real $a$ write
$$
 d_i(a)=\lfloor H_{i+1}-a\rfloor-\lfloor H_i-a\rfloor,\qquad
 C_N^\pm(a)=\sum_{i=0}^{N-1}(\pm d_i(a))_+ .
$$
These counts include every level traversed on a long drop.

For every $a$ one has $\theta P_{A_N}\le C_N^+(a)$. Along any
sequence of $N\to\infty$, the condition $P_{A_N}=o(N)$ is
equivalent to a partition into $o(N)$ consecutive blocks of returns
with $o(N)$ total upward crossings using one cut per block.
Evaluate both ends of each return at its block's cut.

**Joint law.** Assume this condition. Sample $i$ uniformly among
$0,\ldots,N-1$ and observe phases, gaps and residues at fixed
integer offsets from $i$. Discard missing initial entries when
observing a finite window. Every subsequential limiting law uses
independent $U,D$ on $\mathbb R/\mathbb Z$, with $U$ uniform and
$D$ of some probability law $\mu$. Taking $0\le U<1$, the phase
and gap at relative date $j\in\mathbb Z$ are
$$
 \phi(j)=U+D+j\theta\bmod1,\qquad
 g(j)=\lfloor U+(j+1)\theta\rfloor-\lfloor U+j\theta\rfloor .       \tag{1}
$$
For any fixed $k,\ell\ge0$, the residue modulo $2^k3^\ell$ is a
function of $U$. For its binary part work backwards over $k$
future gaps by $x=(2^g y-1)/3$ from an odd terminal value. For its
ternary part work forwards over $\ell$ past gaps by $y=(3x+1)/2^g$
from any initial value.

On the same subsequence both signs satisfy, uniformly in $a$,
$$
 \frac{C_N^\pm(a)}N\longrightarrow
 \int K(a-u)\,d\mu(u),\qquad
 K(v)=\min(\operatorname{dist}(v,\mathbb Z),b).                  \tag{2}
$$
The profile in (2) determines $\mu$. The distribution of the
block cuts modulo one, weighted by the fractions of returns in
their blocks, also converges to $\mu$ for any partitions as above.
A second observable determining $\mu$ is the mean of $g(0)$
conditional on $\phi(0)$.

**Sparse changes.** Given any circle probability $\mu$, there is
one map $F$ on the positive integers obtained from $T$ by disjoint
exchanges of outputs at odd inputs. It retains every time from an
odd input to the next odd site, the number of parents of each
parity at every target, and the cycle $1,2$. Through $X$ it differs
from $T$ at $O((\ln\ln X)^4)$ inputs. At changed inputs tending to
infinity, $|F(x)-T(x)|=x^{o(1)}$. Every fixed modulus divides
this difference at all sufficiently large inputs. For some $c>0$
the two maps give the same first $\lfloor c\ln x/\ln\ln x\rfloor$
departure parities at every sufficiently large $x$.

Starting at $3$, the $F$ orbit escapes. It satisfies (1) and (2)
along the full sequence, including the residue law. For each fixed
length, every sufficiently late gap word occurs in the coding
(1). With $P_t$ computed from its own shortcut bits,
$$
 P_t\asymp t/(\ln t)^2,\qquad
 H_j=H_0+j\theta-A_j+\sum_{i<j}\log_2(1+1/(3x_i))
                                  +O(x_j^{-1+o(1)}).             \tag{3}
$$
The sum in (3) converges as $j$ tends to infinity.

## What it says

The next gap is one exactly on $0\le U<b$ in the limiting law.
If $C_N^+(a)=o(N)$ at one fixed cut, the offset equals $a$
almost surely and the limiting profile is $K(\cdot-a)$.
The zero minimum is unique. The flat part is at the maximum.
More generally if the limiting profile at $a$ is at most $u$,
the mass at distance at least $r$ from $a$ is at most $u/r$
for $0<r\le b$. A constant conditional mean gap forces the
real phase to be independent of all fixed gap and residue data.

## What it does not give

No ordinary escape is constructed. At a swap the next odd
integer can differ from the one given by the exact affine
recursion. Agreement of departure bits through a fixed fraction
of the bit length and agreement of higher inverse trees are
not asserted. Fourier inversion here is an identification result
with no uniform error bound at high frequencies.

## Comparison

L874 gives the uniform phase marginal and L14074 gives the
rotation coding of shortcut words. The integral in
[[theory/g2_divergence/L14089_diffraction_and_upward_variation/_index|L14089]]
detects the sublinear variation regime. Formula (2) identifies
the offset within it.
[[theory/models_computation/tao_power_rate/L13873_exact_depth_predecessors/_index|L13873]]
imposes an additional lift identity in its predecessor tests.
[[theory/models_computation/tao_power_rate/L14086_exact_windows_for_preserving_mergers/_index|L14086]]
preserves equal-date meeting tests in a growing range.
The exchanges here prescribe the entire limiting law while
preserving the individual gaps and one-step counts.

## Standing

Author-recorded at tier 0. Two Astra readers, independent of
the writers of the working arguments and of the card author,
checked the rotation law, inversion and sparse construction.
The card author derived the proof here, including the cut
partition criterion. The cited inputs are used at their
recorded standing. No independent verification record is filed.

**Dependency roles.**
[[theory/g2_divergence/L874_divergent_orbit_positional_sparsity/_index|L874(a)]]
gives equidistribution at odd sites.
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]]
bounds the sum of logarithmic corrections on a distinct path.
The proof of
[[theory/g2_divergence/L14074_upward_variation_from_individual_states/_index|L14074]]
gives the shortcut word law along the selected horizons.
All three are tier 0. The construction uses none of them.

## How to verify

Read the [proof](_proof.md). Check the conditional phase at an
odd date, the orientation of the crossing arc and the nonzero
Fourier multipliers. In the construction check how many gaps
are available before each new choice and why the same error
bound holds at both exchanged inputs.

## Roadmap

A restriction on the offset for the ordinary rule must use
information beyond the properties preserved by these swaps.
