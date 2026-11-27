---
name: theory/models_computation/relational_induction/L8267_unbounded_escape_clause/_proof
desc: "An unbounded native mixed-state escape has an asynchronous helper paid at the unchanged original price."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/models_computation/relational_induction/L8267_unbounded_escape_clause/_proof

***

Use native E(x)=x/2 and O(x)=(3x+1)/2. All prices refer to the
original n. The initial word W is part of every hypothesis, with r,t
unchanged. Its earlier companion is h0=(8n+27)/9<n; h0 is not the
true top-bit head h=n-2^floor(log2 n).

## Native departure and exit

[[theory/models_computation/relational_induction/L8261_unpaid_return_direct_merger/_index|L8261 supplies the original native pair and its departure]]:
the source k follows O^s EO to 9u+2 and the earlier companion
3k-1 reaches u. Since k=2 modulo 9, the full source guards give
v3(u+1)=1, as derived in
[[theory/models_computation/relational_induction/L8263_mixed_cycle_supplier_price/_index|L8263's mixed-state divisibility]].
Division by 2^(3q) preserves this, so v3(z)=1.

Direct iteration gives the native cycle identity

    9u+2 --(OEO)^q--> X=3^(2q+2)z-7=M-7.

At each proper cycle prefix the displayed power of two in u+1 forces
the next required parity. The exit word D=EEEEOOEO has affine data
(27,368,256), hence is native precisely for X=176 modulo 256,
equivalently M=183 modulo 256. Its endpoint is

    Z=(27M+179)/256.

The integer m=2^(a-1)(z/3)-1 is positive: a>=2 and z/3 is positive
odd. Its first a-1 odd steps end at M/9-1. The exit congruence gives
M/9=191 modulo 256, so one even step leaves a value 95 modulo 128.
Its next five steps are odd, and then two even steps are native.
Composition of this word H=O^(a-1) E O^5 EE gives exactly Z.
Thus the two paths meet at unequal clocks, with every guard retained.

An equivalent guard check uses the following elementary fact. For a word
F of length ell with affine form (3^d x+C)/2^ell, integrality of its
endpoint for an integer x implies every intermediate native parity.
Reduce the full numerator modulo two. All contributions after the first
letter contain a factor of two. Its parity therefore forces x odd for
an initial O, and x even for an initial E. Apply that first native
step and repeat the argument on the remaining integer input and word.
The literal words above also verify this fact directly in the present case.

## The price calculation

Substitution of 4u+1=3^(s-1)(k+1)/2^s gives

    m+1=[3^(s-2)(k+1)+2^s]/2^(q+s+1).

[[theory/models_computation/relational_induction/L8262_first_mixed_terminal_price/_proof|The full-guard carry bound in L8262]] gives

    n>2^(11r)>64, lambda>1, k<lambda(n+64).

For the middle inequality, lambda increases with r,t and its minimum
is 3^521/2^825>1, an exact integer comparison.

Let alpha=3^(s-2)/2^(q+s+1). The assumed price inequality says
alpha*lambda<=1/2; in particular alpha<1/2. Therefore

    m=alpha*k+alpha+2^(-q-1)-1 < n/2+32 < n.

This is a call below the original n even though k>n. Convergence of
m, if needed, comes from strong induction at n, not from a renamed
local return. Without the price inequality the helper can be overpriced:
the least positive n divisible by 9 native for W O^2 EO D at
(r,t)=(80,1) satisfies m>n. The evidence constructs this exact 1312-bit
hard original and replays its true top-bit head certificate.

## Infinitely many native original guards

For each r,t,s,q the full word

    S=W O^s EO (OEO)^q D

has one native residue modulo 2^length(S). CRT with n=0 modulo 9
supplies an infinite positive progression. Its native letters force the
specified s, the complementary mixed departure, the exact valuation
v2(u+1)=3q and the stated exit congruence. Thus the price condition
holds on inhabited guards for all sufficiently large q at fixed r,t,s.

The coefficient of n at the merger is

    Lambda=lambda*3^(s+4)/2^(s+10)*(9/8)^q.

It tends to infinity, while the helper's coefficient is
alpha*lambda, which tends to zero. For r>=38 the prefixes of W
all have coefficient at least one; this follows by comparing the finitely
many prefixes of V,B,P and the increasing factors 3^7/2^11 and
3^36/2^57. The O^s EO and OEO-cycle prefixes also stay above
one. For large q, all prefixes of D do as well. Their carries are
positive, so the source never falls below n through this merger.

Choose the least positive CRT original. Then n<9*2^length(S), so
its top-bit clock is at most length(S)+3. For large q, Lambda>=8,
and the at most three extra shortcut steps each retain at least half
the current positive value. Hence the original is hard through its
actual top-bit clock and Z/n tends to infinity. This argument requires
no infinite integer, density statement or convergence premise.

## Controls and limits

The local case q=0,z=447 gives m=297,X=4016,Z=425. Under 3x-1
and 5x+1 the first step from m is respectively 445 and 743, both
odd, so the next required E fails. The +1 carry is essential.
The clause leaves other escape residues, phases and source histories
uncovered. It proves neither B2 nor convergence.
