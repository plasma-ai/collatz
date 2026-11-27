---
name: research/models_computation/source_sensitive_nonvanishing/coupled_prices
title: "Coupled prefix and periodic-comparison prices"
desc: "Exact prefix bounds and separated periodic comparisons retain all costs, while the ordinary-source height and selection inputs remain open."
tags: []
sources: []
created: 2026-10-29T09:15:00Z
updated: 2026-10-29T09:15:00Z
---

# Coupled prefix and periodic-comparison prices

***

[[theory/models_computation/L10919_coupled_native_prefix_prices/_index|L10919 proves the coupled-prefix identities and full-price bounds]].
[[theory/models_computation/L10920_periodic_comparator_prices/_index|L10920 proves separated coding and the periodic-comparison transport price]].
Both are author-recorded results. The active sourcewise tool
[CSU-root](sourcewise_height.md) remains open; neither result is a
uniform arithmetic upper bound.

With p=243,q=128,R=115 and ell=log2(p/q), the complete source identity
and logarithmic grouping retain M,P,H,n as defined in the linked proof.
For sigma=(21-5log2(3))/2,

```text
Q_B=log2 M-1.5log2 P-2log2 H-4n,
L_B=sigma B-2log2(Rs)+0.5l log2 p-2log2 H-4n,
L_B<=Q_B<=L_B+10.5f+1.5v2(V)+9.87.
```

All prefixes are partial sums of the same rational source series. The
upper estimate still contains the growing B term; it is not CSU-root.
The missing input is a bound on Q_B across every valid prefix of one
unchanged complete positive root s. Regrouping alone supplies none, but
the equivalence CSU-root<=>native GE exclusion does not show that a new
inequality on those same data is impossible. The stronger absolute
CSU-log estimate and its common clock floor remain separate open claims.

## Separated coding does not supply repetitions

For mu=128/243, a binary tail with no three equal consecutive symbols has
real shadow at most47488/106537 when it starts with0 and at least its
complement when it starts with1. It therefore avoids the overlap
[1-mu,mu], with gap712171/25888491. The associated forward error gap
is712171/6290903313. The exact cap-three tail(0111)^infinity lies inside
the overlap. The proof is geometric block maximization, not integrality.

The encoding0->01,1->10 gives run cap2 for every input. An encoded
binary de Bruijn cycle of order h has at least2^h distinct factors of
length2h+2. Encoding a word containing every finite binary factor gives
an infinite separated formal word with exponential factor complexity.
Thus separated coding does not force the repetitions required by the
paid p-adic consumer. A property forced by the endpoints of one ordinary
source is not refuted by this word-only example.

For the order8 cycle, all512 length18 factors are distinct. One retained
complete positive finite root realizes two periods and then a changed
letter: length1025, source7175 bits. The periodic comparison pays its
full denominator. After content42665 is removed the denominator has4043
bits; at the unchanged source its value has2-valuation7168 and more than
4055 bits of logarithmic height slack. No affordable form results.

## Cancelling the common source and retaining the past

Two reduced periodic shadows E_i/D_i give primitive original-coordinate
forms F_i(s)=A_i s+b_i, with the full content c_i dividing115 retained.
For g=gcd(A_1,A_2), the primitive source annihilator has residual

```text
J=(A_2 b_1-A_1 b_2)/g,
W=115D_1D_2/(c_1c_2g),
v2(J)=7B, v3(J)=5S, q^B p^S<=abs(J)<=W(q/p)^B.
```

Here B,S are the maximal common future and past of the references.
Thus W>=p^(B+S); this is already a restriction on the reference words,
without using the size of an ordinary source. At a complete positive
source184090131, the references01 and010 give

```text
F_1=42665s-3211, F_2=12251755s-927729,
106537F_1-371F_2=128^3.
```

Their precision is exactly spent. The all-order periods01 and(01)^k0,
L=2k+1, give at every cut h the determinant q^(L-h)p^h. Transporting
either primitive endpoint form back to the original gives
q^h F_(i,h)(t_h)=p^h F_(i,0)(s). The whole coefficient content p^h
removes exactly the extra ternary precision. Finally the constant form
(0,J) has primitive reduction(0,+/-1), with no remaining dyadic gain.
These scoped failures do not rule out nonperiodic forms or other
correlated combinations retaining quantitative information about s.

## Evidence and remaining consumers

The default [evidence entry point](evidence/_index.md) includes
`coupled_prefixes` and `periodic_prices`. The former checks all8190
short native words, all270 switched prefixes of three retained histories,
and134 selected prefixes of the8192-letter source, including every change
of bin size. All8192 native blocks are replayed. It also retains all840
cap-two periodic words, the exact cap-three counterexample, the encoded
de Bruijn comparison and its full content. Its179323 obligations use
integer or rational comparisons; floating logarithms are diagnostics.

The latter has3460034 exact checks:782 distinct references from840
cyclic cap-two words,305371 pairs,128 tight odd-length family instances
through257 and all16768 cuts at their actual positive endpoints. The
L257 root has1806 bits and the second native content is115. The sources
vary with the finite family; none is claimed to realize an infinite word.
The default fixture and word parts preserve all five mandatory native
tests, distinct x/zeta conventions, full reset terms and four control cycles.

The [applications](applications.md) retain all residual obligations:
all three block exclusions and other L528 classes; arbitrary H1 tapes,
cofinal selection, mixed phase, fixed-source stabilization and the paid
L527 consumer after its entire nonunit endpoint; and universal generation
and occurrence of a useful primitive form at the unchanged original n
for C. The open RS4,Q64,Q2-64,WB and reset estimates retain their own
quantifiers. A determinant rank calculation bounds neither the integer
lift nor the last weighted spanning minimum.

The recognized published implication remains
C=>CSU-root<=>RC<=>termination of the restricted native ceiling-map
instance m'=ceil(243m/128),m mod128 in{18,87},m>0. The transformation
is m=t-1; t=1 has no first native edge. Dubickas--Mossinghoff,
*Lower bounds for Z-numbers*, Math.Comp.78(2009),section1,map(1.1),
pp1837--1838,DOI10.1090/S0025-5718-09-02211-X, uses the ceiling map.
This is one restricted instance, not the whole published family.
The rational Periodicity Conjecture and Dubickas's full-complexity
conjecture imply the native exclusion, as documented in applications;
no converse is proved. No recognized published open-problem consequence
is known from the new local price identities alone.
