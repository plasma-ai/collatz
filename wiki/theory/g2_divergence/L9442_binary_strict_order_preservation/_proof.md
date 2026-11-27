---
name: theory/g2_divergence/L9442_binary_strict_order_preservation/_proof
title: "Proof: Strict order persists below the numerator budget"
desc: "For state sums in one conductor class, a nonzero equal-mass difference preserves its sign at budget below P; this propagates zeros backwards but not forwards."
tags: []
sources: []
created: 2026-10-28T06:16:58Z
updated: 2026-10-28T06:16:58Z
---

# Proof: Strict order persists below the numerator budget

***

All states have the same residue modulo D, by reducing the
recurrence modulo D and cancelling Q. Thus N_r=D n_r for an
integer n_r. The binary defect X_r=sum gamma_i s_(i+r) satisfies
|X_r|<=k. Division of the recurrence by D gives

    Q n_(r+1)=P n_r-X_r.

If n_r>=1, the right side is at least P-k>0. If n_r<=-1 it is
at most -P+k<0. This proves strict sign preservation and backward
propagation of any observed equality. Only the available past
from the original seed is used.

An equality may split forward; sign preservation then says it
cannot return. This cannot replace Q-1 by P-1 in a count requiring
all sums to be distinct at the initial shift.

The local numerator threshold is sharp in the original ternary
class, without any common-orbit assertion. Take P=243
numbers a_i initially 17 and b_i=79; increase a_0 by
sum b_i-sum a_i-1. The families Q a_i+1 and Q b_i
are all 107 modulo 115. Their sum difference is 115, digit
difference 243, and next sum difference zero. These are
different legal starts, not one orbit.

After b steps the complete block digit is

    E_n=sum_(j<b) P^(b-1-j)Q^j s_(n+j),
    0<=E_n<=S_b=(P^b-Q^b)/(P-Q).

An equal-mass block defect has magnitude at most k S_b.
The uniform sufficient forward condition is k S_b<Q^b;
the strict-order condition is k S_b<P^b. The bounds on k are

    D/((P/Q)^b-1),  D/(1-(Q/P)^b).

Both decrease with b. The first starts at Q and tends to zero;
the second starts at P and tends to D. Blocking without paying
the enlarged alphabet cannot increase either uniform budget.
No necessity is asserted for a selected filter whose actual
defects have a smaller range.
