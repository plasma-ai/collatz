---
name: theory/g2_divergence/L4763_subcritical_envelope_excess/_proof
title: "Proof: Unbounded subcritical excess of the moving-centre envelope"
desc: "A literal ordinary two-run family defeats every constant-error bound at the critical ternary height when the time penalty is subcritical."
tags: []
sources: []
created: 2026-10-27T17:35:00Z
updated: 2026-10-27T17:35:00Z
---

# Proof: Unbounded subcritical excess of the moving-centre envelope

***

For each n>=1 choose an odd positive m with

```text
3^m = 9/11 modulo 2^(4n+2).
```

Such m exist at every precision. Indeed v_2(3^(2^j)-1)=j+2 for j>=1,
by induction from 3^2-1=8 and squaring. Hence three has order
2^(N-2) modulo 2^N. Its odd powers are distinct and all are 3 modulo
eight, so they exhaust that residue class. The target 9/11 is 3 modulo
eight. This proves the lifting assertion without an external source.

Put u=4(3^m-1). Then u=-8/11 modulo 2^(4n+4), which makes 3^n an
actual accepted word including terminal depth three. Set y=f_3^n(u).
The word 2^((m-1)/2) is the complete greedy past from
12*8^((m-1)/2)-4 to u. The envelope recurrence gives H_tau(u)=m.
Here the odd representative has m>=3, and 3-4tau>0. Thus each following
greedy depth-three block chooses the nonempty branch, giving

```text
H_tau(y)=m+(3-4tau)*n,
y=(27/16)^n*(u+8/11)-8/11 < 4*3^(m+3n)/2^(4n).
```

Consequently

```text
H_tau(y)-log_3(y) > 4*(log_3(2)-tau)*n-log_3(4) -> infinity.
```

These are ordinary integers, with one fixed m and u for every cut of
each word. Varying m between examples refutes a universal upper bound;
it does not construct an infinite ordinary trajectory.

The first lifted exponents are 11,219,475,16859 for n=1,2,3,4. The
evidence constructs their ordinary integers and replays their cuts.
Lifts through n=12 are checked modulo powers of two only; at n=12,
m=57327424717275, and no claim is made to have constructed 3^m.
The all-parameter proof is the lifting and inequalities above.

The obstruction is specific to the coefficient 1/log_2(3). Increasing
only the additive constant cannot repair it. A larger logarithmic
coefficient remains possible, as the separate relaxed-bound question states.
