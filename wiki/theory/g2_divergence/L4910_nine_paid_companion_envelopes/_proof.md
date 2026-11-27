---
name: theory/g2_divergence/L4910_nine_paid_companion_envelopes/_proof
title: "Nine paid companions can all have large full envelopes: proof"
desc: "Nine literal sources paid at one shallow present-dominated original have unbounded minimum full output envelope."
tags: []
sources: []
created: 2026-10-27T12:50:00Z
updated: 2026-10-27T12:50:00Z
---

# Nine paid companions can all have large full envelopes: proof

***

Throughout, a 1 denotes an odd shortcut step and a 0 an even one. The
[[theory/g2_divergence/L4909_full_depth_envelope_certificates/_index|full-depth cutoff]]
will certify all future scores, rather than just an observed window.

## Literal sources and their complete prices

The identity A+143356=304M+1 gives q_H=143356 mod M. Therefore
n_H=71071+497664h for a nonnegative integer h. Its depth is five and
its residue modulo three is one. At h=0 the source (272n_H-419)/243
is 79551. The word w=111111010100110 has ten odd letters and affine map

```text
F_w(m)=(59049m+82409)/32768.
```

At 79551 it is literal and gives 143356. Increasing h by one increases
the source by 17*2^15. Adding 2^15*i likewise preserves the whole word
and adds R*i to its endpoint. All displayed sources have depth six.
These finite word identities are checked from the original integers in the
[exact evidence](../../../research/spine_potential/g2_prime_top_density_kill_l528/original_source_selectors/evidence/main.py).

For H>=1024 the original n_H exceeds 2^40. Since

```text
m_{H,0}+1=(272/243)(n_H+1)-448/243,
9/8-272/243=11/1944,
```

the additional 2^15*i, i<=8, still leaves
(m_{H,i}+1)/(n_H+1)<9/8. Consequently

```text
J(m_{H,i})/J(n_H)<(9/8)^9/256<1/64,
```

where the last comparison is 9^9<4*8^9. Every price refers to the
entire original source before its fifteen-step word.

## The complete input envelope

Use the rational centre

```text
a_0=(1213-2048A)/4131=-624684802883/4131.
```

Parity of a rational with odd denominator means its residue modulo two.
Its exact itinerary reaches 16/17 after 151 steps, with 77 odd steps,
and then follows the seven-cycle

```text
16/17, 8/17, 4/17, 2/17, 1/17, 10/17, 5/17.
```

Its periodic word is 0000101. The maximum score
3v2(a_t+1)-2t through the preperiod and one cycle is 15, its initial
depth is five, all preperiod depths are at most five, and cycle depths
are at most one. These are finite exact rational calculations. The full
151-letter word and the nine signed words below are retained in
[the exact input record](../../../research/spine_potential/g2_prime_top_density_kill_l528/original_source_selectors/evidence/assets/nine_inputs.json)
and recomputed by the entry point; the stored record is not a cached verdict.

The ordinary source differs from a_0 by c_H*2^(H+11)/4131. Through
clock t its difference is c_H*3^p_t*2^(H+11-t)/4131. Its valuation
is H+11-t. Hence all literal parities and depths agree through

```text
L=151+7v, v=floor((H-151)/7), 0<=H-L<=6.
```

Indeed the difference has valuation at least eleven throughout the
periodic part and exceeds every preperiod depth. At L the ordinary state is

```text
x_L=(16+c_H*2^(H+11-L)*3^(72+2v))/17.
```

It is positive and integral. Since c_H<2^21, H+11-L<=17 and
3^72<2^144, the loose bound x_L+1<2^182*9^v holds. Thus

```text
(x_L+1)^3<2^(546+10v),
546+10v<=317+14v=2L+15,
```

using 3^6<2^10 and v>=124. L4909 bounds every later score by 15.
The initial depth attains that value, so D(n_H)=15. The rational shadow
alone would not have established the full input envelope.

## All nine output envelopes

For i=0,...,8, the positive integers A-R*i reach 1 under the signed
ternary map at respective clocks

```text
t_i=(101,101,63,128,147,63,185,63,101).
```

The exact words are retained and checked as above. The ordinary output
c_H*2^H-(A-R*i) follows the corresponding negative-centre word. At each
intermediate clock t its difference from that centre has valuation H-t>0,
so the parity is literal. At its endpoint the state is

```text
c_H*3^p_i*2^(H-t_i)-1,
```

with depth H-t_i. Therefore D(q_H+R*i)>=3H-5t_i, proving the
stated minimum lower bound. The output current depths are only
(2,0,1,0,4,0,1,0,2). Bounded current depth does not bound the full future.

## Scope and controls

The first tests at H=1024,1025,1056,2048 check every source price and
literal word, the complete original envelope and all output witnesses.
The universal conclusion follows from the displayed bounds and the fixed
finite word calculations. It assumes neither original minimality nor
original divergence. It refutes this nine-companion uniform envelope rule,
not a divergence-conditioned supplier or every finite companion palette.

All sources are 3 mod4. On native 3x-1 and 5x+1 maps their second
parity is even, so the displayed word already fails there. Positive ordinary
integrality, the ternary guards and the real cutoff all enter the argument.
No formal two-adic orbit is treated as an ordinary divergent orbit. ∎
