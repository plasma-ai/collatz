---
name: theory/models_computation/L9674_record_span_strict_pair_bound/_proof
desc: "Positive source recurrence bounds record-height span and yields a pair count after all exact zero collisions are subtracted."
tags: []
sources: []
created: 2026-10-29T07:08:00Z
updated: 2026-10-29T07:08:00Z
---

# theory/models_computation/L9674_record_span_strict_pair_bound/_proof

***

This is the author-recorded proof of [[theory/models_computation/L9674_record_span_strict_pair_bound/_index|L9674]].

## Records partition the source into first contraction blocks

Set S_j=j log p-E_j log 2 on the lifted periodic word. It satisfies
S_(j+K)=S_j-Lambda with Lambda>0. A record r is strictly below all of
the preceding K-1 values. Let t be the first index after r with S_t<S_r;
such a t exists at or before r+K. Every intermediate index has r in its
preceding window and is not a record. Every index in the K-window before
t either precedes r and is above S_r, is r itself, or lies strictly
between r and t and is above S_r. Thus t is the next record. Equalities
S_j=S_r cannot occur at distinct indices: an odd power p^(j-r) cannot
equal a power of two. This proves the asserted partition, including wrap.

For a block of length ell between consecutive records put
lambda_j=p^j/2^E_j. Then lambda_0=1, lambda_j>1 for 0<j<ell,
and lambda_ell<1. Its affine offset is

    b = C_ell/2^E_ell
      = (lambda_ell/p) sum_(j=0)^(ell-1) 1/lambda_j < ell/p.

Since its start height is positive,

    x_next = lambda_ell x_start+b,
    x_next-x_start < ell/p.

Follow the cyclic record path from a smallest record height to a largest
one. Summing these inequalities gives width<K/p. If there is just one
distinct height, the width is zero and the result is immediate.

## Subtracting the full zero fibre

Sort the d distinct record heights. If L adjacent gaps are at least two,
then 2L<=width<K/p, so L<=ceil(K/(2p))-1. Among the d-1 adjacent
distinct pairs, at least d-ceil(K/(2p)) therefore have distance below two.
Each contributes at least one actual record-position pair to B-Z.
Multiplicities can increase this count, and equal-image pairs contribute
exactly zero after subtraction. This proves the stated bound even when
different record positions have identical images.

For p=3 a strict pair gives E_i-E_j, of even coefficient sum and the
claimed costs. On an ordinary source it would be a nonzero even integer
of absolute value below two. For a primitive word the rotation heights are
distinct: equality of two heights forces the same exact 2-adic valuation
of p x+1, the same next height, and hence the same future exponent sequence.
It would give a proper period of the word. Thus d equals the record count
for a primitive source, proving the necessary restriction on an ordinary
3x+1 cycle.

## Scope and controls

For (1,1,3,1,2,2), records 0 and 3 have difference 20/295=4/59.
The bound forces this mass-two residual. However, both complete long
sources in the accompanying evidence and all twelve specified
rearrangements have exactly one record. Their record pools have B=Z=0.
This is the exact coverage failure of the record-only selection rule.

The positive-offset argument also holds for p=5 and preserves its native
cycles. Repetition adds equal record heights, which Z removes. Replacing
d by the number of record positions would discard that distinction. The
native 3x-1 controls have negative signed conductor and do not satisfy the
positive-offset, positive-drift hypotheses. No universal positive strict
pair supply, and no 3x+1-specific exclusion, is claimed.
