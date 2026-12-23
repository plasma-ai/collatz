---
name: theory/g2_divergence/L14395_first_same_time_meetings_on_two_clocks
desc: |
  For an explicit family of starts X=8^r a-5, the first
  same-time meeting with any smaller start occurs at step
  3r+8 on the shortcut map and 5r+11 on the ordinary map.
  Exponentially many smaller starts match the odd count at
  both first dates, before X descends.
tags: []
sources: []
id: L14395
statement: |
  On positive integers let T, F and V halve even inputs and
  send odd x to (3x+1)/2, 3x+1 and (3x-1)/2 respectively.
  For integers r>=14, a>=1 with B=9^r a congruent to 177
  modulo 256 put A=8^r a, X=A-5 and E=(81B-1)/256.
  For H=T or F let t_H be the first integer i>=0 with
  H^i y=H^i X for some integer 0<y<X, regardless of odd
  count. Then (t_T,T^(t_T) X)=(3r+8,E) and
  (t_F,F^(t_F) X)=(5r+11,2E). For each H, H^i X>X at every
  1<=i<=t_H. Among the smaller starts meeting X at t_H,
  those with the same number 2r+4 of odd departures before
  t_H are exactly A-b for positive integers b reaching one
  under V with r-4 or r-3 even departures before first entry.
  This common set has least member A-2^(r-3) and at least
  2^floor((r-4)/6)+2^floor((r-3)/6) members.
  For r=32j-2 with integer j>=1 one may take a=1.
  Then y=(2X-1)/3 is a smaller positive start with
  T y=F^2 y=X.
  [map: shortcut T and ordinary 3x+1]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T02:45:43Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14395_first_same_time_meetings_on_two_clocks

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14395_first_same_time_meetings_on_two_clocks/_proof|_proof]]: Test the two parents of the first common shortcut value.
Seven inverse steps at either parent give a short list.
Reflection bounds the odd counts at the earlier date and
identifies the smaller starts at the meeting.

***

**A start can remain the least positive source of its endpoint for
arbitrarily many steps, then meet exponentially many smaller starts
at once. The same examples work on the shortcut and ordinary maps.**

## Statement

On positive integers let $T,F,V$ halve even inputs. For odd $x$ put
$$
 T(x)=(3x+1)/2,\qquad F(x)=3x+1,\qquad V(x)=(3x-1)/2 .
$$
All paths start at date zero and continue through one. For
integers $r\ge14$, $a\ge1$ take
$$
 B=9^r a\equiv177\pmod{256},\qquad
 A=8^r a,\qquad X=A-5,\qquad E=(81B-1)/256 .
$$
For each $r$ this selects one odd class of $a$ modulo $256$.

For $H=T,F$ let $t_H$ be the first date $i\ge0$ at which
$H^i y=H^i X$ for some positive integer $y<X$. Allow any odd
count on the competing path. Then
$$
 (t_T,T^{t_T}X)=(3r+8,E),\qquad
 (t_F,F^{t_F}X)=(5r+11,2E).
$$
On each path $H^i X>X$ for every $1\le i\le t_H$.

Call a meeting balanced if the paths also have the same number of
odd departures, counting inputs at dates $0$ through $t_H-1$.
This count for $X$ is $2r+4$ on both clocks. The set of smaller
starts giving a balanced meeting at the first date is the same for
both maps. It consists exactly of the integers $A-b$ such that
$b$ is a positive integer reaching one under $V$ with $r-4$ or
$r-3$ even departures before first entry. Its least member is
$A-2^{r-3}$ and its size is at least
$$
             2^{\lfloor(r-4)/6\rfloor}
             +2^{\lfloor(r-3)/6\rfloor}.
$$

## What it says

For instance take $a=1$ and $r=32j-2$ for any integer $j\ge1$.
Then
$$
 X=2^{96j-6}-5,\quad t_T=96j+2,\quad t_F=160j+1,\quad
 E=(3^{64j}-1)/256 .
$$
In this subfamily a smaller start $(2X-1)/3$ already reaches
$X$ in one shortcut or two ordinary steps. Allowing different
arrival dates would put first contact at date zero on the
reference path.

With equal dates, every balanced smaller start reaches $E$ from
$2E$ on the shortcut clock, while $X$ arrives from an odd input.
On the ordinary clock they first meet at $2E$ itself.

## What it does not give

The exclusion through the preceding date covers every smaller
positive start. The list at the first date classifies only
balanced meetings. The examples vary the starting integer and
give no general descent bound.

## What was on file and what is new

[[theory/spine_potential/L1563_negative_five_join_clock/_index|L1563]]
uses reflection to compare sources by a height at the end of
$(110)^r$. For $8^r-5$ with $r\equiv13\bmod32$,
[[theory/spine_potential/L1565_shifted_mersenne_shadow_join/_index|L1565]]
gives a particular meeting at shortcut dates $3r+8$ and $2r+10$.
[[theory/models_computation/source_elimination/L10033_shallow_meeting_delayed_descent/_index|L10033]]
allows arbitrarily long delay before descent after a meeting at
dates nine and one.
[[theory/g2_divergence/pole_excursions/L10370_unbounded_first_trade_delay/_index|L10370]]
delays the first opportunity to reach the endpoint in strictly
fewer steps with the same odd count.

[[theory/g2_divergence/L14002_counts_at_one_fixed_start/_index|L14002]]
counts matching starts prime to three at prescribed dates for a
fixed odd input preceded by halvings. The
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/meeting_dates|first-date estimate accompanying L14135]]
concerns predicting when a prescribed list of multiples meets.
[[theory/g2_divergence/L14186_delayed_first_contact/_index|L14186]]
bounds avoidance of smaller starts with unrestricted arrival
times under a Subspace Theorem hypothesis.
[[theory/g2_divergence/L14217_prescribed_parity_before_unrestricted_contact/_index|L14217]]
prescribes a parity suffix while excluding all smaller visitors
through the segment, again allowing any arrival time.

Here the minimization ranges over **all** smaller starts with
equal arrival dates. The result gives both first dates and
counts balanced meetings at those very dates.

**The search behind "new".** The search on 2026-12-23 covered the
ledger, theory and research pages and library cards. Terms included
“same-time meeting”, “first simultaneous meeting”, “first
synchronous meeting”, “negative five”, $8^r-5$, $3r+8$ and
$5r+11$. The comparison is internal to the corpus. There was
no external literature search or priority assessment.

## Standing

Proved at tier 0, recorded by Plasma AI. The construction comes
from a working argument on simultaneous meetings. Two readers
(Astra), distinct from the writer of that argument and the card
author, checked the seven- and eight-step suffix lists and both
clocks. The card author derived the proof throughout,
using the two parents of $E$ to reduce both lists to seven
inverse steps. No formal proof or independent verification
record is filed.

**Dependency roles.** The proof is elementary and self-contained.
The linked results are comparisons only.

## How to verify

In the [[theory/g2_divergence/L14395_first_same_time_meetings_on_two_clocks/_proof|proof]],
generate each child in (2) by the stated parity of its exponent.
Check that discarding excess odd steps leaves the required
length bound in (3). For the ordinary clock, check compression
at the odd endpoint and after appending the final halving.
The lower count follows by reversing first-hit paths modulo nine.

## Roadmap

The construction and the classification of its balanced first
meetings are complete.
