---
name: theory/models_computation/L5836_two_run_shadow_rigidity/_proof
desc: "The full two-run ray has no strictly paying cycle head; exact argument and limitations."
tags: []
sources: []
created: 2026-10-27T19:45:13Z
updated: 2026-10-27T19:45:13Z
---

# theory/models_computation/L5836_two_run_shadow_rigidity/_proof

Conventions: S has literal branches o(x)=(3x+1)/2 on odd x,
u(x)=3x/4 on x=0 mod4, and p(x)=(x-2)/4 on x=2 mod4.
Words act left to right. Its inverses are P(y)=4y+2, U(y)=4y/3
on 3|y, and V(y)=(2y-1)/3 on y=2 mod3. Every claimed capture
uses a nonnegative integer endpoint below one unchanged positive original.
Formal shadows certify only the guards explicitly transferred from them.

In v=-(z+1), inverse maps are V(v)=2v/3, U(v)=(4v+1)/3 and
P(v)=4v+1, with their exact ternary guards. After

```text
f=op o^t u o^k,       t,k>=0,
```

the shadow and charge are

```text
v=3^k(3^(t+1)-2^(t+1))/2^(t+k+3)>0,
ch(f)=4-t-k.
```

There is no head to v=0, since all inverse maps preserve positivity.
The least charge of a head to v=2 is exactly 4-t-k. Equality is attained
by V^k U V^t P V and is cancellation in charge, not payment.

For the lower bound let d=t+k+3. Stop a head at its first integer, which
must be 2 or 3, and append V in the latter case. Subsequent integer
predecessors of 2 and 3 form only their zero-charge cycle, so those loops
can be removed. The normalized binary cost b is at most d+2. A strictly
cheaper head would satisfy

```text
ch=-b+3#U+6#P <= 6-d,
3#U+6#P <= 8.
```

With no P, the guards force V^k U V^t U, whose first integer is1.
With one P there is no U. Using P before the first k V letters are spent
leaves residue 1 mod 3 at a noninteger and no available next letter. Using
it after those letters gives 3^(t+1)/2^(t+1), whose forced V letters also
end at1. Neither case reaches2 or 3. This exhausts the cheaper heads.
Complete-head checks independently replay 256 pairs 0<=t,k<=15.

This refutes any bound C*h+L0 for the cycle-head escape lag over the full
cofactor family: fix h and increase k. For each such fixed word, one may
also choose r sufficiently large in its class that all its forward states
stay above the original n; the packet factor (9/8)^r dominates the fixed
affine prefix. Thus ordinary forward descent does not repair that bound.
Actual-unit inverse crossings remain available. This theorem does not
exclude them or the complete capture grammar.

## Verification standing

This is an author-recorded argument. Finite checks test the displayed inputs and identities; they do not replace the universal deductions or supply outer termination.
