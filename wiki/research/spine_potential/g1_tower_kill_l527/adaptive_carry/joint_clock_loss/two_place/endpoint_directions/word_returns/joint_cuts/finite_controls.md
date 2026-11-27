---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/joint_cuts/finite_controls
desc: Exact finite domains distinguish failed center constructions from open cofinal claims.
tags: []
sources: []
created: 2026-10-28T15:10:00Z
updated: 2026-10-28T15:10:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/joint_cuts/finite_controls

***

`evidence/util/cut_tradeoff.py` probes every proper convergent in its
specified cut/content/valuation cells on the unchanged source-one path.
The cells include z=1 and proper source-bank content, not just one axis.
At j=8,16,32 the valid candidate counts are 1067,2604,4571. Every candidate
passes the exact L3807 inequalities and the exact continued-fraction price identity. Independently
clearing the GLOBAL denominators and gcd verifies 20,35,63 selected cases,
including each new minimum and regularly spaced interior candidates.
The smallest J/N values in these sampled cells are about 1.0780,1.3793,1.5002.
There is no cheap center in the sampled cells. This is not an exhaustive
search of every cut or valuation at these endpoints.

The seed-seven edges `(3,2,1),(2,7,65)` and unit cycle `(1,2,1)` are replayed
with the same formulas. They retain finite cheap centers: counts 2 and 4
at the two seed-seven endpoints and 1 on the unit cycle. Thus the checks
are not vacuous probes only on centers with large price. They do not exclude
the admissible controls or mistake a finite saving for a cofinal one.

There is a further explicit late-cut control. Repeat the held seven-edge
cycle q times, let e be its endpoint bank one, and append
`2^9*13=3^8+95`. With q0=U_e-1 and q_j=1/2 the complete primitive pair
is P=243,Q=13 and

```text
W=52 H(U_e-1).
```

For q=1,2,4,8,64, the cut has N_e/N_j tending toward one and the saving
is about 3.301--3.390 bits. It remains O(1): as q tends to infinity,
H(U_e-1)=2^N_e-3^S_e eventually and W/2^N_j tends to 52/512.
This falsifies an unqualified assertion that every macroscopic cut costs
at least 2^N. It does not give a fixed fractional saving as N tends to
infinity, and its repeated clocks do not tend to infinity.

## Exceptional-cut repair and complete finite probes

It is tempting to delete the bounded collection in the L3807 cut-count bound by asserting that
the source cost or the fixed growth allowance forbids large D_e there.
That finite assertion is false even with one fixed normalized source and
one fixed allowance. The following family probes the exception itself.

Let the saved seven-edge cycle have totals (N_c,S_c)=(1539,971).
For each K>=6 use L3808's even exponent D=D(K) and its edge

```text
2^K m'=3^D+7.
```

Repeat the saved cycle q=ceil(4D/N_c) times, put e at that bank-one return,
then take this burst. Append r=floor(D/10) generalized edges as follows.
For an odd bank m choose the least d in {2,3,4,5} for which

```text
C=(8-3^d m) mod 16 belongs to {1,5,7},
m_next=(3^d m+C)/8.
```

Such d always exists: the powers {9,11,1,3} modulo 16 form the four-element
subgroup; its two odd cosets meet {1,3,7}, whose complements to eight are
{7,5,1}. The congruence makes m_next odd; C prime to three makes m_next
prime to three. Every tail has K=3, 2<=D<=5, and the exact floor, since
7^1000<=2^2853. Moreover m_next<32m.

The first attempted version used K=2,C=1 and chose D by m modulo four.
That is false as a unit-bank construction: m=7,D=2 gives m_next=16.
The modulus-16 rule above repairs the exact-valuation failure rather than
discarding the family.

This entire generalized finite family has M=1 and one allowance c=32.
The seven edges of the first cycle satisfy the envelope by the exact
integer check `m_i 2^N_i <= 2^32 3^N_i`; repetitions only enlarge its
right-side allowance relative to the repeated bank. After the burst,
`m'<3^D`, while q N_c>=4D. At every subsequent tail prefix,

```text
log2 m <= aD+5r <= (a+1/2)D < 4(a-1)D <= (a-1)N.
```

The strict inequality follows from a>3/2, equivalently 9>8. Thus the
post-burst portion satisfies the envelope even with c=0. No fresh source
or fresh allowance is needed from one member of this finite family to another.

At the chosen cut, m_e=1 and P0<2^(N_e+1). As K tends to infinity,

```text
N_e/N_j -> 40/43,    D_e/N_j -> 10/43.
```

Hence the source price alone allows a one-percent saving for all sufficiently
large K, even though this is an exceptional macroscopic ternary jump.
This does NOT produce a cheap center; it shows why source cost and a fixed
envelope alone cannot dismiss the exceptional cut before checking its actual
primitive price.

Exact members K=6,8,10,12,14 have N_j=1563,1616,4909,9912,59462.
Their complete normalized paths, unit banks, floor predicates and fixed
envelope are checked. The short-clock tail rule is part of the input;
the members have minimum K=3. Their longer cycle prefixes and branching
burst choices do not form one infinite growing-clock history. Nor is one
compatible original Collatz phase asserted for the cycles and these tails.
These are finite controls for L3797's generalized normalized hypotheses,
not finite realizers silently substituted for L527's one integer orbit.

### Full endpoint price at the two smallest exceptional cuts

The sampled quotient construction also failed here, so it was repaired by
covering every potentially cheap endpoint direction at the two smallest cuts.
The source center is still exactly U_e: no additional source optimization is
claimed. The script is `evidence/util/complete_cut.py`.

For K=6, any cheap center has

```text
H(q_j) <= floor((2^ceil(.99N_j)-1)/P0)=256,
```

because out(Q)>=1. The test enumerates all 79791 reduced, nonzero-residual
positive endpoint evaluations in this box, including every valuation case.
There is no cheap center; the minimum J/N is approximately 1.003689.

For K=8 the same height cap is 1154050288537457682, so direct denominator
enumeration is inappropriate. The binary-saturated and ternary-saturated
cases are excluded by exact comparisons with the upper threshold. The
remaining cases are covered by L3806's proper-convergent necessity:

* m_e=1 exhausts the source content choices at this cut;
* all s with 2^s<=cap are tried;
* for z=0 all 0<=w<T are tried; for z>0, w=0 and every
  2^s3^z<=cap is tried;
* every proper convergent with r<=cap/(2^s3^z) is tested, retaining
  H(q_j)<=cap and all reduced-fraction conditions.

This covers 19973 valuation cells and 1392 surviving endpoint centers.
None meets W^100<2^(99N_j). The least price in the screened convergent
set has J/N approximately 1.018632. This latter minimum is over the
screened set; the no-cheap conclusion is complete at this fixed source cut
because every cheap main-case center must occur in that set.

This finite construction fails at these two exact
instances. It does not prove that the infinite cofinal selector is impossible,
and it does not settle arbitrary larger K, other cuts or fresh source centers.
