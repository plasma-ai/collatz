---
name: theory/models_computation/L9927_quadratic_window_core_reserve/_proof
title: "A total quadratic-window reserve and its exact payment gap: proof"
desc: "A total natural orbit-window reserve pays all shorter-image cores; its remaining payment is exactly quotient-tail domination and, globally, score-peak capture."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T02:54:22Z
---

# A total quadratic-window reserve and its exact payment gap: proof

***

Use the halted shortcut map T and the complete core transition of
[[theory/models_computation/L9916_odd_core_rank_normalization/_index|L9916]].
For x>1 put h(x)=bitlen(x), phi(x)=h(x)^2, and phi(1)=0. For L>=0 set

```text
V_L(x)=max(phi(T^j(x))+j : 0<=j<=L, stopping at the first 1),
N(m)=2h(m)^2, F_2(m)=V_(N(m))(m), F_2(1)=0.
```

This is a total finite algorithm on one positive integer, even on a
hypothetical infinite orbit: it takes at most N(m) steps. It uses no
oracle for stopping time or independent source/image coordinates.

## Bounds and the exact boundary comparison

An odd native step increases bit length by at most one, and a nonterminal
halving loses one bit. Hence h(T^j(m))<=h(m)+j. For h=h(m),

```text
h^2 <= F_2(m) <= (h+2h^2)^2+2h^2 = 4h^4+4h^3+3h^2.
```

Write m+1=2^k*u, E=3^k*u-1=2^a*z, z=U(m), w=k+a.
Here k<=h, u<=2^(h-k), E<2^(h+k), a<=h+k-1, and therefore
w<=3h-1<=2h^2. Scores phi(T^j(m))+j increase during the odd run
and decrease during the ensuing even run, including the 2->1 override.
The maximum before the next core is A=h(E)^2+k. Splitting the literal
source window at time w gives, for L=N(m)-w,

```text
F_2(m)=max(A, w+V_L(z)).
```

If N(z)<=L, payment follows by containment. Otherwise let B be the
maximum of phi(T^j(z))+j for L<j<=N(z), through the halt only. An empty
tail imposes no condition. Exactly, without an endpoint relaxation,

```text
F_2(m)>=w+F_2(z)
    iff B <= max(h(E)^2-a,V_L(z)).
```

This is boundary domination, BD. If h(z)<=h-1 then
N(m)-N(z)>=4h-2>=3h-1>=w, so every binary-length-decreasing core pays
at every height. This includes terminal cores. The remaining domain
h(z)>=h(m) is infinite and open.

## Global payment is peak capture, not a stopping-within-window bound

Let W(m) be the supremum of phi(T^j(m))+j over all legal halted-orbit
times j, allowing infinity. If F_2 pays every core, telescope payment
to the core containing any chosen time j. That core's complete run lies
inside its own window, so the remaining score is bounded by its F_2.
Thus every legal score from m is at most F_2(m). An infinite unhalted
orbit would have scores at least j for arbitrarily large j, impossible.
The orbit is therefore finite and W(m)=F_2(m). Conversely the whole
shifted orbit of U(m) is a suffix of the orbit of m. Thus
W(m)>=w+W(U(m)), and equality W=F_2 everywhere implies payment.

Global payment is consequently equivalent to termination of every unit
orbit together with capture of its earliest global score maximum by
2h(m)^2. It is not established by a finite test. A single paying edge
does not imply peak capture for that source: the forward proof uses
future core payment. The sufficient bound sigma(m)<=2h(m)^2 is false:
sigma(31)=67>50, although its global maximum occurs at time 42, at
state 4616, with score 211. Its image 121 has rank 205 and w=6, so the
edge pays exactly. Global F_2 payment would imply sigma(m)<=F_2(m)
and the displayed quartic bound; no converse from Collatz is proved.

L9916 then gives S(2^b*m)=b+F_2(m), the odd lift and the finite nonunit
exit clock. The all-halving identities hold without BD. The inference
to the full conjecture remains conditional on all-input core payment.

## Native evidence and its limits

For each of c=1/4,1/2,1,2,3 the evidence checks the window
floor(c*h^2) on all 1364 odd units from 5 through 4095. The failure
counts are 64,87,4,0,0. The first failures are 7->13 with deficits
3 and 2, and 31->121 with deficit 90, respectively. For c=2,

```text
N(31)=50, N(121)=98, w=6, L=44,
F_2(31)=211, F_2(121)=205,
B=109 <=205=V_44(121).
```

The retained exact inputs also give 272 passing core tests, all 216
native source tests including 191 packet edges, 171 complete core edges
on 27 joint-observation climbs, and four unpaid control cycles. Among
the 272 inputs, only 31 has an unfinished source window. Most finite
successes therefore include an already terminated orbit and do not
test the unresolved uniform arithmetic estimate deeply.

On the actual signed 3x-1 and 5x+1 cycles, applying the fixed native
F_2 readout to the core edges gives failures at 5->5,17->41,13->13,
17->27, with weights 3,5,7,4 and deficits 3,190,7,190. Using each
control map's own finite-window readout also fails on every cycle.
The quinary vertices divisible by three are not discarded.

The unconditional h^2 lower bound escapes the O(h) growth of fixed
rational additive finite-state readouts with fixed-centre valuations.
Input-dependent literal orbit depth also falls outside the fixed local
record obstruction. Neither observation proves payment.
The [[research/models_computation/nonlinear_divisibility_reserves/finite_windows/guarded_repairs|guarded repair analysis]]
retains exact failures of the upper-envelope switch and its first two
Bellman propagations. The
[[research/models_computation/nonlinear_divisibility_reserves/finite_windows/creation_domain|power-linked creation domain]]
states an explicit still-open infinite subfamily of BD.
