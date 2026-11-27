---
name: research/g2_original_source_carry/original_atlas/credit_limits
title: Original credit, finite tests and the missing all-time bound
desc: Exact finite-bank extraction, automatic completion bounds, a formal
  dichotomy counterexample and the surviving source-conditioned repair.
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: 2026-10-29T07:12:31Z
---

# Original credit, finite tests and the missing all-time bound

***

These arguments support the [whole-target sketch](_index.md). They preserve
the distinction between a complete global minimum, a finite forward price
floor, and a formal continuation. All are author-recorded; none supplies
the missing unrestricted original source.

## Exact finite-bank extraction

For a fixed nonempty finite bank C, suppose each \(a_{c,i}\) is
nondecreasing in i. Then in the extended reals

\[
\sup_i\min_c a_{c,i}=\min_c\sup_i a_{c,i}.
\]

For any K strictly below the right side, each c eventually has
\(a_{c,i}>K\); choosing the largest of those finitely many indices
proves the nontrivial direction. The reverse inequality is immediate.
This justifies fixed-member extraction in
[[theory/g2_divergence/L11542_original_bank_deposit_potential/_index|L11542's monotone bank criterion]].
It does not supply a strict supremum margin. The singleton sequence
\(a_i=\Lambda-1/(i+1)\) is strictly below Lambda at every cut but has
supremum Lambda. If \(\min_c a_{c,i}<\Lambda\) at every cut, nested
finite sets select one member strictly below Lambda at every cut; its
supremum may equal Lambda. Either version gives finite completion if a
finite bound is actually established.

Once an original is strictly paid, exceeding a proposed intermediate
completion-price ceiling does not disqualify it. A larger finite completion
could still supply divergence. The ceiling is a sufficient estimate,
not a second original price condition. The stripped original's exact
initial slack in J9 bits is
\(25k-7-9\log_2(1+4/Z)\), with 25k-7 only its large-Z limit.

For N consecutive original lift coefficients, every length-L binary
word is guaranteed only when \(2^L\le N\). When \(2^L>N\), a
prescribed residue class contains at most one member, not necessarily zero.
There is no resulting upper bound on the match length of a particular
member: a genuine common future can match forever. A finite copied word
controls its closed bursts, not its unseen full D.

## Why most finite credit passes are automatic

For a positive shifted original M, with \(O_t\) preceding odd letters,
its complete original normalization at source time s is

\[
C_s=M+\sum_{t<s,\,b_t=0}\frac{2^t}{3^{O_t}}
\le M+2^s-1.
\]

This follows directly by dividing every actual even-step deposit by the
gain from the original. It is independent of the input word. For an original
lift \(M_c=(Z+4)/2^{k+1}+c2^{2k+3h}\), depth 2k, the inequality
\((M_c+2^s-1)^9<J_9(n)2^{16k}\) therefore guarantees every proposed
completion-price inequality through time s.

In each retained 47-member bank, 43 pass by this word-independent estimate.
The remaining four, ordered cmax,cmax-1,cmax-2,cmax-3, fail at the exact
source times below. Ninth-root brackets and integer ninth powers determine
the first crossing and certify the immediately preceding strict inequality.
Floating logarithmic differences cannot decide these near-ceiling cases.

| Input | Final source clock | Exact first failures of the four upper members |
| --- | ---: | --- |
| Precision 0 | 1125 | 296,234,397,397 |
| Precision 1 | 1719 | 340,226,245,344 |
| Precision 2 | 2145 | 332,254,362,477 |
| Precision 4 | 1260 | 329,323,386,263 |
| Mixed [1,2,3,4] six times | 187 | 24,33,113,53 |
| Eighty runs | 720 | 422,222,268,255 |

Every member is paid at its original. The mixed input fails its forward
floor at clock eight; the other five displayed heads pass. Thus these
finite successes are not evidence for an all-time complete-minimum credit.

For the unchanged 736-bit eighty-run input, the first aligned block outside
I/J is 100 at input time 741. The first original floor loss is time 903;
native value one is reached at time 4105. Its complete initial D is six.
Continuing seven unchanged paid originals gives the following exact failures.

| Original member | Native value one reached | First completion-ceiling failure | Complete D there |
| --- | ---: | ---: | ---: |
| cmin | 299 | 3795 | 3 |
| -32 | 3761 | 3993 | 3 |
| -1 | 3677 | 3909 | 3 |
| 0 | 4086 | 4318 | 3 |
| Original copying member | 5051 | 5261 | 3 |
| Original all-ones member | 5973 | 6177 | 3 |
| cmax | 3834 | 422 | 12 |

These are convergent ordinary fixtures, so none has the complete-minimum
premise. The small full D at a failed ceiling cut does not establish finite
completion. The exact original integers and lift coefficients are retained
with the [evidence](evidence/_index.md).

## A reachable good state is not coverage of the actual continuation

For the formal run recurrence, write a state as (e,R,p), with
\(Y=R+(3^e/2)(X-p)\), p=-4 or -6. Starting from the genuine bank
parameter k=h=1,c=-1 gives (0,-80,-4). The run word (3,6,16,8,4)
reaches (1,-9,-6), the uniform merge Y=3X/2. All continuations remain
in the pair (1,-9,-6),(1,-6,-4), so its normalized reference is bounded
on that subtree.

The same start along runs (5,16) reaches
\((-12,1062883/531441,-4)\). Continue with all run lengths one.
The shifted input's periodic point is -84/17, giving shifted source
2007667/1003833. Its native word has transient

```text
01000101101011001101
```

and then the cycle at native value 50/17 with word

```text
0101110110100111101010111000110
```

The cycle gain is \(3^{18}/2^{31}<1\). The transported slope tends
to zero, the reference stays positive, and its normalized completion
diverges. Thus a bounded reachable subtree and an unbounded branch coexist
from the same formal state. They are not mutually exclusive alternatives.
The valid one-way diagonal principle remains: if no member has any
reachable subtree on which it is uniformly bounded, successively visiting
the finitely many members and thresholds builds a defeating branch.
It does not convert existence of a good subtree into actual input coverage.
These formal/rational inputs are not positive ordinary infinite realizations.

The all-period theorem
[[theory/g2_divergence/L11547_translated_periodic_core/_index|L11547 classifies only a same-level translated periodic core]].
It does not classify changing-count or unbounded-denominator states.
For each zero-reference state (e,0,-4), e=0 through 40, the evidence
retains a two-run escape into the positive invariant region and its exact
nonnegative contracting reference cycle. For example e=39 uses (17,119)
and e=40 uses (16,119). This finite domain is not an all-exponent theorem.

## What the repairs do and do not exclude

A target H word IK has the negative rational fixed point -108/17. The four
source shadows -8/17,-4/17,-2/17,-1/17 all enter a seven-cycle of gain
9/128 and two odd letters. Across fourteen target blocks their relative
odd-count defects fall by sixteen. Therefore an atlas with bounded defect
cannot cover every formal branch. This is not a positive ordinary input
counterexample. The ordinary repair must retain its actual cofactor;
[[theory/g2_divergence/L11546_ordinary_cofactor_cost/_index|the fixed-cofactor family]]
tests precisely the proposed uniform decay estimate from finite positive
guards and floors, and leaves the complete-minimum implication open.

Direct ternary predecessor credit in the H component is also bounded at
block cuts: after two blocks its ternary valuation is 0 if the last block
is I, 2 after JJ and 3 after IJ. In particular

\[
H(F_J(F_I(Z)))=27(15Z+44)/128,\qquad
H(F_J^2(Z))=(405Z+1278)/128.
\]

This does not exclude a different originally paid source from the component.
Indeed Q's depth payment in L11543 is such a repair, and does not require
that its algebraic ancestors be paid. Absence of a cheaper ancestor is not
a generic eventual property of a divergent orbit: its original start is
cheaper than sufficiently late values since J9 is proper. One must keep
the actual complete-minimum premise.

The remaining link is unknown: from that complete minimum obtain one fixed
paid original with bounded whole deposits and cofinal complete D, or a literal
common future. The tested replacement uses original integer diagonals and
actual reciprocal-cofactor costs, retaining both coordinates and common-future
classes. No available result proves their required summability or depth
coverage; no counterexample refutes this complete-minimum implication.
