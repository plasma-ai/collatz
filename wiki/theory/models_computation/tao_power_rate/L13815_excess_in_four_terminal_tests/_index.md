---
name: theory/models_computation/tao_power_rate/L13815_excess_in_four_terminal_tests
desc: |
  Four terminal digit tests have a common lower bound
  for their excess in terms of the squared masses of
  tilted minima. Two of the tests taken together force
  a larger excess than their separate bounds give.
tags: []
sources: []
id: L13815
statement: |
  Let T(2x)=x, T(2x+1)=3x+2 and X be uniform through 2^b
  on the positive integers. At integer time b/(1-log_2(3)/2)
  plus o(sqrt(b)), let A,B,C,F be the probabilities of odd,
  2 mod 3, 3 mod 4 and 8 mod 9 respectively. Let E be the
  set of positive integers missing 1, delta its density and
  D the sum on E of pi(z)^2 for the law in L13778.
  There is an absolute c>0 for which the lower limits of
  A-1/2, B-7/12, C-1/8-delta/12 and F-11/63-delta/12
  are all at least cD. Also liminf (B/2+F) is at least
  7/24+11/63+delta/8. For delta=0 all these bounds are
  limits with equality. D is comparable to the limit of
  R(s,floor(7s/4)) in L13813. [map: shortcut]
status: proved
tier: 0
depends_on: [L13778, L13789, L13813, L13814]
created: 2026-12-13T00:41:21Z
updated: 2026-12-13T00:41:21Z
---

# theory/models_computation/tao_power_rate/L13815_excess_in_four_terminal_tests

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13815_excess_in_four_terminal_tests/_proof|_proof]]: Four terminal digit tests have a common lower bound
for their excess in terms of the squared masses of
tilted minima. Two of the tests taken together force
a larger excess than their separate bounds give.

***

**A single exception forces an excess in each of four
counts at the same time. The same quantity measures the
guaranteed excess in all four.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers.
Let $E$ be the set of starts missing one and $\delta$
its natural density. Write $\pi$ for the limiting law of
the state at the first minimum of $2^{j/128}T^j x$ from
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
and put
$$
                   D=\sum_{z\in E}\pi(z)^2 .
$$
This is the probability that two independent draws from
$\pi$ coincide at a state in $E$.

Let $b$ tend to infinity through positive integers. Take
$X$ uniform on $1,\ldots,2^b$ and an integer time
$$
             M=\frac b{1-\tfrac12\log_2 3}+o(\sqrt b).
$$
Let $A,B,C,F$ be the probabilities that $T^M X$ is odd,
$2\bmod3$, $3\bmod4$ and $8\bmod9$, respectively.
There is an absolute $c>0$ such that
$$
 \begin{aligned}
   \liminf A&\ge\tfrac12+cD,\qquad
   &\liminf B&\ge\tfrac7{12}+cD,\\
   \liminf C&\ge\tfrac18+\delta/12+cD,
   &\liminf F&\ge\tfrac{11}{63}+\delta/12+cD .                 \tag{1}
 \end{aligned}
$$
Taking two of the tests together gives
$$
       \liminf(B/2+F)\ge \tfrac7{24}+\tfrac{11}{63}+\delta/8 . \tag{2}
$$
In particular $\liminf(4B+F)\ge158/63+\delta/8+cD$.

Under full convergence all the individual probabilities
tend to the indicated constants. Conversely an upper bound
on any one lower limit by its constant would prove full
convergence. For some absolute $K>0$ we have
$$
   D\gg\delta^K,\qquad
   D\asymp\sum_{x\in E,\ x\ {\rm odd}}x^{-2}
     \asymp\lim_{s\to\infty}R(s,\lfloor7s/4\rfloor),           \tag{3}
$$
using the count of words with one specified pattern in
[[theory/models_computation/tao_power_rate/L13813_one_pattern_of_leading_bits/_index|L13813]].

## Standing

Proved, tier 0, recorded by Plasma AI.
The comparison covers the ledger, theory, research and
library on terminal bits, trits and collisions at a minimum.
[[theory/models_computation/tao_power_rate/L13789_terminal_bits/_index|L13789]]
gives the terminal formula for two binary tests and the
strict single bit criterion.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]
counts the two groups of arrivals at each minimum and
compares $D$ with the reciprocal squares. Here the separation
of the two groups controls the size of the strict excess.
The joint bound uses the permitted transitions modulo nine.

## How to verify

Check the centering at short times for the ternary tests,
the direction of the shift between observations, the cost
of translating through the jump of the phase weight, and
the disjointness of the groups over different minima.

## Roadmap

- [x] Obtain the common excess and the joint bound.
- [ ] Independent adversarial verification for tier 1.
- [ ] Establish a matching upper bound at one constant.
