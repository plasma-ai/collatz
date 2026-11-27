---
name: theory/models_computation/L11178_quadratic_source_odd_conductor
title: "Exact conductor and odd nonzero coset for a quadratic source"
desc: "A distinguished odd kernel coordinate certifies nonvanishing; the full source image has exact local denominators and indices."
tags: []
sources: []
id: L11178
statement: |
  Use the binary quadratic source, rectangular kernel Gamma, weights W,
  source xi and integers nu,D2,D3 defined in Conventions below. For every
  binary tape, n>=1, d>=n+1 and J>=0, Gamma has rank d+1-n,
  v2(SU-V)>=nu for every lambda in Gamma, and equality holds exactly
  when lambda_n is odd. That odd coset is nonempty. The rational image
  lambda -> (27U,35U+(2^11/3^7)V) has rank two and smallest common
  denominator 2^D2*3^D3. Its cleared integral image has global content
  prime to 6. After dividing that entire content, its index I satisfies
  v2(I)=D2+11+nu and v3(I)=D3+3. Over Z_2 the normalized image is
  exactly {(a,b):a*xi+b is divisible by 2^(D2+11+nu)}, and its first
  coordinate projection contains a unit. Over Z_3 its first coordinates
  have minimum valuation D3+3 and its second coordinates include a unit.
status: proved
tier: 0
lean: Collatz.L11178.claim
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-11-23T16:45:28Z
---

# Exact conductor and odd nonzero coset for a quadratic source

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11178_quadratic_source_odd_conductor/_proof|_proof]]: Strict valuation assignment minima give a local kernel basis, exact tail conductor and complete image denominators.

***

## Conventions

Let epsilon_k belong to {0,1} for k>=0 and E_k=sum_(i=0..k)epsilon_i.
Set C(k)=k(k-1)/2 and

```text
r=2/3, q=2^10/3^8, z0=2^38/3^27, z1=(32/27)z0,
c0=-51/5, c1=(56/5)(32/27)^5, c=2^11/3^7,
h_k=r^E_k(c0*z0^k+c1*z1^k), f_k=q^C(k)h_k,
H_j=sum_(k<j)f_k, S=sum_(k>=0)f_k in Q_2,
xi=-(35+c*S)/27.
```

The real series with these same rational summands also converges. Its
value is not identified with the 2-adic value. For integers n>=1,
d>=n+1 and J>=0, put

```text
A_(t,j)=q^(tj)h_(J+t+j), 0<=t<n, 0<=j<=d,
Gamma=ker(A) intersect Z^(d+1),
L_j=C(j)+Jj, W_j=q^(-L_j), mu_j=W_j*lambda_j,
U=sum_j mu_j, V=sum_j mu_j*H_(J+j), Lambda=S*U-V,
nu=10(C(J+n)+C(n))+38(J+2n)+E_(J+n)+n*epsilon_(J+n),
D2=10L_d,
D3=8C(J)+22(J+d-n-1)+E_(J+d-n-1)+22.
```

Valuations are normalized by v_p(p)=1, and v_p(0)=infinity.
The content of an integral image means the positive gcd of all entries
of all its vectors. Its index means its index as a rank-two sublattice
of Z^2 after dividing this content. This global content is distinct from
the individual gcd used to make one affine form primitive.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is uniform
in every binary tape. No bound for the height of the odd coset is asserted.
The declaration named in the `lean:` field, `Collatz.L11178.claim`, exists
in the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the card stays author-recorded (tier 0).

**Source use.** The exact identity
27U*xi+35U+cV=-c*Lambda retains the original source. If xi=M is one
fixed positive integer, all heads subtract from the same rational S.
After complete denominator clearing and division by the individual gcd,
an odd-coset vector gives a primitive nonzero integer aM+b. The
[[research/models_computation/source_arithmetic_tools/mahler/construction|construction explains the height still needed to contradict its binary divisor]].
Other primes of the image index are not declared absent or free.

**How to verify.** Read the proof and run, from the repository root,

```sh
uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py
```

The evidence replays retained finite witnesses directly at the full
source; the universal conductor and image assertions use the proof.

## Roadmap

The stated local arithmetic is closed at author standing.
[[theory/models_computation/L11182_quadratic_odd_coset_height/_index|A uniform affordable odd-coset vector remains open]].
