---
name: theory/g2_divergence/L14408_first_contact_after_an_adjacent_exchange
desc: |
  Swapping two adjacent departure bits separates the first
  contact dates with smaller starts on a pair of translated
  progressions. Hiding the order forces an error rate of at
  least 49 percent even with the exact late site and odd count.
  The limiting estimate concerns this particular sampling law.
tags: []
sources: []
id: L14408
statement: |
  On positive integers use T(2v)=v, T(2v+1)=3v+2. Let J_t(x)
  count odd departures before t. Let B(x) be the first date
  t>=0 with T^s z=T^t x for some s>=0 and 0<z<x, or infinity
  if absent. All dates are integers. For integers m>=1, M>=0,
  put A=110, D=101, P=A^(m+7) D^7 A^5, Q=A^(m+7) D^8 A^4,
  n=3m+57. Prescribe P or Q as the n departure parities
  starting at x, with 3^M dividing x. All sites at dates 1
  through n exceed x. For t<=n on P or t<=n-2 on Q every
  such visitor satisfies s-t>=J_s(z)-J_t(x)>M. On Q the
  source (x+5)/2^m-1 visits at t=n-1 with s=t-m and both
  odd counts 2m+38.
  Fix integers m>=1, M>=265 and a ternary precision
  p>=0. Optionally prescribe T^n x odd in both classes. Some
  fixed positive I divisible by 3^p translates the P class
  to Q. For x uniform through X on P the probability of
  B(x)>n and B(x+I)=n-1 has a limit at least 1-delta,
  delta=2500001/10^12. On a subprogression of relative density
  3^(-M-4) both first dates are one. With the extra bit the
  first odd sites with smaller visitors have indices >2m+38
  and 2m+38 (from zero) on the displayed good event, and on
  every pair when visitors must satisfy J_s(z)<=J_t(x)+M.
  Choose either member u by a fair coin. Reveal its n bits
  except the order at positions 3m+43 and 3m+44 (from zero),
  u modulo 3^p and (T^h u,J_h(u)) at any deterministic date
  h=h(X) tending to infinity. Every decision of B(u)<=n has
  lower limiting error at least (1-delta)/2. The same joint
  good event limit and error bound hold conditional on both
  members reaching any fixed odd y prime to three at a common
  date r with equal counts and T^i u>2^((r-i)/128)y on each
  for 0<=i<r. This condition has positive limiting probability.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13814, L14135]
created: 2026-12-23T02:58:18Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14408_first_contact_after_an_adjacent_exchange

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14408_first_contact_after_an_adjacent_exchange/_proof|_proof]]: Reduce the last negative odd count difference to a shift by
four. Project longer visits to small odd starts and count the
two progressions together at the first inverse crossing.
Coalescence transfers strict arrivals to the translated start.

[[theory/g2_divergence/L14408_first_contact_after_an_adjacent_exchange/evidence/_index|evidence/]]: Reproduce the 50 shifted word comparisons and the maximum
odd count surplus on seven million odd starts. Check the
constants and four translated pairs with both kinds of visitor.

***

**The order of two adjacent bits can decide whether a smaller
start ever visits the prescribed segment, even when the two
paths later agree in both site and odd count.**

## Statement

Take $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. The
departure bit at date $i$ is $T^i x\bmod2$. Write $J_t(x)$
for the number of ones before $t$. A visitor to $x$ at date
$t$ is a positive integer $z<x$ with $T^s z=T^t x$ for some
$s\ge0$. Let $B(x)$ be the first such $t\ge0$, or infinity
if there is none. All dates are integers.

For integers $m\ge1$, $M\ge0$ put
$$
 A=110,\qquad D=101,\qquad n=3m+57,\qquad
 P=A^{m+7}D^7A^5,\qquad Q=A^{m+7}D^8A^4 .
$$
Each class prescribes the indicated $n$ bits and $3^M\mid x$.
The next ternary digit is free. The only changed bits are
$10$ on $P$ and $01$ on $Q$ at positions $3m+43,3m+44$
numbered from zero.

**(1) Two visitor budgets.** In both classes $T^t x>x$ for
$1\le t\le n$. For every visitor at $t\le n$ on $P$ or
$t\le n-2$ on $Q$,
$$
                       s-t\ge J_s(z)-J_t(x)>M .
$$
On $Q$ at $t=n-1$ the positive visitor $z=(x+5)/2^m-1$
takes $s=t-m$ steps with $J_s(z)=J_t(x)=2m+38$. Thus under
either restriction $s\le t$ or $J_s(z)\le J_t(x)+M$ the
first dates are respectively greater than $n$ and exactly
$n-1$ on every pair.

**(2) Unlimited visitor time.** Fix $m\ge1$, $M\ge265$ and
an integer $p\ge0$. One may optionally prescribe one further
bit, $T^n x$ odd, in both classes. There exists a fixed positive
$I$ divisible by $3^p$ taking the $P$ progression onto the $Q$
progression by translation up to finitely many initial terms.
Take $x$ uniformly among the first progression's positive
members through $X$. Then
$$
 \lim_{X\to\infty}\Pr\big(B(x)>n,\ B(x+I)=n-1\big)
               \ge1-\delta,\qquad \delta=\frac{2500001}{10^{12}}. \tag{*}
$$
The limit exists. On a subprogression of relative density
$3^{-(M+4)}$ both first dates equal one.

With the extra bit, count only visits to odd reference sites,
indexing the odd sites from zero and using infinity for absence.
On the event in $(*)$ the first indices are greater than $2m+38$
and exactly $2m+38$, respectively. With the restriction
$J_s(z)\le J_t(x)+M$ these indices hold on every pair.

**(3) Observation and conditioning.** Choose a member $u$ of
the pair by an independent fair coin. Reveal the following data.

- The $n$ departure bits except for the order of the swapped pair.
- The residue $u\bmod 3^p$.
- The exact site $T^h u$ and count $J_h(u)$ at any deterministic
  integer date $h=h(X)\to\infty$, hence also the entire future
  from that site.

Every decision of whether $B(u)\le n$ based on these data,
including a randomized decision, has lower limiting error at
least $(1-\delta)/2$.

Fix any positive odd $y$ prime to three. One may first condition
the pair on both members reaching $y$ at a common date $r$
with equal odd counts and, for each member $u$,
$$
                T^i u>2^{(r-i)/128}y\qquad(0\le i<r).
$$
This event has positive limiting probability. The joint limit
in $(*)$ is unchanged and the same error bound holds.

## What it says

Every aligned triple has two ones. A visitor on $Q$ saves
an unbounded number of steps as $m$ increases, at no extra
odd count. The unrestricted comparison counts the possible
exceptions on the two progressions together by choosing a
translation that preserves the relevant ternary tests.

## What it does not give

The limiting assertion fixes the words, translation and
ternary precision before $X$ grows. The joint constant is for
the chosen translation. The error estimate does not apply to
general samples of paths without descent. It does not force
a meeting on a fixed infinite path.

## What was on file and what is new

[[theory/g2_divergence/L11809_paired_shallow_join_delay/_index|L11809]]
gives seven-bit words differing by an adjacent exchange for
individual starts whose first contacts are at dates 12 and 10.
[[theory/g2_divergence/L14217_prescribed_parity_before_unrestricted_contact/_index|L14217]]
prescribes any suffix after a long initial rise while excluding
smaller visitors throughout. Here the first rise lasts two
steps and the exchange changes the answer within the prescribed
length on a translated sample. L14072 estimates a change
in contact density after at least four initial ones.
[[theory/g2_divergence/L14064_local_tests_and_the_excursion_before_first_contact/_index|L14064]]
studies average decisions in a different sample with a size
cutoff tied to the length. The present decision concerns exactly
one missing order, even with the late record and a common
strict target.

**The search behind "new".** On 2026-12-23 the comparison
covered the ledger, theory and research pages and library cards
for “first unrestricted contact”, “unrestricted first contact”,
“smaller visitor”, “adjacent exchange”, “adjacent swap”,
“3m+57” and “3m+43”. No literature search or priority
assessment was made.

## Standing

Proved at tier 0, recorded by Plasma AI. The construction and
argument come from working notes on translated starts and
smaller visitors. Separate Astra readers checked the finite
comparison and the common count of ternary classes. A further
reading covered the observation and strict arrival argument.
These readings are separate from this writeup. No independence
from the original writers is assumed. The author derived all
three parts in the [proof](_proof.md) and recomputed the two
finite inputs. No formal proof or independent verification
record is filed.

**Dependency roles.** Part (3) uses the tier 0 upper bound of
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
for failure to agree in site and count at a fixed translation and
the tier 0 estimate of
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]]
for strict arrivals in fixed progressions. The comparison
identity of L14069, the inverse stopping estimate used in L14035
and the late target count of L14217 are derived directly here.

## How to verify

Check the last negative count difference on an arbitrary suffix,
including a tie from the origin. Check the size of the odd cut
before summing the reverse words once for the two starts.
Fix the visitor deadline before the translation. In the strict
arrival argument take the limit on starts before increasing
either comparison date. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14408_first_contact_after_an_adjacent_exchange/evidence/main.py
~~~

The [[theory/g2_divergence/L14408_first_contact_after_an_adjacent_exchange/evidence/_index|integer checks]]
include the first attainment of the maximum surplus. The
infinite duration and density conclusions require the proof.

## Roadmap

The paired comparison is complete. A test for an individual
start would need control of its higher ternary digits beyond
the average over the progression.
