---
name: research/models_computation/exact_invariants_and_burst_ranks/rational_shadows/literal_words
title: "Real intervals and least literal sources"
desc: "A full real return interval, a fixed-positive-source counterfamily to a word-free relaxation, and exact least-source plateaus."
tags: []
sources: []
created: 2026-10-26T13:13:18Z
updated: 2026-10-26T13:13:18Z
---

# Real intervals and least literal sources

***

## Real return interval

Consider the actual two-burst return words

    w_h=OOE O^h E, h>=3.

Their affine maps and inverse maps on negative shadow magnitudes are

    F_h(n)=(3^(h+2)n+C_h)/2^(h+4),
    C_h=13*3^h-2^(h+3),
    f_h(c)=13/9+(8/9)(2/3)^h(2c-1).              (8)

Their real slopes F_h exceed 1. They are the literal shortcut versions
of the L5115 quotient returns. Put L=13/9, U=287/115 and I=[L,U].
Every f_h(I) is contained in I, f_3(U)=U, and their endpoints tend to
L as h increases. Consecutive images overlap strictly because

    f_h(L)<f_(h+1)(U)
    <=> 17/9 < 306/115.

The difference is 799/1035. Hence exactly

    union_{h>=3} f_h(I)=(L,U],
    closure(union_{h>=3} f_h(I))=I.              (9)

The slopes are at most 128/243<1. The closed real inverse-system
attractor is the whole interval I. The endpoint L is in its closure,
not in any single branch image; no endpoint equality is being added.

**[GAP 6: interval separation or real thinness of changing centers.]**
Equation (9) refutes this supplier for precisely the live return family.
This is more than one accidentally overlapping pair. Finite products
have negative periodic centers in the same interval, and their literal
parity words have positive integer realizations by their binary residue
classes. An increasing family of such positive realizations still does
not produce one positive integer following an infinite word.

The prefix centers themselves satisfy another exact, but insufficient,
bound. Put A_t=3^h/2^t and c_t=(C+2^t)/3^h. Appending O leaves c_t
unchanged; appending E increases it by 1/A_t. Consequently

    c_t=1+sum_{i<t, n_i even}2^i/3^h_i.

If A_w(x) denotes the formal affine map for this word (not the actual
orbit of x when its parities disagree), then

    X_t=(n_t+1)/(1+A_w(1))
       =1+(n0-1)/(1+c_t)

is nonincreasing and lies between 1 and (n0+1)/2. It is constant on
odd steps, so it earns no odd-step payment. Even X_t tending to 1
would not assert a finite visit to 1. This repairs neither GAP 1 nor 6.

## A fixed-source relaxation

For the linear part of f_h the real, binary, and ternary absolute values
are respectively

    2^(h+4)/3^(h+2), 2^(-(h+4)), 3^(h+2).

Their product is one. Contraction at the real and binary places is
balanced by escape in the ternary denominator. The following elementary
construction shows why that is a genuine obstruction to a relaxation.

Fix any positive integer n0. For m>=3 let

    D=3^(5m), P=2^(7m),
    k=1+6*ceil((((n0+L)*D/P)-1)/6),
    B=P*k-D*n0.

Since

    (U-L)D/P=(1088/1035)(243/128)^m>=6,

we have L<=B/D<U, k=1 mod6, gcd(D,B)=1, and

    D*n0+B=P*k, v2(D*n0+B)=7m.                  (10)

Thus at this SAME original positive integer the shadows remain in a
compact negative real interval while their binary depth tends to
infinity. The exponent totals (5m,7m) even match w_3 repeated m times.
For n0=3,m=3 the exact data are

    D=14348907, B=21964991, k=31,
    3D+B=2^21*31.

**[GAP 7: compact real center plus binary depth plus primitive ternary
denominator plus a fixed positive source forces finite escape.]** This
is false by (10). These pairs are NOT asserted to come from the specified
literal word or to have its denominator-exhaustion time. Their matching
numerical totals do not certify that membership. The construction
refutes the relaxation, not the fully word-dependent budget. It prevents
a purported arithmetic compactness argument from omitting exactly the
remaining structure it needs.

## Exact source cylinders

Retain the entire affine word and the exact original
source cylinder. For a finite concatenation w of (8), write

    F_w(n)=(A_w n+C_w)/2^t, A_w=3^h.

Require the final quotient layer to be exactly 2 by imposing final
n=3 mod8, and require the initial unit to be prime to three. The binary
least residue and least positive admissible original source are

    r_w=((3*2^t-C_w)*A_w^(-1)) mod 2^(t+3),
    R_w=r_w if r_w!=2 mod3, otherwise r_w+2^(t+3). (11)

The leading word forces r_w=3 mod8, so R_w>0. The modulo-three
condition says (R_w+1)/4 is a unit. The endpoint of every nonempty
return word is 1 modulo 3, so its final 3-modulo-8 condition also
gives a quotient layer exactly 2. Each finite binary condition is a
literal parity condition, and the affine formula checks its endpoint.
On extending w, the eligible source sets are nested. Therefore their
least elements R_w are nondecreasing.

**[GAP 8: every return, or every two returns, strictly increases R_w.]**
A positive payment at every one or two returns is false. For the word

    (3,4,3,4,4,3,3,3)

the last two least sources are both 31124729973355099. The stronger
two-return version fails at

    (4,3,3,3,4,4,3,4,3,3,3,4,3,3,3):

its least sources after lengths 13,14,15 are all

    N=182430099320745595356671561371.

This is a single positive integer throughout. Its actual return states
after the last three of these prefixes are

    5763744770793745988551480897000027,
    10942109213303752150140702015398491,
    20772910459631341972532738982358075.

Both additional expanding blocks are real, have the required quotient
layers and unit conditions, and add no increase to (11). The complete integer replay and every least source are retained in
`evidence/assets/literal_plateaus.json`. These are exact finite
witnesses, not a bound on the length of other unpaid packets.

These witnesses keep the structure discarded in (10), so its failure
cannot be dismissed as a rational or unattached-word artifact. It does
not show unbounded unpaid packets at a fixed integer. It refutes the
specific one- and two-block charge, and requires a new variable-depth
packet bound or another supplier.

[[theory/models_computation/L5117_literal_unpaid_packets/_index|L5117 supplies the symbolic obstruction to every uniform packet length]] for the full alphabet h>=3. Its adjustable h does not settle unbounded packet lengths over the fixed alphabet {3,4}.
