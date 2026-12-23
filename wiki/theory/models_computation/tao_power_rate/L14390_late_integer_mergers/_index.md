---
name: theory/models_computation/tao_power_rate/L14390_late_integer_mergers
desc: |
  At and just above the critical bias, the probability that a random
  parity word acquires any new competing source after n steps decays
  on the scale n^(1/3) (log n)^(2/3) in the exponent. The finite-place
  Subspace Theorem allows every fixed positive constant on this scale.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums, J. Théor. Nombres Bordeaux 17 (2005), p. 741, Subspace Theorem."
id: L14390
statement: |
  For a chronological shortcut parity word w of length l with j
  ones write 2^l T^l x=3^j x+C_w. Let S_l be the set of integral
  differences (C_w-C_v)/3^j over words v of the same length
  and count. Use the successive prefixes w of independent bits
  with probability q of a one and set S_infty=union_l S_l.
  Put F(n)=n^(1/3) (log_2 n)^(2/3). For some A>0, uniformly for
  log_3 2<=q<=0.631 and integers n>=2, the probability that
  S_n differs from S_infty is O_A(exp(-A F(n))). Assuming the
  finite-place rational Subspace Theorem, this holds for every
  fixed A>0. [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L14108, L14389]
created: 2026-12-23T02:37:27Z
updated: 2026-12-23T02:40:26Z
---

# theory/models_computation/tao_power_rate/L14390_late_integer_mergers

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14390_late_integer_mergers/_proof|_proof]]: Draw a uniform sibling. A short block gives few choices of the
integer displacement. Test each on a longer suffix. A bound on
agreement lengths suffices for one constant. The Subspace Theorem
rules out bounded logarithmic cost per window for every constant.

***

**The probability that even one competing source first joins
after $n$ steps is exponentially small in
$n^{1/3}(\log_2 n)^{2/3}$.**

## Statement

Use the shortcut $T(x)=(3^e x+e)/2$, $e=x\bmod 2$, on positive
integers. For a chronological parity word $w=e_0\cdots e_{l-1}$
put $J_t(w)=\sum_{0\le i<t}e_i$ and $j=J_l(w)$. Write
$$
 C_w=\sum_{i<l}e_i2^i3^{j-J_{i+1}(w)},\qquad
 h_w=3^{-j}C_w,\qquad T^l x=\frac{3^j x+C_w}{2^l}
$$
when $x$ follows $w$. Call $w'$ a sibling of $w$ if it has the
same length and count and $C_{w'}\equiv C_w\pmod{3^j}$.
For successive prefixes $w$ of a sequence put
$$
 S_l=\{(C_w-C_{w'})/3^j:w'\text{ a sibling of }w\},\qquad
 K_l=|S_l|,\qquad S_\infty=\bigcup_{l\ge0} S_l .
$$
In particular $S_0=\{0\}$.

Take independent bits with probability $q$ of a one. For some
$A>0$, uniformly in $\kappa=\log_3 2\le q\le 0.631$ and
integers $n\ge2$,
$$
 \Pr_q(S_n\ne S_\infty)\ll_A \exp(-A F(n)),\qquad
 F(n)=n^{1/3}(\log_2 n)^{2/3}.                                \tag{1}
$$
Assuming the finite-place rational Subspace Theorem, (1) holds
for **every fixed $A>0$**.

## What it says

Each sibling can arrive at a common positive terminal in the
same number of steps with the same number of odd departures.
Its starting integer minus the reference start is the indicated
element of $S_l$. Appending a common suffix preserves this
difference. The bound covers the appearance of even one further
difference at any later length.

## What it does not give

The bits are sampled independently. The estimate supplies no
last meeting bound for the word of a prescribed positive integer.
It gives no effective threshold for the version with arbitrary
$A$ and no estimate here for a bias below $\kappa$ or a
prescribed total count.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14106_finite_classes_at_the_critical_count/_index|L14106]]
gives an $O(\exp(-c\ln^2 n))$ tail for independent bits on
$[\kappa,q_*]$ for every fixed $\kappa<q_*<1$.
[[theory/models_computation/tao_power_rate/L14108_finite_classes_below_the_critical_count/_index|L14108]]
gives that tail on $[0.62498,0.631]$. Here (1) improves the
rate on $[\kappa,0.631]$. The lower endpoint allows a uniform
bound on how much the multiplier can shrink along any part of
a typical word.

[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index|L14311]]
fixes the relation between two starts in advance and studies
their meeting time for fair words and uniform positive starts.
Here one biased word is sampled and the event ranges over every
new displacement giving a meeting with equal counts.

**The search behind "new".** On 2026-12-23 the ledger, research
pages, theory cards under *Power rates in the density frame* and
library cards were searched for source differences, integer
displacements, new siblings, last competing or equivalent sources,
equal-count meetings, words of the same length and count,
$K_{2n}$ and $C_m$ or $C_n$ with $C_\infty$. No literature search
was made for this comparison. It makes no claim of priority.

## Standing

Proved, tier 0. The statement and method come from the GPT-6
working proof described in the
[[research/models_computation/tao_power_rate/late_integer_mergers|report on late mergers]].
The GPT-6 card author read the whole argument and derived the
pair law, both uses of the description estimate, the deterministic
window bound and the transfer to all later lengths. The card
author read the two claim inputs and the library statement
below without deriving them here. No independent verification
tier is claimed.

An Opus 5.5 reader independent of the writers and the card
author checked the working proof and the translation estimates
it uses from the proof of L14389. A separate Fable 5.2 reader
checked the derivation for this card, including the sampling
argument, the fixed windows and the exceptional subspaces.
Both readings take the moment bound and the published theorem
as inputs.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14389_biased_affine_overlaps/_index|L14389 (b)]]
supplies the count of short descriptions and the exponential
bound on the mass of long ones at slope one, uniformly in $q$.
[[theory/models_computation/tao_power_rate/L14108_finite_classes_below_the_critical_count/_index|L14108 (1)]]
supplies the uniform positive moment of the class size, used
to pass from one sampled sibling to any new sibling. Both are
tier 0. Only the assertion for every $A$ uses the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
as stated by Corvaja and Zannier, p. 741 (claims checked).
It confines the vectors in (7) of the proof to finitely many
proper rational subspaces. The places are infinity, two and
three. The dimension is fixed on a subsequence.

## How to verify

In the [proof](_proof.md), check the count of siblings meeting
by $n$ and the use of unconditional marginals at a fixed cut.
Check the cost of a truncated run and the recovery of an integer
from $2R$ bits. In section 6 check the two possible starting
hypotheses, the omitted coordinate at each place and the valuation
of the first term of a fixed rational combination. Finally check
the order of choices of $D$ and $n$ and the loss in the exponent
when transferring the estimate by the positive moment.

## Roadmap

Both bounds follow on the stated inputs.
