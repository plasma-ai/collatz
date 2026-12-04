---
name: theory/g0_cycles/L2375_actual_pair_maximum_escape/_proof
desc: "Exact argument and qualifications for L2375."
tags: []
sources: []
created: 2026-10-28T01:35:00Z
updated: 2026-10-28T01:35:00Z
---

# theory/g0_cycles/L2375_actual_pair_maximum_escape/_proof

***

**Verification record.** Author-recorded argument. The power-gap tail consumes
L328's published-Rhin premise with its existing qualification; the finite
power comparisons are exact. No independent review of this consumer.

## Common-reset maximum and actual spacing

Both y_j are positive odd integers. Their mean Ybar is an integer and

$$M=\overline Y+|\delta|/(2B).$$

On a common normal reversal run with positive normalized means r,s and
r+s<=d, L2374 gives Ybar_out<=Ybar_in and gain mu<1. The spread
satisfies |delta_out|=mu|delta_in|. Distinct actual rows have nonzero
spread. Therefore M_out<M_in, and the odd-integer gap is at least two.

For a complete differing-flag group, put N=3^n, X=2^A. L2362 gives
nu_2(delta_in)=A, because the outgoing mean is odd and equals plus
or minus N*delta_in/X. Hence

$$|y_0-y_1|=|\delta_{\rm in}|/B\ge2^{A-H},
\qquad M_{\rm in}\ge2^{A-H}+1. \tag{1}$$

This is a floor on actual positive integer phases, not a statement about
a normalized rational mean. A normal suffix ending at a differing column
has the same spacing law with its own remaining total A.

## Columnwise domination

Retain positive forcing f for the identities and write
F_alpha(z)=(3z+f)/2^alpha, m_normal=(3m-f(B-1))/2^alpha.

If neither row reverses, M_next=F_alpha(M). If both reverse, their
outgoing smaller phases come from their incoming larger phases. Since
max(l_0,l_1)=BM+m, direct substitution gives

$$M_{\rm next}=F_\alpha(M)+m_{\rm normal}/B. \tag{2}$$

If the flags differ and m_normal<0, the larger outgoing smaller phase
is on the normal row. Thus M_next=F_alpha(y_normal)<=F_alpha(M).
These statements use the actual inverse grid and preserve which physical
row is followed. If every flagged column has negative provisional mean,
composition along the same unsigned word therefore gives

$$M_{\rm out}\le(NM_{\rm in}+fR)/X. \tag{3}$$

For a normal last tail the right formula is exactly
M_out=(N*y_normal,in+fR)/X. The normal incoming phase need not attain
M_in; replacing it by M_in only weakens the upper bound.

## Numerator and power gap

Let alpha_n>H be the last letter. If E_j is the exponent total before
letter j+1, positivity of the other letters gives
E_j<=A-alpha_n-(n-1-j). Consequently

$$R=\sum_{j=0}^{n-1}3^{n-1-j}2^{E_j}
 \le2^{A-\alpha_n-n+1}(3^n-2^n)
 <N2^{A-\alpha_n-n+1}.$$

Dividing by (1) and using alpha_n>=H+1 gives R/M_in<N/2^n.
Thus the elementary criterion

$$X-N>fN/2^n \tag{4}$$

makes (3) strictly smaller than M_in, for arbitrary length and any number
of common reversals. This part is independent of L328.

For f=1 and n>=2, every contracting pair of powers satisfies

$$(2^A-3^n)2^n>3^n. \tag{5}$$

For 2<=n<=255 check the least possible A, the bit length of 3^n;
the evidence performs all 254 exact comparisons. Larger A only increases
the left side. For n>=256 consume exactly L328's strict bound
|log_2(3)-A/n|>1/(360 n^(143/10)). Since A/n>log_2(3) and ln 2>1/2,

$$\lambda=A\log2-n\log3>
 \frac1{720n^{133/10}}\ge\frac1{720n^{14}}>2^{-n}.$$

The last inequality holds at n=256 by 2^256>720*256^14. It propagates
because (257/256)^14<2 and (1+1/n)^14 decreases. Both integer base
comparisons are checked. Finally exp(lambda)-1>lambda proves (5).
For n=1, the terminal condition A>=H+1>=4 proves (5) directly.
No claim is made to reconstruct the external proof underlying L328.

## Complete-source alternative

L2362 gives a nonempty even cyclic list of groups for any distinct actual
row pair. Its pair maximum returns to the initial value over the full
existing half-word. If all group gains were below one and every flagged
provisional mean were negative, (1)--(5) would strictly decrease it at
every group. Therefore one group expands, or one flagged provisional
mean is positive.

Equality of the two powers is impossible. A zero provisional mean is
also impossible. With common flags it would make the outgoing mean zero,
contrary to its odd parity; with differing flags it would make the outgoing
rows equal, contradicting original primitivity.

At a common positive flagged mean, exact divisibility gives
3m-(B-1)>=2^(H+1), so odd m>=B+1. At a differing column the next-group
clock gives

$$3m-(B-1)\ge2^{\alpha+A_{\rm next}}\ge2^{2H+2}.$$

If d_j is its actual mean denominator and g=(B-1)/d_j, either bound
implies m/g>d_j. Such positive-mean high events are outside the negative
seed events controlled by Lambda. An odd row pair retains only its own
d_j; it cannot borrow the original denominator's extra root conditions.

## Changed-map and full-source limits

For odd multiplier p>=3 the column identities and phase spacing remain,
while the unsigned bound is

$$R_p\le2^{A-\alpha_n-n+1}(p^n-2^n)/(p-2).$$

The sufficient criterion is X-p^n>f*p^n/((p-2)2^n). L328 supplies no
corresponding multiplier-five bound. Negative sources fail the positive
phase floor; negative forcing changes the seed and crossing arguments.
The known sign and multiplier controls are preserved, not excluded by a
claimed universal group partition.

The complete H8 changed-forcing source in the research account has two
contracting mixed groups with negative provisional means. Both return
their maximum exactly, because f is too large for (4). Local forcing-one
examples in L2377 realize both remaining escapes at actual height.
Neither kind of example is a counterexample to this theorem. Bounding the
net gain of escapes using both complete conductors remains open.
