---
name: theory/models_computation/pair_trace/L6060_paired_digit_coordinate/_proof
desc: "Proof, exact hypotheses and scope of L6060."
tags: []
sources: []
created: 2026-10-28T02:15:00Z
updated: 2026-10-28T02:15:00Z
---

# theory/models_computation/pair_trace/L6060_paired_digit_coordinate/_proof

***

## Exact two-symbol coding

Write A=110 and B=1110 for parity blocks of the shortcut map.
The two pair maps are

    T_AB(x)=(243x+287)/128,
    T_BA(x)=(243x+251)/128.

Set z=128/243 and g(x)=27(115x+287)/460. Direct substitution gives

    g(T_AB(x))=g(x)/z,
    g(T_BA(x))=(g(x)-1)/z.                            (1)

An infinite pair itinerary therefore implies in Q_2

    g(x)=sum_(k>=0)epsilon_k z^k,
    epsilon_k=0 for AB and 1 for BA.                 (2)

The residual z^K g(x_K) tends to zero: x_K lies in Z_2 and
v2(g(x_K))>=-2 uniformly. Conversely the series and (1) make
the prescribed affine endpoints integral in Z_2. Each length-seven
affine numerator has a unique source class modulo 128; this is the
class with the stated parity word. The complete parity itinerary
therefore follows. No real expansion is substituted for (2).

For a positive ordinary integer x, the real binary series h_R(z)
is at most 1/(1-z)=243/115, whereas

    g(x)-h_R(z) >= g(1)-243/115 = 4941/230 > 20.       (3)

This separation is the ordinary positive integer input.

## Ceiling coordinates retain their terminal guard

At a pair entrance the next two parities are 11, so x is 3 modulo 4
and y=(x+1)/4 is integral. The two maps become

    128y'=243y+43  (AB),   or   243y+34  (BA).

Whenever the entire next entrance guard holds, these are restricted
instances of y'=ceil(243y/128). Squaring gives the four allowed
rounding numerators

    12614, 13766, 14801, 15953,

each below 16384. The squared multiplier is 59049/16384.
The ceiling equation alone does not retain the restricted alphabet
or all its entrance guards.

For example AB at x=91 ends at 175 and BA at x=167 ends at 319.
The seven-symbol BA prefix at 39 ends at 76: it is a legal single
pair but is not followed by another entrance with initial 11.
The least positive realizers of two pairs followed by 11 are

| Pairs | Source | Endpoint after the two pairs |
| --- | ---: | ---: |
| ABAB | 21083 | 75991 |
| ABBA | 5211 | 18787 |
| BAAB | 47783 | 172219 |
| BABA | 31911 | 115015 |

After the first pair, the endpoint x is 31 modulo 36. Thus
u=(x+5)/36 is integral and

    u'=(243u-d)/128, d in {8,9}.

The real shadow interval I=[8/115,9/115] is the union of its
two inverse images. Written with denominator 27945, they are
[1944,2072]/27945 and [2059,2187]/27945; they overlap.
The alphabet alone therefore does not force a narrower shadow
interval. Joint restrictions on an ordinary integer remain possible.

## Conditional rectangular approximation criterion

Let h(X)=sum epsilon_k X^k, with the same binary schedule as (2).
Take integer P,Q of degrees at most d satisfying
Qh-P=O(X^H), H=d+m+1. The absolute value of every tail
coefficient is at most ||Q||_1, hence

    |Q(z)h_R(z)-P(z)| <= ||Q||_1 z^H/(1-z).           (4)

If

    |Q(z)| > ||Q||_1 z^H/[20(1-z)],                  (5)

then (3)-(4) show Q(z)g(x)-P(z) is nonzero as a rational
number. This step needs a nonzero evaluation with its actual
size, not just a formally nonzero polynomial.

Clear all evaluated denominators with 243^d and set
U0=243^d P(z), V0=243^d Q(z), g0=gcd(U0,V0)>0.
For primitive (U,V)=(U0,V0)/g0, formal order gives

    v2(Vg(x)-U)>=7H-v2(g0).                          (6)

If every coefficient of Q is at most K in magnitude, convolution
and the geometric sum give

    max(|U0|,|V0|)<=243^d K/(1-z)^2.                 (7)

The full content removes its dyadic valuation from precision and
its whole value from height; its odd part can only improve the
quality. Therefore cofinal forms satisfying (5), polynomial K in d,
and m/d tending to 1/3 have unbounded precision/height ratio:
the exponential rate is 28/3-log2(243)>0.

For a fixed positive integer source, g(x)=a/b in lowest terms.
At a paired entrance b is odd. The nonzero integer aV-bU obeys

    2^v2(aV-bU)<=|aV-bU|<=(|a|+b)max(|U|,|V|).

This contradicts that unbounded quality. It is a conditional
criterion; no source-uniform construction satisfying (5) and (7)
is supplied.

## Cheap formal kernels do not yet supply escape

Restrict columns to 0,D,...,d, with s=d-D+2 columns and m
binary-coefficient cancellation rows. Pigeonhole gives a nonzero
integer kernel vector of coefficient magnitude at most K whenever

    (K+1)^s > (sK+1)^m.

This allows polynomial K for m near d/3 and D=O(log d).
It does not preserve q_0, a lower bound for Q(z), or condition (5).

For epsilon_32=1 and all other digits zero, d=24,m=8,D=8,
the last cancellation equation forces q_0=0. Thus an all-order
distinguished-coordinate claim is false. It does not refute the
criterion: Q=X^8,P=0 passes (5), and factoring the leading
monomial is a legitimate repair with adjusted degrees and order.

The exact finite binary witness in the evidence gives a degree-24
form with coefficients at most 1 and conservative margin 47,
and a degree-48 form with coefficients at most 682 and margin 72.
Both satisfy (5). Its first 33 pairs followed by 11 have positive
integer realizer

    2261283542010249210909010086857661634196592612915360734560363493227687.

The rational g(x) has height 240 bits and the degree-24 error has
valuation 231. The finite witness does not assume its future remains
paired and does not yield a contradiction. Constant and period-two
binary schedules are rational controls; their 2-adic realizers do not
satisfy the positive-source separation. The source-27 join, signed-map
cycle and full same-landing three-row cancellation are also replayed
as controls.
