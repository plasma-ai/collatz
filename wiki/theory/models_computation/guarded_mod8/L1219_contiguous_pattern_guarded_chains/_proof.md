---
name: theory/models_computation/guarded_mod8/L1219_contiguous_pattern_guarded_chains/_proof
desc: "All contiguous binary pattern counts of length at most 31 can increase simultaneously on arbitrary finite guarded chains. Complete argument at author standing."
tags: []
sources: []
created: 2026-10-24T22:18:40Z
updated: 2026-10-24T22:18:40Z
---

# theory/models_computation/guarded_mod8/L1219_contiguous_pattern_guarded_chains/_proof

Use the shortcut map T(n)=n/2 for even n and T(n)=(3n+1)/2
for odd n. Put E4={n: T^i(n)=7 modulo 8 for some 0<=i<=4}, and
Omega_H={n>=H: 3 does not divide n and n is outside E4}. A guarded
segment has all its points in Omega_H. Words are canonical finite
binary numerals, read most significant first, unless padding is specified.

If (U,Y) is lexicographically weak on every guarded step, weakness
composes along a segment. Every segment with an increase of Y forces
a strict drop of U. If U has B+1 values there are at most B such
segments. This elementary observation is denoted PA below.

All arguments on this page are author-recorded. The finite evidence
checks the stated arithmetic and examples; it is not independent review.

### A genuine finite pattern counter: PROVED at the stated scope

Use the rational family and dyadic-interval estimates of
[[theory/models_computation/guarded_mod8/L1215_scattered_subsequence_guarded_chains/_index|L1215]].
Initially sigma=(110)^6 10, m=20,a=1594323,b=4301599,D=545747,
P=D-1, S_j=64+mR(L-j), F=42RL, and
n_j=(a^(Rj)2^S_j z-b)/D with z=z0+6DV as there.

The length-two finite check uses this K=6 wall. The exact cyclic tail counts are

    00:136436, 01:136437, 10:136437, 11:136436.

The program checks that the binary division carry does not return early
before its 545746th step. Its period therefore visits every one of the
D-1 nonzero residue classes. Given such a carry c, the next k emitted
bits have value c D^(-1) modulo 2^k. The consecutive range of D-1
possible carries and this permutation show that every k-bit pattern
has cyclic frequency p_w with

    |p_w-2^(-k)| <= 1/(D-1).

Reversing the reading direction permutes these patterns and preserves
the bound. For a fixed pattern w of length k, its count in a uniform
binary word of length F has mean F/2^k+O(k) and variance O(kF+k^2):
disjoint windows are independent and only O(kF) pairs overlap. The
dyadic-interval decomposition proved in L1215 gives the analogous
estimate on the top part. At most k-1 occurrences cross each split.
The arithmetic progression discrepancy remains negligible after
increasing the fixed additive allowance in F if needed.

Consequently the expected pattern-count gain per segment is

    R gamma_w + O(P+k+1),
    gamma_w = (log_2 a)/2^k - 20 p_w,

and its variance is O_k(LR+1). The exact integer checks

    a^250 > 2^5151,
    151*(D-1) > 5000*2^14

give gamma_w>0 for EVERY word of length at most 14. A union bound over
this fixed finite set and all endpoints, followed by sufficiently large
R, proves simultaneous strict increase of all those pattern counts.
This excludes nonconstant nonnegative-coefficient polynomials in these
counts beneath an arbitrary finite upper value.

Counting an occurrence of 01 is represented by a finite suffix tracker
with a one-way crossing into a second copy when the pattern completes.
Its internal products in each copy are 0/1. Thus this is a specified
one-component-crossing case of the original polynomial problem, not
only a scalar digit-count calculation. It uses unrestricted final
acceptance of the count; a terminal support mask can still defeat the
comparison and is not included in the theorem.

The small R=5000 witness is not asserted to satisfy every pattern
increase. For seed 0 all four length-two counts increase simultaneously
at segments 1,2,6,8, but some other segments fail. The proof uses a
sufficiently large R depending on the fixed pattern set. The finite
test verifies the decisive positive tail coefficients and records the
actual endpoint counts without promoting those sample sizes to a
uniform bound. No arbitrary-pattern-length conclusion is drawn from
the single fixed denominator.

## Boundary of the polynomial extension, and its first repair

### One balanced wall does not compare every polynomial automaton

**Standing: FALSE, with an exact adverse coefficient.** Prefix
balance controls scattered subsequences, but does not control every
regular pattern counter. Already (01)^k has bounded prefix imbalance
and no contiguous 00. On the ACTUAL K=6 rational wall, take the
16-bit contiguous pattern

    w = 1000001110100101.

Its integer value is -D^(-1) modulo 2^16 for D=545747. Across the
full carry period, the carries c=-D+1,...,-1 giving this output
block are exactly c=-1-t*2^16, t=0,...,8. Thus its cyclic frequency
is p_w=9/545746. The preceding gain coefficient is

    gamma_w = log_2(1594323)/2^16 - 20*9/545746 < 0.

The strict sign follows without numerical logarithms from
3^5<2^8 and 104*545746<900*2^16. The same moment estimate used
therefore gives decreasing, rather than increasing, counts at all
fixed finitely many segments with probability tending to 1 as R
grows. No universal comparison for arbitrary polynomial automata
can be inferred from this fixed wall's digit balance.

This is a counterexample to that proposed extension of the method.
It is not a weak Collatz value: no claim is made about this pattern
counter on all guarded steps.

### A different rational wall repairs this particular failure

**Standing: PROVED for the two stated finite pattern families.** The
blocks sigma_K=(110)^K 10 with K=10 and K=11 have the following
exact coefficients:

| K | m | a | b | D=a-2^m |
|---|---|---|---|---|
| 10 | 32 | 10460353203 | 37269380479 | 6165385907 |
| 11 | 35 | 94143178827 | 350456809847 | 59783440459 |

In each case D is prime, gcd(b,D)=1 and 2 has order D-1. Therefore
the rational tail visits every nonzero carry and is balanced, and
every length-k pattern has frequency within 1/(D-1) of 2^(-k).
The complete certificates are small: trial division proves these
two primality statements, and the factors of D-1 are

    K=10: 2*29*41*2592677,
    K=11: 2*3*7*20071*70919.

Modular powers at (D-1)/p for each listed prime p are nonidentity;
the half-period power is D-1 in each case. The exact checker
retains every residue. No multi-billion-step carry loop is run.

The exact bound 3^12>2^19 gives log_2(a)-m>5/4 at K=10 and
>17/12 at K=11. The exact inequalities

    5*(6165385907-1) > 128*2^27,
    17*(59783440459-1) > 420*2^31

then give gamma_w>0 for EVERY contiguous pattern of length at most
27 and 31, respectively. The preceding moment and union-bound
argument applies with the new coefficients and a sufficiently long
free prefix (F=80RL suffices for its progression-discrepancy estimate).
It proves simultaneous increases of all those pattern counts on
arbitrarily long guarded finite positive chains, and excludes their
nonconstant nonnegative polynomial combinations beneath finite U.
In particular this repairs the explicit length-16 counterexample.

The limitations remain precise. These are two certified finite
families, not an unbounded-denominator theorem. No claim of infinitely
many such full-order denominators is made. Nor does knowing all
bounded-length local frequencies determine arbitrary permutation-decorated component itineraries. A fixed finite periodic tail always
has exceptional sufficiently long patterns. General matched natural
configurations therefore still need a new comparison theorem.
