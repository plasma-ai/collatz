---
name: theory/models_computation/tao_power_rate/L13813_one_pattern_of_leading_bits
desc: |
  Counting one leading bit followed by zeros detects
  every miss of one. A shorter string detects escape.
  The length of the string selects an entry time scale.
tags: []
sources: []
id: L13813
statement: |
  Let n=128s for a positive integer s. For each n-bit
  word with ones at positions u_1<...<u_q numbered from
  zero, put P=sum_i 3^(q-i) 2^u_i. Count words where
  3^(-s) P mod 2^(n+1) starts with a one and L zeros
  in n+1 bits. Multiply the count by 2^(L-n) to get R(s,L).
  For L=floor(7s/4) the limit is the sum of f(y) over
  positive odd y missing one, with f as in L13786.
  For L=ceil(s log_2 3) only escapes contribute.
  For 0<=J<=s/4 integral and s sufficiently large,
  R(s,2s-J) is comparable with absolute constants to
  sum_(y odd positive) 1/(y^2(1+2^J(3/4)^sigma(y))),
  where sigma is the first odd return index at one,
  allowing zero and infinity.
  [map: shortcut]
status: proved
tier: 0
depends_on: [L13786, L13811]
created: 2026-12-13T00:07:21Z
updated: 2026-12-13T00:09:15Z
---

# theory/models_computation/tao_power_rate/L13813_one_pattern_of_leading_bits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13813_one_pattern_of_leading_bits/_proof|_proof]]: Counting one leading bit followed by zeros detects
every miss of one. A shorter string detects escape.
The length of the string selects an entry time scale.

***

**One count over unrestricted binary words suffices. For
$L=\lfloor7s/4\rfloor$ every positive integer reaches one
if and only if the specified pattern occurs $o(2^{n-L})$
times along some sequence $s\to\infty$.**

## Statement

Fix a positive integer $s$ and set $n=128s$. For each binary
word $w$ of length $n$ with ones at positions
$0\le u_1<\cdots<u_q<n$, put
$$
      P_w=\sum_{i=1}^q3^{q-i}2^{u_i},\qquad
      C_w=3^{-s}P_w\bmod 2^{n+1}.
$$
Use the modular inverse and write the least nonnegative residue
in exactly $n+1$ bits. For $0\le L\le2s$ integral let $N(s,L)$
count words where the leading bit of $C_w$ is one and the next
$L$ bits are all zero. Put $R(s,L)=2^{L-n}N(s,L)$.

Let $T(2x)=x$, $T(2x+1)=3x+2$. For a positive odd integer $y$,
write $\sigma(y)$ for the first odd return index at one,
allowing zero and infinity. Write $f$ for the real density of
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]].
All sums over $y$ use positive odd integers. Then
$$
 \begin{aligned}
  \lim_{s\to\infty} R(s,\lfloor7s/4\rfloor)
     &=\sum_{\sigma(y)=\infty} f(y),\\
  \lim_{s\to\infty} R(s,\lceil s\log_2 3\rceil)
     &=\sum_{T^j y\to\infty} f(y).                              \tag{1}
 \end{aligned}
$$
For all sufficiently large $s$ and integers $0\le J\le s/4$,
with absolute comparison constants,
$$
       R(s,2s-J)\asymp
       \sum_y \frac{1}{y^2(1+2^J(3/4)^{\sigma(y)})}.             \tag{2}
$$
Take $(3/4)^\infty=0$. In particular for each $1<r<2$,
$$
 \sum_{J\ge1} r^J R(4J,7J)<\infty
    \quad\Longleftrightarrow\quad
 \sum_y \frac{r^{\sigma(y)\log_2(4/3)}}{y^2}<\infty .            \tag{3}
$$

## The same words with a harmonic weight

Let $R^+(s,L)$ impose also $P_w>3^s(C_w-2^n)$ on the
counted words. This is automatic for $L\ge s\log_2 3$.
For the harmonic sum $H_s$ of
[[theory/models_computation/tao_power_rate/L13811_harmonic_sum_over_binary_words/_index|L13811]],
$$
         H_s-s\ln2=(\ln2)\sum_{L=0}^{2s-1} R^+(s,L)+O(1).       \tag{4}
$$
The two sides use opposite sides of the same modular cutoff.
The harmonic excess measures a sum across pattern lengths.

## Standing

Proved, tier 0, recorded by Plasma AI. The comparison covers
the ledger, theory, research and library on parity words,
leading bits and harmonic counts. L13786 supplies the law of
the real offset. L13811 supplies the harmonic identity and
the argument for continuity estimates at integers.
The bound in the opening sentence remains open. Uniform
residues would give $R=1/2$, above the required limit zero.

## How to verify

Check the sign of the terminal odd integer when the pattern
is short. Check the approximation error against the term
from $y=1$ in (2). In (4) sum the errors on both sides
of the time of the specified odd return.

## Roadmap

- [x] Count the pattern and compare the weights across lengths.
- [ ] Independent adversarial verification for tier 1.
