---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/ancestry_levels/certificates
desc: "Exact original-cylinder floors, improved native pumps and finite first-level crossings, with a counterexample to identifying suffix reduction with innovation."
tags: []
sources: []
created: 2026-10-29T01:35:00Z
updated: 2026-10-29T01:35:00Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/ancestry_levels/certificates

***

Use the E_9 interface of the
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/ancestry_levels/_index|full conditional consumer]].
For a nonempty binary input s of length t, write

    g_t=(9^t g+P_s)/8^t,        g=r_s modulo 8^t,
    A_s(Y)=(9^t Y+B_s)/8^t,    Y=2g-5.

The normalized source and the native source must remain distinct.
For the single input 0 the least positive normalized source is
g=8, giving g'=9 and Y=11, Y'=13. The native endpoint class is
13 modulo 18. Its ternary projection is 4 modulo 9, whose least positive
member 4 has native ancestor 3 and normalized ancestor 4. It is outside
the continuing normalized cylinder. Using that ternary minimum as its
normalized source minimum is false.

Integral normalized steps preserve positivity and nonpositivity separately.
Thus the least positive representative f_g(s) of r_s modulo 8^t is a
ceiling on any sound whole-cylinder source floor. Along nested prefixes
f_g is nondecreasing. It is bounded exactly when it eventually stabilizes
at one positive integer source; otherwise it tends to infinity. This
criterion supplies no exclusion of the first case.

## Full-cylinder native histories

For a native history V of length ell and j odd symbols let

    T_V(Y)=(3^j Y+B_V)/2^ell,
    Phi(V)=T_V(1)=(3^j+B_V)/2^ell.

Its affine predecessor F_s(g)=T_V^(-1)(A_s(2g-5)) is integral on the full
original input cylinder exactly when j<=2t and it is integral at r_s.
Indeed the endpoint changes by 2*9^t when g changes by 8^t. The inverse
increment has no ternary denominator precisely at that odd budget.
An integer predecessor and integer endpoint force every intermediate
literal parity: the affine numerator modulo 2 fixes the first bit, and
division then gives the induction on the remaining word.

A nonpositive integer cannot reach a positive integer under the native
shortcut map. Hence the certificate floors are

    F_Y(s,V)=(8^t Phi(V)-B_s)/9^t,
    F_g(s,V)=(F_Y(s,V)+5)/2.

The baseline native floor 1 is normalized floor 3. The condition
F_g(s,V)>M is exactly Phi(V)>A_s(2M-5). The maximum B_t over all such
histories, including the baseline, is finite: inserting an even step
reduces an affine word's value at 1, giving

    Phi(V)<=U_j=2(3/2)^j-1,
    F_Y(s,V)<2^(t+1),        F_g(s,V)<2^t+5/2.

The exact arbitrary-length optimization is provided by
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/endpoint_ancestry|the inverse recurrence]].
The ceiling is a certificate-class bound, not a bound on f_g(s).

## An all-scale pump with a stronger floor

Set

    S=0001111111110011,
    V=111111111101110001111011100011110111011100001100,
    h_k=0^(3k)S,       W_k=1^(6k)V,       k>=1.

[[theory/models_computation/L9582_native_nine_eighths_pump/_index|The native pump identity]]
is T_(0^(3k)W_k)(2g-8^k)=T_native(h_k)(2g-5). Removing the initial
3k even output steps with their exact division gives

    T_W_k(2g/8^k-1)=T_native(h_k)(2g-5).                 (1)

The first 3k zero input macros force 8^(3k) to divide every normalized
source on this cylinder. The predecessor 2g/8^k-1 is therefore integral
on the whole original cylinder. Its output has 6k+32 odd steps, exactly
the input budget 2|h_k|, and length 6k+48. The affine identity forces
the literal parities. Positivity of this integer predecessor yields

    g>=8^k.                                             (2)

In native coordinates it is (Y+5)/8^k-1 and its native floor is
2*8^k-5. Every W_k ends in 100 while the last input macro is 101.
This is an all-k construction, not an extrapolation from optimal values.
The evidence separately establishes optimality at k=1,2,3 only and
replays the identity and both original-cylinder lifts through k=8.
The direct zero-prefix divisibility is still stronger than (2); no new
occurrence theorem on codes avoiding triples follows.

## Inheritance, suffix reduction and a non-record witness

Appending the next input block to an output history preserves its original
predecessor. Thus B_(t+1)>=B_t. In particular [h_1] has fair mass 2^-19
and forces B_t>=8 at every t>=19. The probabilities of any positive gain
above baseline 3 cannot be summed over all times. This refutes that
summability argument, not almost-sure boundedness of sup_t B_t.

If the output ends in the last full native input block, remove it from
both histories. The predecessor is unchanged. The enlarged prefix
cylinder is valid: the new odd budget is j-2<=2(t-1), and integrality at
one old-cylinder representative extends to the whole new cylinder.
Repeated removal produces a suffix-reduced certificate. Appending thirty
Thue-Morse macros to W_1 and stripping them preserves g/4-1 and floor 8.

Suffix-reduced does not mean a new record. On input h_1 h_2 take output
W_2 alone. Its original normalized floor is

    8749601229595475968 / 1350851717672992089,

strictly between 3 and 8. It is suffix-reduced because it ends in 100,
but the earlier h_1 already forced 8. The evidence verifies the exact
fraction and literal replay at two lifts of the unchanged original
cylinder. Counting these reduced certificates remains a sufficient
possible upper bound, but still overcounts information already paid.

## First crossings have a finite clock

Fix an integer normalized test level M>=3. The formal endpoint
z=A_s(2M-5)>0 is dyadic, with reduced denominator 2^k, k<=3t.
An integral whole-cylinder inverse history has dyadic values at M: its
coefficient of the original source has no ternary denominator and its
value at the prescribed integer cylinder is integral.

For z=N/2^k with odd N and k>0, the two inverse updates at denominator
2^(k-1) are

    even: N -> N,
    odd:  N -> (N-2^(k-1))/3, if divisible by 3.

The numerator stays odd, so each legal step reduces the denominator
exponent exactly by one. Once a positive integer is reached, every
legal integral predecessor remains positive and integral. If a history
has floor greater than M, stop its inverse at the first value below 1.
The crossing is odd, with result in [1/3,1), and occurs at length

    ell<k<=3t,        j<=2t.                             (3)

Retain that suffix of the output; it is still a full-cylinder certificate.
Conversely every dyadic first passage satisfying the odd budget is a
whole-cylinder certificate. At the actual residue its inverse has both
a dyadic expression, by transporting 3^(2t)(r_s-M), and an expression
whose denominator is a power of 3, by inverting an integer endpoint.
It is therefore integral, and the parity induction applies.

This is an exact finite oracle for B_t>M despite arbitrary original
output lengths. In an inverse branch with J available odd steps, deleting
all even inverses can only lower the value while it remains at least 1.
Thus a safe lower bound is

    z_after >= (2/3)^J(z+1)-1,
    J=min(remaining odd budget,k-1).

If this is at least 1, the branch cannot cross. The integer implementation
checks all branches unless it explicitly reports a cap. It agrees with
complete optimization at levels 3, 8^k-1 and 8^k for k=1,2,3. It also
completes the suffix-reduced search at level 3 for h_1 followed by the
first seventeen Thue-Morse symbols: no crossing exists for that finite
input. This is not an all-length absence statement.

For M>=3 let A_M consist of the first input prefixes whose B_t exceeds M.
These cylinders are disjoint and

    H(M)=sum_(s in A_M) 2^(-|s|)=Prob(sup_t B_t>M).       (4)

Every first crossing is suffix-reduced, but the converse fails above.
Almost-sure boundedness of the full ancestry floor is equivalent to
H(M)->0. A convergent sum sum_m 2^(qm)H(2^m) for some q>0 would suffice.
The tail argument requires q<1. Prefix freeness and a lower length bound
alone cannot prove decay: prefixes ending at the m-th 1 have fair mass 1
and minimum length m. This is an abstract counting counterexample, not a
native orbit.

## A false carry relaxation

Represent a signed state by (3^max(s,0)Y+c)/3^max(-s,0). Keeping only the
minimum carry at each exponent and last two input bits, and filling all
larger carries, invents the following path:

| s | Stored minimum | Used c | Input bit | Output | Next (s,c) |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 4 | 0 | 111 | (-1,2) |
| -1 | 2 | 2 | 0 | 111 | (-2,-4) |
| -2 | -4 | -2 | 1 | 000 | (0,-1) |

Already the first step substitutes the unreachable carry 4 for the true
initial carry 0. The final map sends Y=1 to 0, but is not reachable in
the native system. The forward input 100 avoids triples. This refutes
that interval relaxation; it supplies no actual avoiding-code gain.
An envelope must retain carry residues or prove an equivalent restriction.
