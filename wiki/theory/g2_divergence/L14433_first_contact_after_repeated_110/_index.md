---
name: theory/g2_divergence/L14433_first_contact_after_repeated_110
desc: |
  After k repetitions of 110, more than 19/20 of a specified
  progression have their first contact with a smaller positive
  start in the next six steps. The visitor has unlimited time.
  The progression can vary with the octave.
tags: []
sources: []
id: L14433
statement: |
  On positive integers use T(2u)=u, T(2u+1)=3u+2. Let B(d) be the
  least integer i>=0 with T^i d=T^s y for integers 0<y<d and
  s>=0, or infinity if none. Let B_U(d) require also 3 not
  dividing y. For integers k>=2 and M with p=3k<=M/20 take
  the d=2^p m-5 in [2^M,2^(M+1)) with m a positive integer,
  3^(2k-1)m=15 mod 64 and d=1 mod 3^76. The sample has size
  2^(M-p-6)/3^76+O(1). Each d starts with k copies of the
  departure bits 110 and has T^p d even. The first i>=0 with
  T^i d=T^i(d-9) is p+6. For all sufficiently large M uniformly
  in k, more than 19/20 of this sample satisfy
  p<B(d)<=B_U(d)<=p+6. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T03:07:03Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14433_first_contact_after_repeated_110

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14433_first_contact_after_repeated_110/_proof|_proof]]: Translate a path ending at the even cut to the cycle of minus
five. Sum the first crossings after 76 odd inversions. A count
of parity words controls every longer visit, allowing all dates
before the next drop from a typical target.

[[theory/g2_divergence/L14433_first_contact_after_repeated_110/evidence/_index|evidence/]]: Sum the inverse charges at 76 odd returns for all odd
sources below 1024. Check the entropy inequalities and
both paths through the first equal-date meeting.

***

**A smaller start can be forced to meet the path within six
steps after a long interval in which every smaller visitor is
absent.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. A departure
bit is the parity before a step. Let $B(d)$ be the least integer
$i\ge0$ such that
$$
                     T^i d=T^s y,\qquad 0<y<d,\quad s\ge0
$$
for integers $y,s$. Define $B_U(d)$ by requiring in addition
$3\nmid y$. Take an empty minimum to be infinity. The incoming
time $s$ has no upper bound in either definition.

For integers $k\ge2$ and $M$ with $p=3k\le M/20$, take all
$$
  d=2^p m-5\in[2^M,2^{M+1}),\qquad
  3^{2k-1}m\equiv15\pmod{64},\qquad d\equiv1\pmod{3^{76}}
$$
with $m$ a positive integer. There are $2^{M-p-6}/3^{76}+O(1)$
such starts. Each has first $p$ departure bits $(110)^k$ and
even $T^p d$. For every member the paths from $d$ and $d-9$
first agree at equal dates at $p+6$. For all sufficiently large
$M$, uniformly in $k$, more than $19/20$ of the sample satisfy
$$
                         p<B(d)\le B_U(d)\le p+6 .
$$

## What it says

The lower bound excludes even visitors and visitors divisible
by three along with all others. The upper bound uses the even
visitor $d-9$, which is prime to three. The deadline $p+6$
is exact for this pair at equal dates. A different visitor or
a different incoming time could give an earlier first contact.
For $k\ge36$ the original path stays above $d$ at every positive
date through $p+6$.

## What it does not give

The fraction is conditional on both congruences in the stated
octave. It gives no estimate for the fraction among all starts
or among starts surviving any additional test. The construction
varies the start with the length. It gives no conclusion about
a single infinite path.

## What was on file and what is new

[[theory/g2_divergence/pole_excursions/L10370_unbounded_first_trade_delay/_index|L10370]]
locates the first equal-count shortening in a fourteen-step
window after repeated $110$ on particular converging paths.
Here arbitrary odd counts and incoming durations are allowed.
[[theory/g2_divergence/L13878_first_contact_after_a_rise/_index|L13878]]
bounds first contact through the halving after an initial rise.
[[theory/g2_divergence/L13914_first_meetings_on_successive_rises/_index|L13914]]
and [[theory/g2_divergence/L13915_first_meetings_after_prescribed_words/_index|L13915]]
test smaller visitors prime to three for starts $4\bmod27$.

[[theory/g2_divergence/L14186_delayed_first_contact/_index|L14186]]
counts long delays without prescribing this progression.
[[theory/g2_divergence/L14217_prescribed_parity_before_unrestricted_contact/_index|L14217]]
allows an arbitrary suffix following a long initial rise and
specifies all visitors up to a size cutoff. The present
progression starts with rises of length two and locates both
ends of the window for first unrestricted contact.

**The search behind "new".** The comparison on 2026-12-23
covered the ledger, theory and research pages and library cards.
Searches included “first contact”, “first unrestricted contact”,
“smaller visitor”, “(110)^k”, “3^76”, “3k+6” and “d-9”.
There was no literature search or priority assessment.

## Standing

Proved at tier 0, recorded by Plasma AI. The statement and
argument come from working notes on prescribed prefixes and
timed contacts. Two Astra readers separate from the card
author checked the signed translation, the crossing bound and
the count of dates before a drop. No independence from the
original writers is assumed. The card author derived the
[[theory/g2_divergence/L14433_first_contact_after_repeated_110/_proof|full argument]]
and recomputed the finite bounds. No independent verification
record or formal proof is filed.

**Dependency roles.** The proof is elementary and self-contained.
The other claims above are comparisons only.

## How to verify

Check the even terminal and the two sites at $p+5$. At the
inverse cut distinguish the odd target from the even terminal.
Check the conditional cost of a continuation after 76 odd
parents. For the late visits count every intervening date from
a fixed restart before the drop. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14433_first_contact_after_repeated_110/evidence/main.py
~~~

The [[theory/g2_divergence/L14433_first_contact_after_repeated_110/evidence/_index|finite checks]]
cover the sum, entropy inequalities and example pairs. The
uniform fraction with no incoming deadline requires the proof.

## Roadmap

The six-step window is proved. Locating the first date within
it would require separating the other visitors and their
possible arrival times.
