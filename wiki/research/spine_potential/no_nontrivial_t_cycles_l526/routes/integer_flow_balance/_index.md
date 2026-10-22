---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/integer_flow_balance
title: "Integer flow balance and the missing endpoint condition"
desc: |
  Exact positive integer transitions balance every prime valuation and
  ordinary row size without closing. A 22-edge example has distinct
  inputs and distinct outputs, so injectivity does not repair the
  projection. Full integer-state matching and the whole-conductor
  estimate remain open.
tags: []
sources: []
created: 2026-10-20T17:10:34Z
updated: 2026-10-20T17:33:41Z
---

# Integer flow balance and the missing endpoint condition

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/integer_flow_balance/evidence/_index|evidence/]]: Exact replay of three finite arithmetic-balance certificates, including
a set of 22 injective integer transitions. Checks full products,
sums, exponents, state boundaries and the disjoint paths, with
mutations and a trivial-cycle control.

***

**Target and standing.** This is an author-recorded attempt by Plasma AI
at the original-integrality link in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_sketch|unrestricted
cycle sketch]]. No cycle case is excluded, and L526 remains open.
The exact certificates below reject two proposed arithmetic relaxations
of endpoint matching. They are collections of actual positive integer
steps, not rational cycles, integer cycles, or examples in the sketch's
surviving integral domain.

Put
\[
 3n+1=2^{e(n)}U(n),\qquad U(n)\text{ odd},
\]
for positive odd \(n\). A nontrivial minimal odd cycle supplies a finite
set \(S\) on which \(U\) is a permutation. In particular its elements
are distinct, \(U\) is injective on \(S\), and
\[
 \prod_{n\in S}U(n)=\prod_{n\in S}n,\qquad
 \sum_{n\in S}U(n)=\sum_{n\in S}n.                    \tag{1}
\]
Every cycle element is prime to 3, since every image of \(U\) is.
It also satisfies
\[
 2^A=\prod_{n\in S}(3+1/n)<4^K,\qquad A<2K,
 \quad K=|S|,\quad A=\sum_{n\in S}e(n).              \tag{2}
\]

The proposed replacement was to use the arithmetic balances (1),
first on multisets and then with distinct inputs and outputs, to force
a contradiction to (2). This would have given a direct exclusion over
the whole cycle domain, without a bound on circuit count. Both proposed
links fail. The failure is exact loss of integer-state matching.

## Prime potentials and an ordinary-size correction

Consider any real \(a\) and any real weights \(w_p\), indexed by the
odd primes. The function
\[
 V(n)=an+\sum_p w_p v_p(n)
\]
is well-defined because each integer has finitely many prime factors.
A uniform inequality
\[
 V(U(n))-V(n)\le e(n)-2                              \tag{3}
\]
on all rows of a nontrivial cycle would, upon summation, imply
\(0\le A-2K\), contradicting (2). A version restricted to rows above
a cutoff would also require a separate exclusion below that cutoff.

Here is a certificate against (3) on the displayed finite inputs.
The last column gives positive integer multiplicities.

| \(n\) | \(U(n)\) | \(e(n)\) | Multiplicity |
| --- | --- | --- | --- |
| 95 | 143 | 1 | 8 |
| 103 | 155 | 1 | 4 |
| 143 | 215 | 1 | 164 |
| 155 | 233 | 1 | 215 |
| 215 | 323 | 1 | 164 |
| 233 | 175 | 2 | 215 |
| 271 | 407 | 1 | 527 |
| 289 | 217 | 2 | 211 |
| 329 | 247 | 2 | 242 |
| 343 | 515 | 1 | 4 |
| 361 | 271 | 2 | 527 |
| 385 | 289 | 2 | 172 |
| 407 | 611 | 1 | 242 |
| 425 | 319 | 2 | 43 |
| 481 | 361 | 2 | 328 |
| 493 | 185 | 3 | 43 |

Writing these multiplicities as \(c_n\), exact integer arithmetic gives
\[
 \prod_n n^{c_n}=\prod_n U(n)^{c_n},\qquad
 \sum_n c_n n=\sum_n c_n U(n),
 \qquad \sum_n c_n=3109,\quad\sum_n c_n e(n)=4933.     \tag{4}
\]
Product equality balances **every** prime valuation, without a
truncated prime list. Thus the sum of the left side of (3), with
these multiplicities, is zero for every choice of its coefficients.
The sum of the right side is \(4933-2(3109)=-1285\).
This contradiction disproves the stated universal inequality.
All inputs and outputs in (4) exceed 1 and are prime to 3.

The simpler multiplicative certificate in the evidence has eight edges,
counting multiplicity, with exponent sum 13. Its output sum exceeds
its input sum by 60. It rejects the case \(a=0\) but, by itself,
does not reject the ordinary-size correction. The two certificates
are kept distinct for this reason.

## Distinct inputs and outputs do not restore the missing information

The repeated multiplicities in (4) leave a legitimate question: could
injectivity, which holds on an actual minimal cycle, make (1)
impossible for a nonempty set of rows greater than 1?

The following twelve vertex-disjoint genuine odd-map paths refute that
proposed repair:

```text
7 -> 11
25 -> 19 -> 29
155 -> 233 -> 175 -> 263 -> 395
209 -> 157
335 -> 503 -> 755
521 -> 391
785 -> 589
1213 -> 455
1309 -> 491 -> 737
2291 -> 3437 -> 1289 -> 967 -> 1451 -> 2177
3473 -> 2605
4043 -> 6065
```

Let \(S\) consist of all nonterminal vertices of these paths.
There are 22 edges, each used once. Their sources are distinct and
their targets are distinct, so \(U\) is injective on \(S\). Every
vertex exceeds 1 and is prime to 3. Exact arithmetic gives
\[
 |S|=22,\qquad \sum_{n\in S}e(n)=35,\qquad
 \sum_{n\in S}n=\sum_{n\in S}U(n)=23194,\qquad
 \prod_{n\in S}n=\prod_{n\in S}U(n).                 \tag{5}
\]
In particular \(A-2K=-9\). The necessary cell sign also holds:
\(2^{35}-3^{22}=2978678759>0\).

Nevertheless \(S\ne U(S)\): 7 is a source with no incoming selected
edge, and 11 is a target with no outgoing selected edge. After
canceling all internal vertices, (5) is exactly equality of the
products and sums of the twelve initial and twelve terminal vertices.
It does not join the paths into a cycle. Assigning the 22 exponents
to a circular list would not turn the listed integers into its
affine fixed point.

Thus injectivity and unit edge multiplicities do not upgrade
arithmetic balances to full endpoint matching. This also gives a
second certificate against (3), now with unit multiplicities.
No minimality of its size is claimed.

## The exact state boundary and its projections

For any finite collection of valid edges with multiplicities \(c_n\),
define its signed integer-state boundary
\[
 B=\sum_n c_n\bigl(\delta_{U(n)}-\delta_n\bigr).
\]
Here \(\delta_t\) denotes a basis element indexed by the integer \(t\),
not by its prime factorization. The multiplicative projection maps
\(\delta_t\) to \((v_p(t))_p\); the ordinary-size projection maps it
to \(t\). Equations (4) and (5) say that both projections vanish.
Their full boundaries are nonzero.

An order-sensitive version of the boundary is the finite step function
\[
 F(t)=\sum_n c_n\left({\bf1}_{n\le t}-{\bf1}_{U(n)\le t}\right).
                                                               \tag{6}
\]
It retains numerical order without assuming circular first-return
order. For a continuously differentiable function \(\phi\) on an
interval containing all the endpoints, the fundamental theorem of
calculus, summed over the finite edge set, gives
\[
 \sum_n c_n\bigl(\phi(U(n))-\phi(n)\bigr)
      =\int \phi'(t)F(t)\,dt.                       \tag{7}
\]
The integral may be restricted to that endpoint interval.
Consequently product and sum balance say
\(\int F(t)/t\,dt=0\) and \(\int F(t)\,dt=0\).
They do not imply \(F=0\): the certificate (4) has \(F(96)=8\),
and the injective certificate (5) has \(F(8)=1\).

Exact state balance \(B=0\) is equivalent to \(F=0\).
One direction follows from (6); for the other, the jump of \(F\)
at each endpoint is minus its coefficient in \(B\).
A finite nonnegative flow with \(B=0\) decomposes into directed
cycles: follow positive edges until a vertex repeats, subtract the
smallest multiplicity on the resulting directed cycle, and repeat.
Balance prevents a dead end, and each subtraction removes an edge.
For \(U\), each vertex has at most one outgoing neighbor.
In the injective case, \(B=0\) simply says that \(U\) permutes \(S\).

This is an exact recovery condition, not a new exclusion theorem.
Replacing the missing arithmetic link by the assertion that no
nontrivial finite flow has \(B=0\) would rename the original cycle
problem. No uniform bound on the number of boundary cuts, induced
paths, coefficients, ranks, runs or heights follows from (6).

## Scope, evidence and post-mortem

The certificates are finite. They refute the proposed statements on
their displayed domains, including exclusion of multiples of 3 and,
for (5), distinctness of inputs and outputs. They do not refute an
estimate required only above a larger cutoff, or a bound that uses
actual cycle closure. Neither certificate supplies a cyclic itinerary
with matching integer rows, so it gives no conclusion
\(\Delta\mid\rho(w)\). Neither is a member of the surviving integral
domain in the combined sketch.
No family exceeding every cutoff has been constructed here.

The distinction from the
[[../library/applegate_lagarias_2006_semigroup/_index|Applegate--Lagarias
semigroup comparison]] is explicit. That source characterizes a
commutative relaxation with repeated generators; it does not supply
endpoint compatibility. Its Theorem 1.1 remains claims checked,
proof unverified. The general theorem is not a premise of the finite
certificates. Its Table 3 motivated the simpler eight-edge control;
all transitions and equalities used here have a direct integer replay.

The [evidence documentation](evidence/_index.md) specifies the complete
fixtures and checker. Discovery used numerical linear optimization,
with binary selection and distinct-output constraints for (5).
The witness for (5) was obtained before a bounded solver reached its
time limit; no optimality or infeasibility verdict is consumed.
The replay uses exact integers, checks every valuation and endpoint,
and has no optimization or source-theorem dependency.

The attempted prime-arithmetic descent failed because balancing
factor counts and ordinary size permits nonzero integer-state
boundaries. The injective test shows that repeated vertices were not
the only cause. Retrying the same two projections with unit edge
weights is therefore not a repair. Nor does merely adding the exact
boundary equation supply the missing arithmetic estimate: that
restores the cycle problem itself.

No positive successor mechanism is supplied. A further attack must
exhibit a new operation or estimate that uses endpoint matching,
or a proved substitute, and demonstrates a quantitative improvement
on the original integral domain. The whole-conductor extractor and
the effective finite remainder in the combined sketch remain open.
