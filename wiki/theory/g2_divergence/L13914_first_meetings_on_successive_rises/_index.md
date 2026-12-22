---
name: theory/g2_divergence/L13914_first_meetings_on_successive_rises
desc: |
  After a long initial rise one further date has positive
  limiting mass for first contact with a smaller unit.
  The law through the prescribed rises does not determine
  later contacts.
tags: []
sources: []
id: L13914
statement: |
  Use T(2u)=u and T(2u+1)=3u+2. Let B be the first date on d
  reached by any orbit from 0<y<d prime to three at any date,
  or infinity. Sample d uniformly in [2^m,2^(m+1)) in 4 mod 27
  and any one class mod 2^p prescribing an initial parity word
  1^a 0 followed by k>=1 blocks 1^b 0 with odd counts b>=2 that
  may differ. Take a>=2 and word length N<=p<=m/50. Report B
  if B<=N, replacing a+2 by a separate symbol *, and report
  infinity for B>N. There is a single probability law on the
  nonnegative integers, * and infinity, given by the two ternary
  tests in the proof, within O((3/4)^a+2^(-m/700)) in total
  variation uniformly in these data. It gives * mass strictly
  between 0.00087 and 0.00801 and infinity mass above 0.84793.
  As a tends to infinity the probability of a+2<B<=N tends
  to zero. Neither the number of blocks nor the visitor time
  has a fixed upper bound.
  [map: shortcut]
status: proved
tier: 0
depends_on:
- L13879
created: 2026-12-16T11:52:00Z
updated: 2026-12-16T11:52:00Z
---

# theory/g2_divergence/L13914_first_meetings_on_successive_rises

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13914_first_meetings_on_successive_rises/_proof|_proof]]: Compare two lists on the same ternary input. A signed
inverse contracts through the first run except on the
branch that gives the second list.

[[theory/g2_divergence/L13914_first_meetings_on_successive_rises/evidence/_index|evidence/]]: Reconstruct the two ternary witnesses and bound the
four probabilities by integer and rational arithmetic.

***

**After the initial rise and halving, only the next step retains positive limiting mass for a first meeting through the prescribed rises.**

## Statement

Let $T(2u)=u$ and $T(2u+1)=3u+2$. A unit is a positive
integer prime to three. Put
$$
 B(d)=\min\{i\ge0:T^i d=T^n y,\quad 0<y<d,\quad
                         3\nmid y,\quad n\ge0\},
$$
with minimum $\infty$ if the set is empty. Only the date on
$d$ is minimized.

Use the input parities, one for odd. Choose integers $a\ge2$,
$k\ge1$ and $b_1,\ldots,b_k\ge2$. Write $N$ for the length of
$$
                1^a0\,1^{b_1}0\,\cdots\,1^{b_k}0 .
$$
For $N\le p\le m/50$ take any class modulo $2^p$ prescribing
this prefix. Choose $d$ uniformly in that class and $4\bmod27$
in $[2^m,2^{m+1})$.

Use the common alphabet $\{0,1,2,\ldots\}\cup\{*,\infty\}$.
Report
$$
 W(d)=
 \begin{cases}
   \ast & B(d)=a+2,\\
   B(d) & B(d)\le N,\ B(d)\ne a+2,\\
   \infty & B(d)>N.
 \end{cases}
$$
In particular the numerical letter $a+2$ is unused at that
sample size. The final vertex at date $N$ is included.

There is one law $\mu$, specified by the
[[theory/g2_divergence/L13914_first_meetings_on_successive_rises/_proof|two ternary tests]], with
$$
 \begin{aligned}
 d_{\rm TV}(\mathcal L(W),\mu)&=O((3/4)^a+2^{-m/700}),\\
 .00087 &<\mu(\{*\})<.00801,\\
 \mu(\{\infty\})&>.84793.
 \end{aligned}
$$
The error is uniform in all the choices. In particular, as
$a\to\infty$,
$$
 \Pr(B=a+2)\to\mu(\{*\}),\qquad
 \Pr(a+2<B\le N)\to0,\qquad
 \Pr(B>N)\to\mu(\{\infty\}).
$$

## What it says

Write $f_i=T^i d$ on the initial rise. A second list of integers,
$2f_i+1$, follows that rise and then reaches $T^{a+2}d$.
The separate letter records first meetings there. Two ternary
classes give visitors through this list. Bounding all earlier
contacts on the same classes leaves positive limiting mass.

## What it does not give

The numerical bounds are on $\mu$. They give no such fixed bounds
for every finite $a$. The estimate allows later first contacts
through $N$ at finite sizes. The letter $\infty$ includes every
first contact beyond $N$. It need not mean permanent avoidance.

## What was on file and what is new

[[theory/g2_divergence/L13878_first_contact_after_a_rise/_index|L13878]]
counts all smaller starts at a single rise and includes the case
of two consecutive halvings.
[[theory/g2_divergence/L13879_smaller_units_on_successive_rises/_index|L13879]]
gives a uniform avoidance bound through successive rises with
$p\le m/100$, including bounded initial runs and a possible last
run of just one odd step. The present law allows $p\le m/50$.
It locates the remaining mass after a growing first rise,
requires at least two odd steps per later run, and uses the
same ternary input to test both lists.

## Standing

Author-recorded at tier 0.

**Dependency roles.** L13879 supplies the deterministic cut in
a visiting path through successive rises and the bounds on its
signed offset. The long-visitor estimate, the two tests and
their numerical bounds are proved here.

## How to verify

Check the cut before reversing the long first run. Isolate the
case where the signed input is $-1$. Check both directions of
the two tests and the length restriction used when counting
finite rows. Run the [[theory/g2_divergence/L13914_first_meetings_on_successive_rises/evidence/_index|finite calculation]]
for the two unconditional costs and the two costs after fixing
ten ternary digits.

## Roadmap

The proof constructs the law, bounds late visits, follows the
signed offset across the rises, and estimates the error in the
joint comparison before bounding the two distinguished masses.
