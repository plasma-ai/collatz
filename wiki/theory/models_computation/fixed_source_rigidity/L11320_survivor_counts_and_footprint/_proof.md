---
name: theory/models_computation/fixed_source_rigidity/L11320_survivor_counts_and_footprint/_proof
title: "Proof of L11320"
desc: "Complete author argument for exact source counts and the logarithmic orbit footprint."
tags: []
sources: []
created: "2026-10-30T00:45:26Z"
updated: "2026-10-30T00:45:26Z"
---

# Proof of L11320

***

**Standing.** Author-recorded, without independent review.

Fix coprime p>q>1 and c=p-q. Each binary word w of length n
gives exactly one least residue r_w modulo M=q^n of integral sources.
The recurrence gives it by

    r_w=-c p^(-n)sum_(i=0)^(n-1) e_i p^(n-1-i)q^i modulo q^n.

Reduction of this congruence modulo every q^j, followed by cancellation
of the unit p^(n-j), shows that all intermediate endpoints are integral.
Two distinct binary words give different residues: at the first differing
digit, divide out its q power and reduce modulo q. Both c and p are
units, and the difference is 1 or -1, impossible modulo q. Thus there
are 2^n residues, including zero. The positive integer count is exactly

    N(X,n)=sum_(r in R_n) c_X(r),
    c_X(0)=floor(X/M),
    c_X(r)=max(0,1+floor((X-r)/M)) for 0<r<M.

This counts ordinary integers, not cylinder nodes. Only when M>X does
it reduce to the number of r in [1,X]. For 9/8 and X=64 the counts
at depths 0,1,2,3 are 64,16,4,2, whereas the first node counts are
1,2,4. At X=2^63 and n=20 the true count is 2^23.

## Exact extension and the late single-child rule

A node (r,z) at depth n records its least residue and endpoint. A lift
r+d q^n changes that endpoint to z+d p^n. For a next digit e its
required lift is the unique d in {0,...,q-1} satisfying

    d=(-e-z)(p^n)^(-1) modulo q.

Its new endpoint is [p(z+d p^n)+c e]/q and the new residue is
r+d q^n. Residues above X can be discarded permanently. At a depth
with q^n>X only the lift d=0 can remain below X, and at most one
of the two distinct digit conditions has that lift. Each remaining
positive source therefore has at most one child. Zero is dropped only
when its cylinder contains no positive source below the bound.

## The positive-orbit footprint

If s>=1 has an infinite ordinary path, its states are distinct and
each one also survives every number of steps. The recurrence implies

    y_j+1 <= (s+1)(p/q)^j.

Therefore, for X>=s and every n,

    N(X,n)>=floor(log_(p/q)((X+1)/(s+1)))+1.

This is a lower bound, not a theorem forbidding additional arithmetic
proliferation. A bare estimate O(X^eta) with eta>0 is compatible with
it. An exclusion using counts alone needs a bound smaller than this
footprint for an appropriate depth. The real involution y -> -1-y
exchanges the two digits and fixes the signed endpoints as a pair;
it does not remove the additional native source classes at larger ratios.
