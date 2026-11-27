---
name: theory/models_computation/sparse_transport/L8068_equal_multiplier_digit_growth/_proof
title: "Two equal-multiplier words have unbounded normalized digit size"
desc: "Two equal-multiplier words have unbounded normalized digit size."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T17:43:34Z
---

# Two equal-multiplier words have unbounded normalized digit size

***

## Composition and normalization

For an A return with current reserve r and next reserve s, the exact map is

    2^(3s+3)t'=3*9^r t+3.

L8060 supplies these guarded integer maps and the complete source lift of
every finite word. Both displayed words have k source reserves summing to
9k, begin and end at 9, and therefore have numerator multiplier 3^(19k)
and denominator 2^(30k).

For any maps B0 t_next=G t+d_b, subtracting adjacent equations shows

    B0 Z_n=G Z_(n-1)+d_(b_n)-d_(b_(n-1)),
    Z_n=t_(n+1)-t_n.

If g3=gcd(G,all translation differences), then g3 divides Z_n after one
previous block. If 2^h divides all differences and 2^h divides B0, the NEXT
equation forces 2^h to divide Z_n. Interior differences can thus be divided
by both prime factors, with their distinct past and future requirements.

In the two words at issue, the first translation term is common. After
removing it, the first differing term on the path whose first transition
is 9 to 2 has binary valuation exactly 9; all other differing terms have
larger valuation. The last translation term is also common; the preceding
differing term on the word whose last source reserve is 2 has ternary
valuation exactly 6, and all other differing terms have larger valuation.
This proves the two exact valuations, without assuming an integral lift
of an arbitrary residue vector.

## Exact growth formula

Put ell=3^5/2^9<1 and h=3^19/2^30>1. In the section coordinate z the
A map is z_next=lambda_r z+1/8, lambda_r=3^(2r+1)/2^(3r+3).
Expand the affine compositions, pairing their common first and last
translation terms. At reserve 9, t=3z/2^27. The remaining geometric sums
give exactly

    (d_l-d_e)/3^(19k)
      =(3/2^30)[h^(-1) sum_(i=1)^(k-2)ell^(-i)
                    -h^(-k) sum_(i=1)^(k-2)ell^i].

The bracket is positive: each h^(-1)ell^(-i) exceeds h^(-k)ell^i.
The first sum grows without bound; the second is bounded and multiplied
by h^(-k). Division by the fixed 2^9*3^6 proves the stated divergence.
The difference equation is

    2^(30k)W_(n+1)=3^(19k)W_n+K_k(eta_(n+1)-eta_n).

There are only two choices and their differences alternate, but the
usual real alternating-series bound is K_k/3^(19k), an unbounded parameter.
The theorem refutes a uniform tiny-digit deduction from equal slopes and
two choices. It does not prove that every possible refined real-error
estimate fails, or that an infinite positive original follows these words.

## Exact finite unpaid witnesses

The retained constructor checks k=3,8,16,24,32,48,64,96 with concatenation
early,late,early,late. It verifies every guard, original, companion, literal
Q edge, valuation and interior difference. The unbuffered examples can
descend below R and are not used as unpaid-window witnesses.

For k=48,64,96 prepend reserves 9,10k+32 before that concatenation, which
itself starts at 9. The three complete original ranks have respectively
7446,9846,14647 bits. Their K_k to 3^(19k) bit-length differences are
3,20,55. The evidence checks canonical rank/R>=1 through the initial 86
literal steps and through every mixed Q state (2453,3253,4853 states).
All inputs and large integer sources are retained in the selection assets.
These are finite unpaid counterexamples to a window bound of one; no
unproved all-k unpaid classification is inferred.

A different issue is fresh-height charging. A buffer with reserve b has
lambda_b=(3/2)(9/8)^b. Since R is affine in its initial section and every
finite word has arbitrarily large positive lifts, the later section rank
H_entry satisfies sup H_entry/R=infinity as b grows. Replacing the actual
atom 4/R^2 by 4/H_entry^2 costs exactly (H_entry/R)^2; a universal constant
cannot silently perform that reset. This leaves source-dependent charges
and all actual exits open.
