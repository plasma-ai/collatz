---
name: theory/models_computation/tao_power_rate/L14332_joint_mass_after_changing_high_trits
desc: |
  For the same gap series in the reals and at three, the
  scaled mass just above one tends to zero at ternary residue
  one. Changing fewer than 0.0534j high trits can give order j
  at every large depth j. Uniform decay for sublinear changes
  is equivalent to a logarithmic time bound on hits.
tags: []
sources: []
id: L14332
statement: |
  Let g_i be independent with Pr(g_i=g)=2^(-g) for positive
  integers g and put H_i=sum_(l=1)^i g_l. Take U,Z to be
  the real and 3-adic values of the same sum_(i>=1)
  3^(i-1) 2^(-H_i). Fix 0<a<b. For integers j>=1 put
  d=floor(7j/4), r=3^j 2^(-d), and B_j(t)=2^d times the
  probability of Z=t mod 3^j and ar<U-1<=br. For 0<=k<=j
  integral let M_j(k) be the maximum of B_j(t) over residues
  t mod 3^j with t=1 mod 3^(j-k). Then M_j(0) tends to zero.
  For K_j=ceil(267j/5000)-1, both M_j(K_j) and M_j(j) are
  comparable to j at every sufficiently large j, with constants
  depending only on a,b. Moreover M_j(k_j) tends to zero for
  every such sequence k_j=o(j) iff tau(z)=O(log(1+z)) on all
  positive odd integers z with tau(z) finite, where tau is the
  first visit time to one, including time zero, under the odd
  return S(z)=(3z+1)/2^v_2(3z+1). If the time bound fails,
  M_j(k_j) is at least a positive constant times k_j along a
  subsequence with k_j tending to infinity and k_j=o(j).
  [map: odd return S of shortcut T]
status: proved
tier: 0
depends_on: [L13786, L13804, L14148]
created: 2026-12-23T00:47:00Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14332_joint_mass_after_changing_high_trits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14332_joint_mass_after_changing_high_trits/_proof|_proof]]: Invert a gap list and sum by total duration. A simultaneous
merger fixes the binary beginning of many paths. Two inverse
pairs complete them to a common target. Append a strict first
hit to preserve most of the ternary digits.

***

**At each depth $j$, use the same real interval for every residue.
Changing fewer than $0.0534j$ of the high ternary digits can turn
a scaled probability tending to zero into one of order $j$.**

## Statement

Let $g_i$ be independent with $\Pr(g_i=g)=2^{-g}$ for integers
$g\ge1$, and $H_i=\sum_{l=1}^i g_l$. Write $U,Z$ for the
values in $\mathbb R,\mathbb Z_3$ of the same series
$$
                   \sum_{i\ge1}3^{i-1}2^{-H_i}.
$$
Fix $0<a<b$. For integers $j\ge1$ put
$$
 \begin{aligned}
 d&=\lfloor 7j/4\rfloor,\qquad r=3^j2^{-d},\\
 B_j(t)&=2^d\Pr(Z\equiv t\bmod 3^j,\ ar<U-1\le br),\\
 M_j(k)&=\max_{t\bmod 3^j,\ t\equiv1\bmod 3^{j-k}} B_j(t)
                \qquad(0\le k\le j,\ k\text{ integral}).
 \end{aligned}
$$
Set $K_j=\lceil267j/5000\rceil-1$, the largest integer
strictly below $0.0534j$. Then
$$
 M_j(0)\longrightarrow0,\qquad
                 j\ll_{a,b} M_j(K_j)\le M_j(j)\ll_{a,b} j.    \tag{1}
$$
The bounds hold at every sufficiently large $j$.

On positive odd integers put $S(z)=(3z+1)/2^{v_2(3z+1)}$ and
$\tau(z)=\inf\{n\ge0:S^n z=1\}$, allowing infinity. Then
$$
 \begin{aligned}
 &M_j(k_j)\to0\quad\text{for every }0\le k_j\le j
                           \text{ with }k_j=o(j)\\
 &\qquad\Longleftrightarrow\quad
   \tau(z)\ll\log(1+z)\quad\text{uniformly for }\tau(z)<\infty.
 \end{aligned}                                                 \tag{2}
$$
Failure of the time bound gives a subsequence with
$k_j\to\infty$, $k_j=o(j)$ and $M_j(k_j)\gg_{a,b} k_j$.

## What it says

A single ternary class can collect contributions from a linear
number of different total halving counts at the same depth.
The lower bound uses only positive inverse inputs. The upper
bound includes signed ones. The choice of class may depend on
$j$.

## What it does not give

The right side of (2) imposes no deadline on starts that never
reach one. Neither the time bound nor convergence for every
start follows from (1).

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13865_a_floor_test_on_two_values_of_one_series/_index|L13865]]
matches the ternary value to the actual odd floor.
[[theory/models_computation/tao_power_rate/L14195_dispersion_for_the_odd_floor_test/_index|L14195]]
retains that match while varying the real width.
[[theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms/_index|L14157]]
compares the largest ternary probabilities without a real
restriction. Here the maximum is over nearby residues with
the same real restriction throughout.

**The search behind "new".** The search on 2026-12-23 covered
the ledger, theory, research and library pages for trit cells,
altered trits, nearby trits, the odd floor test, real offset
density and $7j/4$. The comparison is with the results above.
No outside literature search was made.

## Standing

Proved, tier 0 on the inputs below. The statement and
construction come from working notes on ternary changes at
one. Two Astra readers separate from the original writer and
this card's author independently checked the construction
and the equivalence. One reconstructed the argument and
identified the constant profile in L14148. The other tested
the rational lifts, clock margins and signed inputs. The card's
author derived (1) and (2) from the stated inputs, which are
used at their recorded standing. No independent verification
record or formal proof is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
supplies the density of the real series with upper and lower
bounds. Equations (1) and (2) of
[[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|L13804]]
supply the binary residue giving simultaneous mergers with
equal adjusted odd counts.
[[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_index|L14148]]
supplies a first hit of one with prescribed duration and count
for the lower bound in (1). Only existence at a constant
profile is needed. This avoids using the stronger path
inequalities of L13848. All three inputs are recorded at tier 0.

## How to verify

In the [[theory/models_computation/tao_power_rate/L14332_joint_mass_after_changing_high_trits/_proof|proof]]
check that reversing the sampled gaps gives the forward
trajectory. In Section 2 check the extra binary digit at the
merger and the sign of the discarded remainder. In Section 3
check how the total duration and the number of guaranteed
trits are determined separately. In Section 4 retain negative
inverse inputs when the integer at the cut is small.

## Roadmap

The comparison leaves the logarithmic bound for successful
starts undecided. Excluding a miss would require information
beyond that bound.
