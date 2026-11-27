---
name: theory/g1_tower/L3903_word_conditioned_conductor_measure/_proof
desc: Proof of the exact statement and its scope for ordinary positive sources.
tags: []
sources: []
created: 2026-10-27T20:16:18Z
updated: 2026-10-27T20:16:18Z
---

# theory/g1_tower/L3903_word_conditioned_conductor_measure/_proof

***

Put F_1(Y)=3Y/2 and F_0(Y)=(Y+1)/2. Then C starts at zero;
an odd letter multiplies C by three and an even letter at position j
adds 2^j. The inverse word is

```text
F_v^(-1)(y)=(2^L y-C_v)/3^S.
```

At an integer endpoint y>=2, integrality of this value forces every
intermediate inverse value to be integral. Such a value lies in Z[1/3]
by inverse iteration from y, and in Z[1/2] by forward iteration from
the integral starting value. Their intersection is Z. The resulting
parities are literal, and E(y)=2y-1 and O(y)=2y/3, when 3 divides y,
preserve y>=2. Thus this is the full ordinary guard, including positivity,
when evaluated at an ordinary endpoint.

Over Z_3 the guard is exactly B_v, of Haar mass 3^(-S). The endpoints
of the original binary cylinder n=n0+2^t R have the form y0+3^s R.
As R ranges with ternary Haar measure this is normalized Haar on B_w.
Two ternary balls are disjoint or one contains the other. Comparing
their exponents proves the stated conditional mass. The parameter R
in this measure statement is not the one fixed ordinary source.

Stop a formal inverse word at its first crossing 3^S/2^L>=c. These
stopped words are prefix-free, and

```text
3^(-S) <= c^(-2) * 3^S/4^L.
```

The right-hand word weights are the Bernoulli weights with odd weight
3/4 and even weight 1/4, whose sum over a prefix-free family is at
most one. A union bound proves the unconditional estimate. Conditioning
an event on a ball of mass 3^(-s) supplies at most a factor 3^s,
with a cap at one. At c=q*A_w this is q^(-2)*4^t/3^s before capping;
it does not decay as t grows.

For the counterexample family write n+1=2^D*m. Literal w=1^D00
means m is odd and 3^D*m+1 is divisible by four. Then u+1=2^(D-1)*m.
After D-1 odd steps from u, the shifted value is 3^(D-1)*m, and
one even then one odd step gives (3^D*m+3)/4, the original endpoint
in shifted coordinates. The divisibility condition makes both final
parities literal. D>=3 gives u>=1 and u<n. The words have the same
odd count and v is one letter shorter. Every point of B_w therefore
has this guard. A finite-cylinder identity is not an H1 realization.

The ternary guard calculation also exists for the signed map and cannot
exclude its cycle atoms. The Bernoulli argument is specific to multiplier
three: replacing its odd weight by 5/4 destroys the probability sum.
