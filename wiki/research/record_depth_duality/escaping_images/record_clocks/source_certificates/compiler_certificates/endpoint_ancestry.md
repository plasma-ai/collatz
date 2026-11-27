---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/endpoint_ancestry
desc: "Exact native inverse thresholds and periodic-cylinder barriers leave unrestricted nonperiodic original-source gain open."
tags: []
sources: []
created: 2026-10-28T22:56:33Z
updated: 2026-10-29T01:51:12Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/endpoint_ancestry

***

The target remains boundedness of every positive integer shortcut orbit,
with the complete SLOW/FAST and characteristic-factor consumers in the
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/_index|compiler sketch]].
Endpoint ancestry is a proposed source-floor supplier. It replaces graph
joins by requiring every finite certificate to end at one unchanged
positive future comparison endpoint. The original positive source,
signed constants and every native parity are retained.

## The source and endpoint interface

Write p=3^h>q=2^b, qg'=pg+d+epsilon and Y=A g+C, where A is a
positive integer prime to 3. The three concrete comparisons are

| Instance | h,b,d,A,C | Native comparison blocks |
| --- | --- | --- |
| Binary macro | 5,7,106,17,12 | 0111110, 1100111 |
| E_9 | 2,3,0,2,-5 | 110, 101 |
| E_2187 | 7,11,0,1,-34 | 01111011100, 11011001110 |

The source dictionaries and their finite entry qualifications are
[[theory/models_computation/L9567_binary_macro_interface/_index|the binary interface]]
and [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/further_grammars|the additional grammar interfaces]].
Their infinite positive-integer exclusions remain open separately.

For a length-t input s let g_t=(p^t g+C_s)/q^t and let r_s be its
prescribed integer source residue modulo q^t. A native word v with
length n, H odd symbols and offset B gives

    F_s(g)=(2^n Y_t(g)-B)/3^H=u_s g+c_s,
    u_s=A 3^(ht-H)2^(n-bt).

Integrality on the whole input cylinder is equivalent to H<=ht and
integrality at r_s: the endpoint changes by A p^t when g changes by
q^t. Integer initial and final values force all the literal parities
of v, by induction modulo 2. If Y_t(g)>0, its integer predecessor
must be positive. This proves the exact floor g>=(1-c_s)/u_s.
It uses one ordinary integer on its original cylinder, not a real
shadow or a varying CRT lift.

If C/A<=(d+1)/(p-q), the native lower offset bound B>=3^H-2^H gives

    c_s <= u_s(d+1)/(p-q)-1+(2/3)^H,
    g >= [2-(2/3)^H]/u_s-(d+1)/(p-q).

Thus uniform slopes tending to zero would imply exclusion: from
n>=H and u_s>=A(p/q)^t(2/3)^H the odd counts tend to infinity.
However [[theory/models_computation/L9579_periodic_endpoint_ancestry_barrier/_index|the periodic endpoint barrier]]
refutes this uniform supplier. It bounds both slopes away from zero
and positivity floors above on constant input cylinders, for histories
of arbitrary length. This does not refute full native compiler L9576,
whose outputs need not merge at this comparison endpoint.

## Complete optimization without a word-length cutoff

Define V_H(a) to be the largest affine value T_v(1) over native words
with H odd symbols whose inverse is integral on every integer endpoint
Y congruent to a modulo 3^H. This is evaluation of an affine word at 1;
the word need not be the actual parity word starting at 1. Put V_0=1.
For H>0 no such word exists when 3 divides a. Otherwise, reading
backwards, choose e even predecessors before the first odd predecessor:

    2^e a = 2 modulo 3,
    a'=(2^(e+1)a-1)/3 modulo 3^(H-1),
    V_H(a)=max_e [3 V_(H-1)(a')+1]/2^(e+1).          (1)

Impossible subproblems are omitted. Every history has this form.
Any remaining even predecessors after the last odd step only lower
T_v(1), justifying V_0=1. The universal upper bound is

    U_H=2(3/2)^H-1.

Indeed inserting an even step into a word decreases its value at 1,
and the all-odd word has value U_H. For every unit a, V_H(a)>=1/13.
At H=1 choose e<=1. At H>=2 the first two eligible exponents have
e<=3; at least one leaves a' a unit. Multiplication by 4 permutes
the three eligible classes modulo 9, only one of which gives a'=0
modulo 3. Induction gives (3/13+1)/16=1/13. A candidate with
2^e>13 U_H therefore cannot maximize (1). This proves that the
recursion is finite and exact despite arbitrary native history length.
A completed branch value can tighten this cutoff to U_H/2^e below
that value without changing the result.

If Y_t(g)=L_t g+Y0, L_t=A(p/q)^t, the exact optimal floor is

    max_(0<=H<=ht) [V_H(Y_t(r_s) mod 3^H)-Y0]/L_t.   (2)

The maximizing word is reconstructed by (1); the integrality
criterion above gives its full original-cylinder warrant. Direct
enumeration through H=1,2,3,4 checks all residues, using the proved
total length bounds 5,11,18,25 and respectively 15,220,3876,65780
native words. This is author evidence, not independent verification.

## Exact threshold decisions by dyadic descent

At an integer test source G with Y_t(G)>0, a certificate has floor
greater than G precisely when a legal inverse history takes Y_t(G)
below 1, using at most ht odd inverses. Work in Z[1/2]. For a reduced
nonintegral y=N/2^k, each legal inverse y->2y or y->(2y-1)/3 reduces
the denominator exponent by at least one. At a positive integer,
every legal integer predecessor stays positive. Thus any crossing
occurs within k steps. The odd budget remains necessary: dyadic
integrality at G alone does not give whole-cylinder integrality.
This is a finite exact decision procedure for arbitrarily long histories.
For sufficiency with that budget, Y_t(r_s)-Y_t(G)=A p^t(r_s-G)/q^t
is divisible by 3^(ht) in Z[1/2]. Thus H<=ht transports each final
ternary divisibility condition from the dyadic test point to the
integer endpoint Y_t(r_s). The whole-cylinder criterion then applies.

The exact unrestricted worst floor over all input words is -10/17
at binary depths 1 through 4, and every binary input through depth
7 has floor at most 0. Every E_9 input through depth 14 has exact
floor 3. The latter is a finite plateau, contradicted by the
[[theory/models_computation/L9582_native_nine_eighths_pump/_index|19-symbol E_9 construction]].
At E_2187 the input 10 has certificate 27g-975, native word
0000000111011111011100 and floor 976/27>36; its source residue is
1958109 modulo 2048^2. This witness is not asserted optimal.

For comparison, complete searches under slope bound u<=A give
worst minimum slopes 17/2 at binary depths 1 through 4, 2 at E_9
depths 1 through 4, and 1/2 at E_2187 depths 1 and 2. These are
optima only at that slope cutoff. Binary input 00 has predecessor
17g/4+5/2 with native word 111101111110, a local improvement that
does not satisfy the complete compiler's native self-loop join.

## The hybrid and its remaining link

For a repeated input window U V^N, u=|U| and ell=|V|, a different
certificate is the divisibility

    q^(N ell) divides (p^ell-q^ell)g_u+C_V >0.

At the original source it gives

    g >= [q^u(q^(N ell)-C_V)-(p^ell-q^ell)C_U]
             /[(p^ell-q^ell)p^u].                 (3)

For e^t this is (q^t-d-e)/(p-q), which grows despite the endpoint
cycle barrier. The root discount (q/p)^u and signed offsets cannot
be removed. Combining (3) with histories at u_s<=17 has worst
floor 21/115 at binary lengths 1,2,3 and 87377311/2263545 at length
4, attained at 1011. These hybrid values are valid certificates,
not a claimed optimum of (2) at every length.

[[theory/models_computation/L9580_bounded_periodic_window_bills/_index|Periodic bills are bounded almost surely]]
on formal binary codes. Thus the endpoint component must provide
the gain on rich nonperiodic codes. Old histories extend by appending
the known comparison block, so their floors never decrease; genuine
gain needs a new inverse branch or a newly paid repetition.

The proposed construction that the maximum of (2) and (3) tends
unbounded along every formal code remains open. It would exclude
the corresponding positive integer grammar, since each bill applies
at the same original source. No converse is known. Restricted to
hypothetical actual infinite positive codes, this gain assertion is
equivalent to exclusion by vacuity, and is not a weaker keystone.

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/clock_excursions|Signed clock excursions]]
give a tested continuation outside the bounded-clock obstruction.
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/compiler_extensions|Full compiler extensions and initial-state palettes]]
remain separate open suppliers. A smaller output orbit in a different
grammar still requires a closure theorem before iteration.

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/ancestry_levels/certificates|The exact source-level calculus]]
separates normalized and native floors, proves the strict first-crossing
clock bound and gives a suffix-reduced certificate that is not a new
floor record. Its [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/ancestry_levels/tails|tail analysis]]
refutes a finite-first-moment bound for the full ancestry supremum, while
retaining an open fractional or capital estimate for all mixed histories.
The probability statements concern formal codes and provide no
ordinary-integer exclusion.
