---
name: theory/models_computation/tao_power_rate/L13860_simultaneous_forgetting_on_a_rational_grid
desc: |
  The late counts, states and odd dates on a fixed
  list of translated grids jointly forget a restriction
  of their common index to an interval. For all small
  integer shifts and powers of three of one input, the
  comparison also keeps a linear number of low bits
  of the index. The error is absolute.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, finite-place rational Subspace Theorem"
id: L13860
statement: |
  Assume the finite-place rational Subspace Theorem.
  On the 2-adic integers use T(2x)=x, T(2x+1)=3x+2.
  Let J_t(y) count odd departures before date t and
  G_j(y) be the date t with J_t(y)=j and T^t y odd.
  Put A_j(y)=(G_j(y),T^(G_j(y)) y), a fixed symbol
  if absent. Fix epsilon, eta > 0. For integer D
  tending to infinity compare v uniform on 0,...,3^D-1
  with v uniform on any M consecutive indices there,
  K=log_3 M >= epsilon D. Put t_+=ceil(2(D-K)+eta D)
  and Z(y,h)=((J_t(y),T^t y) for all t>=t_+,
  A_j(y) for all j>=h). Use the same parameters in
  both samples and one v for all coordinates.
  For fixed n and any bound E_D=o(D) the total
  variation distance for the joint list
  (Z((v+b_i)/3^(D-e_i),D-e_i))_(1<=i<=n) tends
  to zero uniformly in M, the interval, the 2-adic
  integers b_i and the integers 0<=e_i<=E_D.
  For fixed C>0 and 0<lambda<min(epsilon,eta,1)/100
  take X=(v+b)/3^D. The total variation distance
  tends to zero uniformly in M, the interval and
  the 2-adic integer b for the joint data consisting
  of v mod 2^floor(lambda D) and Z(3^a X+c,D-a)
  for all integers 0<=a<=C sqrt(D), |c|<=2^(C sqrt(D)).
  [map: shortcut T on the 2-adic integers]
status: proved
tier: 0
depends_on: [L13744, L13804, L13859]
created: 2026-12-14T08:49:05Z
updated: 2026-12-14T08:49:05Z
---

# theory/models_computation/tao_power_rate/L13860_simultaneous_forgetting_on_a_rational_grid

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13860_simultaneous_forgetting_on_a_rational_grid/_proof|_proof]]: Use one binary word on each interval for the
entire fixed list. Align the affine expressions
at two and three and project one joint test.
For the growing array, reveal low bits and bound
the remaining number of distinct expressions in mean.

***

**One can inspect the late trajectories of an entire
array of starts before choosing which ones to test.**

## Statement

Use the shortcut $T(2x)=x$, $T(2x+1)=3x+2$ on
$\mathbb Z_2$, the $2$-adic integers. Let $J_t(y)$
count odd departures in the first $t$ steps from $y$.
Write $G_j(y)$ for the unique date $t\ge0$ with
$J_t(y)=j$ and $T^t y$ odd, if it exists. This counts
all initial halvings. Put $A_j(y)=(G_j(y),T^{G_j(y)}y)$,
using a fixed symbol for the whole pair if absent.

Assume the finite-place rational Subspace Theorem.
Fix $\epsilon,\eta>0$. For integers $D\to\infty$
compare uniform $v$ on $\{0,\ldots,3^D-1\}$ with
uniform $v$ on any $M$ consecutive indices there.
Use the same parameters in both samples and one $v$
throughout each sample. Write
$$
 \begin{aligned}
 K&=\log_3 M\ge\epsilon D,\qquad
 t_+=\lceil 2(D-K)+\eta D\rceil,\\
 Z(y,h)&=\big((J_t(y),T^t y)_{t\ge t_+},
                       (A_j(y))_{j\ge h}\big).
 \end{aligned}
$$
Let $\Delta$ denote total variation distance between
the two laws of the indicated data, the supremum of
the absolute difference of event probabilities.

**Fixed list.** Fix a positive integer $n$ and a bound
$E_D=o(D)$. Take $b_i\in\mathbb Z_2$ and integers
$0\le e_i\le E_D$ for $1\le i\le n$. Then
$$
 X_i=\frac{v+b_i}{3^{D-e_i}},\qquad
 \Delta\big((Z(X_i,D-e_i))_{1\le i\le n}\big)=o(1).          \tag{1}
$$
The error is uniform in $M$, the interval and all
these $b_i,e_i$.

**Full array.** Fix $C>0$ and
$0<\lambda<\min(\epsilon,\eta,1)/100$. Put
$$
 \begin{aligned}
 X&=(v+b)/3^D,\qquad b\in\mathbb Z_2,\qquad
 \ell=\lfloor\lambda D\rfloor,\\
 \mathcal I_D&=\{(a,c)\in\mathbb Z^2:
            0\le a\le C\sqrt D,\quad |c|\le 2^{C\sqrt D}\}.
 \end{aligned}
$$
Uniformly in $M$, the interval and $b$,
$$
 \Delta\big((v\bmod2^\ell,\,
      (Z(3^aX+c,D-a))_{(a,c)\in\mathcal I_D})\big)=o(1).      \tag{2}
$$

## What it says

The revealed bits determine the first $\ell$ parities
at every start in (2). The comparison includes events
using those words and all the late observations jointly.
It includes an odd date and its state even when that
date falls before $t_+$.

## What it does not give

The distance in (2) controls the conditional errors
on average over the revealed bits. It gives no uniform
bound for each prescribed word or each index. Neither
comparison asserts independence between trajectories.

## Comparison

[[theory/models_computation/tao_power_rate/L13859_forgetting_on_a_rational_grid/_index|L13859]]
gives both time bounds for one start. The upper bound
here uses the same margin for all the starts together.
Even for a fixed list, estimates for the separate
coordinates would leave the joint law undetermined.

## Standing

Proved, tier 0, recorded by Plasma AI. A working text
on simultaneous observations gave both comparisons.
A separate reader (Astra), distinct from the writer
and the author of this card, checked the argument,
including the integral offset between two affine
expressions and the conditioning in (2). The proof
here derives both comparisons using the common bits
throughout. No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13859_forgetting_on_a_rational_grid/_index|L13859]]
supplies the sparse observation estimate and the
projection and rounding arguments adapted in (1).
Its sparse estimate uses the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
with fixed dimension and fixed forms at infinity,
two and three. The library checked the statement
against the page image and imports the classical
theorem. [[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744 (b1)]]
bounds the time for state and adjusted count to agree
on a pair in (1).
[[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|L13804, proof §2]]
bounds the mean number of distinct affine expressions
after the revealed bits in (2). That estimate allows
the use of (1) at a smaller depth.

## How to verify

Check the affine difference at two and three after
fixing the real corrections. Resample each cell once
for the whole list. Check that every comparison ends
before the requested odd count. After revealing bits,
check the lengths and endpoints of both intervals of
quotients and restore the initial count of each start.

## Roadmap

- [x] Prove the joint comparisons (1) and (2).
- [ ] Independent adversarial verification for tier 1.
