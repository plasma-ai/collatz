---
name: theory/models_computation/L12006_source_ordered_natural_reserve/_proof
title: "A total source-ordered natural reserve: proof"
desc: "A finite source-order constructor has an unconditional natural bound and pays exactly at certified sources; its global coverage is open."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# A total source-ordered natural reserve: proof

***

Use the shortcut map T halted at 1 and h(x)=bitlen(x). As with
the existing F_2 readout, it uses an input-dependent amount of actual
orbit information. It is not asserted to be a function of the excluded
fixed q/H/valuation record alone, and is not an automatic sparse
min-plus series.

Set phi(1)=0 and phi(x)=h(x)^2 for x>1. Use the explicit guarded window

```text
w(x)=2h(x)^2+9*1_{x=27}.
```

Define the following finite constructor through stage N. Initially its
dictionary contains 1 with value 0. At stage m=2,...,N:

1. If m is already in the dictionary, do nothing.
2. Otherwise follow the literal orbit from m for at most w(m) steps,
   stopping at the first already entered vertex or the first vertex
   below m, whichever occurs first.
3. If the stopped endpoint is already entered, accept the prefix. Every
   preceding vertex is at least m. Insert its vertices backwards, with
   K(x)=max(phi(x),1+K(Tx)).
4. Otherwise add nothing. In particular do not continue across an
   uncertified smaller vertex and later treat that as an earlier-source
   certificate.

Let D_N be the dictionary after stage N. Define the intrinsic function

```text
K(1)=0;
K(n)=the stored value if n is in D_n, and 0 otherwise.
```

## Totality, stability, and payment -- PROVED

Each stage makes at most w(m) calls to T. There are finitely many
stages. An accepted prefix is a path to a previously certified path to
1; it cannot contain a nonterminal cycle. Thus every stored vertex has
a complete ordinary halted orbit, and its value is exactly

```text
P_infinity(x)=max_j(phi(T^j x)+j), through its actual halt.
```

Every new vertex at stage m is at least m. Therefore a later stage
m>n cannot change whether n is entered or change its value. Values on
overlaps agree because P_infinity is intrinsic. The entire future of an
entered vertex is entered and has the same value when queried at each
vertex's own stage. This diagonal stability, not a remembered runtime
dictionary, makes K a well-defined function of one integer.

It follows pointwise, for x>1, that

```text
K(x)>=K(Tx)+1  iff  x is in D_x.
```

The forward implication on an entered source follows from the score
recursion and stability. At an unentered source K(x)=0 and the target
is natural, so payment fails. No termination assumption is used in
totality or in either implication.

Write L(N)=sum_{m=2}^N w(m) and wmax(N)=max_{2<=m<=N}w(m).
There are at most 1+L(N) stored vertices. Every certified path from
a query n<=N has length at most L(N). Each new prefix starts at
m<=N and has length at most w(m), so every stored height is at most
h(N)+wmax(N). Consequently

```text
0<=K(n)<=(h(n)+wmax(n))^2+L(n),
L(n)<=2(n-1)h(n)^2+9.
```

The finite universal lower bound is 0. For every b>=1, the power
2^b is certified by halving, and its whole score is exactly (b+1)^2.
This supplies an unconditional quadratic-growth subfamily. The function
therefore is not in a class all of whose scalar outputs are O(H), such
as the finite rational additive class of finite rational additive valuation and terminal-state readouts. This escape does
not prove coverage.

## Full-C interface -- PROVED implication, OPEN input

Ternary units are forward invariant under the native T. Let COV_U be
the assertion that every positive ternary unit n belongs to D_n.
For a nonunit n, write n=2^b m with odd m divisible by 3. Its literal
unit-exit clock is c=b+1 and its exit is y=(3m+1)/2. Define

```text
R(n)=K(n) on units;
R(n)=b+1+K((3m+1)/2) on nonunits n=2^b m.
```

R is total and natural. Every nonunit edge pays exactly one by the
clock identity. Every unit edge pays if and only if its source is
certified. Therefore

```text
COV_U iff R pays every halted T-edge ==> C.
```

In particular the requested even-unit inequality follows by telescoping
along the actual edge to n/2 and its actual odd run. R(2)=4, so 2->1
is included. No independent terminal-state or valuation realizers are
used. Source certificates that use another integer a include the literal
identity T^j(a)=n and the entire compatible path; they are not separate
endpoint witnesses.

**OPEN:** COV_U. It is a quantitative sufficient full-C input, not a
keystone known to be weaker than C. If it holds, certified unit paths
have sigma(n)<=L(n), an O(n log(n)^2) bound. This is not the quartic
in bit length bound required by F_2, but neither bound is proved globally.
No implication from C alone to COV_U, nor a converse to old F_2/S_N
payment, has been established.

## The repair really crosses a missed window -- PROVED finite example

The 27 exception is an explicit finite guard, not a fitted asymptotic
promise. Tau(27)=59, and its accepted first-descent prefix contains
31 at time 3 and lands at 23. The smaller endpoint is certified.
Thus stage 27 assigns K(31)=211, even though w(31)=50 and
tau(31)=56. Its next core 121 has value 205, giving exact payment
of the six-step core.

By the audited base, every source below 2^25 except 31 has its glide
within w. Strong induction certifies these sources, and stage 27
certifies 31. Thus every source below 2^25 is covered without a new
larger census. GC_w itself is false at 31. This disproves a local
necessity of each source's own glide-window test; it does not establish
an unproved global strict implication between coverage and GC.

Without the 27 guard, the constructor honestly leaves 27 and 31
uncertified; the first failures through 256 are retained in the output.
The guard fixes that actual finite failure. It does not supply an
all-height guard for later failures.

## First test and controls -- PROVED finite coverage only

`the owning evidence/main.py` tests the finite constructor through 4095,
and 921 diagonal/payment comparisons, including failing-window variants.
For large declared inputs it constructs finite descent certificates,
then independently replays them in increasing original-source order.
Every accepted prefix has its actual source guard and an earlier
certified endpoint. This certifies membership without enumerating all
integers below a huge test source.

The retained test has 478 declared original inputs, including all 191
literal packet edges, all original 216 native tests, the fixed-profile
obstruction inputs, the power-family inputs and the new inverse-repair
family. The finite union has 78,117 source certificates and 314,370
distinct nonterminal edges. Every declared input and every edge in its
certificate is paid. These numbers describe test scope, not a universal
bound.

Examples (K(source),K(image),margin after paying one):

```text
514->257: 223,222,0; 560->280: 100,81,18;
517->776: 223,222,0; 523->785: 223,222,0;
16->8: 25,16,8; 14->7: 31,30,0; 178->89: 69,68,0.
```

The full certificate paths retain 82->62 and 190->728 as compressed
native witnesses, with their actual edge counts. These paths being paid
by a new candidate does not alter the refutations of the old formulas.

A sound halt certificate cannot enter a nonterminal cycle. Applied to
each control map, K is zero on all vertices of the signed cycles through
5 and 17 and the quinary cycles through 13 and 17; each cycle has unpaid
edges. The native ternary nonunit-exit formula is not silently applied
to 5x+1, which has different residue behavior.

The finite base is replayed by `evidence/util/audit_base.c` through the
owning entry point. Its exact boundary table is generated from integer
powers; overflow, an exhausted cap or a mismatched crossing is a failure.
It checks all 8,388,608 sources congruent to 3 modulo 4 below 2^25.
Even sources descend in one step, and sources congruent to 1 modulo 4
above 1 descend in two. The only glides above 2h^2 are 27 and 31.
These statements and the explicit stage-27 prefix imply the asserted
finite coverage by strong induction. No assertion about a larger base
is needed. See the [arithmetic scope](../../../research/models_computation/nonlinear_divisibility_reserves/source_ordered/descent_arithmetic.md).
