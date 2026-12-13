---
name: theory/models_computation/tao_power_rate/L13819_roots_near_one_and_entry_times
desc: |
  The nearest root of a binary word polynomial measures
  the time to reach one. A single exception forces
  roots on every sufficiently large scale near one.
tags: []
sources: []
id: L13819
statement: |
  Take n=128s. For binary words with q>s ones at positions
  i_1<...<i_q from zero, put P=sum_a 3^(q-a)2^i_a.
  Sum z^(n-i_(q-s+1)) over words with 3^(-s)P modulo
  2^(n+1) strictly between 2^n and 2^n+2^(126s).
  For each nonzero root put r=s|z-1|/sqrt(|z|), and
  let r_s be the least r or infinity. Every positive
  integer reaches one iff limsup_(s->infinity) r_s=infinity.
  For F increasing weakly from F(1)=1 with F(s)/s
  nonincreasing and all N>=s_0 for an absolute s_0,
  1+max_(s_0<=s<=N) F(s)/r_s is comparable with absolute
  constants to 1+max_(odd y>=3) F(min(tau(y),N))/ln y,
  where tau counts odd returns to first reach one.
  [map: shortcut]
status: proved
tier: 0
depends_on: [L13813, L13818]
created: 2026-12-13T02:48:20Z
updated: 2026-12-13T03:00:06Z
---

# theory/models_computation/tao_power_rate/L13819_roots_near_one_and_entry_times

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13819_roots_near_one_and_entry_times/_proof|_proof]]: Two separated coefficients force roots.
Conversely, short entry times bound an exponential moment
and give a disc without roots.

***

**Every positive integer reaches one if and only if the
nearest scaled root distance tends to infinity. It suffices
that it be unbounded along one sequence.**

## Statement

For each positive integer $s$ take $n=128s$. In each binary
word of length $n$ write the positions of its ones as
$0\le i_1<\cdots<i_q<n$. Put $P=\sum_a3^{q-a}2^{i_a}$.
Keep the words with $q>s$ for which
$$
       2^n<[3^{-s}P]_{2^{n+1}}<2^n+2^{126s}.
$$
Use the modular inverse and least nonnegative residue.
The polynomial and the scaled distance for each nonzero
complex root $\zeta$ are
$$
    A_s(z)=\sum_{\rm kept}z^{n-i_{q-s+1}},\qquad
    r=s|1-\zeta|/\sqrt{|\zeta|}.
$$
There is an absolute $s_0$ such that $A_s(1)>0$ for
$s\ge s_0$. Let $r_s$ be the least $r$, taking infinity
for an empty set. Count roots with multiplicity.

If any positive start misses one then uniformly for
$s\ge s_0$ and $2\le R\le s$,
$$
    \sum_{r\le R}\frac1r\ \ge\ \frac{2}{5\pi}\ln R-O(1).
                                                               \tag{1}
$$
The additive constant can depend on a single exception.
In fact $\#\{r\le R\}\ge cR$ for $R_0\le R\le s$, with
an absolute $c>0$ and $R_0$ depending on that exception.

## Entry times

Let $\tau(y)$ count odd returns $x\mapsto(3x+1)/2^{v_2(3x+1)}$
until first reaching one, with infinity on a miss. Let $F$
be nondecreasing on the positive integers, with $F(1)=1$
and $F(s)/s$ nonincreasing. Uniformly in $F$ and integers
$N\ge s_0$,
$$
 1+\max_{s_0\le s\le N}\frac{F(s)}{r_s}
    \asymp 1+\max_{y\ge3\ {\rm odd}}
            \frac{F(\min(\tau(y),N))}{\ln y}.                 \tag{2}
$$
Thus $r_s\gg s^\alpha$ for $0<\alpha\le1$ is equivalent to
$\tau(y)\ll(\ln y)^{1/\alpha}$ at all odd $y>1$.

## Standing

Proved, tier 0, recorded by Plasma AI. The comparison
covers the ledger, theory, research and library on root
counts and leading bits. [[theory/models_computation/tao_power_rate/L13813_one_pattern_of_leading_bits/_index|L13813]]
counts the same leading pattern. Here each word also
records a position. [[theory/models_computation/relational_induction/L13818_sharp_descent_from_the_odd_count/_index|L13818]]
separates the positions before and after entry.
The required unboundedness remains open.

## How to verify

Check absolute error summed over positions. Check the
multiplicity of reciprocal roots and the constant in the
integral in (1). In (2) take the row at the capped entry
time of an optimizing integer.

## Roadmap

- [x] Compare distances to roots with entry times.
- [ ] Independent adversarial verification for tier 1.
- [ ] Prove unboundedness of the nearest scaled distance.
