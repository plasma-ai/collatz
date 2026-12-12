---
name: theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes
desc: |
  Uniform lower counts for first visits to any odd target prime
  to three, in every ternary class up to a growing precision.
  The odd and ordinary times are bounded by log(x/z)/log(4/3)
  and three times that value. The bounds allow multiple components.
tags: []
sources: []
id: L13782
statement: |
  Let S take a positive odd x to the odd part of 3x+1. One ordinary
  step halves an even number or sends an odd number to 3x+1.
  Set D=2^(2^256). For any positive odd z prime to three, real X>=Dz,
  integer 0<=e<=2^(-36)log_2(X/z) and a mod 3^e, at least X/(Dz3^e)
  odd integers x in (X/4,X) in this class first visit z within
  ln(x/z)/ln(4/3) steps of S and within 3ln(x/z)/ln(4/3) ordinary
  steps. Full convergence follows if, for some X tending to infinity
  and some classes mod 3^e with e<=2^(-37)log_2 X, the fraction of
  odd members of the class in (X/4,X) missing 1 tends to zero.
  [map: odd Syracuse and ordinary Collatz]
status: proved
tier: 0
depends_on: [L13781]
created: 2026-12-12T04:37:17Z
updated: 2026-12-12T04:37:32Z
---

# theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_proof|_proof]]: Joint entropy bounds preserve a central range of totals under
inverse iteration. A final block fixes the initial ternary
residue, while a decreasing path supplies the target.

***

**An explicit fraction of each specified ternary class reaches
a given odd target within a logarithmic time.**

## Statement

Let $S$ take a positive odd $x$ to the odd part of $3x+1$.
One ordinary step halves an even number or sends an odd number
to $3x+1$. Set $D=2^{2^{256}}$. Take a positive odd $z$
prime to three, a real $X\ge Dz$, an integer
$0\le e\le 2^{-36}\log_2(X/z)$ and any class $a\bmod3^e$.
There are at least
$$
                       \frac{X}{Dz3^e}
$$
odd integers $x\equiv a\bmod3^e$ strictly between $X/4$ and
$X$ whose first visits to $z$ take at most
$$
        \frac{\ln(x/z)}{\ln(4/3)}\quad\text{steps of }S,\qquad
        \frac{3\ln(x/z)}{\ln(4/3)}\quad\text{ordinary steps}.
$$
Both bounds apply to the same starts. With the count rounded
down, the result holds for $X\ge z$ in the indicated range
of $e$, since it is vacuous below $Dz$.

## What it says

Taking $z=1$ and $e=0$ gives at least $\lfloor X/D\rfloor$
odd starts below $X$ reaching 1 within the stated times.
In the notation $D=2^{2^{2^K}}$ this is $K=8$.
The number of prescribed digits can grow linearly with the number
of bits in the height ratio.

Conversely, any exception to convergence supplies an odd target
$z$ prime to three that misses 1. Remove factors of two and
take one step of $S$ to obtain such a target. Every start
counted for it also misses 1. In particular, suppose that for
some sequence of $X$ tending to infinity and some classes
modulo $3^e$, with $e\le2^{-37}\log_2 X$, the fraction of
odd members in $(X/4,X)$ missing 1 tends to zero. This implies
full convergence. Indeed for fixed $z$ the bound on $e$ in
the statement eventually holds and the class has at most
$X/3^e+1$ members. A target missing 1 would contradict that
vanishing fraction.

The [proof](_proof.md) keeps the joint law of the ternary
digits and the total number of halvings. Its comparison error
is summed over all remaining totals once for each final length.

## What it does not give

The conclusion does not force the fraction missing 1 to tend to
zero in any class. The counts for different targets may include
the same starts. The factor $1/z$ does not give a positive
constant uniform in the size of a possible exception.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756]]
uses joint digit mixing to control entrance laws. Here we prove
explicit one-sided estimates with extra digits and keep the
total through the induction for a lower count at each target.

The explicit density question and the construction of intermediate
targets are discussed in Rahil Banthia's
[An improved explicit positive-density theorem for the Collatz problem](https://github.com/anotb/collatz-density/blob/3276c69d850f04a51cc45c2358177ca4b6120a3b/main.tex#L187-L210).
The present statement gives first visits in prescribed classes,
uses the height ratio $x/z$ and has no additive excess in the
two time coefficients.

**The search behind this comparison.** Searches of the ledger,
theory, research and library covered explicit positive density,
tower exponents, backward seeds, first visits and prescribed
ternary classes. This comparison concerns the cited text and the
corpus. There was no systematic priority search.

## Standing

Proved, tier 0, recorded by Plasma AI.
[[theory/models_computation/tao_power_rate/L13781_polynomial_bit_length_inverse_classes/_index|L13781]]
supplies a nonperiodic intermediate target in the selected class
at precision $17\cdot2^{42}$, with bounds on its height and
on both times to $z$. The mixing argument and count are
proved here. The other comparisons supply no premises.
No independent verification record is filed.

## How to verify

Check the eight applications of the digit inequality in (1),
including digits beyond the word length. In (4) verify that
the comparison keeps the total before the extra convolution.
In the last block check the translation by the prescribed residue,
the distinct remaining totals and the two time bounds. The last
predecessor of $z$ in L13781 is off cycles. This is what ensures
first visits.

## Roadmap

- [x] Retain the number of halvings during the inverse construction.
- [x] Give explicit counts at both time bounds in growing ternary classes.
- [ ] Independent adversarial verification for tier 1.
- [ ] Decide whether a sequence of classes with vanishing proportion
  missing 1 exists in the range above.
