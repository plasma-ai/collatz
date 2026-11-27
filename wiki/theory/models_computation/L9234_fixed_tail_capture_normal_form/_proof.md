---
name: theory/models_computation/L9234_fixed_tail_capture_normal_form/_proof
title: "Proof of the paying-head normal form"
desc: "Guard transfer, complete dyadic recursion, exact cost and a finite fixed-tail residual language."
tags: []
sources: []
created: 2026-10-28T03:46:30Z
updated: 2026-10-28T03:46:30Z
---

# Proof of the paying-head normal form

## Literal consumer and unchanged original

Use the forward letters on the claim card. For \(n=q8^r-3>0\),
\(8\nmid q\), the literal packet \((ou)^r\) reaches \(q9^r-3\).
Each \(ou\) sends \(q8^j-3\) to \(9q8^{j-1}-3\), and both guards hold
when \(j\ge1\). Let \(f\) be an actual forward prefix there, and let a
guarded dyadic head satisfy \(G(f(-3))=-3\). Define

\[
D=a_f-a_G,\quad B=b_G-b_f,\quad v=v_3(q),\quad
d=\lfloor(v+D)/2\rfloor.
\]

The actual value and the shadow differ initially by \(q9^r\), then by that
quantity times \(3^{a_f}/2^{b_f}\). Each inverse ternary division has the
same guard for the two values while that difference remains divisible by 3.
Thus all actual inverse guards transfer if

\[
a_G\le2r+v+a_f,\qquad\text{equivalently }r+d\ge0.
\]

After \(G\), the actual value plus three is
\(q3^{2r+D}2^B\). The suffix \((UV)^{r+d}\) is legal because its needed
ternary valuation is at most \(v+2r+D\); each \(UV\) multiplies value plus
three by \(8/9\). It produces an ordinary nonnegative integer \(m\), since
every legal inverse preserves nonnegativity, and

\[
\frac{m+3}{n+3}=2^{B+3d}3^{D-2d}.
\]

A ratio below one pays the unchanged original. In particular no later, larger
packet representative may replace that original. For \(q=12,r=2^h-1\),
the next literal prefix \(op\,o^{h+2}\) ends at
\(3^{h+2}A_h-1\), with \(A_h=(9^{2^h}-1)/2^{h+3}\): after \(op\),
value plus one is \(2^{h+2}A_h\).
The subsequent exact cost proof applies to this family.

## Complete dyadic decoding

Write a noninteger shadow as \(Y/2^d\), with \(Y\) odd and \(d\ge1\).
The legal inverse \(V\) sends it to
\(((Y-2^{d-1})/3,d-1)\) when its numerator is divisible by three.
For \(d\ge2\), \(P\) sends it to \((Y+2^{d-1},d-2)\), while \(U\)
sends it to \((Y/3,d-2)\) if \(3\mid Y\). For \(d=1\), their integer
outputs are \(2Y+2\) and \(2Y/3\). These last letters still have binary
count two. Numerators stay odd until the first integer, so no cancellation
case is omitted.

An integer can reach \(-3\) under inverse letters only if it lies on the
forward orbit \(-3,-4,-3\). The reduced decoder stops at \(-3\), or uses
\(V\) at \(-4\); other integer endpoints are dead. This is a finite
recursion in the denominator exponent. Any omitted repetitions \(UV\) at
\(-3\) have counts \((2,3)\), canceled exactly by one unit of inverse
reserve, and cannot improve payment.

Before a tail begins, the shadow after \(op\,o^j\) is
\(y_j=-1-3^j/2^{j+1}\). For \(j\ge1\), only \(V\) or \(P\) passes the
ternary guard. The necessary size condition for a negative shadow to finish is
\(|y+1|(2/3)^d\le3\): every inverse letter decreases its magnitude by at
most that factor per denominator bit, and a successful first integer has
\(|y+1|\le3\). The \(P\) option at \(y_j\) violates this, since its
normalized magnitude is \(3+(2/3)^{j-1}\). Therefore \(V\) is forced down
to \(y_0=-3/2\), where \(U\) leads to the dead integer \(-2\) and \(P\)
leads to \(-4\), then \(V\) to \(-3\). The unique reduced head is
\(V^jPV\), with ratio one. The earlier prefixes also have ratio one.
This conclusion concerns this \(-3\) production, not every conceivable
smaller-orbit certificate.

The zero-head decoder can also prune a positive numerator C at binary budget
b when C>3^(b-2). To justify this bound, reverse a zero head into an affine
forward word from w=x+1=0. A first o would waste a denominator bit and cannot
produce the required odd numerator; the first u or p gives C=1 at b=2.
Appending o replaces C by 3C and b by b+1. Appending u or p replaces C by
3C+2^b or C+2^b and b by b+2. For b>=2, both preserve C<=3^(b-2) with
the new value of b. Thus the pruning removes no zero head, including heads
with a nonmaximal ternary count needed by the normal form.


## Exact cost criterion

Write H=h+2, f_H=`op o^H T`, and let T start u or p. Let (a,b) be its
ternary and binary counts, `T(-1)+1=C/2^b`, and c=b-a. In the coordinate
v=-(x+1),

    f_H(-3) has v=[3^(H+a)-2^(H+1)C]/2^E, E=H+1+b.

The numerator is odd. Every reduced head ending at -3 has total binary count
`b_G=E+k`, k in {0,1,2}: before the first integer its denominator exponent
strictly falls, the last binary step can overshoot by only one, and the only
other first integer allowed is -4, followed by V. Put

    beta=a_G-(H+a),  c_G=b_G-a_G.

The ratio for the original q=12 packet is

    R=2^(k+1+3 floor(-beta/2)) * 3^((-beta mod 2)-1).       (P1)

It follows by considering the two parities, or monotonicity in beta, that

    R<1  iff beta>=k  iff c_G<=c+1.                       (P2)

At beta=k the three ratios are respectively 2/3, 1/2 and 1/3. Increasing beta
strictly lowers the ratio. Here c_G counts U once and P twice; V costs zero.
As always, literal guard transfer also requires `a_G<=2r+1+a_f`, with
`r=2^h-1` and `a_f=H+1+a`. A cheap sufficient condition is `2r>=c+2`.
The cost criterion does not remove this reserve condition.

This proves completeness of a simpler bounded-cost decoder. The retained
evidence compares this bounded-cost decoder with a separate
decoder that keeps maximum ternary counts for each binary count.
The decoder's state is a dyadic `v=Y/2^d` and remaining cost. V sends it to
`(Y/3,d-1)` when 3 divides Y. For d>=2, put D=Y+2^(d-2): P sends it to
`(D,d-2)` at cost 2, and U sends it to `(D/3,d-2)` at cost 1 when legal.
For d=1 the corresponding integer numerator is 2Y+1. Integer endpoints
2 and 3 finish (3 by V); other integers are dead for this production.

## Fixed-tail normal form, with its uniformity limit

Define L by exact inequalities

    (3/2)^L <= 6^(c+1)(1+C/2^b) < (3/2)^(L+1),
    T_T=2c+2+L.                                          (P3)

**Theorem.** If H>T_T, every reduced paying head factors as

    G=G0 V^(H-e-s) J,                                    (P4)

where G0 first takes T(-1) to -1 with counts `(a+e,b)`,
`1<=e<=c-1`, `s>=0`, `H>=e+s`, and J is a guarded reduced finisher from

    v=3^s/2^(e+s+1) to v=2, with c_J<=e+1.               (P5)

Conversely every such factorization pays, subject to the actual reserve and
literal-tail hypotheses. When s>0, a normalized J starts P, and necessarily

    s <= e-1+floor(log_(3/2)(3^(e-1))).                   (P6)

Thus for fixed T the eventual paying language is decided by its finitely many
zero heads and finitely many normalized residual finishers. All attainable
zero-head counts must be kept: productivity is not monotone in e.

**Proof.** Paying gives c_G<=c+1 and a_G>=H+a by (P2). For the first H+a
inverse ternary divisions, every guard transfers from the full shadow to
`B=-C/2^b` in the v coordinate, since their difference retains a factor of 3
until that division. The B shadow reaches its first integer after at most
b+1 binary cost. This occurs before the H+a-th ternary division: the threshold
implies H+a>b+1. If that integer j is nonzero, subsequent guarded integer
states remain nonzero. On rationals, |v|+1 grows by at most 4/3 under U and
4 under P, and does not grow under V. Hence

    |j| <= 2^(c+1)(1+C/2^b).

On nonzero integers, U increases magnitude by at most 5/3, P by at most 5,
and V multiplies it by 2/3. The total U/P growth is at most 3^(c+1), so at
most L subsequent V letters and at most c+1 subsequent U letters occur
before the H+a-th ternary division. Thus

    H+a <= b+1+(c+1)+L, i.e. H<=T_T,

a contradiction. The first integer must be zero. Its prefix G0 has binary
cost exactly b. Since its last step is P or U, a_G0<=b-1, so e<=c-1.
The total cost bound gives e>=-1 and leaves at most e+1 non-V cost.

For e=-1 only V remains, which reaches v=1 rather than 2. For e=0 at most
one U remains; the only possible U after the leading V's takes 1/2 to 1,
and 1 cannot reach 2 with the remaining zero cost. Thus e>=1. After G0 the
full shadow is `3^(H-e)/2^(H+1)`. Strip its actual leading V run, leaving
(P5) for some s>=0; a further V after all H-e available ternary powers
would fail the dyadic guard. This proves (P4), and the cost budget for J
is exactly e+1. Reversing the calculation proves the converse.

For s>0, a normalized residual cannot start U: its numerator 3^s plus the
power of 2 in that U guard is nonzero modulo 3. Hence it starts P. On the
constant-zero shadow this P reaches integer 1 and uses two cost units. The
finisher must contain at least s ternary divisions. Otherwise its zero shadow
would still be a positive integer j at the endpoint, while the actual
endpoint 2 would exceed j by

    3^(s-a_J) * 2^(b_J-(e+s+1)) >= 3,

because any reduced finisher has b_J>=e+s+1. This is impossible.
The first s ternary divisions therefore transfer to that integer shadow.
With at most e-1
non-V units left, there can be at most e-1 U letters and at most
floor(log_(3/2)(3^(e-1))) V letters while remaining a nonzero integer.
This proves (P6). QED.

This argument uses its displayed cost and residual denominator throughout.
Counts in a differently normalized fixed-tail production cannot be substituted
for e.
