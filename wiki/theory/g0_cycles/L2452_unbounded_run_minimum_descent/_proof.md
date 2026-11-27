---
name: theory/g0_cycles/L2452_unbounded_run_minimum_descent/_proof
desc: "An infinite compatible row family, a finite exit certificate, and strict descent at an actual ordinary minimum."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2452_unbounded_run_minimum_descent/_proof

Use shortcut bits P=110, Q=11010, O=1. The state at corresponding
source and target times is sigma_(d,c)(x)=(73x+c)/3^d. For source
bit e, substitution in both branches gives the exact rule

    f=(e+c) mod2, d'=d+e-f,
    c'=(3^e c-73e+3^d' f)/2,
    sigma_(d',c') f_e=f_f sigma_(d,c).              (1)

All boundary states below have positive d and integer c. Normalized
integrality c/3^min(d,0) in Z is preserved at intermediate steps.

## Complete unbounded family

The three boundary states are a=(3,-13), b=(4,-40), c=(4,-28).
The P and Q rows are:

| State | P target | P-successor | Q target | Q-successor |
| --- | --- | --- | --- | --- |
| a | 010 | b | 01010 | c |
| b | 110 | b | 11010 | c |
| c | 111 | a | 11100 | c |

Let p_s be the P target from state s, and set z_s=1 for s=a,b
and z_s=0 for s=c. Every W_j ends at c and has target

    j=1:  p_s z_s 110 10110,
    j>=2: p_s z_s 110 101 (110)^(j-2) 11010.        (2)

These are bit concatenations, including the single bit z_s.
For a direct proof at all depths, the P prefix ends at a or b;
the following O emits z_s and ends at h=(4,-56). The next P emits
110 and ends at i=(4,-58). From i, Q emits 10110 and ends at c,
whereas P emits 101 and ends at b. Every further P at b emits
110 and stays at b; Q then emits 11010 and ends at c. This proves
(2) without a cutoff on j, and preserves every incident equation.

After Q or W_j the boundary state is c. After P it is a if the
preceding block was Q or W_j, and b otherwise. Thus the last two
blocks assign a valid state at every cut in any cyclic parsing.
The state walk closes after one original source turn. All-P words
have state b; they cannot have positive conductor.

## Complete exit comparison

For a row r, let t_r be its target bits and i(t_r) its number of
internal pairs 10. The source exit counts for P,Q,W_j are 1,2,j+3.
For consecutive rows r,s define

    gain(r,s)=exits(source(s))-i(t_s)
                 -[last(t_r)=1 and first(t_s)=0].

Assign potential p=-1 to every row except P and Q from state c,
which have p=0. The tables and (2) give

    gain(r,s)+p(r)-p(s)>=0                         (3)

for every compatible pair. It suffices to substitute P,Q,W_1,W_2:
increasing j>=2 inserts 110 into a target at a boundary where it
adds exactly one exit, just as the inserted source P does. It changes
neither endpoint bit, state nor potential. Hence this finite check
includes every carry decoration and every j. Summing (3) around
the cycle gives at most E target exits.

Strict saving is not automatic. For example W_1 P (QP)^20 has
K=110,A=175 and positive conductor, but its cyclic target has exactly
the same number of exits. This is a rational control, not an asserted
integer cycle. A separate rank comparison is necessary.

## Ordinary transfer and the actual minimum

For a bit word of length A and weight K let N be its chronological
numerator, so f_w(x)=(3^K x+N)/2^A. A closed walk in (1) has
the same A,K for source and target, and at every cut gives

    3^d N(target)=73N(source)+c Delta,
    Delta=2^A-3^K.

The ordinary source has Delta dividing N(source). Coprimality of
Delta with six gives divisibility for the target. Rotation by a bit
preserves it through 2N(rotated)=3^f N+f Delta. Consequently every
target phase is integral. Every target numerator is positive, Delta>0,
and the odd-denominator branch criterion makes the entire positive
target literal. No such inference is made from an ordinary open path.

For positive x, O(x)>x and P(x)>x. The first two odd vertices
inside Q are (3x+1)/2 and (9x+5)/8, both larger than x. Thus a
minimum of the original cycle must occur immediately after a Q.
Every Q in the stated parsing is either a separate Q block or the
final part of W_j. At every such cut the fold state is c=(4,-28).
The target therefore contains the positive ordinary vertex

    y=(73m-28)/81,
    m-y=(8m+28)/81>0.                             (4)

In particular its minimum is less than m. Each source macro has
A<2K, and these totals are preserved, so the target cannot be a
presentation of the fixed odd state 1 with exponent 2. Its primitive
root is nontrivial and has no more exits than its presented word.
If that primitive count is smaller than E, the first rank coordinate
decreases. If it equals E, (4) decreases the second coordinate.
Both coordinates are positive integers, so the lexicographic rank
is well founded on nontrivial ordinary cycles.

The comparison is with one original primitive source turn, not with
a powered presentation. It does not require the target to admit this
same parsing: choosing a global least pair among all nontrivial
ordinary cycles gives the stated restriction on that chosen source.

## Controls

Equation (1), the centers and the signed intercept in (4) use
multiplier 3 and forcing +1. The negative cycle through -5 has P
coding, state b, and target -5, with no strict decrease of its positive
absolute minimum. The 3x-1 cycles through 5 and 17 remain controls;
the multiplier-five cycles through 13 and 17 do not satisfy these
row identities. The argument imposes no bound on open continuations,
no unfurled path order, and no maximum-height comparison. It therefore
leaves the nesting, alias and unbounded-open-path controls intact.
