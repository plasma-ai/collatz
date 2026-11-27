---
name: research/models_computation/source_sensitive_nonvanishing/applications
title: "Native applications and residual suppliers"
desc: "All three native charts retain original-coordinate prices; variable reset endpoints, universal occurrence and full block exclusions remain open."
tags: []
sources: []
created: 2026-10-28T22:54:28Z
updated: 2026-10-29T05:20:33Z
---

# Native applications and residual suppliers

***

## Three native constant-multiplier charts

L10896 has useful positive margins at the following exact inputs.
The test raises its strict numerical criterion to integer powers.
For epsilon=0,1 the literal words and source charts are:

| p,q | kappa | words | x in terms of v | y |
| --- | --- | --- | --- | --- |
| 243,128 | 10 | 1110110; 1101110 | 36v-5 | 115v-9 |
| 9,8 | 26 | 110; 101 | 2v-5 | v |
| 2187,2048 | 130 | 11110111000; 11110110100 | 128v-17 | 139v |

The GE11 literal offsets are 2363 and 2491. The corresponding v
deposits are 0 and 1, as for GE3; the GE7 deposits are -9 and -8.
All native parity guards, integer endpoints and halting boundaries
are part of a valid application.

Finite alternating examples have (B,h)=(20,2),(52,2),(260,2).
They replay 140,156,2860 native steps. Their y-source bit lengths are
147,156,2866, and their primitive original-coordinate precisions are
142,157,2867. Their source lower bounds per B are approximately
6.0867567, 2.8358519, 10.9067525. Each example uses one fixed source
throughout; changing the source between examples proves no infinite case.

If y0=(a n+b)/c at the unchanged physical source and
q^h N=A_y y0+B_y, the integer original pair is

```text
A=a A_y, B=b A_y+c B_y, A n+B=c q^h N.
```

The triples (a,b,c) are (115,251,36), (1,5,2), (139,2363,128).
Remove the entire gcd only after this identity and subtract its
2-valuation from precision. The three finite contents are 115,1,139.
No affine denominator, nonunit factor 139 or source height is free.
These finite forms do not beat their actual source prices.

The partial clock consequence is R_*>=-700 when the complete inverse
word has h<=B/10. All 8190 supplied words are reconstructed to their
true roots; 67 have extra predecessors and only 18 qualify for that
condition. The least observed eligible clock is 317, not a universal
minimum. The global clock floor remains open for h>B/10. Even GE
exclusion would leave the other two block languages and other classes
needed for L528. None of the three full block exclusions is proved here.

## Reset endpoint and L527

For d_j=6+j+Thue(j), where Thue(j) is the parity of the number of
binary ones in j, put S_i=sum_(j<i)d_j and E_0=0. Conditional on
one fixed positive M supplying positive integral reset endpoints,
the complete identity is

    2^T_i M_i=3^S_i M+E_i,
    E_(i+1)=3^d_i E_i+2^T_i,
    T_i=S_i+i+d_i-6,
    E_i=sum_(k<i) 2^T_k 3^(S_i-S_(k+1)).

There are i expanded unit terms. At i>=1, Mi is odd and prime to 3, so
its *whole* value is the nonunit endpoint. The first deposit is odd and
the last is prime to 3; hence the expanded tuple has primitive content one
(at i=1 the single deposit is 1). With M>0 all terms except the negative
endpoint are positive, so no proper zero subsum can vanish.

For one fixed M, not changing least CRT sources,

    log2 Mi = (log2 3-1)S_i-i-d_i+6+log2(M+beta_i),
    beta_i=E_i/3^S_i -> beta>0,
    log2 Mi = ((log2 3-1)/2)i^2 + O_M(i).

A uniform S-unit estimate with loss `log2 C_i=o(i^2)` would still pay
this endpoint for epsilon with
`epsilon*(log2 3-1)<1`: the gap between log height and
`(1+epsilon)log(nonunit product)` has leading coefficient
`[1-epsilon(log2 3-1)]/2` times i^2. No such growing-term estimate was
proved. Treating Mi as a bounded-height coefficient is false.

CF does not transfer to the reset tape: its multiplier
`3^d_i/2^(d_(i+1)+1)` varies with i. A recurrence for the binary Thue
perturbation does not give the required constant-multiplier filter for
actual reset endpoints. That transfer is unproved here, not a prohibition
on all renormalizations.

The normalized coordinates U_i=2^T_i M_i/3^S_i=M+E_i/3^S_i satisfy
U_(i+1)-U_i=2^T_i/3^S_(i+1), but their exact reduced denominator is
3^S_i for i>=1, since E_i is prime to3. The finite test at i=40 has
denominator3^1040, of1649 bits, and a whole endpoint of1648 bits.
Clearing the normalization restores the quadratic price; it has not
produced integer endpoints for the constant-multiplier theorem.

Even a successful special-tape estimate would leave arbitrary H1 tapes,
cofinal selection, the paid L527 consumer, and the mixed-source residue
stabilization target unproved. Formal tape freedom and modulo-every-modulus
phase periodicity supply none of those links.

For the latter target, the elementary price is binding:
if `Au0+B!=0` and `2^V | Au0+B`, then
`2^V <= |Au0+B| <= (u0+1)max(|A|,|B|)`. Consequently a genuine supplier
must beat the full original coefficient/denominator/conductor price; an
improved residue image alone leaves this inequality unchanged.

The exact test uses d_j=6+j+Thue(j), j=0,...,40, retains all
40 positive odd 3-free endpoints and all i unit terms in E_i. Its
finite least source has approximately 1119.274 bits; T_40=1120,
S_40=1040 and log2(M_40) is approximately 1647.635. This changing-horizon CRT construction is calibration, not one infinite ordinary M.
The constant-multiplier height theorem does not transfer directly to
3^d_i/2^(d_(i+1)+1). A recurrence for the Thue perturbation alone
does not make filters of the actual endpoints homogeneous.

## Full original-source contradiction interface

For Collatz, an admissible primitive integer pair (a,b) at the unchanged
positive original n must satisfy v2(an+b)>=K, an+b!=0 and
|an+b|<2^K after all denominator, coefficient and endpoint costs.
The arithmetic contradiction would then be immediate. No universal
generation and occurrence theorem for such a pair is proved. The
special GE and reset tapes do not cover every hypothetical counterexample.

## Controls

Complete native controls are 3x-1 cycles through 5 and 17 and 5x+1
cycles through 13 and 17, with every state listed in the evidence index.
For the signed ternary periodic sources the leading defect is zero,
so the positive-beta nonvanishing hypothesis fails. For the quinary
cycles the complete-cycle multiplier is 125/128<1, so expansion fails.
The bounded-word height theorem itself may hold on a control word;
only an invalid universal source inference would be objectionable.

Quinary GE uses 3125/128, literal offsets 1187 and 1087, and x=100u+29
deposits 881 and 880. Terminal literal guards in u modulo128 are
{19,51,83,115} and {16,48,80,112}; requiring the following initial11
leaves 51 and 80. Shorter 110,101 have deposits7,9 and guards1,7
modulo8. Their high-degree degree-2L price is
7-2log2(3125/128)<0. A ternary price cannot be transplanted. The
ternary 101 path at x=1 is rejected as halted.

## Recognized published-problem implications

The open universal L10901, together with the proved window consumer,
or the source-conditioned Q64 as formulated in [the lift proposal](quotient_lifts.md),
would exclude every positive ordinary survivor of
128y'=243y+115epsilon, whose legal residues are {0,127} and whose
legal map is ceil(243y/128). It would also exclude the native
(p,q,S)=(243,128,{18,87}) GE instance in u=t-1 coordinates. T1 or
the physical-source RC implies the latter instance only.
USU-half (L10913) and CSU-log (L10908) each imply T1 by their fully
priced conditional consumers, hence that same native instance. The
every-epsilon USU with kappa=599/100 remains an open sufficient
version as well.

These are instances of the approximate-multiplication problem described
by Dubickas--Mossinghoff, *Lower bounds for Z-numbers*, Math. Comp.78
(2009), Section1, map(1.1), pp.1837--1838;
[published source](https://doi.org/10.1090/S0025-5718-09-02211-X).
The [[../library/dubickas_mossinghoff_2009_lower_bounds_z_numbers/_index|source card]]
supplies the bibliographic context. No converse, implication for Mahler's
3/2 problem, or use of Proposition3.1 is asserted.

The full q-ary complexity conjecture stated after Theorem5 in Dubickas,
*On integer sequences generated by linear maps*, Glasgow Math.J.51(2009),
p.246, would imply these binary exclusions; the arithmetic tool is not
shown to imply that conjecture. The direction is conjecture to exclusion,
not a settlement of the full conjecture by the tool;
[published source](https://doi.org/10.1017/S0017089508004655).

No recognized published open-problem settlement by the restricted
recurrence, quotient, exact-content, compression or bounded-run lemmas
alone is known here. Their missing universal
suppliers remain explicit. The re-entry and common-endpoint interfaces
are additional open consumers, not consequences of these restricted tools.


The rational Periodicity Conjecture of Bernstein--Lagarias, stated in
*The 3x+1 conjugacy map*, Canadian Journal of Mathematics48 (1996),
[the author text, page3](https://websites.umich.edu/~lagarias/doc/bernstein.pdf),
would imply physical GE exclusion: its positive native endpoints grow
geometrically and so cannot have eventually periodic parity. The larger
all-y chart corresponds to an odd rational native denominator115 and
would also be covered by the full rational conjecture. Neither
CSU-log nor USU-half is shown to imply that conjecture. These directions
are context, not adopted premises.

The [grouped reset construction](reset_compression.md) separately asks
for RCSU-log on the stipulated Thue tape. Its subquadratic coefficient
price and quadratic conditional contradiction are proved; the height
estimate is open. Plain terminal divisibility must be supplemented by
exact reset valuation (or the next integral reset) before treating the
terminal M_i as wholly odd. The retained finite endpoints satisfy it.

The complete native signed/quinary controls remain binding. The grouped
native estimate is not claimed on those cycles. An auxiliary ordinary
control, L10911, follows y_0=1 under ceil(3y/2) forever and refutes the
generic full-price compressed estimate. It demonstrates a missing native
arithmetic hypothesis without supplying a Collatz counterexample.
For quinary GE the separate multiplier is3125/128 and its own positive
coordinate is y=2997t+880; the ternary height consumer cannot be reused.

Even a separately proved quinary USU-half bound with the same six-bit
switch charge would have all-switch source slope
(2-log2(3125/128))/4<0, since3125>4*128. It therefore gives no positive
growing source floor by that consumer. No quinary CSU-log estimate is
asserted; the full-cycle multiplier125/128 and the native GE multiplier
3125/128 are distinct inputs.
