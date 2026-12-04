---
name: theory/models_computation/L9676_record_repeat_coverage_counterexample/_proof
desc: "One complete 306-letter source defeats record crowding, small block quotients, every strict mass-two pair and every expanding repeated block."
tags: []
sources: []
created: 2026-10-29T07:08:00Z
updated: 2026-10-29T07:08:00Z
---

# theory/models_computation/L9676_record_repeat_coverage_counterexample/_proof

***

This is the author-recorded proof of [[theory/models_computation/L9676_record_repeat_coverage_counterexample/_index|L9676]].

## Exact subject and original source

The full exponent array is held at
`wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/evidence/assets/repeat_counterexample.json`.
The asset also gives the original conductor and selected original
numerators. The checker recomputes them from the array; cached success
or a random seed is not an input to the proof. The word was obtained by
permuting 127 ones and 179 twos and rotating to its record. Its discovery
procedure is not required to verify it.

Compute D=2^485-3^306, then N_0 by the Horner recurrence
N<-3N+2^E, E<-E+e over the word, starting at N=E=0. Stream all
original numerators by 2^e_i N_(i+1)=3N_i+D and check closure. For
each maximal block of k letters, consisting of k-1 ones and its following
non-one exponent, include Q_s=(N_s+D)/2^k in the full numerator list.
The retained checks establish these exact inequalities:

    N_0 = min_i N_i > 3D,
    min_s Q_s > D,
    min{|a-b|: a,b in the full numerator list, a!=b} > 2D.

The corresponding displays are about 7212.334636108456,
278.359148205420 and 8.03743886282057. Decimal displays decide none
of the comparisons. Direct period tests establish primitivity and exact
power comparisons establish a unique record at zero. These facts rule
out record crowding, small block quotients and distinct strict pairs.

## Finite reduction for all repeated blocks

Suppose B^2 occurs in the infinite periodic word and h=|B|>=K. Equality
under shift h then holds for at least K consecutive places, hence for all
residues modulo K. Primitivity implies K divides h. Such a block comprises
whole periods and has 3^h<2^a, so it is not expanding.

It remains to test h=1,...,K-1 at each cyclic start i. The common-prefix
length L of the word and its h-shift is at most K-1, since otherwise h
would be a proper global period. The maximum repeat count at (i,h) is
r=1+floor(L/h). For an expanding B its numerator
Y=(3^h-2^a)x_i+C is positive and fixed, while Y/2^(ar) decreases as r
increases. Failure of the strict cylinder at the maximum r therefore
proves failure at every smaller allowed r.

The checker implements both direct cyclic comparison and a
longest-common-prefix recurrence. Their sets agree on exactly 131
expanding maximal occurrences. Every one satisfies the exact lower
bound in the statement. The least normalized value is about
15.4221199553215, attained at i=284 by (1,2)^4. This finite reduction
covers windows longer than one source period; it is not a period-16 scan.

## The finite mixed repair and the unchanged gap

Direct evaluation of the original numerators gives

    51x_5+149x_300-2650x_0+1144x_1 = (x_0-170587)/93312.

The vector has coefficient sum -1306 and the costs in the statement.
The exact image lies in (-2,0); its display is -1.75084303587847.
It is the forward-five/backward-six compiler of
[[theory/models_computation/L9673_two_sided_window_literal_compiler/_index|L9673, which explains this finite repair]].
The direct equality and band check also verify the vector independently
of its construction formula.

This is a rational source, not an ordinary integer cycle. The proof refutes
only coverage by the four stated sufficient rules on the rational domain.
Transporting their real lower bounds cannot make this source infeasible,
because it satisfies them all. Additional integer information might still
prove an ordinary-source supplier. This example makes no assertion that
all nonlocal or growing-coefficient constructions must fail.
