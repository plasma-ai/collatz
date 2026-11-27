---
name: theory/g2_divergence/L4693_guarded_original_graph_acquisition/_proof
title: Original payment and an actual graph endpoint
desc: A whole-cylinder inverse identity pays the unchanged original before invoking the full excursion continuation.
tags: []
sources: []
created: 2026-10-28T05:45:00Z
updated: 2026-10-28T05:45:00Z
---

# Original payment and an actual graph endpoint

***

Write I=110, P=11110110111011011110 and

    v=1111110101010011011111100110.

The word P has length twenty and fifteen odd letters; v has length
twenty-eight and nineteen odd letters. The complete binary and ternary
guard has the exact positive parametrization

    n=17831996532847 + 81*2^38 j,                 j>=0,
    m=34728363617983 + 631*2^36 j.

Indeed the first residue has word P I^6 and is 64 modulo81. It is the
least nonnegative solution modulo 81*2^38. The second expression equals
(631n+35)/324. This proves integrality and positivity for every positive
n under the stated guard, without a variable rational substitute.

The first nine input bits give n=111 modulo512. The formulas imply

    d(n)=4,   d(m)=6,   m>n,
    m+1=(631(n+1)-272)/324 < (631/324)(n+1).

The displayed progression steps preserve both exact depths. Consequently

    J9(m)/J9(n) < (631/324)^9 / 2^16 < 1/128,
    631^9 < 512*324^9.

This price is measured against the unchanged depth-four original n.

## The literal source word

For a binary word w let E(w) be defined by E(empty)=0 and

    E(w epsilon)=3^epsilon E(w)+(1-epsilon)2^|w|.

The affine branch composition in shifted coordinates is

    F_w(z)+1=(3^O(w)(z+1)+E(w))/2^|w|.

Direct integer composition of P and v gives the affine identity

    F_v((631n+35)/324)=631(F_P(n)+5)/1024-5.       (A)

This identity includes both the slope and the intercept. For the first
member of the progression, literal shortcut iteration of m has word v.
Its progression step is divisible by 2^36, so every further member has the
same first twenty-eight parity letters. Thus F_v(m)=T^28(m) for the
entire cylinder. Likewise F_P(n)=T^20(n). This proves (A) for actual
positive integer orbits and retains the entire inverse word.

For the inherited entrance Q=P W8 W8 followed by six I copies, where
W8=I^8 0, the same source can be followed a further fifty steps. The two
output words are

    1101101101101111010111001,
    1100101101101111010111001.

Their concatenation is
11011011011011110101110011100101101101111010111001.
At clock seventy-eight the actual endpoint is

    T^78(m)=1893(T^70(n)+5)/1024-13.

This is the B state of the same graph. Its binary guard is supplied by
six I copies at the next input block. No source is acquired or priced
anew at Q.

## Whole future and scope

Put x=T^20(n). The hypothesis on the entire future makes x an input
of the (k,p,e)=(10,631,4) case of
[[theory/g2_divergence/L4689_paid_excursion_atlases/_index|L4689's original-source excursion theorem]].
Its source g(x)=631(x+5)/1024-5 is exactly T^28(m) by (A).
That theorem bounds every future output odd run by five, hence
D(T^(28+t)(m))<=15 for every t>=0. It also transfers divergence from
x to g(x). A finite prefix changes neither divergence nor H2, so the
same properties hold for the fixed paid original m whenever n diverges.
This contradicts a J9-minimum in DIV intersect H2 on the stated guard
and complete language.

The guard is one ternary residue, not a covering theorem. A finite
positive realization of P I^6 is not asserted to have the infinite
continuation. The ordinary example n=17831996532847 has m=34728363617983;
its finite word and original price do not certify divergence.

The inverse arithmetic and the graph identities use the positive ternary
map. For the native coordinate Z=(p-2)x+sigma, the even deposit is sigma:
2Z'=p^epsilon Z+sigma(1-epsilon). The signed map changes the intercept
in (A), and the quinary map changes its slope. The literal identity does
not transfer to either control. Native signed cycles through 1,5,17 and
quinary cycles through 1,13,17 satisfy their own recurrences and are not
excluded. All statements here remain author-recorded.
