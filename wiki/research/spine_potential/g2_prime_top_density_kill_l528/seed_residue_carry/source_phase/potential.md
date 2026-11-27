---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/potential
title: Potential minima and original-source rewrites
desc: Positive potential minima, dependent source cylinders, whole-run trimming and an exact fixed-companion transducer.
tags: []
sources: []
created: 2026-10-28T07:20:21Z
updated: 2026-10-28T07:20:21Z
---

# Potential minima and original-source rewrites

***

For the shortcut map, F denotes concatenations of blocks 2=110 and
3=1110. A positive integer F-infinite orbit diverges and has infinitely
many block-3 starts, each pd of depth three. An all-2 tail would require
8^j to divide one fixed positive x+5 for every j. No reduction from
general H2 to F is assumed. H2 has the meaning in the
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/_index|target sketch]]. All complete arguments here are
author-recorded; open implications and finite tests have their stated scope. The [[theory/g2_divergence/L4721_positive_potential_minimum/_index|positive-minimum result]] records its precise claim scope.

### The finite statement

Fix t and j. The first t parities are fixed by n modulo 2^t. On that
binary cylinder,

    x_i = (3^o_i n + B_i)/2^i.

Thus n modulo 3^j and the specified binary word determine every x_i modulo
3^j. Inverses are y to 2y, always, and y to (2y-1)/3 when y=2 mod 3.
Their existence to total depth j is determined modulo 3^j, and their
multipliers depend only on their words. The finite combined predicate is
therefore periodic modulo 2^(t+1) 3^j. A slightly smaller modulus suffices
when oddness is incorporated into the binary cylinder.

This proof does **not** split the predicate into a binary condition times a
fixed ternary condition. In particular, when o_i>=j, x_i modulo 3^j loses
dependence on n modulo 3^j and is determined by the binary history through
B_i. This is a source of exact dependence, not independence.

### A full binary cylinder forces acceptance

For every positive n=15 mod 64, the actual six-step prefix is 111100 and

    x_6 = (81n+65)/64.

The positive integer

    m=(3n-1)/4

has actual prefix 1101 and reaches the same x_6. Indeed

    (27m+23)/16 = (81n+65)/64.

The two prices are 81/64 and 27/16, with ratio 4/3 in favor of the
ancestor. The original prefix stays above price one at all six cuts, so
the forward ballot test alone does not detect this. At n=15 the source
tree itself has only doubling ancestors, yet 11 reaches 20 by 1101 while
15 reaches 20 by 111100. No assumption about a divergent realization is
used in this finite identity. It excludes this cylinder for any hypothesized
positive potential-minimal divergent source.

`evidence/util/potential_windows.py` enumerates the complete period at t=6, j=4:

- the root-only safety predicate has 45/81 ternary classes in every odd
  binary cylinder;
- among the eight ballot cylinders, joint spine safety has 0/81 classes
  at n=15 mod 64 and 45/81 at the other seven;
- the predicate agrees at n and n+5184 throughout the enumeration.

Hence the finite periodicity theorem passes and the inference of joint CRT
independence fails on exactly the observable to which it was applied.

### The union error is separate

Let E_k contain those positive n with v3(n) odd and v3(n)<2k. Each E_k is
periodic modulo 3^(2k), and E_k increases with k. Their union is

    E={n>=1: v3(n) is odd},

which has no positive period p. Set s=v3(p), and choose h>s with parity
opposite to s. Then 3^h and 3^h+p have valuations h and s, so exactly
one belongs to E. Thus an increasing union of finite-level periodic sets
need not be periodic.

Even a periodic union can exhaust all positive ordinary points while no
finite level does. The increasing sets {n>=1:3^k does not divide n}
exhaust all positive n, by choosing k>v3(n); every finite complement has
arbitrarily large positive realizers. This is precisely why varying finite
lifts and one stabilized ordinary source are different quantifiers.

The exact finite predicate retains forward-word dependence; no CRT independence or arbitrary-union conclusion follows.

## Potential normalization and a whole run-trimming identity

For a positive divergent ternary orbit, L4706 gives

    Lambda(n)=n+S_infinity(n)=lim x_t/P_t > 0.

If T^a(y)=T^b(z), direct comparison of the common tails gives

    Lambda(y) P_a(y) = Lambda(z) P_b(z).

Every member of the common-tail component has finite Lambda. Since
Lambda(m)>=m, its sublevel sets are finite, and its positive minimum is
attained at some m-star. This does not assert that Lambda is a discrete
subset of all positive reals; finite sublevel sets are the needed property.

For every k>0,

    Lambda(x_k)=P_k Lambda(m-star) >= Lambda(m-star).

Since 3^o_k cannot equal 2^k, P_k>1. Then x_k=P_k(m-star+S_k)>m-star.
For any nonempty ancestor word w ending at x_j,

    Lambda(y)=Lambda(m-star) P_j/P_w,

so P_w<=P_j. At j=0 equality is impossible for a nonempty word.
The minimum is odd and is not 2 modulo 3.

### A ternary price improvement that is not just the ballot test

Suppose an ordinary positive n has an initial odd run of length d>=2,
followed by at least two even steps. Put b=1 for 3x+1, or b=-1 for the
signed control. The exact transformation is

    m=(3n-b)/4,
    1^d 00 from n  <->  1^(d-2) 01 from m,

with the same endpoint. For 3x+1, 0<m<n and every displayed parity is
actual. To check this, write n+b=2^d u with u odd. Then

    m+b = 3*2^(d-2) u.

After d-2 odd steps from m the state is 3^(d-1)u-b. It is even; its
halving is odd exactly when the original state 3^d u-b is divisible by
four. Applying the last odd step gives (3^d u-b)/4, the endpoint of
the original two even steps. The case d=2 allows m to be even and the
shorter word begins with zero.

The multiplier improvement is

    (3^(d-1)/2^d)/(3^d/2^(d+2)) = 4/3.

Therefore the potential-minimal source has d>=2 and its **first** odd
run is followed by exactly one even step. Depth one is already excluded
by its first two steps having price 3/4. This is not a statement that all
its later zero runs have length one, nor that d is two or three, nor that
the minimum is a pd anchor.

The signed identity has m=(3n+1)/4. Its 5,7,10 cycle is not excluded.
For a general multiplier a the two words' price ratio is 4/a; at a=5
it is 4/5, so this is not a price-improving quinary construction. The
simple source formula also uses the ternary cancellation: equating the
two general affine words leaves the extra term

    -b(a-3) 2^(d-2)/((a-2)a^(d-1))

in m, in addition to a*n/4+b(a-4)/(4(a-2)). It vanishes when a=3.

The exact first test checks 2048 positive ternary and 2048 positive
signed sources below 2^14 satisfying the run condition. It checks actual
parities, the shared endpoint, and the exact multiplier ratio.

### Transporting a later trim to the original source

This is where the attempted amortization first breaks. Keep the original
prefix 2^t x=3^o n+B. Applying the local trim to x and pulling back
through **that same prefix** would give

    m0=(3^(o+1)n-B-b*2^t)/(4*3^o).

It requires the ternary guard 3^o | (B+b*2^t), as well as the binary
guards. On any noninitial F block start for 3x+1, x=1 mod 3, so
x+1=2 mod 3; the guard already fails modulo three.

A complete ordinary witness is n=411. Its first F block reaches x=463.
The local trim gives 347, and the actual words 111100 from 463 and 1101
from 347 meet at 587. But pulling 347 back through 411's original 110
prefix gives

    (8*347-5)/9 = 2771/9,

not an integer. The checker follows 411,463,347 to 1, in respectively
85,82,80 shortcut steps. This is a failure of the transported operation
on complete positive histories, not a divergent-H2 counterexample.

**Post-mortem and repair.** The first-run identity is a genuine original-source
certificate. Repeating it at shifted anchors does not produce a certificate
at the original source for free. To retain the whole price and source, keep
one fixed companion m=(3n-1)/4 and evolve its actual parity alongside the
original tape; do not reset the companion at each block. This gives the
explicit construction in the transducer below.

### Corrected controls for the potential itself

On the signed cycle 5,7,10, x_(3k)=5 and P_(3k)=(9/8)^k, so

    Lambda(5)=0,  S_infinity(5)=-5.

The component has a zero minimum; it is false that no minimum exists.
The invalid operation would be dividing the transport inequality by zero.
The positive minimum proof and strict ballot conclusion use Lambda>0.
Negative ternary cycles have the analogous zero normalized limit.

For 5x+1, existence of a proper positive minimum is valid **conditional on
finite Lambda**, since Lambda(m)>=m then holds. Neither P1 nor the first
tests prove that every divergent quinary component has finite Lambda.

A finite height or price cutoff supplies no error estimate for the full arithmetic ancestor tree. No probabilistic approximation is a premise here.

## Fixed companion and its tested limit

For n=3 mod 4, set m=(3n-1)/4 once and retain it. After the first two odd
steps of n, x_2=3m+2. At the aligned clocks t and t-2 keep the primitive
integer relation

    A x_t - B y_(t-2) = C,

where A and B are nonnegative powers of three and one of them is one.
Initially (A,B,C)=(1,3,2). Given the next original parity e, the companion
parity is

    f=(A e-C) mod 2.

Before removing the common ternary factor, the exact update is

    A'=A*3^f,  B'=B*3^e,
    C'=(3^(e+f) C + b*A'*e - b*B'*f)/2.

The parity condition makes C' integral. Whenever A' and B' have a common
factor three, C' has it too: in the only nontrivial unequal-parity cases,
the old coefficient being divided already contains that factor. Dividing
the full triple preserves the exact relation. This gives the entire actual
companion tape when n is an ordinary source, with no ternary admissibility
gap and no moving choice of m.

The multiplier comparison is retained as well:

    A/B = (3/4) P_(t-2)(m)/P_t(n),
    C/(B P_(t-2)(m)) = (1+3S_t(n))/4 - S_(t-2)(m).

Thus an amortized estimate must control the same companion's forcing, not
only a local block gain. The formulas are identities; the forcing difference
has no sign or boundedness theorem here strong enough for the target.

### First tests and the false compact-state repair

`evidence/util/companions.py` checks the exact relation at every aligned state of
all 23 retained least F-prefix rows (21 distinct sources). It also transduces every F word
of one through twelve blocks, 8190 words, to test the concrete proposed
bound |C|<=5(A+B).

That bound is false, including on one ordinary positive finite history:

    original n       = 49078882907
    fixed companion m= 36809162180
    F word           = 232332233323
    original length  = 43
    terminal state   = (A,B,C)=(1,2187,-365783)
    original endpoint= 3446384686465
    companion endpoint=1575850504.

The equation x-2187*y=-365783 holds exactly, and
|C|/(A+B)=365783/2188>5. This refutes the proposed constant five, not
every universal constant and not a source-dependent bound.

The two periodic formal controls show why a source-free growth argument
cannot replace the missing estimate:

- All block 2 has 2-adic source -5. Its companion -4 has parity
  00 followed by all ones and reaches -1. A grows without bound.
- All block 3 has source -19/11. Its companion -17/11 reaches the
  positive rational cycle
  (4,2,1,7,16,8)/11, with repeating word 001100 and price 9/64.
  B grows without bound.

For the second prescribed tape, an auxiliary positive real input such as
7 grows under the all-block-3 affine rule, while its prescribed real
companion tape has an eventually contracting multiplier and stays bounded.
This is a counterexample only to the relaxed formal-tape/real-growth
transfer. Its complete two-adic source is -19/11, not 7. Both controls
therefore leave the ordinary-positive infinite implication unrefuted.

**Exact remaining input.** A successful companion argument must prove either
that it meets an actual endpoint with a price improvement, or that from a
least divergent-H2 source it gives a smaller positive divergent-H2 source.
The exact transducer does not prove either alternative. H2 of the input is
not a theorem about the output depths. Summability of the original forcing
does not establish the companion's divergence or H2. Replacing the failed
constant bound by a source-dependent bound alone would still need such a
consumer; it must not be presented as a new supplier without one.

**Post-mortem.** The fixed companion repairs the illegal re-anchoring and
exposes the full accumulated arithmetic state. A compact finite state
obtained from the tested constant bound is unavailable. The live object is
the unbounded integral state (A,B,C), with the actual original source and
the companion's own full forcing. A next attempt must use that state or a
proved source-dependent estimate, not replace it by the signs of the two
multiplier drifts. No claim that this construction exhausts the frame is
supported.
