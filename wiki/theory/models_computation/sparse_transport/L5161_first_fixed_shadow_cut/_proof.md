---
name: theory/models_computation/sparse_transport/L5161_first_fixed_shadow_cut/_proof
title: "Proof: the unique clock of a first fixed-shadow cut"
desc: "Every first complementary value c=1 occurs at one exact inverse clock, giving at most h+1 literal candidates."
tags: []
sources: []
created: 2026-10-26T19:30:00Z
updated: 2026-10-26T19:30:00Z
---

# Proof: the unique clock of a first fixed-shadow cut

***

The initial all-odd burst keeps its complementary value c=1.
Its next actual letter is E, giving c=1/2. Every subsequent forward
letter increases the reduced dyadic denominator by exactly one power
of two: c maps to c/2 or (3c-1)/2, with odd reduced numerator.
Thus c0 has reduced denominator exactly 2^h.

At inverse clock r=q+d the leading term is
2^(r-h)3^(b-q)v. For q<=b, subtracting the actual integer n shows
that c has exact dyadic denominator 2^(h-r) when r<h and is an
ordinary integer when r>=h. In particular it cannot equal one before
clock h. Once integral, a value different from one cannot map to one:
2c=1 has no integral solution, and (2c+1)/3=1 requires c=1.

When q>b, the leading term has exact ternary denominator 3^(q-b),
because v is a ternary unit. Its difference from n has that same
ternary denominator and cannot equal one. Subsequent inverse letters
cannot clear it. Therefore every first visit is at r=h with q<=b.
At that clock c=1 gives precisely n_q=3^(b-q)v-1. There are at
most h+1 possibilities. Determinism makes the stated h-step forward
replay necessary and sufficient for each positive candidate.

For k=b-q>=1, the next k inverse O values from 3^k v-1 are
2^r3^(k-r)v-1, 1<=r<=k. They are positive literal predecessors,
ending at 2^k v-1. The finite-fiber identity of L5150 identifies its
state as (k,v). Comparison with 2^j v-1 proves the size test.
While c=1, inverse O keeps it there; inverse E gives c=2 and cannot
return. Thus each inverse path has at most one contiguous O segment
at c=1.

On the whole binary class v=v0 mod 2^h the candidate values differ
by multiples of 2^h and their h-letter words are unchanged. The same
cut classification holds for all positive units in the class. It
classifies these cuts only, not every smaller ancestor.
