---
name: theory/g2_divergence/L4858_original_coalescent_descent/_proof
title: Ordinary merger, original price and failed unchanged-prefix pullback
desc: Literal word formulas prove the merger and complete twelve-step acquisition; a ternary unit blocks the proposed late pullback.
tags: []
sources: []
created: 2026-10-27T11:20:00Z
updated: 2026-12-09T08:21:53Z
---

# Ordinary merger, original price and failed unchanged-prefix pullback

***

This is the author proof of
[[theory/g2_divergence/L4858_original_coalescent_descent/_index|L4858]].
For a word w of length l and weight s, write

    T_w(x)=(3^s x+C(w))/2^l.

The carry starts at zero; appending a one at position i replaces it by
3C+2^i, and appending a zero leaves it unchanged. Every nonzero word has
a positive ternary-unit carry. A word of length l prescribes exactly one
residue modulo 2^l. Conversely, integrality of the displayed endpoint
implies that residue and all its intermediate literal parities: reduction
modulo two fixes the first bit, and induction fixes the remaining bits. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

## The half-source merger

For u=1^r00 and v=1^(r-1)01, direct composition gives

    T_u(x)=(3^r(x+1)-2^r)/2^(r+2),
    T_v(h)=(3^r(h+1)-2^(r-1))/2^(r+1).

Substitution of h=(x-1)/2 makes the expressions equal. Because the input
word is literal, this common endpoint is an integer. The residue argument
above makes the output word literal too. Positivity holds at every step
since h is a positive ordinary integer. All later iterates therefore agree
with a fixed time shift. Divergence, and any property of cofinal times
defined from the future such as H2, transfer in both directions.

For precision, put d_x(t)=v2(T^t(x)+1), and let a time be present-dominated
when 3d_x(t) is at least every 3d_x(t+j)-2j, j>=0. H2 asks for cofinally
many such times with bounded d. The common future identifies these
quantities exactly after the two merger times, so no separate envelope
estimate is needed.

At an actual later state x=T^t(n), this supplies a smaller original exactly
when 0<(x-1)/2<n, equivalently 3<=x<2n+1. The word occurrence alone
does not establish this price.

## The complete original acquisition

For J=111110111000 the complete word formula is

    T_J(n)=(6561n+6913)/4096.

If n begins J1^r00, its value x=T^12(n) is odd. Hence

    h=(x-1)/2=(6561n+2817)/8192

is an integer. The five initial ones imply n>=31. In particular x>1,
and 1631n>2817 proves 0<h<n. Applying the merger gives
T^(r+1)(h)=T^(r+14)(n) without any condition on subsequent letters.

At r=6 put A=J1^600. The explicit identities are

    T_A(n)=(3^14 n+7763417)/2^20,
    T_(1111101)(h)=(3^6 h+697)/2^7.

The input residue is 1026719 modulo 2^20. At its least positive member,
(n,h,common endpoint)=(1026719,822303,4683278). Increasing n by 2^20
increases h by 839808, a multiple of 2^7; thus the output word is valid
on the entire cylinder. The 25-bit G guard of
[[theory/g2_divergence/L4855_paid_shadow_phase_entry/_index|L4855]]
is a subcylinder of A. For it, T^12(h)=T^25(n) as well.

There is also a proper-height consequence on this r=6 cylinder. Define
J_9(y)=2^d(y)*oddpart(y+1)^9=(y+1)^9/2^(8d(y)), with d(y)=v2(y+1).
The input word A and output word 1111101 both start with exactly five
ones, so d(n)=d(h)=5. Therefore

    J_9(h)/J_9(n)=((h+1)/(n+1))^9<1.

This height has finite strict sublevels since J_9(y)>=y+1. The same
common future thus excludes this cylinder from a J_9-minimum divergent
H2 source as well. No such height comparison at arbitrary later
occurrences follows from this original-cylinder calculation.

If n were the least positive divergent H2 source in this class, its
smaller positive h would have exactly those same two tail properties,
a contradiction. This argument uses well-ordering of ordinary positive
integers. It is not an exclusion of a formal parity tape or a negative
rational shadow, nor a proof that every hypothetical bad source lies in A.

## Exact price at a later occurrence

Let x=T^t(n) begin A, and let the actual preceding word u have weight s
and carry C_u. Substitution gives the local original

    h_x=[6561(3^s n+C_u)+2817*2^t]/2^(t+13).

It is below the original n if and only if

    (2^(t+13)-3^(s+8))n>6561C_u+2817*2^t,

or equivalently 6561x+2817<8192n. For the ordinary example

    n=684479, T(n)=1026719, h_x=822303,

one has n<h_x<x. Local descent below x therefore does not pay n.
On a divergent orbit, a fixed n eventually lies below every state x by
more than this fixed threshold. This one local operation cannot by itself
supply cofinally many paid originals; an early paid occurrence remains
possible and unproved in general.

The formal preimage of h_x through that unchanged u is

    h_tilde=[6561*3^s n-1631C_u+2817*2^t]/(8192*3^s).

When s>=1, C_u is a ternary unit, and the numerator is a ternary unit
because 6561 and 2817 are divisible by three whereas -1631 is not.
Consequently v3(h_tilde)=-s and the preimage is not an ordinary integer.
In the numerical example it is 1644605/3. Equivalently, every integral
h_x has ternary valuation two, while an ordinary orbit is a ternary unit
after its first odd step. This excludes only the specified pullback;
different literal output prefixes are not classified.

## Controls and verification scope

For the 3x-1 shortcut, the corresponding formula is h=(x+1)/2 with
its own literal 1^r00 guard. The positive cycle 5,7,10 has no 00 and is
not excluded. Its positive inverse chain 1+6(2/3)^t also remains positive.
For 5x+1, retaining h=(x-1)/2 and these words leaves the nonzero residual
2(2^r-5^r)/(3*2^(r+2)). The unchanged merger is specific to the plus-three
arithmetic and proves no quinary convergence claim.

The exact checker tests the symbolic identities and guards, 32 variable
run lengths, signed and quinary controls, and complete histories of 27
and 23547. The finite checks support this author proof; they neither
supply an occurrence theorem nor constitute independent verification.
