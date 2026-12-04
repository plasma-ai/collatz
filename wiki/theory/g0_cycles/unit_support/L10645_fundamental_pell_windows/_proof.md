---
name: theory/g0_cycles/unit_support/L10645_fundamental_pell_windows/_proof
desc: |
  Every finite length admits arbitrarily large positive ordinary exponent-one paths with all full Pell indices equal to one.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/unit_support/L10645_fundamental_pell_windows/_proof

***

**Verification record.** Author-recorded, tier 0. This proof is
elementary. No external theorem or finite search is a premise.

For an integer trace Y>1, write Y+sqrt(Y^2-1)=x+y sqrt(d), with d
squarefree and x,y positive integers. Its full index means its exponent
in the least positive integer-coefficient norm-one unit of Q(sqrt(d)).
Such a least unit exists because the displayed unit exists. Division by
its powers proves that it generates this group, as usual by leastness.

## Counting nonfundamental traces

If the full index exceeds one, it has a prime divisor p. The unit is then
the p-th power of another integer-coefficient unit with integer trace V>=2,
and Y=T_p(V), where T is the first Chebyshev sequence. For even full index,
p=2 gives Y=2V^2-1. In the trace family Y=6n+1 this is exactly
3n+1=V^2, giving O(sqrt(X)) possibilities with Y<=X.

For an odd prime p>=3, write v=V+sqrt(V^2-1)>2V-1. Then
2T_p(V)=v^p+v^(-p)>(2V-1)^p, so
V<((2X)^(1/p)+1)/2. Also T_p(2)>2^p for p>=2, by its recurrence,
so p<log_2(X) if Y<=X. Summing this crude count over possible p gives
O(X^(1/3) log X) odd-index nonfundamental traces. Altogether there are
O(sqrt(X) log X) nonfundamental traces up to X. The more generous logarithm
does not affect the following density comparison.

## Simultaneously avoiding finitely many bad rows

Fix L>=1 and set n_i(q)=q 3^i 2^(L+1-i)-1 for 0<=i<=L.
Every state is positive and odd for q>=1, and direct substitution gives
3n_i(q)+1=2n_(i+1)(q) for i<L. The successor is odd, so its exponent
is exactly one. Restrict q to the two residue classes modulo 3 for which
3 does not divide n_0(q). For every i>=1, n_i(q) is already 2 modulo 3.
These admissible q have positive density.

For each fixed i<L the trace 6n_i(q)+1 is a strictly increasing affine
function of q. On 1<=q<=Q it has size O_L(Q), so the count above excludes
only O_L(sqrt(Q) log Q) values of q for that row. Taking the union over
the fixed L rows leaves O_L(sqrt(Q) log Q) bad q. This is o(Q), while
the admissible residue classes contain 2Q/3+O(1) values. Consequently
arbitrarily large admissible q have full index one in every row.

The evidence in
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/evidence/_index|the junction-constraint checks]]
gives the exact first test L=20,q=1, starting at 2097151 and ending at
6973568801. It tests prime Chebyshev decompositions by integer binary
search, not by floating logarithms or factoring enormous units.

## What this excludes as a source argument

A fixed finite ordinary orbit window, even with every exponent equal to one,
cannot force a proper Pell row. This statement does not supply one infinite
all-fundamental positive orbit: q can depend on L. It does not construct a
cycle, nor refute a forcing theorem using the exact return of one integer.
At every base junction the conic coordinates t=R=S=1 remain legitimate.

The proof uses ordinary positive integers and exact unit-offset rows.
It is compatible with the native 3x-1 and 5x+1 control cycles, whose
displayed full indices are also all one, and it does not apply its
integer-coefficient unit definition verbatim to rational states. The
literal rational unit-3 cycles clear to offsets 5 or 7, changing the
norm-one equations. These controls are retained in the linked evidence.
