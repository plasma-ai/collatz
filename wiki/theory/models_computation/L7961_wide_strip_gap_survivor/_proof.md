---
name: theory/models_computation/L7961_wide_strip_gap_survivor/_proof
desc: Exact return loops and rational balancing in a wider pure-height strip.
tags: []
sources: []
created: 2026-10-27T18:45:00Z
updated: 2026-10-27T18:45:00Z
---

# theory/models_computation/L7961_wide_strip_gap_survivor/_proof

***

This is an author-recorded proof of
[[theory/models_computation/L7961_wide_strip_gap_survivor/_index|L7961]].
Use $A=1$, $B=2$ for the exponent of two in a gap step. The two words

$$
u=BBBABABAABBA,\qquad v=ABABBBABBBBABBAAA
$$

have exact native state lists

```text
u: 24,32,43,57,38,51,34,45,30,20,27,36,24
v: 24,16,21,14,19,25,33,22,29,39,52,69,46,61,81,54,36,24
```

Every $A$ input is divisible by three and every $B$ output is its native
floor value. Both words return to 24; all states are in $[14,81]$.
Their pure multipliers are

$$
c=2^{19}/3^{12}<1,\qquad d=2^{27}/3^{17}>1.
$$

Start at cumulative multiplier $C=1$. Append $u$ whenever $C>1$;
otherwise append $v$. At every block boundary, $c<C\le d$ holds:
if $C>1$, then $c<cC\le cd<d$; if $C\le1$, then
$c<dc<dC\le d$. Each concatenation is a native return to 24.

Let $h$ run through all pure prefix multipliers of $u$ and $v$, including
the empty prefix. At arbitrary intermediate times, the total multiplier
lies between $c\min h$ and $d\max h$. Direct rational products give

$$
c\min h=\frac{8388608}{14348907},\qquad
d\max h=\frac{2251799813685248}{617673396283947}.
$$

This proves the fixed wider-strip claim for the entire infinite word.

The construction concerns the difference maps. Even when each finite
prefix has translated native pairs by L7956, those pairs need not share
one prescribed endpoint across all prefixes. No infinite literal inverse
path of one positive integer is constructed. The conclusion therefore
blocks a height-only replacement for the critical driver; it does not
refute all-wide depth, the coverage conjecture, FAST, or boundedness.
