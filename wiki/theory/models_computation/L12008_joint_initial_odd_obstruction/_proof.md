---
name: theory/models_computation/L12008_joint_initial_odd_obstruction/_proof
title: "An incoming odd-count obstruction at initial odd prefixes: proof"
desc: "A native ternary shadow excludes every bounded incoming odd count at the actual initial odd prefixes; growing merger searches remain open."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# An incoming odd-count obstruction at initial odd prefixes: proof

***

The fixed-depth obstruction extends to shared endpoints and to a bound
on the number of odd letters, rather than the total incoming length.

Let n>1 be an ordinary integer with n=1 mod3^D. Suppose its first j
steps are odd, j>=1. If a positive a<n has an actual word of length k
and p odd letters to T^j(n), then

```text
p>D+j.
```

For j=0, any actual predecessor a<n likewise needs p>D. There is no
bound on the incoming word's even letters in these statements.

Proof for j>=1, under the halted native shortcut map T. Put alpha=(3/2)^j. The shared endpoint is
alpha*(n+1)-1. If k<j, the all-odd upper bound
T^k(a)<=(3/2)^k*(a+1)-1 excludes a<n. Thus k>=j.
Write the incoming word as (3^p*a+C)/2^k with C>=0. If p<=D+j,

```text
lambda=2^(k-j)*3^(j-p),
b=a-lambda*(n-1)
```

is an integer. Formally applying that word to b gives 2*alpha-1.
Moreover a-b is divisible by 2^(k-j+1). Hence the first
ell=k-j+1 letters are the actual parity word of b under the unhalted
integer extension of T. This use of the unhalted extension is only
for the auxiliary integer b, not a replacement for the halted n,a paths.

If b<=0, that literal prefix remains nonpositive. Any remaining j-1
affine letters have output at most (3/2)^(j-1)-1: each branch is
increasing, and their pointwise maximum starting at 0 is achieved by
odd letters. This is less than 2*alpha-1, so b>=1. If b>=2, the
positive carry gives

```text
3^p/2^k <= (2*alpha-1)/b < alpha,
```

so lambda>1 and a=lambda*(n-1)+b>n, a contradiction. If b=1,
the literal ell-prefix follows the unhalted 1,2 cycle. It must end at
2, and all the remaining j-1 letters must be odd, to attain
2*alpha-1. The prefix multiplier is at most 3/2; the whole incoming
multiplier is at most alpha. Therefore lambda>=1 and a>=n again.

For j=0, replace n by 1 in the incoming affine identity. The resulting
integer b has the same literal word to 1, so b>=1. Its identity
2^k=3^p*b+C implies 2^k>3^p, giving a>n. Here k>=1, since an empty word cannot map a<n to n. For p=0 the strict inequality follows from k>=1; for p>0 the carry is positive. No restriction on k is needed.

Consequence: no fixed finite family of two-sided local guards covers all
units. If its forward lengths are at most J and incoming odd counts at
most P, choose one positive integer n satisfying

```text
n=-1 mod2^J, n=1 mod3^max(1,P).
```

All its first J forward letters are odd, and every proposed lower-source
head is obstructed. CRT here constructs one ordinary positive source;
all ensuing statements concern its actual composed paths. It is not an
independent source/image relaxation or a realizer for an infinite word.
This refutes fixed tables, not the source-dependent constructor.

## One extra incoming digit -- FALSE; forward movement repairs parts

The restricted repair would allow p<=v3(n-1)+1 while using endpoints
within the initial odd run. It fails at the native unit

```text
n=258280327=2*3^17+1,
```

for all four endpoints j=0,1,2,3: no smaller unit a reaches any of
them with p<=18, at any incoming length. This is an exhaustive exact
finite calculation, not a search stopped at an arbitrary depth.

For a word with p odd letters and k total letters, commuting zeros
before ones maximizes the carry, giving

```text
C <= 2^(k-p)*(3^p-2^p).
```

If a<n maps to y and p<=P, with y+1>(3/2)^P, then

```text
2^k <= 3^P*(n-1)/(y+1-(3/2)^P).
```

The bound is increasing in P. At the four stated endpoints it gives
maximum lengths 28,27,27,26. The exact inverse trees through those
lengths have no smaller unit source. Branches through multiples of 3
may be discarded when seeking a unit ancestor: their predecessors are
only doublings and stay nonunits. The proof above independently covers
the j>=1 cases; the p=18, j=0 case is beyond its stated bound.

Post-mortem: increasing the incoming budget by one digit while staying
inside the first odd run does not carry the link. Advancing the endpoint
past that run does: the guards in L12007 are all-height examples. This is
why the remaining attack keeps both directions source dependent, rather
than replacing one fixed table with another and calling the problem closed.

The ordinary positive source in the CRT consequence can be chosen above
1. The two moduli are coprime, and n=-1 modulo 2^J forces all first
J steps to be odd without a premature halt. This is one source with
both restrictions, not independent endpoint realizers. The proof uses
native positive carry and the unhalted auxiliary 1,2 cycle. It does not
assert the same lemma for the signed or quinary controls. The exact
control cycles still obstruct any global strict rank.
