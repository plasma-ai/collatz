---
name: research/models_computation/nonlinear_divisibility_reserves/joint_energies/switch_arithmetic
title: "Switch arithmetic and the uniform clock gap"
desc: "A fixed-switch height theorem, exact incoming/outgoing constraints and integer clock payment leave switch-uniform lower bounds open."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T21:45:32Z
---

# Switch arithmetic and the uniform clock gap

***

GE_bin excludes an infinite positive-integer chain of the two native
blocks 1101110 and 1110110. The [block-word reduction](block_words.md)
gives the interior coordinates

```text
128t'=243t-d, d in {8,9}, n=36t-5.
```

All statements here are author-recorded. The conjecture and GE_bin remain
open. C implies GE_bin; no converse or strict weakening is established.
No separate implication to a recognized open problem is known.

## Fixed switch complexity

[[theory/models_computation/L9906_bounded_switch_source_height/_index|L9906 proves a source-height law for a fixed switch bound]].
For any fixed R and c<(14-log_2(243))/3 there is a constant C(R,c) with
H(t0)>=cj-C(R,c) on every j-block positive run having at most R changes.
The proof establishes nondegeneracy of the exact switch S-unit equation
and imports the published integer finiteness theorem. Its constant is
not made effective or uniform as R grows. A hypothetical aperiodic
infinite itinerary may have unbounded switch count, so it remains available.

## Incoming and outgoing arithmetic are different

For a nonempty prefix ending at t_j with last digit d_old, put
b=115t_j-d_old. The last recurrence makes b divisible by 243. This
residue cannot select the next digit: the single chain

```text
386520 -> 733784 -> 1393043 -> 2644605, digits [8,8,9],
a=115*386520-8=44449792,
b_1=84385152, b_2=160199937
```

has both b values zero modulo 243 but next digits 8 and 9. The correct
outgoing rule is

```text
b+d_old-d_next == 0 mod 128, d_next in {8,9}.
```

Residue 0 keeps the digit; residue 1 permits 8 to 9; residue 127
permits 9 to 8. Other cases stop. If a_next=b+d_old-d_next, then the
next endpoint defect is 243a_next/128. The incoming digit is instead
recovered by (-128t_j) mod 243. These use one actual integer; neither
test supplies independent source and quotient realizers.

For fixed a=115t0-d0 there is at most one positive t0 and first digit,
and the subsequent run is deterministic. That observation supplies no
uniform bound on how long the run continues.

## An effective bound with an unpaid switching cost

Let h=H(t0). Split a word of length j with r switches into r+1 constant
segments. A segment beginning at block L and of length ell forces
128^ell to divide 115t_L-d. Since t_L<=2^L t0, this implies
7ell<=h+L+6. Induction gives

```text
j <= (h+6)*((8/7)^(r+1)-1).                                 (1)
```

This effective estimate forces logarithmically many switches in a long
run from fixed t0, but its loss is exponential in r.

Let t_* be the root of the unique finite inverse history, B its length
and r its number of changes. Equation (1) gives a total natural quantity

```text
N(t)=(H(t_*)+6)*(8^(r+1)-7^(r+1))-7^(r+1)*B.
```

It decreases by 7^(r+1) on an edge without a switch. It fails on
24467 -> 46449: the common root is 12888, histories [8] and [8,9],
and values 13 and 202. Nonnegativity alone has not financed switching.

## Integer rounding and its repair

The binary-length clock H(t)-2B(t) drops only one on a block edge
whose height increases. The same 24467 -> 46449 edge has H values
15 and 16 and creates a switch. Consequently H-2B+(21/20)r has
drop -1/20; a real logarithmic margin cannot be used for H unchanged.

[[theory/models_computation/L9907_integer_switch_clock/_index|L9907 proves payment for the total integer expression]]

```text
R_*(t)=H(t^100)-200B(t)+105r(t),
R_*(t)-R_*(t')>=2.
```

**[GAP: common lower bound.]** Find C with R_*(t)>=-C for every
positive integer t. This would exclude infinite partial-map chains and
therefore GE_bin. The finite checks do not establish it. Its inverse
history is total, but the output is signed and not known to be bounded
below. Necessity of this sufficient condition is unknown.

One sufficient estimate in root coordinates, up to an absolute constant,
is

```text
100log_2(t_*) >= (200-100log_2(243/128))*B-105r-C.
```

Indeed t>= (243/128)^B(t_*-9/115) and t_*>=1. The fixed-switch theorem
provides constants depending on r; the needed common constant is not
supplied. The simultaneous outgoing mod-128 and incoming mod-243
constraints must be retained in any attempt at that uniform estimate.

## Exact first tests and limitations

The [evidence contract](evidence/_index.md) describes `switch_words`.
It replays all 8190 words of lengths 1 through 12, their positive
compatible sources and native block guards, the switch identity,
primitive gcd bounds, (1), and the displayed counterexamples. The
minimum tested R_* drop is 2 and its minimum tested value is 317.
These are sample statistics, not global minima.

The exact congruence tree exhausts t0<2^28. Counts admitting depths
1,2,3,4 are 4194304,65536,1024,16 and no source admits depth five.
It computes the full maximal-run (H,j,r) histogram; the smallest
H(t0)-2j is 3. This is a finite first test only.

The height arguments require ordinary positive integers. The primitive
integer normalization has no analog for unrestricted 2-adic points.
The clock concerns the particular partial map above, not every edge of
3x-1 or 5x+1; no claim is made that it descends on their cycles.

The [[research/models_computation/nonlinear_divisibility_reserves/inverse_history/root_reserves|root-compensated guarded reserve]]
keeps this common-floor problem open while replacing it in one construction
by an invariant root-dependent floor. Its bounded period check proves
payment on exit components; positivity on the remaining components is a
separate open condition. The
[[research/models_computation/nonlinear_divisibility_reserves/inverse_history/joint_arithmetic|joint cylinder identity]]
explains why incoming and outgoing residues cannot be counted as independent
extra constraints, and the
[[research/models_computation/nonlinear_divisibility_reserves/inverse_history/periodic_defects|periodic-credit counterfamily]]
exhibits an unpaid creation jump on an actual root edge.
