---
name: theory/models_computation/tao_power_rate/L14383_common_edits_of_balanced_counts
desc: |
  Compare balanced shortcut words with the initial and final
  constant blocks exchanged. One common edit of the low input
  bits has a square root threshold for changing the ratio.
  Longer edits can drive it to zero while almost all edits
  preserve the density reaching one. That density is not evaluated.
tags: []
sources: []
id: L14383
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers. Write rho
  for the natural density of starts reaching one. Let even
  N tend to infinity, theta=log2 3, gamma=1-theta/2,
  b=floor(gamma N), r=floor(N^(2/3)), k>=0 integral with
  k=o(r). For each integer 0<=u<2^k take all starts
  x+2^(N-k)u+2^N a with 1<=x<=2^b and 0<=a<2^N integral.
  Among the first 2N departure bits require N ones.
  Let S_N(u) and A_N(u) count such starts with initial and
  final r-bit blocks (1^r,0^r) and (0^r,1^r), respectively,
  both counts multiplied by sqrt(pi N) 4^r / 2^(b+N).
  Then S_N(u)=1+o(1) uniformly. Write R_N(u)=A_N(u)/S_N(u)
  for large N and M_N=min_u R_N(u).
  (a) R_N(u) tends uniformly to rho iff k=o(sqrt N).
  If k/sqrt N tends to c in (0,infinity), then
  0<rho exp(-c^2/4) erfc(c/2)<=liminf M_N<=limsup M_N<rho,
  with erfc(t)=(2/sqrt(pi)) integral_t^infinity exp(-y^2) dy.
  (b) M_N tends to zero iff k/sqrt N tends to infinity.
  In that regime take positive integers B,L with sqrt N=o(B),
  B=o(L), L=o(k), and put s=floor((N-r-k)/2-B).
  Choose d uniformly in 1,...,2^L excluding multiples of 5.
  For the single u=d/(5 times 3^s) mod 2^k the ratio tends
  to zero in probability and in mean.
  (c) For each fixed epsilon>0 and k>=1 the fraction of u
  with |R_N(u)-rho|>epsilon is O_epsilon(exp(-c_epsilon N/k))
  for some c_epsilon>0. [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13756, L13778, L13790, L13814]
created: 2026-12-23T00:44:19Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14383_common_edits_of_balanced_counts

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14383_common_edits_of_balanced_counts/_proof|_proof]]: Reduce both counts to one binomial weight. Couple state and
count through a passage of a fair walk, also for offset five.
The two passage parities give equal visiting masses. Averaging
an exponent gives strict loss at each positive fixed multiple.

***

**Exchanging the two ends of a balanced shortcut word gives a
count ratio that is uniformly stable under a common edit of
$o(\sqrt N)$ bits. A fixed positive multiple of $\sqrt N$ allows
strict loss, and a diverging multiple can drive the ratio to zero.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. A one records
an odd departure. Let $\rho$ be the natural density of starts
reaching one. For even $N\to\infty$ set
$$
 \theta=\log_2 3,\quad \gamma=1-\theta/2,\quad
 b=\lfloor\gamma N\rfloor,\quad r=\lfloor N^{2/3}\rfloor .
$$
Take any nonnegative integer sequence $k=o(r)$. For each integer
$0\le u<2^k$ take all starts
$$
 x+2^{N-k}u+2^Na,\qquad 1\le x\le2^b,\quad 0\le a<2^N,
$$
with $x,a$ integral. The same $u$ applies to every pair in both
counts. For large $N$, $b<N-k$, so the edit sets just the top
$k$ bits of the low $N$ bits.

Require exactly $N$ ones in the first $2N$ departures. Let
$S_N(u)$ count those starts whose first and last $r$ bits are
$1^r,0^r$ and let $A_N(u)$ count those with $0^r,1^r$.
Multiply both counts by $\sqrt{\pi N}\,4^r/2^{b+N}$.
Then $S_N(u)=1+o(1)$ uniformly. In particular for large $N$ define
$$
 R_N(u)=A_N(u)/S_N(u),\qquad M_N=\min_{0\le u<2^k}R_N(u).
$$

**(a) Uniform stability.** The ratios tend uniformly to $\rho$
if and only if $k=o(\sqrt N)$. If $k/\sqrt N\to c\in(0,\infty)$,
then
$$
 0<\rho e^{-c^2/4}\operatorname{erfc}(c/2)
 \le\liminf M_N\le\limsup M_N<\rho,\qquad
 \operatorname{erfc}(t)=\frac2{\sqrt\pi}\int_t^\infty e^{-y^2}\,dy.
$$

**(b) Vanishing minimum.** $M_N\to0$ if and only if
$k/\sqrt N\to\infty$. In this regime choose positive integers
$B,L$ with $\sqrt N=o(B)$, $B=o(L)$ and $L=o(k)$. Set
$s=\lfloor(N-r-k)/2-B\rfloor$. Draw $d$ once, uniformly from
$1,\ldots,2^L$ excluding multiples of five. The common choice
$$
 u\equiv d(5\cdot3^s)^{-1}\pmod{2^k},\qquad 0\le u<2^k
$$
gives $R_N(u)\to0$ in probability and in mean.

**(c) Typical edits.** For every fixed $\epsilon>0$ and $k\ge1$,
some $c_\epsilon>0$ gives
$$
 2^{-k}\#\{0\le u<2^k\mid |R_N(u)-\rho|>\epsilon\}
       \ll_\epsilon \exp(-c_\epsilon N/k).
$$

## What it says

The free upper bits give a binomial weight. Before the edit,
the low starts with $r$ initial ones still have enough binary
digits for a fair count after any translation. Most of the
contribution from $r$ initial zeros comes from the two sites of
the ordinary cycle. A single modular choice can change their
next count by more than the binomial width. This uses the map
with odd step $(3y+5)/2$ to prescribe a block of ordinary parities.

## What it does not give

Part (a) bounds the minimum at fixed $c$ without identifying
its limit. All three parts concern one specified interval of
input bits. There is no assertion about changes at arbitrary
positions. The estimate for typical edits is centered at
$\rho$ and supplies no lower bound of one at the unedited input.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]]
gives the count process near the time the initial height runs out.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
controls the state and count after prescribing an odd modulus
in the ordinary map.
[[theory/models_computation/tao_power_rate/L13838_one_cutoff_on_balanced_numerators/_index|L13838]]
imposes a congruence and a cutoff on a balanced numerator.
[[theory/g2_divergence/L14060_oscillation_of_balanced_counts/_index|L14060]]
fixes the terminal site. Here both end blocks are prescribed
and the same edit is optimized over an entire family of starts.

**The search behind "new".** A search on 2026-12-23 covered the
ledger, theory, research and library pages for balanced counts,
critical odd count, common edit, edit threshold and edited binary
words. The comparison is with the results above. No outside
literature search was made.

## Standing

Recorded at tier 0. The statement and argument come from working
notes on exchanging end blocks and varying a shared input block.
Two Astra readers separate from the writers and the card author
examined the notes, one deriving the comparison and one testing
the joint law, passage and fixed multiple estimates. The card
author, also Astra, derived the proof below, taking the cited
digit estimates and density law at their recorded standing.
These readings share a model family and give no independent
verification standing.

**Dependency roles.** All four inputs are at tier 0.
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (E2)]]
provides one more ternary digit jointly with the gap total for
the local replacement.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814, proof (6)]]
provides a small linear number of further digits.
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790, proof Sections 1 and 2]]
supplies the successive replacements with a delay before exact
agreement. The proof gives the changes for the offset five.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778(a,b)]]
gives existence of $\rho$ and positivity since one is a fertile head.

## How to verify

Read the [[theory/models_computation/tao_power_rate/L14383_common_edits_of_balanced_counts/_proof|proof]] in order.
Check the parity of the free binomial count, the delay between
replacement and observation, and the invariant restriction
$5\nmid y$. The strict loss at a fixed multiple uses both
parities of the passage date and an average over a common
exponent. All small cycles needed in that argument are checked
by the displayed paths.

## Roadmap

At $u=0$ the ratio tends to $\rho$. To deduce convergence one
would need, for example, an independent lower bound of one in
the limit along a subsequence. Indeed any miss yields a missed
odd site prime to three by taking the next odd return. Its first
minimum under the tilt $2^{i/128}T^i x$ is also odd, since an
even site would drop at the next step. It is still prime to
three and is a fertile head by minimality. By L13778 the missed
set would then have positive density.
