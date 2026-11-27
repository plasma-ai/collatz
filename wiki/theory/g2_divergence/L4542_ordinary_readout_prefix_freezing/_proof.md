---
name: theory/g2_divergence/L4542_ordinary_readout_prefix_freezing/_proof
title: "Ordinary source readout and prefix freezing \u2014 argument"
desc: "Parity readout recovers the ordinary binary source, and retaining its sufficiently long prefix prevents a cheaper positive source."
tags: []
sources: []
created: 2026-10-27T20:40:00Z
updated: 2026-10-27T20:40:00Z
---

# Ordinary source readout and prefix freezing — argument

***

The statement is [[theory/g2_divergence/L4542_ordinary_readout_prefix_freezing/_index|L4542]].

For the shortcut map T(n)=n/2 on even n and (3n+1)/2 on odd n,
write d(n)=v2(n+1), u(n)=(n+1)/2^d(n). A binary prefix of length t
and weight o has affine expression (3^o n+c)/2^t. Let r_t be its
unique source in [0,2^t), and put R_t=(3^o r_t+c)/2^t.

## Exact source digits

One has 0<=R_t<3^o. In particular R_t is the least nonnegative
residue of c*2^(-t) modulo 3^o. For the next prescribed parity e_t,

    b_t=e_t XOR (R_t mod2),
    r_(t+1)=r_t+b_t*2^t,
    R_(t+1)=T(R_t+b_t*3^o).                       (R)

Prove these simultaneously from (r_0,R_0,o)=(0,0,0). The added
3^o is odd, so b_t enforces the next parity. Its argument lies in
[0,2*3^o). Halving an even value leaves it below 3^o. Applying the
odd branch to an odd value at most 2*3^o-1 leaves it below 3^(o+1).
The affine identity propagates, proving both the bound and the recurrence.
The unique source residues are compatible modulo powers of two.

For an ordinary nonnegative source n, b_t is its binary digit at t.
Thus R_t equals the actual endpoint once t>=bit_length(n). Conversely,
an infinite tape is realized by an ordinary nonnegative source exactly
when b_t=0 eventually: the residues then stabilize to that one integer.
The all-zero tape is the zero case. For an odd source n and
h=(n-1)/2, b_t(h)=b_(t+1)(n); imposing both eventual finite-support
conditions is not a second independent arithmetic input.

The induction also works for the native maps (Qn+c)/2 on odd n,
with odd Q>=3 and c in {-1,1}, using Q^o and the signed carry. The
same bounds hold: the smallest positive odd branch input is one and
the largest is 2Q^o-1. This readout by itself excludes neither control.

## Original-prefix freezing

Any two ordinary integers with the same literal parity prefix of length
t are congruent modulo 2^t. If t>d(n) and 2^t>n, every positive one
sharing that prefix with n is n+j2^t with j>=0. It has depth d(n)
and odd part u(n)+j2^(t-d(n)). Hence none has smaller (u,d) order.
For the prefix of h=(n-1)/2, the same hypotheses with t>d(h) and
2^t>n leave h itself as the only positive member cheaper than n.
This is precisely where ordinary finite binary support is used.

## Actual return transplantation

Let X_t=T^(t+1)n, Y_t=T^t h, and delta_t=X_t-Y_t. At equal-lag
cuts p<q the two actual words a,b have length L=q-p and common
weight s. Then

    2^L delta_q=3^s delta_p+c(a)-c(b).

Using word b backward from X_q yields

    z=X_p+[c(a)-c(b)]/3^s.

Let the full original prefix from n to X_p have weight k and length
p+1. Pulling z through it yields

    m=n+2^(p+1)[c(a)-c(b)]/3^(k+s).              (P)

The local integrality test is 3^s | c(a)-c(b); the original one is
3^(k+s) | c(a)-c(b). An integral affine inverse is literal, since
its source congruence enforces the first parity and then inductively
every succeeding parity. If p+1>d(n) and 2^(p+1)>n, the freezing
argument shows that (P) cannot give a strict original-order descent.

For the whole companion prefix of length t and weight b, the candidate
at endpoint X_t is h+2^t delta_t/3^b. Beyond the same binary bound,
its only paid positive value is h, requiring delta_t=0. This allows
an actual merger, but does not infer it from a small real difference.

For a concrete counterexample to an integrality inference, take
n=8^7-5=2097147, h=1048573, and p=21,q=24. The actual words are
a=010,b=001, s=1, k=14, and c(a)-c(b)=-2. Moreover

    delta_p=-191318762, delta_q=-71744536,
    8 delta_q=3 delta_p-2.

The normalized difference (2/3)^t*abs(delta_t) strictly contracts,
but the local candidate is X_p-2/3 and (P) is n-2^23/3^15. Neither
is integral. This return ends at input time 25, before the first
forward order violation at time 26. No global minimum is claimed
for this example. The all-future minimum-conditioned supplier remains open.
