---
name: theory/g2_divergence/L14331_peak_cap_at_a_rational_ternary_limit
desc: |
  The least integer bound on the past maximum relative to a growing
  endpoint with prescribed rational ternary limit is determined by
  one lap of a signed cycle. The bound can depend on the phase.
  Varying positive starts that reach one suffice.
tags: []
sources: []
id: L14331
statement: |
  Use T(x)=x/2 for even x and (3x+1)/2 for odd x on positive integers.
  On signed integers let S_d halve evens and take odds to (3x+d)/2.
  Fix positive integers M,d with gcd(d,6)=1 and any integer a.
  The following conditions are equivalent.
  (1) For every integer n>=1 there exist positive integers y,t
  with w=T^t y, min(t,w)>=n, 3^n dividing dw-a and T^i y<=Mw
  for 0<=i<=t.
  (2) There is a lap z_0=a,z_1,...,z_p=a with
  p>=1, S_d(z_i)=z_(i-1) for 1<=i<=p and all z_i<=-d, such that
  L_p>1 and M L_i>=1 for 0<=i<p, where L_i=3^J_i/2^i and J_i
  counts odd sites among z_1,...,z_i.
  Either condition forces a to be prime to three.
  For such a lap the least integer cap is ceil(max_(0<=i<p) 1/L_i).
  The same criterion holds in (1) with w required to be an arbitrarily
  large power of two, or with w required to be of the form
  (4^k-1)/3 for arbitrarily large positive integers k.
  [map: shortcut T and signed shortcut S_d]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T00:39:43Z
updated: 2026-12-23T01:03:31Z
---

# theory/g2_divergence/L14331_peak_cap_at_a_rational_ternary_limit

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14331_peak_cap_at_a_rational_ternary_limit/_proof|_proof]]: A limiting suffix gives an integer backward path with slopes
bounded away from zero. Counting small signed sites forces
periodicity. Lift the lap to positive paths with either of
two prescribed types of converging endpoint.

***

**One lap read backwards gives the exact cap on the past maximum.**
Two phases of the same cycle can require different caps.

## Statement

Use the positive shortcut $T$, which halves evens and sends odd $x$
to $(3x+1)/2$. Let $S_d$ act on all integers by halving evens and
sending odd $x$ to $(3x+d)/2$. Fix positive integers $M,d$ with
$\gcd(d,6)=1$ and any integer $a$. The fraction $a/d$ need not be
reduced.

For every integer $n\ge1$ seek positive integers $y,t$ satisfying
$$
 w=T^t y,\qquad t,w\ge n,\qquad dw\equiv a\pmod{3^n},\qquad
 \max_{0\le i\le t}T^i y\le Mw.                                  \tag{1}
$$
Both $y$ and $t$ may depend on $n$.

Condition (1) holds at all precisions exactly when there is a lap
$z_0=a,z_1,\ldots,z_p=a$ with $p\ge1$ and $S_d(z_i)=z_{i-1}$ for
$1\le i\le p$ satisfying the following test. Write
$$
 J_i=\#\{1\le j\le i:z_j\text{ odd}\},\qquad L_i=3^{J_i}/2^i .
$$
The test is
$$
 z_i\le-d\quad(0\le i\le p),\qquad L_p>1,\qquad
 ML_i\ge1\quad(0\le i<p).                                       \tag{2}
$$
In particular $3\nmid a$. Given a lap with the sign and expansion
in (2), the least integer cap is
$\lceil\max_{0\le i<p}L_i^{-1}\rceil$.

For each $n$ one may require $w$ to be an arbitrarily large power
of two. One may instead require $w=(4^k-1)/3$ for arbitrarily large
positive integers $k$. In both cases $y$ reaches one.

## What it says

For $d=1$ the forward cycle is $-5,-7,-10,-5$. The three
successive slopes read backwards into $-5$ are $1/2,3/4,9/8$.
Into $-10$ they are $3/2,9/4,9/8$. Thus $-5$ requires $M\ge2$,
whereas $-10$ already occurs with $M=1$.

## What it does not give

The construction varies the positive start. It does not put
arbitrarily accurate approximations on one positive trajectory or
classify irrational ternary limits. The signed cycle describes the
past of the approximations and gives no additional positive cycle.

## What was on file and what is new

[[theory/spine_potential/L39_negative_cycle_shadows/_index|L39]]
realizes words of two negative odd-return cycles at arbitrary finite
depth. Here the endpoint residue and a bound on all earlier heights
force a signed cycle, and the suffix slopes at that endpoint give
both the necessary cap and positive realizations at the cap.

**The search behind "new".** The search on 2026-12-23 covered
the ledger, theory, research and library cards for “rational ternary
limit”, “rational 3-adic limit”, “negative-cycle shadow”, “bounded
past maximum” and “signed backward history”. This is a comparison
within the corpus. There was no literature search.

## Standing

Proved at tier 0, recorded by Plasma AI. The criterion comes from
working arguments on signed histories and converging realizations.
Two Astra readers, independent of the original writer and the card
author, checked the backward limit, periodicity and the converse.
The card author derived both directions, including the signed count
and both endpoint constructions. No independent verification record
or formal proof is filed.

**Dependency roles.** The proof is elementary and self-contained.
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]]
bounds reciprocals on distinct positive segments. Here the counting
argument treats signed sites with offset $d$. Both comparisons are
for context.

## How to verify

In the [[theory/g2_divergence/L14331_peak_cap_at_a_rational_ternary_limit/_proof|proof]]
check that each fixed suffix has an integral lift, that the slope
bound survives at equality and that the repetition argument applies
to every tail. For the converse check the congruence for every
predecessor and the sign of the ordinary affine offset.

## Roadmap

The criterion is complete for varying starts. Using it on a single
orbit would require control of when that orbit realizes the signed
suffixes.
