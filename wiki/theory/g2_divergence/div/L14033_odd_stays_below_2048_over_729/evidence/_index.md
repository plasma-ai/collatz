---
name: theory/g2_divergence/div/L14033_odd_stays_below_2048_over_729/evidence
desc: |
  Check the seven preceding phases, all possible carries
  before a return to zero, the moment coefficient and the
  inequalities for every group and component size.
tags: []
sources: []
created: 2026-12-17T06:04:49Z
updated: 2026-12-17T06:17:52Z
---

# theory/g2_divergence/div/L14033_odd_stays_below_2048_over_729/evidence

[[theory/g2_divergence/div/L14033_odd_stays_below_2048_over_729/_index|..]]

[[theory/g2_divergence/div/L14033_odd_stays_below_2048_over_729/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/div/L14033_odd_stays_below_2048_over_729/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/div/L14033_odd_stays_below_2048_over_729/evidence/main.py --quick
~~~

Both modes perform the same 111 checks in under a second
on a typical development machine. The program uses integer
and rational arithmetic, the standard library and the
repository's checker.

## Return to zero

For [[theory/g2_divergence/div/L14033_odd_stays_below_2048_over_729/_proof|Sections 1–2 of the proof]],
the program checks the logarithm brackets by integer powers
and encloses all seven preceding phases. At distance six the
strict inequality $D+2w<6c-2$ applies to the same $c$ as
the rotation. This use of the exact formula matters when
the ratio is near its upper endpoint.

Starting with $U_t=-1$ or $-2$, enumerate all possible
nonzero carries until the first zero, allowing every integer
$V$ of absolute value at most eight except where the phase
forces $V=0$. Keep only transitions with integral output
$(2^f U-V)/3$. The only surviving value after each of two,
four and six steps is $-4$. No path survives seven steps.
Allowing a free $V$ at the sixth date leaves survivors.
This is a control on these local equations, without asserting
that the additional paths can occur in an orbit.

## Counting and constants

For each length one through eight, test recovery from the
first power sums on every multiset from $\{0,1,2,3,4\}$.
Check the sixteenth moment coefficient and the strict bound
$a(R)<1/11$ by integer arithmetic. Check the slack in applying
Wu–Wang and all four ranges in Section 6 at their worst ends.
For each range the upper endpoint tests integrality of the
moments and the lower endpoint tests the bound on choices
for each group size. For the last component estimate check
every possible number of labels and entries at $\alpha=4/5$.

The checks do not verify Wu–Wang, the prime dilation argument,
the general polynomial comparison or the asymptotics.
