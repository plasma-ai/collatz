---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/first_entry
title: First entry into smaller-source orbits
desc: Persistent smaller-ancestor membership differs from first-entry flux; complete positive merge witnesses and a valuation functional retain the original source without implying infinite exhaustion.
tags: []
sources: []
created: 2026-10-28T04:31:12Z
updated: 2026-10-28T04:31:12Z
---

# First entry into smaller-source orbits

For a deterministic map T and a fixed positive source n, put
U_n=union_(1<=m<n) O(m), where O(m) includes m itself. This set is
forward invariant. Along x_t=T^t(n), the sets

$$C_t=\{m:1\le m<n,\ x_t\in O(m)\}$$

are increasing. Thus E_t=1_(C_t nonempty) is nondecreasing, and
its sum over an infinite time axis is either zero or infinite.
The first-entry indicator has total at most one, while the total
new-source flux sum_t |C_t minus C_(t-1)| is at most n-1, taking
C_(-1) empty. These are different observables.

A decaying estimate for independently sampled endpoint membership
cannot therefore be assigned to E_t on one actual orbit. Nor does
summable first-entry supply prohibit arithmetic exhaustion. For
example, the disjoint conditions v_3(n)=j, j>=0, exhaust all positive
integers although their densities 2/3^(j+1) are summable. No
probability model here proves or refutes the needed pointwise
acceptance theorem for L528.

## Stopping segments and actual merges

A least positive ancestor of a target, if smaller than that target,
first reaches it before dropping below its own start or repeating a
vertex. A drop would give a smaller ancestor, and a repeated vertex
before the first hit prevents a later first hit. The source itself
must also be included at time zero: the target 3 has least ancestor
3, but its subsequent shortcut orbit 5,8,4,2,1,2,... never returns
to 3. A generic stopping scan is not known to terminate on a
hypothetical smaller divergent source. Cycle detection is necessary
even for bounded controls: the 5x+1 history
5,13,33,83,208,104,52,26,13,... never falls below its start.

The following actual positive merges occur after the end of each
source's initial F prefix. The displayed times are checked merge
times, not claimed minimal entry times; m is not claimed the least
ancestor. At every later original endpoint, this same m remains an
ancestor by forward invariance.

| Original n | Original time t | Endpoint x_t | Smaller m |
| ---: | ---: | ---: | ---: |
| 1096359 | 41 | 1267292 | 750987 |
| 1455847 | 35 | 1329640 | 1329640 |
| 16324603 | 31 | 8835206 | 5890137 |
| 29152999 | 52 | 107955848 | 28432815 |
| 31767291 | 40 | 24480020 | 16320013 |
| 43882491 | 46 | 128395307 | 22544031 |
| 51919611 | 35 | 47418653 | 31612435 |

The shared
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|evidence driver]]
replays both complete positive histories, their identical suffixes
and their full affine price at the common endpoint. In particular,
n=16324603 has

$$m=(387420489n+768999021)/1073741824=5890137.$$

Its original prefix has 19 odd steps and length 31; the alternative
has one odd step and length one. The negative excess is consistent
with the
[[theory/g2_divergence/L4714_fixed_odd_inverse_minimum/_index|fixed-odd obstruction on F prefixes]],
because the original history has already left F.

## A valuation functional and its echo obstruction

For 3x+1 and r=v_3(4y+1)>=2, define

$$M(y)=2^{r-1}(4y+1)/3^r-1.$$

When positive, this is an actual predecessor following shortcut
parity word 1^(r-1)01. More generally, direct affine composition
for T_(a,b) gives

$$(a-2)m+b=
\frac{2^{r-1}\big(4(a-2)y+(4-a)b\big)}{a^r}.$$

The signed numerator is 4y-1 and the quinary numerator is 12y-1.
Integrality, positivity and parity are checked before treating a
candidate as an actual ancestor. The functional recovers the
displayed smaller sources for n=1096359,29152999 and 43882491,
at r=3,5 and 6 respectively.

It does not force descent on F. An F block of depth d sends u to z,
and its next odd shortcut step sends z to y. Then

$$4y+1=3^{d+1}(u+1)/2^d.$$

If u=1 modulo 3, the valuation is exactly d+1, so M(y)=u. Every F
block output is one modulo 3. Thus the functional can simply recover
the already known source. The signed cycle 5,7,10 survives its
corresponding functional; the finite quinary source-7 control gives
no smaller source during the first 2000 steps. No divergence is
inferred from that finite control.

The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/inverse_branches|mixed-branch and source-height construction]]
repairs this narrow word family by allowing true inverse choices
with exact phase and price. A theorem forcing first entry on the
actual divergent-H2 orbit remains open.
