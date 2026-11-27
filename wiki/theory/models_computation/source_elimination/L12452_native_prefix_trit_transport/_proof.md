---
name: theory/models_computation/source_elimination/L12452_native_prefix_trit_transport/_proof
title: "Proof of L12452"
desc: "Exact prefix transport loses the fixed twenty-four trits and supplies two conditional native payers without paying the unchanged fixtures."
tags: []
sources: []
created: 2026-10-30T02:00:00Z
updated: 2026-10-30T02:00:00Z
---

# Proof of L12452

***

Write D=3^23, C0=452462283127, N0=181549864782, P=188286357654,
N=N0+Pj, A=2N/3+2 and R=(2^(N+36)-C0)/D+1 for ordinary j>=0.
L12433 supplies the native packet, its canonical original and
2^(N-1)<R<2^N. The low cut is H0=2^(N+2)-4 at source clock 34;
the exit is 3^A-10 at source clock N+36.

## Transport of native residue information

For a 3-adic parameter, admission here means that each displayed division
by 3 lies in Z_3. It is literal positive ordinary nativity only at an
ordinary parameter. No parity orbit of a general 3-adic parameter is
asserted.

Each inverse letter multiplies the numerator by 2; E subtracts the
current denominator and O multiplies that denominator by 3. This
gives the displayed state. Final integrality forces all earlier O
divisions to be integral, as in L12446. For two parameters,

    v3(H_W(j)-H_W(j'))=24-e+v3(j-j').

The map j to 2^(N0+2+Pj) is a bijection onto its fixed 24-trit coset.
If e<=24, integrality at one j therefore implies integrality at every
j, and the image is precisely the stated coset. If e>=24, the exact
native cylinder fixes e-24 trits. Parameterize it as
j=j0+3^(e-24)k. The displayed valuation becomes v3(k-k'), and finite
residue bijectivity at every depth proves surjectivity onto Z_3.

Thus a deep prefix cannot inherit the original twenty-four fixed trits.
This removes a proposed uniform low-cut obstruction after such prefixes;
it does not supply a joint priced suffix on one fixed ordinary parameter.

## Complete positive controls

Two native prefixes, of lengths 52 and 122 and odd counts 30 and 70,
are retained as exact words. Append respectively O E O^16 and O E O^28.
The resulting full lengths are 70 and 152 and odd counts 47 and 99.
Their endpoint coefficient triples (u,c,e) are retained and recomputed.
Solving u*2^(N+2)+c=0 modulo 3^(e+1) gives the two stated parameter
classes, with endpoint valuation zero and canonical even Q.

For exact price, compute

    p=D*u-2^34*3^e,
    q=D*c-(D-C0)*3^e.

Both have p<0 and |q|<2^(N+2) at the least ordinary class member and
therefore throughout that positive class, so p*2^(N+2)+q<0 and Q<R.
Every prefix parity and every divisor is checked. The full source clock
is 34 and the full donor clock is the word length.

At the unchanged j_star the first word fails at letter 53; at
j_star+2^256 the second fails at letter 123. These are positive controls
for transport, never substitutions for those sources. The two sources
have other retained payers. Neither prefix transport nor a guard's
measure proves the whole ordinary supplier. Full control cycles remain
unchanged under their own affine letters.
