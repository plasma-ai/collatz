---
name: theory/models_computation/tao_power_rate/L13786_real_offset_density
desc: |
  The real series of fair affine offsets has a positive density.
  Its values on the odd integers give the limiting distribution
  after clearing powers of three from a rational input.
tags: []
sources: []
id: L13786
statement: |
  For independent positive gaps of mass 2^(-g) with partial
  sums H_i, the real law of sum_(i>=1) 3^(i-1) 2^(-H_i) has
  a left-continuous density f, continuous at positive integers,
  with f(x) comparable to (1+x)^(-2) throughout x>0. Use
  zero extension to x<=0. Write LF(x)=(1/3) sum_(g>=1)
  F((2^g x-1)/3). Then Lf=f pointwise. For each continuous
  probability density F of bounded variation supported on [1,2],
  the sup norm of L^n F-f is O_(A,F)(n^(-A)) for every A>0.
  For each positive odd q, masses 2f(y/q)/q on positive odd y
  sum to one. Start alternatively with those weights using F
  in place of f and q*3^n in place of q. Apply n odd returns
  x -> (3x+1)/2^v2(3x+1) to x=y/(q*3^n). The final numerator
  at displayed denominator q has masses within O_(A,F)(n^(-A))
  in summed absolute difference of 2f(y/q)/q uniformly in q.
  [map: odd return S]
status: proved
tier: 0
depends_on: []
created: 2026-12-12T06:31:52Z
updated: 2026-12-12T06:31:52Z
---

# theory/models_computation/tao_power_rate/L13786_real_offset_density

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_proof|_proof]]: Pairing bits gives Fourier decay at real frequencies.
Counting possible gap totals upgrades an integral estimate
to a uniform one. Integer sampling then follows by inversion.

***

**The unconditioned real law has a positive density, and its
values determine the distribution at the end of a rational
prefix.**

## Statement

Let $g_i$ be independent with $\Pr(g_i=a)=2^{-a}$ for
$a=1,2,\ldots$ and $H_i=\sum_{l=1}^i g_l$. Then
$$
                      Y=\sum_{i\ge1}3^{i-1}2^{-H_i}
$$
converges almost surely in the reals. Its law has a
left-continuous density $f$ with
$$
             f(x)\asymp(1+x)^{-2}\qquad(x>0).
$$
The density is continuous at each positive integer. Extend
functions by zero to $x\le0$ and put
$$
             LF(x)=\tfrac13\sum_{g\ge1} F((2^g x-1)/3).
$$
Then $Lf=f$ pointwise. For each continuous probability density
$F$ of bounded variation supported in $[1,2]$ and every $A>0$,
$$
                   \|L^n F-f\|_{\sup}\ll_{A,F} n^{-A}.           \tag{1}
$$
The supremum includes every individual real argument.

For each positive odd integer $q$ the masses
$$
             \Pi_q(y)=\frac2q f(y/q),\qquad y=1,3,5,\ldots      \tag{2}
$$
sum to one. To obtain them as a limit, start with masses
$2F(y/(q3^n))/(q3^n)$ on positive odd $y$. Apply $n$ returns
$$
                       Sx=(3x+1)2^{-v_2(3x+1)}
$$
to $x=y/(q3^n)$. These are odd rationals, with parity read
modulo two. Keep the final denominator $q$ even if the fraction
reduces. The masses of the final numerators differ from (2)
by $O_{A,F}(n^{-A})$ in summed absolute value uniformly in $q$.

## What it says

For $q=1$, every positive odd integer $z$ receives limiting mass
$2f(z)\asymp z^{-2}$. In particular if $\tau(z)$ denotes the first
odd return time at 1, allowing time zero and taking infinity for
a miss, then full Collatz convergence is equivalent to
$$
          \lim_{j\to\infty}\sum_{\tau(z)\le j}2f(z)=1 .
$$
Indeed even one missing odd integer has positive mass, and an
even start first reduces to an odd one. The sum is over positive
odd integers.

## What it does not give

The theorem does not prove this last limit. The positive
density concerns the unconditioned real series. The proof
does not supply a density after specifying its value in the
ternary integers.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13785_shorter_congruences/_index|L13785]]
bounds the time to clear a denominator in a balanced count.
Here the real transfer converges pointwise with a uniform
bound and determines a probability law for the resulting site.

**The search behind this comparison.** Searches of the ledger,
theory, research and library covered real offsets, stationary
laws and real marginal densities. The comparison is confined
to this corpus.

## Standing

Proved, tier 0, recorded by Plasma AI. The proof uses fair
binary words, real Fourier analysis and the arithmetic of
the rational grids.

## How to verify

Check that a mixed pair can be averaged after its count has
been fixed. Check the conditioning at each candidate start
in the frequency argument. For the supremum in (1), verify
the count of possible total lengths even at dyadic endpoints.
For (2), verify inversion and the uniform tail of the grid sum.

## Roadmap

- [x] Control the real transfer at individual points.
- [x] Evaluate the limiting masses by sampling the density.
- [ ] Independent adversarial verification for tier 1.
- [ ] Determine whether the mass of the basin of 1 is one.
