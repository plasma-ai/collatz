---
name: research/models_computation/nonlinear_divisibility_reserves/compatible_continuations/power_continuation
title: "Power-linked continuation and its moving cost"
desc: "The actual quotient permits every finite suffix; a published valuation bound controls fixed depth but leaves uniform payment open."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# Power-linked continuation and its moving cost

***

The [creation-domain boundary inequality](../finite_windows/creation_domain.md)
is still open on m=2^k-1, z=(3^k-1)/2 for odd k>=3. Its exact
score ceiling is max((h(z)+1)^2-1,V_(2k^2-k-1)(z)). All legal
extra quotient-tail scores must lie below this value. The statements
below restrict compatible continuations, without asserting that inequality.

## A forced second core does not settle the tail

[[theory/models_computation/L9930_power_family_continuation/_index|L9930]]
gives r=v2(k+1) and
U(z)=(3^(k+1)-1)/2^(r+2)<z. If r>=2, the second core has
smaller height and F_2 pays that second core by its general lemma.
The first core's extra tail remains uncontrolled.

For k=2s-1 with odd s>=3, the second image is v=(9^s-1)/8.
The identity v2(f(a)-f(b))=v2(a-b) for f(s)=(9^s-1)/8
gives a permutation modulo every 2-power. Combining it with the
literal parity-cylinder bijection realizes every finite odd-start
word from some ordinary positive source m. Taking s sufficiently
large in the unique residue class proves the no-halt guard for the
whole finite word. This is forall word, exists source, not one
ordinary source for an infinite word.

Thus each exact next pair of odd/even lengths (K,A)>=1 is possible.
For example (K,A,s)=(3,1,31),(4,1,7),(6,1,23),(3,5,143),
(6,5,2967). At s=7 the path z=797161->v=597871->1513363
already exceeds the preceding z. Repeating the exact pair (2,1)
B times gives 8^B(x_B+5)=9^B(v+5). For B=3,
2048x_3=2187z+5069>2048z; s=291 mod1024 realizes this
continuation. The combined eleven-symbol word 10110110110 is
distinct from both words of the separately specified eleven-step
language. This example establishes no implication about that language.

The targeted s=3,7,15,23,55,87,291 score tests all give zero
F_2 payment margin at the original m->z core. Their first peak
times are 42,23,35,56,117,185,602. Only the s=3 source window
is unfinished. Finite suffix freedom has not refuted F_2.

## Fixed-depth arithmetic estimate

[[theory/models_computation/L9931_moving_offset_core_bound/_index|L9931]]
uses the published
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud--Laurent two-logarithm estimate]]
as an explicit external premise. The actual original-exponent identity is

```text
x_t=(3^(2s+o_t)+D_t)/2^(t+3), D_0=-1,
5<=D_t<=7*3^t-8*2^t and 3 does not divide D_t for t>=1.
```

At an odd core E=2s+o_t,J=t+3,C=D_t+2^J. Both creation and
exit are exact valuations of 3^E plus the appropriate actual offset.
For P(s,t)=500(2t+3)max(bitlen(2s+t)+2,10)^2,
the next core boundary obeys t_next+3<=P(s,P(s,t)). Consequently
each fixed number r of post-v cores uses O_r((log s)^(4r))
steps. For every fixed r and sufficiently large odd s those r cores
all exist and remain above the original m. A fixed number of later
cores therefore cannot guarantee return below the original source.

This does not contradict peak capture. It also cannot be iterated
at a cost independent of r: C changes with the actual word. On the
s=3 path the first six offset heights are 5,12,18,20,25,28.
Replacing them by the initial constant 7 would discard the input
that the published bound charges.

## Two exact failures of a natural history credit

The rational credit G=3^E/C strictly decreases on every complete
core in this represented history, since

```text
C_next=3^k C+2^(J+k)(2^a-1), E_next=E+k.
```

Its natural quantizer floor(G) is nonincreasing but need not pay.
Starting from s=15, the actual 175->445 core of weight5 occurs
at t=202->207, E=134->138, with

```text
C_source=455230508095206099813614188095701670125631010215601079885665063,
C_target=37696423434372297105980233827030510532667479760280477402413174615.
```

Both quantizers are 18. Multiplying by current size also fails:
on s=3, 103->175 has (t,E,D,C)=(3,8,31,95) then
(7,11,2053,3077). The value floor((x+1)G) rises from7182
to10132. The evidence replays these histories one shortcut step
at a time, independently of the complete-core formulas.

The credit also depends on its history: at x=175 its floor is57
on the s=3 history and18 on the s=15 history. A full unit rank
cannot assign these values to x without a proved intrinsic choice
or an additional well-founded lift. Subtracting elapsed core count
would pay but has no established common lower bound. None of
these failed repairs refutes a different natural nonlinear construction.

[GAP] A uniform bound on the changing offset cost, or a natural
reserve on its actual compatible states with a proved common floor,
is still missing. It must imply the score/height tail inequality or
otherwise pay every unit edge. The fixed-depth estimate alone does not.
