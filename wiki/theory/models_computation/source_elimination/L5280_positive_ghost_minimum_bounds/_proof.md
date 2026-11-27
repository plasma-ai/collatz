---
name: theory/models_computation/source_elimination/L5280_positive_ghost_minimum_bounds/_proof
title: "Proof: Positive ghost bounds for complete inverse minima"
desc: "Exact ternary congruences give uniform lower bounds on every inverse word and on both children of a first actual ancestor."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Proof: Positive ghost bounds for complete inverse minima

Verification record: author-recorded. Exact finite witnesses are
recomputed by the shared guarded-word evidence. No independent review
or formal verification is claimed.

For the shortcut map T(n)=n/2 on even n and T(n)=(3n+1)/2 on odd
n, put kappa(a)=2^v3(a)*a/3^v3(a). Let S be the positive even integers
not divisible by 3. Write R=2^i*w in S, with gcd(w,6)=1. Its canonical
odd head R-1 reaches the first even endpoint Psi(R)=3^i*w-1 by i odd
steps. The unique parent P is the first positive-time return on endpoints
congruent to 2 modulo 6. Its formulas and literal even costs are

    P(R)=(3^i*w+1)/2, c=1, if 3^i*w=3 mod4;
    P(R)=(3^(i-1)*w+1)/2, c=2, if i>=2 and 3^i*w=1 mod4;
    P(R)=kappa((R+2)/4), c=2, if i=1 and w=3 mod4.

The complete inverse children at X=2^i*w are

    B_s(X)=kappa(2X-1), cost1, if X=2 mod3,
      where s=v3(2X-1);
    S_0(X)=kappa(4X-2), cost2;
    S_j(X)=4(3/2)^j X-2, cost2, 1<=j<i.

Thus S_0(X)=4X-2 for X=1 mod3, and S_0(X)=2B_s(X) otherwise.
The complete finite minimum is

    M_d(X)=min(X,min_(Q,c in Child(X),c<=d) M_(d-c)(Q)).

It is the least canonical rank of a literal incoming odd head at Psi(X)
using at most d inverse doublings and any number of legal inverse odd
steps. The referenced parent and minimum theorems supply these interfaces;
the new deductions follow below. All budgets d are nonnegative integers.

These estimates certify whole unpaid regions while retaining their boundary
states. They are lower bounds and do not supply a smaller incoming source.

**Theorem (author proof).** For d>=1,

    R in S, R=2 mod3^(2d) ==> M_d(R)=R.                    (12)

For d=0 this holds for every R. In shifted coordinates a=n+1 the inverse
operations are Ebar(a)=2a-1 and Obar(a)=2a/3, the latter legal iff 3|a.

A word with no Ebar stays on the initial odd tail and cannot beat R.
Otherwise let m>=0 be the remaining original Obar reserve at the first
Ebar. After e>=1 Ebar and k<=m Obar the exact shifted state is

    a=2^e(3/2)^(m-k)R-b,
    b a positive integer with b<=2^e-1.                   (13)

The shadow starts at b=1 and follows b->2b+1 and b->2b/3. Through reserve
exhaustion, the leading term is divisible by 3 before each Obar, so actual
legality makes the shadow integral. Thus a>=2^e(R-1)+1>R. A paying word
must pass the m-th Obar cut. For m=0 this cut is immediately after the
first Ebar.

At the cut a=2^e R-b. Substitute the terminal reference R*=2 to get

    g=2^(e+1)-b, a positive integer shifted ghost,
    2<=g<2^(e+1).

After q additional Obar and t additional Ebar, actual minus ghost is

    2^(e+t+q)(R-2)/3^q.                                  (14)

Before the q-th Obar for q<=2d the difference remains an even integer
divisible by 3, so actual legality implies ghost legality. A legal positive
shifted ghost stays at least 2, while

    g<2^(e+t+1)(2/3)^q<=2^(d+1)(2/3)^q.

At q=2d the last bound is 2(8/9)^d<2, impossible. This prefix argument
proves the common precision is never exhausted; it does not assume
coupling forever. At the terminal state write a=lambda R-b', b'>0.
The shadow need no longer be integral after the cut. The coupled ghost
satisfies 2lambda-b'>=2, so lambda>1 and

    a=g+lambda(R-2)>=R.

Complete any terminal odd head to a canonical head by zero-even-cost Obar
steps. The same argument applies to this whole word, so its rank obeys
the inequality. The original head attains R, proving (12).

For R>2 with v3(R-2)=nu, strict inverse-only payment therefore needs at
least floor(nu/2)+1 even steps. This is only a lower bound;
[[theory/models_computation/source_elimination/L5279_unbounded_inverse_tree_minima/_index|unbounded inverse-tree minima]]
preclude inferring that a payment eventually exists. The base R=2 is treated directly
without v3(0).

## Fractional branch bounds at an actual ancestor

Transporting the positive ghost unchanged along P fails at an exact sign
change. For R=2^i with i odd,

    A=P(R)=(3^i+1)/2, v2(A)=1,
    Psi(A)=(3^(i+1)-1)/4.

Set formally 3^i=0. The endpoint ghost is -1/4; the physical inverse maps
Oinv(z)=(2z-1)/3 and Einv(z)=2z send it successively to -1/2 and -1,
and Oinv fixes -1. On the actual positive endpoint
the same prefix reaches 3^i-1, then Oinv^i reaches R-1. Arbitrarily long
zero-even-cost returns therefore ride a negative ghost. The positive-height
bound in (12) cannot be pasted onto this ancestor. The exact identities were
checked for i=1,3,7,15,31.

A valid repair compares each complete branch fractionally after its own
positive cut, without assuming twin domination.

**General ghost bound.** Let C>=2 be an even integer, X>=C canonical,
d>=0 and N>=1, with

    X=C mod3^N, C*2^d*(2/3)^N<2.

Then

    M_d(X)>=2X/C.                                         (15)

For a word using Ebar the inequality is strict if X>C. Repeat (13) to
the cut, substitute C and obtain g=2^e C-b>=2. Precision coupling holds
until N extra Obar; that prefix would give
g<C*2^d*(2/3)^N<2, impossible. At the end g=lambda C-b'>=2 implies
lambda>2/C, and a=g+lambda(X-C)>=2X/C. Before the cut a>X; a word
without Ebar has minimum X. This proof does NOT assume anything about
the minimum of C's inverse subtree.

**First-ancestor corollary.** Suppose R=2^i*w has i>=2, 3^i*w=3 mod4, v2(P(R))=1,
R=2 mod3^(2d), d>=1. Put A=P(R)>R. Its only children are R with cost 1
and 2R with cost 2. Formula (12) gives M_d(R)=R. Apply (15) to X=2R,
C=4, allowance d-1, N=2d. Its numerical condition is

    4*2^(d-1)*(2/3)^(2d)=2(8/9)^d<2.

Thus M_(d-1)(2R)>R: all words with Ebar are strictly above R and the
zero-E candidate is 2R. The complete recurrence proves

    M_(d+1)(P(R))=R.                                      (16)

For every d this is an infinite family: choose odd i>=3, w=1 mod8 and
2^i w=2 mod3^(2d), possible by CRT, and let R=2^i w. Each parameter
is an actual positive integer with all the required guards. This is not a
claim about one compatible p-adic limit.

Forty exact tests used d=1,...,8 and i=3,7,11,31,63; independent literal
recursion checked the d<=4 cases. The largest tested rank had 91 bits.
The proof, not these finite tests, warrants the uniform statement.

## Controls and scope

All deductions concern literal positive integer trajectories of 3x+1.
The native 3x-1 cycles through 5 and 17 and the 5x+1 cycles through
13 and 17 remain in the evidence as controls. Lower bounds and scoped
families give no universal convergence conclusion for those maps.
For the word decoder, equal-constant algebra also holds with the
opposite sign, so it is native guard coverage that would need to
separate that control. For multiplier 5, the
[[theory/models_computation/source_elimination/L5282_guarded_twelve_ancestor_payment/_index|two long words]]
have different constants. The unresolved global coverage is explicit in
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_source_words|the complete argument]].
