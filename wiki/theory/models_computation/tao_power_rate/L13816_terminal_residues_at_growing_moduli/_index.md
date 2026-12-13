---
name: theory/models_computation/tao_power_rate/L13816_terminal_residues_at_growing_moduli
desc: |
  A single residue at any growing modulus tests convergence.
  Exactly the positive periodic points retain positive mass
  in their classes. The time spent near several cycles obeys
  a joint bound from the even departures on escape.
tags: []
sources: []
id: L13816
statement: |
  Put T(2x)=x and T(2x+1)=3x+2. For X uniform through 2^b
  on the positive integers put theta=log_2 3, N=floor(b/(1-theta/2))
  and P_b(a)=Pr(T^N X=a mod q_b) for any integers q_b tending to
  infinity. For every fixed positive integer a which is not periodic,
  P_b(a) tends to zero. On each positive cycle C of length l_C,
  odd fraction p_C and basin density d_C, the probabilities differ
  by o(1) and liminf l_C P_b(a) >= d_C/2 > 0 for a in C.
  Let e be the density of escape. For any finite collection of
  distinct cycles with a_C in C,
    limsup sum_C (1-p_C)(2 l_C P_b(a_C)-d_C) <= (1-1/theta)e.
  For c the density entering other cycles than {1,2},
    c/4+(2/theta-1)e/4 <= liminf (1/4-P_b(1))
    <= limsup (1/4-P_b(1)) <= (c+e)/4.
  Hence limsup P_b(1)>=1/4 for one such sequence of moduli
  is equivalent to full convergence. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13782, L13790]
created: 2026-12-13T01:23:10Z
updated: 2026-12-13T01:23:10Z
---

# theory/models_computation/tao_power_rate/L13816_terminal_residues_at_growing_moduli

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13816_terminal_residues_at_growing_moduli/_proof|_proof]]: Nearby visits to a fixed finite set
of residues force the exact ordinary steps. A cyclic sum
averages the stopping threshold at the original observation
date. The remaining lengths count the actual visits.

***

**At the central time, testing one residue suffices even
when the modulus tends to infinity arbitrarily slowly.**

## Statement

Use $T(2x)=x$ and $T(2x+1)=3x+2$ on positive integers.
Let $X$ be uniform through $2^b$ for a positive integer $b$.
Set
$$
 \theta=\log_2 3,\qquad N=\lfloor b/(1-\theta/2)\rfloor,\qquad
 P_b(a)=\Pr(T^N X\equiv a\bmod q_b)
$$
for any sequence of positive integers $q_b\to\infty$.
There is no restriction on its prime factors or rate of growth.

For each fixed positive integer $a$ off cycles, $P_b(a)\to0$.
For each cycle $C$, let $\ell_C$ be its least period,
$p_C$ its fraction of odd sites and $d_C$ the natural density
of its basin. For any $a,a'\in C$,
$$
 P_b(a)-P_b(a')\to0,\qquad
 \liminf_b\ell_C P_b(a)\ge d_C/2>0 .                         \tag{1}
$$
Let $e$ be the density of escaping inputs. For any finite
collection of distinct cycles and choices $a_C\in C$,
$$
 \limsup_b\sum_C(1-p_C)(2\ell_C P_b(a_C)-d_C)
                    \le(1-1/\theta)e .                       \tag{2}
$$
Write $c$ for the density entering cycles other than
$\{1,2\}$. Taking that one cycle in (1) and (2) gives
$$
 \frac c4+\frac{2/\theta-1}{4}e
 \le\liminf_b(1/4-P_b(1))
 \le\limsup_b(1/4-P_b(1))\le\frac{c+e}{4}.                    \tag{3}
$$
A lower bound of $1/4$ for $\limsup_b P_b(1)$ along one
sequence of growing moduli would therefore prove convergence.

## Standing

Proved, tier 0, recorded by Plasma AI.
The comparison covers terminal digit tests, the stopped
walk and periodic points in the ledger, theory, research
and library. [[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]]
supplies the comparison with a fair walk up to a stop.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives the densities and [[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
makes the density of each nonempty component positive.
The new estimate keeps the same paths through repeated
visits at a growing modulus. It leaves open a matching
lower bound on the probability at one.

## How to verify

Check the modulus at intermediate times when it has factors
two or three. Count one free last departure per run. In the
averaging argument retain the restart integer and the time
left, and take the input size to infinity before increasing
the stopping heights.

## Roadmap

- [x] Identify the fixed positive residues retaining mass.
- [x] Bound their combined excess on escaping components.
- [ ] Independent adversarial verification for tier 1.
- [ ] Obtain the lower bound at one.
