---
name: research/models_computation/relational_induction/original_price_clauses/terminal_ladders
desc: "Whole-family fixed-core coverage, a paid ladder beyond its first price boundary, and precise obstructions to bounded or immediately re-paired completion."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T09:29:51Z
---

# research/models_computation/relational_induction/original_price_clauses/terminal_ladders

***

The original is always the positive integer n, its genuine top-bit head
is h=n-2^floor(log2 n), and every substitute must satisfy 0<m<n.
The full native word is W=OOE V^r B^(7t) P, with the notation of
[[theory/models_computation/relational_induction/L8261_unpaid_return_direct_merger/_index|L8261's guarded source family]].
No later endpoint becomes a new price. All results below are at author scope.

## The entire r=38 terminal family has a paid closure

[[theory/models_computation/relational_induction/L8268_terminal_mersenne_price_gap/_index|L8268]]
shows that two specified Mersenne heads exceed n. It does not leave its
family uncovered by the full clause bank:
[[theory/models_computation/relational_induction/L8270_fixed_core_price_region/_index|L8270's original-paid region]]
includes r=38,t=1 and supplies another head on every such original.

Let G be its displayed length-74 core and H=(OOE)^16 G. Its affine
data have A_H=3^79,D_H=2^122. With k=T_W(n), put

    M=(D_H*(2k+1)-C_H)/A_H=alpha*n+beta,
    alpha=3^449/2^713<1,
    beta=[D_H*(2*C_W+D_W)-C_H*D_W]/(A_H*D_W).

The full suffix makes M positive integral, and the exact comparison
0<beta/(1-alpha)<2^418<n gives M<n throughout this family.
Here k+1=4w with w=3 modulo 4. Consequently the two native paths

    n --W OOEO--> (27w-1)/4 <--H OOOEE-- M

merge at the original price. Their witness clocks are 840 and 127;
these are not assertions of first meeting. Thus a proposed residual
must be tested against all already available clauses. The two price
obstructions in L8268 remain valid.

At r=53,t=1 the same core has
alpha=3^554/2^878>1 and beta>0. This is its first unpaid r in
that row. The full terminal constructor and a different paid ladder
on an infinite refinement are proved in
[[theory/models_computation/relational_induction/L8272_paid_terminal_ladder_class/_index|L8272]].
The full family has e=e53 modulo 2*3^677, v3(e)=42,
2^(e-7)<n<2^(e-6), and source terminal 3^(e-3)-1.
The cheaper head 2^(e-9)-1 closes the refinement
e=e53 modulo 2^47*3^677 by a length-49 identity. The
[prefixed funnel](prefixed_funnel.md) closes the entire exponent
progression with a different incoming head, by
[[theory/models_computation/relational_induction/L8274_paid_prefixed_funnel/_index|L8274]].
The unprefixed ladder identity still has only its stated refinement.

A smaller calibration on the r=38 family uses the words
EEEOEEOEEEEOOEEEOEEEEOOOEO and EOEEEOOEOEEEEOOEOEEOOOOOEE.
They have length 26, odd counts 9 and 12, and common shifted carry
161061605. They close the paid rung d=3 on the refinement
e=e38 modulo 2^24*3^572, but add no coverage beyond the whole-family
fixed-core closure. Three further exact finite calibrations are useful
against mistaking a short unsuccessful search for an obstruction:
choose the least e>=e38 in the full class with e=3 modulo 2^N,
for N=107,151,160. The actual valuations of e-3 are 107,155,162;
native ladder identities close them at (d,J)=(60,1065),(66,1655),
(64,1066). Their exponent lifts and word identities are reconstructed
by the evidence. They provide no bound for all N or all r.

## What the ladder identity requires

For P=2^a w-1 with w positive odd, its a initial odd steps reach
3^a w-1. A proposed head 2^(a-d)w-1 has the analogous endpoint
3^(a-d)w-1; positivity and the original price still require proof.
The case a=d,w=1 would give zero, so it is not a licensed call.

For endpoints Y-1 and Y/3^d-1, equality after fixed words F,G on
infinitely many Y forces

    |F|=|G|, #O(G)=#O(F)+d,
    C_F-3^(#O(F))=C_G-3^(#O(G)).

Indeed equality of the leading coefficients equates powers of 2 and 3.
Unequal original clocks are still allowed through the earlier macros;
unequal local fixed clocks cannot add another identity in this form.
A fixed odd multiplier w can only help such an identity if w=3^h,
again by unique factorization. Its endpoint is then also supplied by
the cheaper unit rung with shift d-h. This does not exclude variable
cores, parameter-dependent clocks or other copied relations.

For finite comparisons at Y=3^p, a nonidentity equality with both
clocks at most J implies

    3^p <= 2*3^d*6^J.

To see this, clear the two denominators. The nonzero coefficient of
3^p is an integer of absolute value at least one, while each word
has |C_F-3^(#O(F))|<=3^|F| by the carry recurrence. In particular
p>d+2J+1 excludes accidental equalities in that box. This explains
why a synchronous identity test suffices for that explicitly bounded
unequal-clock search; it proves no uniform upper bound.

The relational automaton x=3^d*x'+nu, d integral and nu in Z[1/3],
has these synchronous transitions, with parity read using odd denominators:

| Parity of nu | Parity of x' | New d | New nu |
| --- | --- | --- | --- |
| even | even | d | nu/2 |
| even | odd | d | (3nu+1-3^d)/2 |
| odd | even | d+1 | (3nu+1)/2 |
| odd | odd | d-1 | (nu-3^(d-1))/2 |

Reaching (0,0) proves merger. A recurrence of d alone supplies no
absorption theorem for the two-coordinate state.

## The zero-exponent obstruction and its limited force

For every d>=2, the rational native orbit of z_d=3^(-d)-1 never
reaches zero. A word doing so must start E; if it has k odd letters,
its carry would satisfy C=3^k-3^(k-d). Integrality requires k>=d.
The last odd letter makes C nonzero modulo 3, so k=d. But the
d odd positions are at least 1,...,d, implying

    C>=2*(3^d-2^d)>3^d-1,

a contradiction. The exception d=1 reaches zero by EO.
This is a statement about rational constants, not a positive original.
For ordinary p with v2(p)=N>=1, the integer 3^p-1 begins with
exactly N+2 even steps. Before that shadow separates, the zero-hit
obstruction blocks a uniform fixed-word ladder closure. It does not
prove an ordinary infinite survivor or exclude later parameter-dependent
mergers. Finite successful searches at large N do not remove the gap.

After the long even run, put

    F_N(q)=(3^(2^N q)-1)/2^(N+2), q odd.

The elementary valuation formula gives
v2(F_N(q1)-F_N(q2))=v2(q1-q2). Therefore F_N permutes the
odd residue classes at each binary precision. Its finite binary guards
are compatible by CRT with the retained ternary exponent class. Every
finite odd source word can occur after deflation, using separate ordinary
originals. This observation alone gives neither a finite-word cover nor
an infinite prescribed ordinary trajectory.

Immediate trailing-one deletion after deflation can also fail payment.
In the full r=53 family, impose p=e-3, v2(p)=5 and
F_5(q)=2^20-1 modulo 2^21. The unique class is
q=1756587 modulo 2^21 and is compatible with the full exponent
class. The source then begins E^7 O^20. The smallest helper from
deleting any of those twenty trailing ones is

    (3^p+2^7-1)/2^27-1.

It exceeds 2^(p+3)>n: the retained exponent is larger than
2*(5+20+10), which gives more than the required exponential margin.
Only this immediate price repair fails. Other incoming states remain open.

## Exact scope of the remaining attempt

The ladder supplies some paid clauses beyond the fixed core's region.
The zero-shadow and refill arguments explain why a bounded ladder or
automatic immediate re-pairing is insufficient. They do not prove the
full ladder impossible. The alternative
[[research/models_computation/relational_induction/original_price_clauses/center_copies|center-copy construction]]
handles unbounded native copying at the original price and has a different
explicit terminal merger gap. The full r=53 original family itself
is paid by the incoming prefix, which avoids both restricted gaps.
Complete original-conditioned coverage and a global decreasing trace
remain open.

Clock measurements must include every macro and subsequent merger,
not only the clock when a helper was proposed. For example n=7 first
descends at clock 7; helper 3 meets at source clock 7 and helper 1 at
clock 10, although both can be proposed at clock zero. For n=27,
first descent is at clock 59, while the corresponding helpers 13 and 6
first meet at source clocks 64 and 66. Proposal-time frequencies do
not measure physical payment before descent.

The [evidence specification](evidence/_index.md) retains the exact
constructor, words and repair witnesses. No convergence, B2 or
ordinary block-exclusion verdict is asserted.
