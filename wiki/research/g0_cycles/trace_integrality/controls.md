---
name: research/g0_cycles/trace_integrality/controls
desc: "Complete least-rank changed-forcing controls and the exact limits of height-restricted descent."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/g0_cycles/trace_integrality/controls

***

All maps in the table are the actual positive integer odd map
x -> (3x+b)/2^v2(3x+b). The distinguished fixed cycle is x=b.
The normalized unit-forcing sources x/b are rational; they are not ordinary
positive integer 3x+1 sources. The
[[theory/g0_cycles/L2633_complementary_denominator_descent/_refutation|minimum-bound argument]]
makes each finite rank census exhaustive for its stated period bound.

| b | Period bound K | Uniform bound on a possible cycle minimum | Complete cycle types (period,total), with multiplicity | Least nonfixed rank |
|---:|---:|---:|---|---|
| 191 | 24 | 28033 | one (1,2), one (24,46) | (24,1519) |
| 277 | 63 | 330207 | one (1,2), one (63,120) | (63,7889) |
| 251 | 50 | 299213 | one each of (1,2), (40,74), (50,80) | (40,15787) globally; (50,319051) when min >=3b |
| 233 | 8 | 7412 | one (1,2), fifteen (8,13) | (8,4201) |
| 499 | 10 | 15874 | one (1,2), forty-one (10,16) | (10,23507) |

The first two sources cancel the complete complementary factor, for quotient
counts (12,23) and (21,40), yet have no nonfixed lower rank at any density.
The second has odd gcd three. The 251 source has min=1445>3*251 and
q=251 divides Delta_(25,40). Its only shorter nonfixed cycle has minimum
91<251. It is least among the cycles with normalized minimum at least three,
not least globally. This refutes the height-restricted rational repair, not
an ordinary-only supplier.

The coprime least-rank control at b=233 is

```text
e=(1,2,1,2,1,2,2,2),
x=(1907,2977,2291,3553,2723,4201,3209,2465).
```

Its minimum exceeds 8b. All 792 positive (8,13) words are additionally
checked: exactly 120 are integral, representing fifteen cycles and their
rotations, and none has maximum below 4201.

The even-gcd least-rank control at b=499 is

```text
e=(1,1,2,1,2,2,1,2,1,3),
x=(8837,13505,20507,15505,23507,17755,13441,20411,15433,23399).
```

Its minimum exceeds 17b. Delta_(10,16)=13*499 and Delta_(5,8)=13;
the normalized source is integral at the target prime thirteen and misses
the complementary prime 499. This strengthens target-local controls by
retaining leastness and large normalized height.

The free-closing-window test admits only the fixed point on all five
displayed rank witnesses. It succeeds on the
[[theory/g0_cycles/L2634_free_closing_window/_proof|coprime 3x+5 source]]
and repairs the unmodified subsequence failure at 3x+11: its source word
(1,1,2,2,1,1,3,3) supplies the prefix (1), which closes with exponent five
to the target (1,7). The latter target has normalized minimum below one.

The signed and window tests also include 3x-1 cycles through 5 and 17,
negative 3x+1 cycles through -1,-5,-17, and 5x+1 cycles through 13 and 17.
For 3x-1 the smaller nonbasic target through five is available from seventeen
but not from five. The two named 5x+1 sources supply only its basic cycle
(1,3) through a shorter window. No argument may conclude ordinary cycle
exclusion merely from properties those controls retain.
