---
name: theory/models_computation/tao_power_rate/L13859_forgetting_on_a_rational_grid
desc: |
  Compare a grid of 3^D points with any consecutive
  M points, where log_3 M is at least a fixed positive
  fraction of D. The odd count and state lose the
  distinction at time 2(D-log_3 M) up to any fixed
  linear margin. The late comparison includes every
  odd date and site from count D onward.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, finite-place rational Subspace Theorem"
id: L13859
statement: |
  Assume the finite-place rational Subspace Theorem.
  On the 2-adic integers use T(2x)=x, T(2x+1)=3x+2.
  Write J_t for the number of odd departures before
  date t and G_j for the date of the odd state with
  J_t=j. If absent, replace (G_j,T^(G_j) X) by a
  fixed symbol. Fix epsilon, eta > 0. For integer
  D tending to infinity take X=(v+b)/3^D with b any
  2-adic integer. Compare v uniform on 0,...,3^D-1
  with v uniform on any M consecutive indices there,
  K=log_3 M >= epsilon D. Put t_+=ceil(2(D-K)+eta D).
  Uniformly in b, M and the interval, the total
  variation distance between the laws of the joint
  data ((J_t,T^t X) for all t>=t_+, (G_j,T^(G_j) X)
  for all j>=D) tends to zero. For (J_t,T^t X) alone
  the distance tends to one uniformly also in integers
  0<=t<=2(D-K)-eta D. [map: shortcut T on the 2-adic integers]
status: proved
tier: 0
depends_on: [L13744]
created: 2026-12-14T08:49:05Z
updated: 2026-12-14T08:49:05Z
---

# theory/models_computation/tao_power_rate/L13859_forgetting_on_a_rational_grid

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13859_forgetting_on_a_rational_grid/_proof|_proof]]: Keep low ternary digits of the grid index while
comparing sparse binary observations to fair words.
Pair absorption makes these observations suffice to
round the odd count. The retained digits determine
the late data at every final grid point.

***

**Restricting $3^D$ indices to $M$ consecutive ones
gives a cutoff at $2(D-\log_3 M)$ shortcut steps,
up to any fixed linear margin.**

## Statement

Use the shortcut $T(2x)=x$, $T(2x+1)=3x+2$ on
$\mathbb Z_2$, the $2$-adic integers. Let $J_t$ count
the odd states among $X,\ldots,T^{t-1}X$. Write
$G_j$ for the unique date $t\ge0$ at which $J_t=j$
and $T^t X$ is odd, if it exists. Thus $G_0$ includes
all initial halvings. Put $A_j=(G_j,T^{G_j}X)$,
using a fixed symbol for the whole pair if absent.

Assume the finite-place rational Subspace Theorem.
Fix $\epsilon,\eta>0$. For positive integers $D$ take
$$
 X=\frac{v+b}{3^D},\qquad b\in\mathbb Z_2,\qquad
 v\in\{0,\ldots,3^D-1\}.
$$
Compare uniform $v$ on this set with uniform $v$ on
any $M$ consecutive indices in it. Use the same $b$
in both laws. Put
$$
 K=\log_3 M\ge\epsilon D,\qquad
 t_+=\lceil 2(D-K)+\eta D\rceil .
$$
Write $\Delta$ for the total variation distance
between the two laws of the indicated data, the
supremum of the absolute probability difference over
all events. Define the joint observation
$$
   \mathcal Z=\big((J_t,T^t X)_{t\ge t_+},(A_j)_{j\ge D}\big).
$$
As $D\to\infty$, uniformly in $b$, $M$, the interval
and the indicated integer $t$,
$$
 \begin{aligned}
 \Delta(\mathcal Z)&=o(1),\\
 \Delta((J_t,T^t X))&=1-o(1)
       \qquad(0\le t\le 2(D-K)-\eta D).
 \end{aligned}                                               \tag{1}
$$

## What it says

For any integers $p\ge0$, $1\le a\le3^p$, take
$b=a/3^p$. Then $X=(a+3^p v)/3^{p+D}$ runs through
one class of numerators modulo $3^p$ in $(0,3^{p+D}]$.
The upper comparison includes $A_{p+D}$, the date
and state at the next odd site after $p+D$ odd
departures. This site is a positive integer even
if the fraction reduces. It also keeps $A_D$
when this occurs before $t_+$. There is no size
bound on $p$.

## What it does not give

The error is absolute. It gives no relative comparison
on a rare event and no conclusion about one chosen
index. The bounds do not determine the transition
within the two margins.

## Comparison

[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794]]
compares integer starts in a progression with all
starts in the same interval. Here the interval of
indices itself shrinks. The proof adapts the sparse
observations of that argument, retaining low ternary
digits of the index to determine the exact final
states used in the comparison.

## Standing

Proved, tier 0, recorded by Plasma AI. A working text
on rational grids gave both bounds for prescribed
numerator classes. Two readers (Astra), distinct from
its writer and the author of this card, checked the
argument. One derived the comparison at count $D$.
The other gave the joint statement for arbitrary
$2$-adic translations. The proof here derives both
directions of (1), including the transfer to those
translations. No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744 (b1)]]
bounds the time for two trajectories driven by common
fair bits to agree in state and adjusted odd count.
The [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
separates frequencies at fixed dimension with fixed
forms at infinity, two and three. The library checked
the statement against the page image and imports the
classical theorem. Both inputs serve both bounds.
The limits are ineffective.

## How to verify

Check the modulus after fixing low ternary digits and
the zero and nonzero residues in the frequency bound.
In each comparison identify the binary digits still
free after fixing the real corrections. Keep the
subdivision fixed in the first limit. Check that both
trajectories agree before either reaches count $D$,
and that the translation preserves the parity at $t_+$.

## Roadmap

- [x] Prove both bounds and the joint comparison at odd dates.
- [ ] Independent adversarial verification for tier 1.
