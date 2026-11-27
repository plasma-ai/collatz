---
name: research/basin_section_rigidity/stateful_descent/recursive_capture/packet_interfaces/compilation
desc: "Two finite compiler interfaces separate unbounded word parameters from the unresolved original-preserving outer transition."
tags: []
sources: []
created: 2026-10-28T08:30:00Z
updated: 2026-10-28T08:30:00Z
---

# research/basin_section_rigidity/stateful_descent/recursive_capture/packet_interfaces/compilation

***

The shared-companion and packet-normalized compilers solve different inner
queries. They may be combined only by preserving the same original and
checking the complete affine identity at the join.

## Symbolic long-run query

In w=x+1, use o(w)=3w/2, u(w)=(3w+1)/4 and p(w)=(w+1)/4.
For B starting with u or p, write B(0)=c/2^{b_B}, c positive odd.
The reduced count query for f=p o^k B has a=k+alpha, b=k+beta and

\[
 D=3^k A+2^k C,\quad
 A=2\cdot 3^\alpha-3^{a_B}2^{\beta-b_B-2},\quad
 C=c2^{\beta-b_B}>0.
\]

At a fixed count pair, the binary residue uniquely forces the next non-o
letter. A negative A bounds k; A=0 exposes the one variable run and a finite
suffix. Every other non-o decision decreases b-a. Thus
[[theory/models_computation/recursive_capture/L5858_symbolic_run_decoder/_index|L5858]]
compiles the full all-k query without enumerating non-o patterns. Its
finite fallback is part of completeness, not a numerical approximation.

At two runs, positive-offset separation gives

\[
 \sum K_i(2/3)^{j_i}=A+D(2/3)^k+C(2/3)^{k+l},\qquad K_i,D,C>0.
\]

A negative residual bounds one run, and two zero residuals force the
separated form ruled out by the no-gain/monomial finish argument. This gives
[[theory/models_computation/recursive_capture/L5861_two_run_exceptional_strips/_index|effective exceptional strips]]
for each fixed B. It does not exclude a growing suffix or changed companion.

## Packet cut and bounded extra depth

The [[theory/models_computation/recursive_capture/L5862_native_packet_potential/_index|native potential]]
reduces arbitrary balanced inverse prefixes to B_y(n), where a>=0 and
3y+1<=7*2^a. If a first capture needs at most s further divisions, then
2^(a+s)<3^s. This bounds a and y independently of the huge packet clock.
At fixed t, the native membership test stops after 2t non-p steps; a p-only
string decreases a positive native state. A symbolic all-t catalogue must
retain any unresolved native candidates instead of guessing their basin.

For n>=s3^s, a first numerical capture has strict total slope below one.
Conversely a guarded strict-slope output captures throughout that size range,
as proved in [[theory/models_computation/recursive_capture/L5863_bounded_extra_trit_compiler/_index|L5863]].
The slope bounds all P padding, giving a finite exact residue query. Equal
remaining residue and division count permit retaining the least binary
exponent. This compression is not valid for unrestricted offset-sensitive
queries below the stated size bound.

## Complete anchor reserve

For a positive anchor v, complete every owner orbit 0,...,v+1 and let M be
the maximum of their union. A strictly contracting normalized tail at B_y(v)
ends at an owner at mostv+1. Therefore

\[
 2^a(3v+2)\leq 3M+2,\qquad 3y+1\leq 7\cdot 2^a.
\]

The candidate set is finite. After its native membership tests are supplied,
every tail is the reverse of an occurrence prefix in that complete union.
There is no tail-depth cutoff. Each occurrence supplies an affine endpoint,
an exact ternary guard and a numerical threshold by
[[theory/models_computation/recursive_capture/L5866_completed_anchor_compiler/_index|L5866]].
The universal induction can call this compiler only when the owners have
already been justified, for example v+1<n. It cannot use n's convergence
to finish n.

At anchor 7 no normalized strict-slope tail exists at any depth. At 22 there
are three owner occurrences and at 70 twenty. The complete finite table is
in [[research/basin_section_rigidity/stateful_descent/recursive_capture/packet_interfaces/finite_domains|the finite domains]].
The number counts occurrences, not distinct cylinders.

None of these terminating internal procedures guarantees a productive anchor
or bounds how many actual forward exits an unchanged original needs.
