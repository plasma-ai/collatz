---
name: theory/models_computation/tao_power_rate/L13789_terminal_bits
desc: |
  On the full range of b-bit inputs, test the parity after
  floor(b/(1-log_2(3)/2)) steps, or test for two odd steps
  there. A single exception forces both proportions strictly
  above their respective thresholds of 1/2 and 1/8 in the limit
  inferior. The matching upper estimates are open.
tags: []
sources: []
id: L13789
statement: |
  Take T(2x)=x, T(2x+1)=3x+2 and N=floor(b/(1-log_2(3)/2))
  for positive integers b. Among 0<=x<2^b let A_b be the
  fraction with T^N x odd and B_b the fraction with T^N x
  congruent to 3 modulo 4. Write delta for the natural density
  of positive integers missing 1. Then liminf A_b>=1/2 and
  1/8+delta/12<=liminf B_b<=limsup B_b<=1/8+delta/2.
  If all positive integers reach 1, A_b tends to 1/2 and B_b
  tends to 1/8. Otherwise liminf A_b>1/2 and liminf B_b>1/8.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13756, L13782, L13783, L13785]
created: 2026-12-12T08:02:08Z
updated: 2026-12-12T08:02:08Z
---

# theory/models_computation/tao_power_rate/L13789_terminal_bits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13789_terminal_bits/_proof|_proof]]: A scalar recurrence leaves a weighted average of parities
on a circle. Rearrangement gives the thresholds, and two
inverse branches give strictness for one bit.

***

**One parity bit at a fixed time on the whole input range
gives a test for full convergence.**

## Statement

Let $T(2x)=x$, $T(2x+1)=3x+2$. For positive integers $b$ set
$$
 N=\left\lfloor\frac b{1-\tfrac12\log_2 3}\right\rfloor .
$$
Take $x$ uniform on $0\le x<2^b$. Put
$$
 A_b=\Pr(T^N x\text{ odd}),\qquad B_b=\Pr(T^N x\equiv3\bmod4).
$$
Write $\delta$ for the natural density of positive integers
missing 1. Then
$$
 \liminf_b A_b\ge\tfrac12,\qquad
 \tfrac18+\tfrac{\delta}{12}\le\liminf_b B_b
       \le\limsup_b B_b\le\tfrac18+\tfrac{\delta}{2}.
$$
If every positive integer reaches 1, then $A_b\to1/2$ and
$B_b\to1/8$. Otherwise both lower limits strictly exceed
$1/2$ and $1/8$, respectively.

## What it says

Either $\liminf_b A_b\le1/2$ or $\liminf_b B_b\le1/8$ would
prove full convergence.
Both counts have equal weights and use every input. The second
test asks whether departures $N$ and $N+1$ are both odd. The
factor $1/8$ combines a fair pair of bits with a factor $1/2$
from the time of observation.

## What it does not give

The upper bound needed for either test is open. The strict
inequality for a single bit has no stated rate or size.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13783_one_more_parity_bit/_index|L13783]]
tests the next bit with a prescribed count of odd departures
and reciprocal weights. Here both restrictions are removed.
The remaining time introduces a rotation on a circle of
length $\log_2 3$. Its effect survives in the formula for the
unweighted proportion.

**The search behind these tests.** Searches of the ledger,
theory, research and library covered terminal parities, the
last two bits, the critical time and counts on binary intervals.
The comparison is confined to this corpus.

## Standing

Proved, tier 0, recorded by Plasma AI. L13756 supplies the
joint digit estimate, L13782 the positive visitor counts,
L13783 the density and L13785 the reciprocal tail argument
for distinct states.

## How to verify

Check the last ternary digit with the total retained, the
shift of phase by one, the normalization of the binomial sum
and the separation of the two inverse branches.

## Roadmap

- [x] Remove the conditioning on the number of odd steps.
- [x] Prove strictness for both tests under any exception.
- [ ] Independent adversarial verification for tier 1.
- [ ] Obtain the upper estimate for either lower limit.
