---
name: theory/models_computation/weak_proper_interpretations/L5989_state_transfer_closure/_proof
desc: "A least-closure criterion and a literal affine lift isolate the missing repeatability condition."
tags: []
sources: []
created: 2026-10-27T15:00:00Z
updated: 2026-10-27T15:00:00Z
---

# theory/models_computation/weak_proper_interpretations/L5989_state_transfer_closure/_proof

***

## 1. Closure criterion

Write L(n)=floor(log_2 n), K(n)=L(n)+1 and T for shortcut Collatz.
Equal states at equal lengths remain equal after any common binary suffix.
Thus ~ is a right congruence on the canonical words. A readout R(L,p)
is constant on each class.

If W is weak and has finite sublevel sets, its sublevel set below W(n)
contains Cl(n), by induction over the generating equality and T steps.
Hence every closure is finite. Conversely, if every closure is finite,
put W(n)=max{L(y):y in Cl(n)}. Equality n~m gives Cl(n)=Cl(m), and
Cl(T(n)) is contained in Cl(n) for n>=2. Thus this is a readout of
(L,p), is weak, and is at least L(n). Its sublevel sets are finite.
This definition provides neither a finite presentation nor a procedure
for deciding where a closure ends.

## 2. Exact affine lift

For an arbitrary fixed positive v, take b>=s sufficiently large.
During the first s steps from H*2^b+v the difference from the orbit
of v remains divisible by 2^(b-j) at time j<s. The parities therefore
agree. If o of these s steps are odd, induction gives

    T^s(H*2^b+v)=3^o H*2^(b-s)+T^s(v).

This also proves the usual formula T^s(2^s h+u)=3^o h+T^s(u)
for 0<=u<2^s. Odd multipliers a and odd increments give a^o instead
of 3^o, with the same finite-integer proof.

Set A=3^o and c=T^s(v). If A>2^s choose H=2^j-1 with j>=K(A).
Since A is odd and greater than one,

    K(AH)=j+K(A),      delta=K(A)-s>=1.

For large b, the low parts fit into their displayed gaps, so

    n_b=H*2^b+v,       y_b=AH*2^(b-s)+c,
    T^s(n_b)=y_b,     K(y_b)=K(n_(b+delta)).

If their states also agree at every b>=B, then

    n_B ->* y_B ~ n_(B+delta) ->* y_(B+delta) ~ n_(B+2delta) ->* ...

lies in Cl(n_B). The integers n_(B+k*delta) are distinct, so this
closure is infinite. Section 1 excludes every proper weak R(L,p).

## 3. Why the conclusion has this scope

The argument uses one fixed start of the transfer closure, not a different
starting integer for each desired height. However, the ~ steps change
the native integer. No divergent orbit is obtained. The native cycles
5->7->10->5 for 3x-1 and 1->3->8->4->2->1 for 5x+1 remain legitimate
bounded orbits. For any other map one must prove its own affine identity,
length gain, and repeatable state equality; copying the 3x+1 segment is
not such a proof.
