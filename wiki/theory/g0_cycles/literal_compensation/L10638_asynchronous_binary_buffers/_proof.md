---
name: theory/g0_cycles/literal_compensation/L10638_asynchronous_binary_buffers/_proof
desc: "Complete author argument and exact scope for L10638."
tags: []
sources: []
created: 2026-10-29T16:25:13Z
updated: 2026-10-29T16:25:13Z
---

# theory/g0_cycles/literal_compensation/L10638_asynchronous_binary_buffers/_proof

***

The following proof applies to the stated source language. Write

    U=11221211, V=12112311121,
    E_n=U 2^(n+4), F_n=V 2^n 3       (n>=0),
    T_b(X)=(125X-71b)/108,
    S_b(X)=(125X+3b)/128.

Here 2^r denotes r repeated exponent-2 letters, not the integer 2^r. Each
E_n and F_n has counts (K,A)=(12+n,19+2n). Direct affine multiplication gives

    S L_U = L_V T,
    S L_(2) = L_(2) S,
    T L_(2222) = L_(3) S.

Therefore T L_(E_n)=L_(F_n) T for every n. This supplies both interfaces
at each packet boundary and the full seam for every finite cyclic string
of these packets. The entry and exit have unequal local odd counts; the
whole packets have equal counts.

Here is an all-length maximum proof, not an inference from successful
examples. The entry endpoint is

    Z=L_U(X)=(6561X+11353b)/2048.

For every target prefix V[:j], 0<=j<11, the difference
Z-L_(V[:j])(T_b(X)) has strictly positive slope and strictly positive
b-coefficient. All eleven exact differences are retained in
wiki/research/g0_cycles/higher_support_literal_descent/binary_returns/evidence/assets/buffers.json and rechecked by wiki/research/g0_cycles/higher_support_literal_descent/binary_returns/evidence/util/buffers.py. Thus each entry
target phase is below this actual source endpoint for X>0,b>0. Also Z>b.
The subsequent source exponent-2 steps stay above b and decrease. Since
S fixes b with slope 125/128, every buffered target phase S(L_(2^j)(Z))
is strictly between b and its corresponding source phase, and hence below
Z. The final target endpoint is the next packet's entry, which the next
packet bounds in turn. This covers every target phase in the closed cycle.

Every positive source packet endpoint exceeds b: explicitly

    L_(E_n)(X)=b+(3/4)^(n+4)(L_U(X)-b)>b.

Thus every source packet boundary X exceeds b in a positive periodic
source, and T_b(X)>b/2. Every target phase is positive. The target has
exponent 1, so it cannot reduce to the trivial exponent-2 cycle. If the
original source is ordinary and b=1, its target coordinates are in
Z[1/6]. The complete target cycle also has denominator dividing
2^A-3^K, which is coprime to 6; therefore all target coordinates are
integers. The closed integer equations force every target coordinate odd
and give exactly the stated valuations. There is no finite-transient
admission step hidden here.

Both target and source have the original K,A. Reducing the target to its
primitive period either lowers K or retains K and lowers maximum. For a
positive shortcut cycle the full maximum is (3M+b)/2, where M is its odd
maximum; hence the strict odd-maximum comparison also lowers the maximum
in the shortcut-cycle rank. No source repetition is used.

This is literally a four-phase source operation. The first four actual
source phases start with exponents 1,1,2, and the coefficients

    (331,27,210,-352)/216

sum to 1 and evaluate to T_b(X). The subsequent identities, not this
representation by itself, supply the changed closed return.

This language is not confined to bounded rational minima or even-even
totals. E_0 has slope lambda=3^12/2^19>1 and E_1 has slope
mu=3^13/2^21<1. For E_0^m E_1^n the count determinant is 5. Choose
m divisible by 5 and n congruent to 1 modulo 5 with
q=lambda^m mu^n approaching 1 from below. Such pairs exist by irrational
rotation: log(lambda)/log(mu) is irrational, since a rational relation
would give both 12a+13b=0 and 19a+21b=0. Divide m,n by their common divisor;
the error still tends to zero and the divisor is not 5. The reduced pairs
have coprime total counts. If E_0(X)=lambda X+c_0 b and
E_1(X)=mu X+c_1 b, set h=c_0/(lambda-1)>0 and z=c_1/(1-mu)>0. At b=1
the first boundary value is

    [h(q-mu^n)+z(1-mu^n)]/(1-q),

which tends to infinity. It exceeds z; the E_0 boundaries increase and
the E_1 boundaries decrease back to it. Fixed positive prefix slopes of
the two packets then make every odd phase tend to infinity. Coprime totals
also ensure the whole word is primitive. These are rational cycles, not
ordinary counterexamples.

The exact fixture E_0^20 E_1 has coprime counts (253,401), minimum strictly
between 14284 and 14285, and lower target maximum. Seven full fixtures,
all row equations, the full functional seams and all maximum inequalities
passed wiki/research/g0_cycles/higher_support_literal_descent/binary_returns/evidence/util/buffers.py. Every required native control fails to parse in
this language, even allowing every possible buffer length. Multiplier 5
fails each of the entry, loop and exit identities; its loop defect alone
is -3b/256. The positive-b and positive-phase hypotheses are used in the
height argument. This is a restricted source-language theorem, not a
control-based claim of arbitrary ordinary coverage.
