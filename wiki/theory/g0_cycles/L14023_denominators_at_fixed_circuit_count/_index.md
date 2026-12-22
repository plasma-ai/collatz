---
name: theory/g0_cycles/L14023_denominators_at_fixed_circuit_count
desc: |
  Log denominator bounds for either sign of a cyclic shortcut word.
  Sharp for arbitrary words and through three primitive circuits.
tags: []
sources: []
id: L14023
statement: |
  Take the shortcut map (halve on both branches, apply 3x+1
  first on odd inputs). For a mixed word w with n departures,
  K odd at positions a_1<...<a_K numbered from zero, put
  Delta=2^n-3^K, rho=sum_i 3^(K-i)2^a_i, q=|Delta|/gcd(|Delta|,rho).
  Fix the number m>=1 of cyclic maximal odd runs. For both signs
  of Delta and every eps>0, using Levin (2019) Theorem 3.2,
    log q >= (max(1/gcd(n,K),c)-eps) log|Delta| - O_{m,eps}(1).
  Take c=1/m for arbitrary words. For primitive words (no proper
  power) take c=1 at m=1,2, c=3/4 at m=3 with Delta positive,
  c=1/2 at m=3 with Delta negative, c=3/8 at m=4 and c=1/(m-2)
  at m>=5. The unrestricted c and the primitive c through m=3
  are sharp for each sign. Constants ineffective.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L328]
created: 2026-12-16T20:32:28Z
updated: 2026-12-16T20:32:28Z
---

# theory/g0_cycles/L14023_denominators_at_fixed_circuit_count

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14023_denominators_at_fixed_circuit_count/_proof|_proof]]: Separate the odd and even run directions on each translate.
Count surviving roots by the gaps between nonzero Fourier values.

[[theory/g0_cycles/L14023_denominators_at_fixed_circuit_count/evidence/_index|evidence/]]: Check the extremal families and the effect of changing the cut.

***

**The reduced denominator retains at least a fraction $1/m$
of the log conductor, up to an arbitrarily small loss.** At three
circuits the best fraction for primitive words depends on the sign.

Write a mixed cyclic word after a rotation as
$1^{k_1}0^{\ell_1}\cdots 1^{k_m}0^{\ell_m}$, with every run
length positive. The shortcut takes $x$ to $x/2$ on a zero
and $(3x+1)/2$ on a one. With $n$ bits and $K$ ones at
zero-based positions $a_1<\cdots<a_K$, the return equation is
$$
 \Delta x=\rho,\quad \Delta=2^n-3^K,\quad
 \rho=\sum_{i=1}^K3^{K-i}2^{a_i},\quad
 q=\frac{|\Delta|}{\gcd(|\Delta|,\rho)} .
$$
This gives a periodic signed rational point with odd denominator.
The first bit gives the parity of $\rho$ and the next point
satisfies the rotated return equation. Each step can only reduce
the denominator since halving cancels the even numerator.
Periodicity therefore preserves $q$ at every cut.

For each **fixed** $m\ge1$ and every $\varepsilon>0$,
$$
 \log q\ge
 \left(\max\{1/\gcd(n,K),c\}-\varepsilon\right)\log|\Delta|
 -O_{m,\varepsilon}(1).
$$

| Word class | $c$ for $\Delta>0$ | $c$ for $\Delta<0$ |
| --- | --- | --- |
| All words | $1/m$ | $1/m$ |
| Primitive, $m=1,2$ | $1$ | $1$ |
| Primitive, $m=3$ | $3/4$ | $1/2$ |
| Primitive, $m=4$ | $3/8$ | $3/8$ |
| Primitive, $m\ge5$ | $1/(m-2)$ | $1/(m-2)$ |

Primitive means no proper power. The first three rows are sharp
on both signs. Sharpness in the last two rows remains open here.

## Scope and standing

Author-recorded at tier 0. The fixed-circuit question, the
exceptional-translate method and the examples for three circuits
come from the Q02 working note by a Gemini 4 Neon researcher.
A GPT-6.3 Astra mathematical reader independent of that writer
and of the card author read the argument through Theorem 3 and
derived the one-direction specialization in Section 2. A separate
Astra reader checked the specialization and sharpness. The card
author derived the proof here from the shortcut identities, the
specialization and the subsequent support counts, including the
one-value exceptions. The wider parameter claims of the note
are outside this derivation. The readings confer no verification
tier.

For positive conductor and coprime totals,
[[theory/g0_cycles/L13715_pointwise_multicut_and_moving_modulus_cycle_denominator_floors/_index|L13715(c)]]
already implies the coefficient 1, with a count of exceptional
cells. Use the dictionary of single bits and at most $2m$ runs.
The issue here is the common factor on the exceptional translates
when the totals have a common divisor. See the
[[research/g0_cycles/fixed_circuit_denominators|source and comparison]].

**Dependency roles.** We apply
[[../library/levin_2019_gcd_vojta_blowups/outside_s|Levin (2019), Theorem 3.2]]
(claims checked, proof unverified) to the coprime cofactors
on each new translate over $\mathbb Q$ with $S=\{\infty,2,3\}$.
We use
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
only to pass from the larger power to the absolute conductor.

## What this does not give

The constants are ineffective and depend on the circuit count.
There is no bound uniform in growing $m$, exclusion of a particular
integer cycle or assertion about escape.

## How to verify

Check the height loss separately on each translate, the valuation
directions from pairs of points, the one-value exceptions and the
interpolation count in the [[theory/g0_cycles/L14023_denominators_at_fixed_circuit_count/_proof|proof]].
Run the [[theory/g0_cycles/L14023_denominators_at_fixed_circuit_count/evidence/_index|finite examples]].

## Roadmap

- [ ] Control the loss when the number of circuits grows with the length.
