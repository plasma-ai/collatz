---
name: theory/g2_divergence/L4753_bounded_depth_positive_joint_entropy/_proof
title: Proof of the fixed bounded-depth entropy obstruction
desc: The exact alphabet count, ordinary-orbit conditional coverage and a rational positive exponent certificate.
tags: []
sources: []
created: 2026-10-27T09:01:43Z
updated: 2026-10-27T09:01:43Z
---

# Proof of the fixed bounded-depth entropy obstruction

***

A codeword is a sequence of 25 positive depths at most three with sum 43.
Let r be the number of threes. The number of twos is 18-2r and the number
of ones is 7+r. Therefore

```text
m = sum_(r=0)^9 25! / ((7+r)! (18-2r)! r!)
  = 19331110150.
```

There are 43 odd and 25 even shortcuts, so its time is 68. Composition
in z=x+1 gives

```text
2^68 z_end = 3^43 z_start + A_w,     A_w>0.
```

Exact integer comparison gives 2^68<3^43<2^69. The common multiplier
alpha is thus strictly between one and two. All m offsets form one fixed
finite set. Along an ordinary infinite concatenation, successive return
anchors grow by more than alpha and, for sufficiently large anchors, by
less than two. They diverge and meet every sufficiently large dyadic band.
At most 68 shortcuts lie between returns, and every intermediate value
is at least 2^-68 times the preceding anchor. The whole orbit therefore
diverges as well.

All shortcut depths are at most three. At an anchor of depth d>=2, the
next depth is d-1, so the pd inequality holds at s=1. For s>=2,

```text
3*v_2(z_(t+s))-2*s <= 9-4=5 <= 3*d.
```

It holds trivially at s=0. Each codeword has a depth at least two,
because 43>25. These anchors are cofinal and satisfy H2 with V=3.
This reasoning is explicitly conditional on an ordinary infinite
concatenation; a formal infinite parity tape does not supply one.

The m codewords are distinct parity words of length 68. Their dyadic
cylinders are disjoint and each has Haar mass 2^-68. Concatenating n
codewords gives exactly m^n formal words and exact Haar mass
(m/2^68)^n. A ternary first-crossing past at height 2^b uses
n=b/(43 log_2(3))+O(1) codewords. A future of time at least b uses
b/68+O(1) codewords. Bounded rounding affects constants only. Their
formal-past factor times Haar-future factor has exponential scale

```text
2^(delta*b),
delta = log(m)/(43 log(3)) + log_2(m)/68 - 1.
```

This is a computation of the proposed upper-bound scale, not a lower
bound on actual joint counts or an assumption of independence. The exact
inequalities

```text
m^25 > 2^854,       3^215 < 2^341
```

give

```text
delta > (854/25)/(341/5)+(854/25)/68-1
      = 937/289850 > 0.
```

Thus this scale does not tend to zero even after multiplication by any
fixed positive polynomial. A successful bound using these marginals needs
extra exponential arithmetic saving, or a different conclusion. It does
not follow that no such saving exists. In particular, this calculation
does not refute the narrower correlation estimate L4752.

A literal finite compatibility witness uses four codewords

```text
u=1^16 3^9, reverse(u), a=2^18 1^7, reverse(a),
z_0=19057641896222824616520024990231188254633061487700662092292359352008584901429297154.
```

Each has 25 depths and sum 43. Exact replay gives 100 complete depth
blocks, time 272, odd count 172 and final depth two. All 54 depth-two
or depth-three anchors satisfy their full finite pd cone. The final z is

```text
29158565421933293062548266328018387072889392177966828409899599603022531976946012060.
```

The witness is reconstructed from the parity cylinder with terminal depth
two and replayed, not inferred from a success record. It proves only
finite compatibility.

The minus control has a negative additive term, and the quinary control
has a different multiplier and ternary scale. No exclusion for either is
deduced from the above positive-entropy calculation. In particular the
pure affine identity and real convergence are not separation estimates.

**Verification record.** Author derivation, without independent review or
Lean. The evidence uses both exact coefficient extraction and literal
orbit replay. The exact integer inequalities certify the sign; displayed
decimal logarithms are unnecessary to the conclusion.
