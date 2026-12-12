---
name: theory/models_computation/tao_power_rate/L13781_polynomial_bit_length_inverse_classes
desc: |
  Every residue modulo 3^q contains an odd predecessor of any
  positive odd target prime to three. The first r+1 gaps are
  all at least four, with r the ceiling of q^(5/2). For q at
  least 2^40 the logarithm of the height ratio is below 250000q^5.
tags: []
sources: []
id: L13781
statement: |
  Let S(x) be the odd part of 3x+1 on positive odd integers,
  with gap g(x)=v_2(3x+1). For any integer q>=2^40, any class
  y mod 3^q and any positive odd z prime to three, put
  r=ceil(q^(5/2)), h=ceil(log_3(10000r)), L=2*3^h.
  Some positive odd M congruent to y mod 3^q is nonperiodic
  under S, satisfies S^(r+1)(M)=z and g(S^j(M))>=4 for
  0<=j<=r, and has r(L+1)<log_2(M/z)<(r+1)(L+3)+9<250000q^5.
  [map: odd Syracuse]
status: proved
tier: 0
depends_on: []
created: 2026-12-12T04:36:18Z
updated: 2026-12-12T04:37:32Z
---

# theory/models_computation/tao_power_rate/L13781_polynomial_bit_length_inverse_classes

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13781_polynomial_bit_length_inverse_classes/_proof|_proof]]: Summing over higher frequency digits and counting binary
transitions bound a product of Fourier sums. Character
orthogonality gives a strictly decreasing path in each class.

***

**One can prescribe all the low ternary digits of a start reaching
a given odd target, with a polynomial bound on the number of extra
binary digits.**

## Statement

Let $S$ take a positive odd $x$ to the odd part of $3x+1$.
Call $v_2(3x+1)$ its gap. Fix an integer $q\ge2^{40}$, a class
$y\bmod3^q$ and a positive odd $z$ prime to 3. Put
$$
 r=\lceil q^{5/2}\rceil,\qquad h=\lceil\log_3(10000r)\rceil,\qquad
 L=2\cdot3^h.
$$
There is a nonperiodic positive odd $M\equiv y\bmod3^q$
such that $S^{r+1}M=z$. Each of the $r+1$ gaps from $M$
to $z$ is at least 4, and
$$
 r(L+1)<\log_2(M/z)<(r+1)(L+3)+9<250000q^5.
$$
## What it says

The path decreases strictly. The bound is uniform in the target
after dividing the starting height by the target. It applies also
to starting classes divisible by three. Smaller precisions can
be handled by lifting to a class at precision $2^{40}$.

The [proof](_proof.md) uses a product of Fourier sums. Only a
weighted share of the factors needs a large moment. Orthogonality
controls all the remaining higher digits at a cost independent of
their number.

## What it does not give

A predecessor with these properties certifies a path **to** $z$.
It says nothing about where the path from $z$ goes next. There is
no assertion that the least positive representative of the class
reaches $z$, or that the search time to find a predecessor is
polynomial.

## What was on file and what is new

[[theory/g0_cycles/L2811_basin_mixed_residue_density/_index|L2811]]
gives arbitrarily large witnesses reaching 1 in every mixed
binary and ternary class. The present bound concerns ternary
classes, prescribes a general target and bounds the length in bits.

The construction with separate intervals for successive exponents
comes from the work of Cinna Davis as presented by Rahil Banthia
in [An improved explicit positive-density theorem for the Collatz
problem, Section 6](https://github.com/anotb/collatz-density/blob/3276c69d850f04a51cc45c2358177ca4b6120a3b/main.tex#L2155-L2377).
Here we bound the complete product over consecutive levels.
The count and reconstruction for general targets are proved directly.

**The search behind this comparison.** Searches of the ledger,
theory, research and library covered prescribed ternary classes,
backward seeds, window bounds and polynomial bit length.
The comparison uses the cited construction and the corpus.
There was no systematic priority search.

## Standing

Proved, tier 0, recorded by Plasma AI. The proof is self-contained.
The sources above describe related results and the origin of the
construction. No external estimate or numerical certificate is used.
No independent verification record is filed.

## How to verify

In (2) use the same extension for the whole block when applying
Bessel's inequality. Check the assignments of the three costs
at each marked change of bit in (5). In (6) check the last two
levels even when $u=1$. At reconstruction verify the factor
$3/2$ and the choice of a nonperiodic final predecessor.

## Roadmap

- [x] Bound the product summed over all frequencies.
- [x] Recover a decreasing path in the specified class.
- [ ] Independent adversarial verification for tier 1.
- [ ] Determine the height cost of requiring every gap to be at least four.
