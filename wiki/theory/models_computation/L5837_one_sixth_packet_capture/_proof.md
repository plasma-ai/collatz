---
name: theory/models_computation/L5837_one_sixth_packet_capture/_proof
desc: "A guarded one-sixth capture cylinder and its delayed stems; exact argument and limitations."
tags: []
sources: []
created: 2026-10-27T19:45:13Z
updated: 2026-10-27T19:45:13Z
---

# theory/models_computation/L5837_one_sixth_packet_capture/_proof

Conventions: S has literal branches o(x)=(3x+1)/2 on odd x,
u(x)=3x/4 on x=0 mod4, and p(x)=(x-2)/4 on x=2 mod4.
Words act left to right. Its inverses are P(y)=4y+2, U(y)=4y/3
on 3|y, and V(y)=(2y-1)/3 on y=2 mod3. Every claimed capture
uses a nonnegative integer endpoint below one unchanged positive original.
Formal shadows certify only the guards explicitly transferred from them.

Put

```text
R=89478485,  M=134217728=2^27,
f=opooououopouopoupoopop,
H=UPUPPVVVUPUVUVVVUVVVV.
```

For q>=12, q=12 mod 2^32, 3|q, and positive r=R mod M, the exit
Y=q9^r-3 follows f. Its counts are (a_f,b_f)=(16,32); H has counts
(17,31), with every dyadic guard valid, and sends f(-3) to -3.
The exact affine identity is

```text
H(f(Y))=(Y+3)/6-3=(q/6)9^r-3.
```

The actual reserve before H is 2r+v3(q)+16, enough for its 17 divisions.
At least 2r divisions remain; appending (UV)^r gives

```text
m=(q/6)8^r-3 < q8^r-3=n.                            (5.1)
```

For q=12 this is m=2*8^r-3. The binary guard is a finite exact residue
calculation: v2(9^M-1)=30 and v2(q)=2 make the word through binary
cost 32 constant on the stated exponent class. The evidence checks that
word and the affine identity, not a density surrogate.

The exponent point -1/3 has this same 32-bit cylinder, so it is covered.
In particular r=(2^h-1)/3 for even h>=28 uses this fixed production.
Finite delays at h=4,6,8 do not identify an uncovered center.

For delayed originals, impose additionally

```text
q=60 mod 243,   r=5 mod 18.
```

Together with the binary guards these have positive solutions, for
example q=515396075532, r=492131669, and infinite progressions. Then

```text
a=(64q8^r-237)/81
```

is an integer with initial valuations (2,0,1). Its literal oouu stem
reaches q8^r-3. The same endpoint m pays the unchanged a because

```text
81(a-m)=(101q/2)8^r+6>0.
```

Long packets and inverse cycle tails were checked through their closed
integer identities. The finite heads were also replayed on 12 moderate
actual integers in the exact guards. No huge literal word or bounded
smaller-orbit probe was substituted for the argument.

## Verification standing

This is an author-recorded argument. Finite checks test the displayed inputs and identities; they do not replace the universal deductions or supply outer termination.
