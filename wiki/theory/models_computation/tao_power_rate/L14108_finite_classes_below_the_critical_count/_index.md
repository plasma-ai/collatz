---
name: theory/models_computation/tao_power_rate/L14108_finite_classes_below_the_critical_count
desc: |
  A random parity word with bias between .62498 and .631
  acquires its last competing source in finite time.
  The complete sum of maximum weights at five, divided by
  eight to the word length, tends to a positive constant.
  This leaves the maximum at a given integer open.
tags: []
sources: []
id: L14108
statement: |
  Use the shortcut on positive integers. For a chronological
  bit word of length n with h ones write 2^n y=3^h x+B.
  Take C_n to be the set of (B-B')/3^h over such words of
  the same length and count making this difference integral.
  For independent letters of bias p in [.62498,.631], C_n
  increases to C_infty with a uniformly bounded positive
  moment of its size. The probability of any change after
  m is O(exp(-c ln^2 m)) uniformly for some c>0. The same
  tail through n holds conditionally on h=np when integral.
  For h/n in this interval tending to p the uniform layer
  law tends in total variation to that of C_infty at p.
  The number of classes at that count divided by binom(n,h)
  tends to c_p=E_p[1/|C_infty|] in (0,1). For v=3p/(1-p)
  let h_n(y) be the maximum odd count among n-step arrivals
  at y. The sum of v^h_n(y) over 1<=y<=3^n divided by
  (3+v)^n is (1-1/v)c_p + O(exp(-c ln^2 n)), uniformly.
  Thus at v=5 the sum divided by 8^n has positive limit.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-19T03:45:29Z
updated: 2026-12-19T03:45:45Z
---

# theory/models_computation/tao_power_rate/L14108_finite_classes_below_the_critical_count

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14108_finite_classes_below_the_critical_count/_proof|_proof]]: Weight a pair of words by a fractional power of its
class size. Recover their offset on part of a suffix,
then bound the cost of further disagreements.

***

**At weight five the sum of the maximum weights over one
ternary period, divided by $8^n$, has a strictly positive
limit.** A random parity word acquires its last competing
source after a finite time. The tail estimate controls
the arrival of even a single additional competitor.

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers.
For a chronological parity word $w=e_0\cdots e_{n-1}$,
let $J_i=\sum_{j<i}e_j$, $h=J_n$, and
$$
 B(w)=\sum_{i<n}e_i2^i3^{h-J_{i+1}},\qquad
 2^n T^n x=3^h x+B(w).
$$
A class at length $n$ fixes $h$ and $B(w)\bmod 3^h$.
Take the set of signed source differences
$$
 C_n(w)=\{(B(w)-B(w'))/3^h:w'\text{ in the class of }w\}.
$$
Use $C_0=\{0\}$. On a forward sequence these sets increase
by inclusion. Write $C_\infty$ for their union.

Let $P_p$ denote the law of independent letters with
probability $p$ of a one. Uniformly on
$$
                 I=[.62498,.631]
$$
there are constants $c>0$, $s>0$ such that
$$
 \mathbb E_p |C_\infty|^s\ll1,\qquad
 P_p(C_m\ne C_\infty)\ll\exp(-c\ln^2 m)\quad(m\ge2).             \tag{1}
$$
In particular $C_\infty$ is almost surely finite. For
$2\le m\le n$ the same probability bound holds for
$C_m\ne C_n$ under the uniform law on words of length $n$
having $h$ ones, provided $h/n\in I$.

Write $D(n,h)$ for the number of occupied residues
$B\bmod3^h$ at this count. For $h/n\in I$ tending to
$p\in I$, the law of $C_n$ on the layer tends in total
variation to the law of $C_\infty$ under $P_p$, and
$$
 \frac{D(n,h)}{\binom nh}\longrightarrow
               c_p=\mathbb E_p |C_\infty|^{-1}\in(0,1).
$$
For $y\ge1$ and $v>1$ put
$$
 h_n(y)=\max_{x\ge1,\ T^n x=y}J_n(x),\qquad
 R_n(v)=\sum_{y=1}^{3^n} v^{h_n(y)} .
$$
Here $J_n(x)$ counts odd departures in the first $n$
steps from $x$. The source $2^n y$ always works.
Uniformly for $p=v/(3+v)\in I$,
$$
 \frac{R_n(v)}{(3+v)^n}
       =(1-1/v)c_p+O(\exp(-c\ln^2 n))\quad(n\ge2).             \tag{2}
$$
In particular $R_n(5)/8^n$ tends to $(4/5)c_{5/8}>0$.

## What it says

The count fraction $5/8$ lies strictly below $\log_3 2$.
A typical multiplier $3^h/2^n$ then decreases exponentially.
Despite this decrease, a bounded initial segment suffices
to determine the entire set of source differences up to
an error in probability tending to zero with the length
of that segment.

## What it does not give

The maximum is averaged over complete periods. The estimate
does not determine the maximum at a chosen integer, the least
positive representative of a high level or the contribution
of an arbitrary short initial interval. It gives no conclusion
on convergence from every positive start.

## Related results

[[theory/models_computation/pair_trace/L7782_coalesced_period_pressure/_index|The complete period bound]]
gives an upper estimate for the sum.
[[theory/models_computation/tao_power_rate/L14106_finite_classes_at_the_critical_count/_index|The critical count theorem]]
gives stabilization for independent letters at and above
$\log_3 2$ and a shrinking extension below it. The interval
here extends a fixed distance below that point. It includes
$5/8$. The [proof](_proof.md) also gives estimates for the
sum restricted to a terminal residue in section 9.

## Standing

Author-recorded proof, tier 0. The argument derives the
class identities and the estimates directly. The two
related results above are comparisons only.

## How to verify

Check the prefix classes at each fixed suffix in (3),
including the factor $k^{s-1}$. In (7) the congruence
concerns the difference of two input residues before
the test. In (9) clear the negative exponent of three
before recovering the integer by its residue. For the
two cuts check the charge on a split geometric run and
the use of a single suffix in (3). The transition from
a random partner to all partners uses the bounded
positive moment. The final counting argument averages
over every lift in a period.

## Roadmap

Bound the contribution from counts whose ternary period
is much larger than the chosen interval. At weight four
the [[theory/models_computation/pair_trace/L7785_ordered_endpoint_window/_index|initial window]]
requires control at an integer cutoff that depends on
the count. Neither the full period nor the residue estimates
control that cutoff.
