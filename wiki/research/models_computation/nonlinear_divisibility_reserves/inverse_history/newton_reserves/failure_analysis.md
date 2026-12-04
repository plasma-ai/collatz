---
name: research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/failure_analysis
title: "Scoped failures of Newton reserve repairs"
desc: "Actual alternating paths and small roots distinguish failed formulas from still-open native floors; bounded integer forcing loses the binary history."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T00:42:45Z
---

# Scoped failures of Newton reserve repairs

***

Use the notation and exact native dictionary of
[[theory/models_computation/L9918_native_arc_dictionary/_index|L9918]].
All failures below are failures of their stated formulas or relaxations,
not refutations of a native language exclusion or the full conjecture.

## Positive unscaled energy and polynomial-height normalization

For p=q+1, put c_m=Delta^m(e_(j+1)-e_j) at j=0. The carry
identity is

```text
k+sum_(j<m)c_j q^j=q^m A_m.
```

For an alternating binary word beginning 0, c_m=(-2)^m and

```text
A_m=(k+1/(2q+1))q^(-m)-(-2)^m/(2q+1).
```

Every finite word has one compatible residue modulo q^L. Its least
positive source can be lifted by a multiple of q^L to make it a
positive inverse root: among p lifts at most two have predecessors.
This preserves all literal blocks and gives k=O(q^L). Near the end
of a long alternating prefix, |A_m| grows like 2^m. Thus any fixed
positive A_m^2 correction eventually creates more credit than the
raw 9/8 clock's at-most-100 edge drop. A negative correction instead
weakens the lower bound; neither sign rules out general nonlinear
carry readouts.

Normalizing by q^m loses the discrete gap. At the actual 9/8 root
k=1986882188545807, a 17-edge alternating prefix has last carries
-512,1984,-3848,7711, while the last four values of
floor(100bitlen(k)^2(|A_m|+2^m)/8^m) are zero. There are
nonterminal literal edges among them. More generally any fixed
polynomial in bitlen(k) fails on this family: bitlen(k)=O(L) while
the normalized tail decays geometrically. This does not refute
exponential root credit or a different quantizer.

## Linear root credit fails; quadratic root credit remains open

Let V_B=(|A_B|+2^B)/q^B, rho=(2q+1)/q^2 and
J_a(x)=min{j>=0:a^j x<=1}. The actual 9/8 path

```text
(K,e): (7,0),(8,1),(9,1),(10,0),
n:     107,121,137,155,
A:     7,1,0,0
```

has kV values 56,21/8,7/16,7/64 and J_rho(kV) values 4,1,0,0.
The final literal block 101 edge fails strict payment. The alternative
ceil(kV)-1 also fails there, with values 55,2,0,0.

The native k^2V floor remains open and passes its specified first
tests. A universal q>=3 version is false: at p,q=4,3 and root (2,0),
the actual K values 2,3,4,5,7,9,12,16 and labels
0,1,1,0,1,0,0,0 have J_rho(k^2V) values 10,6,3,1,0,0,0,0.
This is a ratio control, not a counterexample to 4/3 termination.
The repaired switched sum reserve of
[[theory/models_computation/L9923_switched_sum_newton_reserve/_index|L9923]]
has proved zero/one-switch floors, and the max reserve of
[[theory/models_computation/L9919_max_newton_reserve/_index|L9919]]
extends those finite switch ranges. Both all-r floors remain open.

## Current-size credit can pay the floor while losing descent

For 9/8 define Xi_B=5K_B^12(|A_B|+2^B)/8^B. Its floor is
unconditional: K_B>=(9/8)^B(k-1/9), 2*9^12>8^13 and
5*8^12>9^12 imply Xi_B>1 on every finite positive path.
Nevertheless the actual root (236860864,0) has
(K_9,A_9)=(683700679,0) and (K_10,A_10)=(769163264,2).
On the literal block edge 10939210859 to 12306612217,

```text
Xi_10/Xi_9=(769163264/683700679)^12 *513/2048 >1.
```

Its integer ceiling increases. The sharper current-size max reserve
also fails there, with equal J ranks 1747,1747 as proved in
[[theory/models_computation/L9921_current_size_newton_reserve/_index|L9921]].
The GE and eleven-step versions remain open on their low-amplitude
domains. This distinguishes lower-bound construction from payment;
automatic positivity does not imply descent.

## Exact missing inputs

| Attempt | Disposition | Missing input or exact failure |
| --- | --- | --- |
| Fixed-switch segment bounds | Insufficient for uniformity | The root exponent grows as a geometric sum in log_q p |
| Native k^2V quantizer | Open | Native all-input floor; the general q>=3 assertion is false |
| Sum and max switched quantizers | Open globally | Actual binary-history floors beyond the proved finite switch ranges |
| Current-size max quantizer, 9/8 | False | Literal edge has 1747 to 1747 |
| Current-size max quantizer, GE/eleven | Open | Actual low-amplitude payment, or sufficient high-amplitude exclusion |
| h>4 forces amplitude at least 4 | False | 13/8 path (3,0),(5,1),(8,0),(13,0), signal 11/4 |
| Free bounded integer forcing | False as a substitute | L9922 reconstructs e_8=-76 after a genuine native prefix |
| Future-switch lexicographic tuple | Open at totality | Needs future switch count by a proved total all-input method |

The integer clipping hypothesis is essential: if integer X drops by
at least 1, its positive part pays exactly at sources X>=1. A merely
real statement with the same one-unit conclusion fails at X=1,X'=1/2.
The retained raw clocks are integer valued; the rational quantizers
use the different exact criterion J_a above.

## Counting remains a separate unsupplied input

Let I be the positive integers t with infinite native GE paths and
lambda=243/128. If I is nonempty it contains a strictly increasing
forward orbit with t_j<lambda^j t_0. Hence

```text
|I intersect [1,X]| >= log_2(X)/log_2(lambda)-O(log_2(t_0)+1).
```

An upper bound c log_2 X+O(1) with a fixed c<1/log_2(lambda)
would therefore exclude I; if I is empty such a bound is automatic.
The finite-cylinder count only gives O(X^(1/7)): choose L with
128^L>X, and each of the 2^L compatible residues contributes at
most one positive integer below X. No logarithmic bound with the
required coefficient follows. This names the exact missing counting
input without replacing a pointwise orbit by a density assertion.

General rationality or analytic-capacity diagnoses, recalled threshold
constants, and proposed decoupling obstructions have not been re-derived
here. They are neither premises nor proved barriers to a natural-rank
construction. The exact native counterexamples above are the retained
obstructions at their stated scopes.
