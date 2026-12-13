---
name: theory/models_computation/tao_power_rate/L13822_parities_at_first_entrance
desc: |
  At first entrance below a moving height, almost a full
  binary address of subsequent parities has the fair law
  in total variation. Shorter words have relative estimates
  even given one tilted minimum. The trajectory beyond the
  minimum need not be typical.
tags: []
sources: []
id: L13822
statement: |
  Use shortcut T, binary logarithms, B=log X and b=log Y
  tending to infinity with b<=.99 B. There are absolute
  epsilon,c,C>0. Draw x uniformly in (X/5,X) in any odd
  class mod 2^d 3^e with 1<=d<=epsilon B, 0<=e<=epsilon B.
  Write x_i=T^i x, t for first entrance into [1,Y]
  (possibly infinite), p for the first minimum time of
  2^(i/128)x_i and P(x)=x_p. Then Pr(t>p)<=C Y^(-c).
  For a nonempty set A of integers prime to three in
  (Y/2,Y], a=|A|/Y, the probability of t<=p and x_t in A
  lies between c a and C a log^2(2/a). The m parities
  starting at t tend in total variation to m fair bits
  whenever b-m tends to infinity, counting nonarrival as
  an extra symbol. For m<=c b each word has probability
  (1+o(1))2^(-m), also conditional on P(x)=z for any odd
  positive z<=Y^c prime to three with P(z)=z. All estimates
  are uniform. Put J_i equal to the odd count by i steps.
  For sqrt(B)<=u<=B, except with probability <=C exp(-c u^2/B),
  p>=d, log P(x)<=C u and |J_i-J_d-(i-d)/2|<=C u for
  d<=i<=p. For integers 1<=n<=epsilon B at most
  C X exp(-c n^2/B) blocks of 2^n consecutive integers
  in (X/5,X) have each member reach [1,2^(n/1024)] by
  B/(2-log 3)+n/16 odd departures. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13814]
created: 2026-12-13T04:14:32Z
updated: 2026-12-13T04:14:32Z
---

# theory/models_computation/tao_power_rate/L13822_parities_at_first_entrance

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13822_parities_at_first_entrance/_proof|_proof]]: Partition entrances by the last strict record
on odd states. Count the delays in full binary periods
and transfer the location estimate between heights.

***

**The parities starting at the first entrance below $Y$
have the fair law in total variation up to any length
$m$ with $\log_2 Y-m\to\infty$.**

## Statement

Write $T(2x)=x$, $T(2x+1)=3x+2$ and use binary logarithms.
For a positive integer $x$ write $x_i=T^i x$, let $J_i$ count
odd departures in the first $i$ steps and put
$$
    p=\min\arg\min_{i\ge0} 2^{i/128}x_i,\qquad P(x)=x_p.
$$
There are absolute $\epsilon,c,C>0$ with the following
properties. Take $B=\log X$ large. Choose $x$ uniformly
in $(X/5,X)$ in any odd class modulo $2^d3^e$ with integers
$1\le d\le\epsilon B$ and $0\le e\le\epsilon B$.
All estimates are uniform.

Let $b=\log Y\to\infty$ with $b\le .99 B$ and put
$t=\min\{i:x_i\le Y\}$, using infinity for no entrance.
For nonempty $A\subset(Y/2,Y]$ consisting of integers prime
to three, put $a=|A|/Y$. Then
$$
 \Pr(t>p)\le C Y^{-c},\qquad
 c a\le\Pr(t\le p,\ x_t\in A)\le C a\log^2(2/a).               \tag{1}
$$
Every finite entrance is prime to three. The bound on $t>p$
includes late entrances as well as nonarrival.

Take the word $U_m$ of $m\ge0$ successive parities starting
at $x_t$, with one separate symbol for $t=\infty$. Its law
is within $o(1)$ in total variation of $m$ independent fair
bits for $b-m\to\infty$. For $m\le cb$ and any word $w$
of length $m$,
$$
 \Pr(U_m=w)=(1+o(1))2^{-m},\qquad
 \Pr(U_m=w\mid P(x)=z)=(1+o(1))2^{-m}                          \tag{2}
$$
for all odd positive $z\le Y^c$ prime to three with $P(z)=z$.

For $\sqrt B\le u\le B$, except with probability at most
$C\exp(-c u^2/B)$,
$$
 p\ge d,\qquad \log P(x)\le Cu,\qquad
 \max_{d\le i\le p}|J_i-J_d-(i-d)/2|\le Cu.                    \tag{3}
$$

Here is a consequence for all starting integers. For
$1\le n\le\epsilon B$ an integer, at most
$$
                       CX\exp(-c n^2/B)                        \tag{4}
$$
blocks of $2^n$ consecutive integers in $(X/5,X)$ have
every member reach some positive integer at most $2^{n/1024}$
by $B/(2-\log 3)+n/16$ odd departures. The sites and
arrival times may differ in the same block.

## What it says

For a fixed odd target prime to three,
[[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|L13804 (3)]]
gives a lower count of order at least $X\exp(-C(1+n^2/B))$
up to a factor depending on the target. This holds for
$1\le n\le c'B$ with $c'$ small enough, even with a shared
first visit and two deadlines. For $n$ sufficiently large
depending on the target this meets the test of (4).

## What it does not give

The conditional law in (2) describes an earlier part of
the path. It gives no fair bits after reaching $z$.
Indeed through $m$ steps from entrance the states are
larger than $Y/2^{m+1}$. Changing the image of five leaves
all these observed words unchanged for $b-m\to\infty$.

## Comparison

[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756]]
gives uniform absolute continuity for several maps and a
pointwise bound with a time cutoff. Here (1) separates
the mass according to the tilted minimum and (2) counts
individual words at the actual entrance for the positive
shortcut. The comparison covers first entrance, passage,
crossing, parity windows and tilted minima in the ledger,
theory, research and library.

## Standing

Proved, tier 0, recorded by Plasma AI.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]
supplies the strict arrival counts, their approximation
in ternary digits from the proof and the tail bound for
possible minima.

## How to verify

Check that the selected odd state precedes entrance even
when the entrance is odd. In the conditional estimate,
track errors relative to the probability of both the
word and the specified minimum. In (4) the slow member
of the block is specified by its own binary residue.

## Roadmap

- [x] Count entrance sites and parity words and bound the
  number of blocks meeting the deadline.
- [ ] Independent adversarial verification for tier 1.
- [ ] Control the first entrance law on the part after
  the tilted minimum at the scale of individual sites.
