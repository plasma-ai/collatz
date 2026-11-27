---
name: theory/models_computation/L5839_unequal_potential_affine_lifts/_proof
desc: "Guard-preserving lifts of finite captures and a fixed-suffix cutoff; exact argument and limitations."
tags: []
sources: []
created: 2026-10-27T19:45:13Z
updated: 2026-10-27T19:45:13Z
---

# theory/models_computation/L5839_unequal_potential_affine_lifts/_proof

Conventions: S has literal branches o(x)=(3x+1)/2 on odd x,
u(x)=3x/4 on x=0 mod4, and p(x)=(x-2)/4 on x=2 mod4.
Words act left to right. Its inverses are P(y)=4y+2, U(y)=4y/3
on 3|y, and V(y)=(2y-1)/3 on y=2 mod3. Every claimed capture
uses a nonnegative integer endpoint below one unchanged positive original.
Formal shadows certify only the guards explicitly transferred from them.

Let literal guarded words F and G satisfy F(n0)=G(m0), with
0<=m0<n0. Write their counts as (a,b) and (c,d), respectively, so their
slopes are 3^a/2^b and 3^c/2^d. Put

```text
M = 2^b 3^max(c-a,0),
J = 2^d 3^max(a-c,0).
```

Then for every integer t>=0 the same forward words are guarded at

```text
n(t)=n0+Mt,       m(t)=m0+Jt,
```

and F(n(t))=G(m(t)). Indeed, their changes at the meeting are both
3^max(a,c)t. Each initial change is divisible by the whole binary cost
of its word, so every parity guard is preserved. This proves the inverse
guards by replaying G forward; a rational inverse expression alone is
not used as a certificate. If J<=M, the same smaller-owner inequality
holds for every t. If J>M, only the explicitly bounded t with
(J-M)t<n0-m0 are accepted. This is a sound parameterized production,
not a coverage theorem.

For smooth endpoints with addresses differing by (lambda,mu), the finite
defect is

```text
D = (d-b)-2(c-a)-lambda-2mu.                         (10.1)
```

This uses only the two finite word counts. If a common future is later
completed, it equals the terminal-potential defect for the completed common future; no
completion is needed to define or use (10.1). Appending a common suffix
does not change D. In particular, a zero-state u loop, with counts (1,2),
cannot remove a nonzero D.

For owner 61, let

```text
F = opooouoopoouuuoooupuouoooppooooooooouopoououooopopooopoppoopupooooupuupuoopoop
G = ou,       H = UV.
```

The counts of F are (61,110). Direct integer replay gives

```text
F(708585)=69=G(61).
```

Including the initial five packets gives counts (71,125) and the infinite
literal production

```text
n(t) = 393213 + 2^125 t,
m(t) = 61 + 8*3^69 t,
(ou)^5 F(n(t)) = G(m(t)),           t>=0.             (10.2)
```

Here 8*3^69<2^125, so m(t)<n(t). The input remains the original
n(t) throughout the derivation. Seven literal replays, including
t=2^100+1, check the formula and guards independently of the algebra.
The proof, rather than these seven instances, covers all t.

This answers the finite count-pair construction. It does not
give an unbounded-packet production: every input in (10.2) still has
v2(n(t)+3)=17, hence the same initial five complete packets.

## The fixed suffix cannot pay an unbounded packet

Exact affine composition gives

```text
H F(Y) = alpha*(Y+3)-3+kappa,
alpha = 3^59/2^107,
kappa = (2^113-4*3^70)/2^107 > 0.                    (10.3)
```

Thus at Y=q9^r-3, against the unchanged original n=q8^r-3,

```text
HF(Y)-n = q*(alpha*9^r-8^r)+kappa.
```

The integers satisfy alpha*9^79<8^79 and alpha*9^80>8^80.
Consequently this fixed F/H suffix cannot capture any q>0 at any r>=80,
even if all its guards hold. This is an exact failure of the proposed
fixed-suffix extension, not an exclusion of variable words or actual
unit crossings.

There is a sharper conclusion for q=12. A guarded S word with binary
cost 110 has one input residue class modulo 2^110. For r!=5,

```text
v2((12*9^r-3)-(12*9^5-3)) = 5+v2(r-5).
```

Hence F is guarded on this packet family exactly when
r=5 mod 2^105. Among the only possible paying range 1<=r<=79, this
leaves r=5 alone. The owner-61 suffix therefore captures exactly one
packet exponent in this q=12 family. Repeating a finite cylinder census
would not repair that failure: the affine words must vary.

Standing: (10.1)--(10.3) and the cutoff are proved here. Uniform extension
of this fixed suffix is false, with every r>=80 a failure of its payment
inequality. No claim is made that those positive orbits fail to capture.

## Verification standing

This is an author-recorded argument. Finite checks test the displayed inputs and identities; they do not replace the universal deductions or supply outer termination.
