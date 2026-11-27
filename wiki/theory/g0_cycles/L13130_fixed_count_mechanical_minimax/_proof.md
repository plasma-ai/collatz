---
name: theory/g0_cycles/L13130_fixed_count_mechanical_minimax/_proof
desc: "Mechanical words uniquely minimize fixed-count maximum, but their conductor blocks ordinary target admission."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g0_cycles/L13130_fixed_count_mechanical_minimax/_proof

***

## Maximum minimization

For a word v of length K with prefix sums Q_t, let
C(v)=sum_(t=0)^(K-1) 3^(K-1-t)2^Q_t and C_i=C(rot_i v).
Its normalized cyclic phase is C_i/D.

For any positive word let P_j be its prefix clocks. Extend the rational
discrepancy KP_j-Aj periodically. Choose j where it is minimal. Then

    P_j(t)>=ceil(At/K), 0<=t<=K,
    C_j>=C_up=sum_(t=0)^(K-1) 3^(K-1-t)2^ceil(At/K).

The first inequality follows because the discrepancy after t steps is
at least its initial value; integrality supplies the ceiling. Every
length-t factor of the lower mechanical word has clock at most
ceil(At/K). A rotation attaining the upper mechanical prefix path exists:
write h=gcd(K,A), k=K/h, a=A/h; its intercept can be (k-1)/k,
since the multiples of a run through all residues modulo k. At that
intercept every prefix clock is ceil(at/k). Thus the mechanical maximum
is C_up/D and attains the universal bound.

If an arbitrary word attains that bound, the chosen phase j has
C_j=C_up. All summands have positive weights and every individual
prefix is at least its upper mechanical value. Equality therefore
forces every prefix to equal that value. The word is an upper mechanical
rotation, proving uniqueness. The argument includes h>1 and the
constant mechanical case.

## Complete conductor and denominator cost

The reduced mechanical word has coprime counts (k,a)=(K/h,A/h).
When k>1 its consecutive letters e,e+1 have coprime multiplicities.
The [[theory/g0_cycles/L11671_christoffel_conductor_transfer/_index|conductor transfer identity]] applies to these two one-letter blocks: their commutator is -2^e,
a unit modulo odd D_0, so gcd(D_0,C_0)=1. If k=1, C_0=1 directly.
The original word repeats this reduced word h times. Both carry and
divisor acquire the same geometric multiplier

    F=sum_(r=0)^(h-1) 2^(a r)3^(k(h-1-r)),
    C=F C_0, D=F D_0.

Hence D/gcd(D,C)=D_0, including its complete prime powers.
This is exactly the scoped specialization of L11671 used here; no
external logarithmic estimate is a premise.

In log2 3<A/K<2, D_0 is positive and cannot equal one. Indeed
2^a-3^k=1 with a>=3 would give 3^k=7 modulo eight, impossible;
the remaining positive solution is (k,a)=(1,2), outside this interval.
Thus the mechanical minimizer is never an ordinary target in that range.

For an ordinary source every C_i is divisible by the original D.
An identity q C(w)=sum n_i C_i consequently implies D|q C(w).
Dividing by gcd(D,C(w)) gives D_0|q. When gcd(K,A)=1, the entire
original D must divide q. A rationally invertible prefix matrix therefore
does not guarantee a unit-denominator representation of this target.
The weighted row (3^(K-1),...,1) sends every source column to C_i,
which vanishes modulo D; rational rank loses that admission information.

## Native hard instance and limitation

At (K,A)=(15601,24727), the binary lower mechanical word has g=1,
normalized minimum floor 206178386 and maximum floor 412338453.
It is primitive and has no equal half; D has 24712 bits. No same-count
target has smaller maximum, and coprime counts prohibit a smaller
primitive period. It therefore refutes universal fixed-count descent
on this native domain. It is already excluded from the ordinary domain
by the conductor calculation. It is not a counterexample to an
ordinary-source-only descent supplier or a conjunction of earlier filters.

The replay checks the minimax inequalities and equality characterization
on all 7835 positive words in the stated small count cells, then constructs
the large mechanical input directly. This finite check supplements the
proof. The remaining problem is a different admitted power-prefix target
between the minimizer and the actual source, with a strict original-rank
gain. Full rational rank, the minimax theorem and denominator clearing
supply none by themselves.
