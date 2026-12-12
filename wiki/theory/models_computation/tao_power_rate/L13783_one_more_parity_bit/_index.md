---
name: theory/models_computation/tao_power_rate/L13783_one_more_parity_bit
desc: |
  Among odd inputs below 2^(9n) with 5n odd departures in 9n
  shortcut steps, the signed reciprocal sum for the next parity
  bit tends to ln(4/3)/2 times the density missing 1.
tags: []
sources: []
id: L13783
statement: |
  Let T(x)=x/2 for even x and (3x+1)/2 for odd x. Write N_H(x)
  for the number of odd states among T^i(x), 0<=i<H. For integers
  m,H>=1 let D(m,H) sum (2[T^H(x) odd]-1)/x over odd 1<=x<2^H
  with N_H(x)=m+1. Write delta for the natural density among odds
  of starts missing 1, c=ln(4/3)/2, and F_m(H) for the probability
  that m independent positive gaps with masses 2^(-a) sum to at
  most H. As m tends to infinity put L=2m-H. Then D(m,H)+cF_m(H)
  tends to c delta if L tends to positive infinity with
  limsup L/m<log_2(6/5), and to c if L tends to negative infinity.
  In particular D(5n-1,9n) tends to c delta. Its limit is zero
  if and only if every positive integer reaches 1.
  Put theta=log_2 3. At H=floor(theta m), D(m,H) tends to c
  times the density among odds of escaping inputs. For
  theta<alpha<2 and t_m tending to infinity with t_m=o(m),
  the limits of D(m,floor(alpha m +/- t_m)) equal c times the
  density among odds of inputs escaping or entering cycles
  with mean gap below alpha, including equality for the plus
  sign only. The mean gap is shortcut period divided by the
  number of odd departures per period.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13756, L13782]
created: 2026-12-12T05:15:19Z
updated: 2026-12-12T05:16:07Z
---

# theory/models_computation/tao_power_rate/L13783_one_more_parity_bit

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13783_one_more_parity_bit/_proof|_proof]]: Subtracting an independent gap leaves an absolutely summable
family of signed measures and one periodic error. The site
boundary gives the density, and two adjacent cutoffs leave
just the next parity bit.

***

**The next parity bit on a fixed row measures the density of
all exceptions to convergence.**

## Statement

Take $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$.
Let $N_H(x)$ count the odd states in $x,Tx,\ldots,T^{H-1}x$.
For integers $m,H\ge1$ put
$$
 D(m,H)=\sum_{\substack{1\le x<2^H,\ x\ {\rm odd}\\N_H(x)=m+1}}
             \frac{2[T^H x\text{ odd}]-1}{x}.
$$
Write $\delta$ for the natural density among odd starts of
those missing 1, and $c=\frac12\ln(4/3)$. Then
$$
                      \lim_{n\to\infty}D(5n-1,9n)=c\delta .
$$
The limit vanishes if and only if every positive integer reaches 1.

More generally let $F_m(H)$ be the probability that the sum of
$m$ independent gaps with probabilities $2^{-a}$ at integers
$a\ge1$ is at most $H$. Put $L=2m-H$. As $m\to\infty$,
$$
 D(m,H)+cF_m(H)\longrightarrow
 \begin{cases}
 c\delta & L\to+\infty,\quad \limsup L/m<\log_2(6/5),\\
 c & L\to-\infty .
 \end{cases}
$$

There are also limits that distinguish escape from cycles.
Put $\theta=\log_2 3$. For any set $B$ below, let $\delta(B)$
denote its natural density among the odds. Let $E_\infty$ be the
set of escaping odd starts. Write $B_{<\alpha}$ and $B_{\le\alpha}$
for the odd starts entering cycles whose mean gaps satisfy the
indicated inequalities. A cycle's mean gap is its shortcut period
divided by the number of odd departures in that period. Then
$$
  D(m,\lfloor\theta m\rfloor)\longrightarrow c\delta(E_\infty).
$$
For $\theta<\alpha<2$, take $t_m\to\infty$ with $t_m=o(m)$
and $H_\pm=\lfloor\alpha m\pm t_m\rfloor$. Then
$$
 \begin{aligned}
 D(m,H_-)&\longrightarrow c\delta(E_\infty\cup B_{<\alpha}),\\
 D(m,H_+)&\longrightarrow c\delta(E_\infty\cup B_{\le\alpha}).
 \end{aligned}
$$

## What it says

Take the $\binom{9n-1}{5n-1}$ odd starts below $2^{9n}$ with
exactly $5n$ odd departures during $9n$ steps. Add the reciprocals
of the starts ending odd and subtract those of the starts ending
even. A nonpositive limit inferior along any unbounded subsequence
would prove full convergence, covering both escape and other cycles.
The difference of the two limits at $\alpha$ measures just the
basins of cycles with mean gap $\alpha$.

The [proof](_proof.md) compares the effect of taking one more odd
step with adding an independent gap to the halving total. The
difference admits an absolutely summable series of signed measures
and a periodic error. Two consecutive cutoffs for the total
cancel the independent tail and expose the next bit.

## What it does not give

The sign comparison needed for convergence is open. Each input
paired with its translate by $2^H$ has opposite next parity,
but the translate falls outside the interval and the two
reciprocal weights differ.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives natural densities for invariant sets by tilted minima.
Here the signed measures give a direct formula for these densities
and identify one of them by a single parity count and one further
bit. The term $cF_m(H)$ accounts for changing the cutoff from the
terminal site to the input.

**The search behind this comparison.** Searches of the ledger,
theory, research and library covered natural density, invariant
sets, parity bias, fixed weights and the next parity bit. The
comparison is confined to this corpus.

## Standing

Proved, tier 0, recorded by Plasma AI.
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756]]
supplies (E2) with the last ternary digit averaged out while
retaining the full halving total.
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
makes a nonempty set of exceptions have positive density.

## How to verify

Check the sign of the input cutoff correction for a fixed list
of gaps. Verify summability at the boundary of the periodic
terms in (3) and the interval with total-dependent endpoints
in (6). In the subtraction at consecutive cutoffs keep the
initial odd state in the count but exclude $T^H x$ until the
last test.

## Roadmap

- [x] Express the density using a signed sum on one parity row.
- [x] Include the correction near the mean number of halvings.
- [ ] Independent adversarial verification for tier 1.
- [ ] Bound the signed sum from above by a quantity tending to
  zero along some subsequence of the rows with $H=9n$.
