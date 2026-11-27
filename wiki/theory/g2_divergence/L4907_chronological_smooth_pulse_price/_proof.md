---
name: theory/g2_divergence/L4907_chronological_smooth_pulse_price/_proof
title: "Chronological smooth pulses have uniformly unpaid source height: proof"
desc: Literal eight and nine pulses occur on a positive integer family, but positive original carry bounds both primitive qualities below one.
tags: []
sources: []
created: 2026-10-27T09:50:00Z
updated: 2026-10-27T09:50:00Z
---

# Chronological smooth pulses have uniformly unpaid source height: proof

***

Use [[research/spine_potential/g2_prime_top_density_kill_l528/coarsening_phase_banks/dictionary|the complete original-source dictionary]].

## An actual chronological family

Let a positive ordinary source n arrive at

```text
x=T^t(n)=14*3^ell-2,       ell>=2,       O=O_n(t)>=ell+2.
```

Write z0=n+1, P=3^O and the complete original shifted carry as

```text
P z0+E=2^t(x+1),       E>=0.
```

The previous state is necessarily 2x: x=1mod3 admits no odd predecessor.
Use the adjacent cuts t,t-1, palette{1,5,7}, and the column order
(current1,current5,current7,previous1,previous5,previous7,constant).

Put q=3^ell. The four shifted states starting at t are

```text
14q-1,       7q,       (7q+1)/2,
(21q+3)/4 if ell is even, or (7q+3)/4 if ell is odd.
```

Their complete rows, including alignment, are

```text
R0=(1,0,1,0,1,0,1),
R1=(0,1,3,1,0,1,1),
R2=R0,
R3=(1,1,0,0,0,1,1).
```

All levels used here are nonnegative. Both parities of ell give the same
rows because the change in odd count compensates the normalization change.
Thus the following vectors have chronological firings:

```text
gamma8=(1,-12,3,0,-4,3,0):       0,0,0,-8;
gamma9=(-2,-2,3,0,0,3,-1):       0,9.
```

This does not assert that the preceding rows force least target 8 or9. In fact these
banks have a unit direction, displayed below.

## Original-prefix-independent price failure

At the eight-pulse firing, M=t+5 and D=35. Summing the complete source
coefficients gives

```text
A8=-562*3^(O-ell),
A8 z0+B8=-35*2^(t+8).
```

Because P z0<=2^t(14q-1),

```text
B8 <= -2^t*(1092+562/q)<-1092*2^t.
```

The odd content is 1:562=2*281 and neither281 nor3 divides35. The complete
content is 2. Therefore every original prefix reaching the prescribed state
satisfies

```text
Q8=2^(t+8)/(|A8|+|B8|) <64/273 <1.
```

At the nine-pulse firing, M=t+3 and

```text
A9=362*3^(O-ell-1),
A9 z0+B9=315*2^(t+3).
```

Here positivity of the complete carry gives

```text
B9 >= 2^t*(2492/3+362/(3q)) > (2492/3)*2^t.
```

The odd content is 3^min(O-ell-1,2), hence at most 9, since181 is coprime to 35.
Accounting for the binary content as well gives

```text
Q9 < (8*9)/(2492/3)=54/623 <1.
```

These bounds cover arbitrary original prefixes, not just the explicit
warmups used in the finite test. A different ancestor cannot repair either
fixed vector. This is a useful local price test: the desired evaluation lies
outside the interval of possible original source contributions permitted by
E>=0. It says nothing against a changed coefficient vector inside that
interval.

The positive carry is a genuine ternary signed distinction. In shifted
coordinates an odd3x-1 or5x+1 step adds a negative carry: x5 for3x-1 and x1
for5x+1 both have one-step E=-2. Thus the same prefix-cone proof does not
exclude the controls' behavior. Ordinary positivity and the single fixed
integer source are used in P z0<=2^t z_t and in the retained coefficient
identities; no formal-tape convergence has been imported.


## Positive integer realizations

For a>=ell+2 choose the positive exponent b satisfying

```text
2^b*(14*3^ell-2)+1=0 mod 3^a,
```

and define

```text
n=2^a*(2^b*(14*3^ell-2)+1)/3^a-1.
```

The first a steps are odd, followed by b even steps, giving the required
arrival at t=a+b with O=a and E=2^t-2^a. This is one fixed positive source
for each test, with its entire prefix charged. The exponent is found by the
unique base-three lift of the binary-power class; no free endpoint residue
or source reset is used.
Existence at every a follows by induction:2 has order 2 modulo 3, and
v3(2^(2*3^(k-1))-1)=k by cubing1+3^k*c with 3 not dividing c. Consequently the
three exponent extensions at level k hit all three lifts of the required
unit modulo 3^(k+1).


The construction proves existence of literal ordinary realizers for every stated pair of parameters; they vary with the parameters. ∎
