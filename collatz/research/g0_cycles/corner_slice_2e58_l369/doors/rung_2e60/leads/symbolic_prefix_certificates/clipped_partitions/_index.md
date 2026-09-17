---
name: research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/clipped_partitions
title: Interval clipping at the forced-prefix floor
desc: |
  A greedy incompatible witness set bounds certificate objects and letters.
  BUDGET persistence, uniform shallow DIP and interval trimming attain the
  bounds for the admitted slices. Exact finite construction
  within the fixed DIP/BUDGET grammar; author-recorded, with no new tier.
tags: []
sources: []
created: 2026-09-13T04:15:00Z
updated: 2026-09-13T05:22:21Z
---

# Interval clipping at the forced-prefix floor

[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/_index|..]]

[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/clipped_partitions/evidence/_index|evidence/]]: Construct and check complete clipped partitions and matching incompatible bases on the admitted finite slices.

***

Interval clipping can reduce the number of certificate objects below the
retained binary-refinement construction. The method below supplies both a
complete family and an incompatible witness set proving a matching lower
bound. The same witnesses bound the total number of stored valuation letters.
These are exact optima within the fixed PINCH and uniform DIP/BUDGET language,
not bounds on every possible Collatz certificate or on a variable-word tail
construction.

The retained h50, h54 and h55 products attain both bounds and pass the
separate consumer. Both complete h55 families share one checked incompatible
basis and satisfy the exact input-binding and complete-stream contract.
[[theory/g0_cycles/L721_clipped_fixed_word_partitions/_index|L721 carries the fixed-word theorem and its checked finite instances at author tier 0]].

The [[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/_index|parent lead supplies the support grammar, extremal inequalities, safe PINCH partition, and first-certificate forcing bound]].
All constants, map conventions, and legal depth restrictions remain those of
that lead. The argument here is author-recorded. The
[[theory/g0_cycles/L369_corner_slice_2e58/_index|held L369 exclusion already covers these slices within its larger 2^58 interval]];
improving a representation does not increase the exclusion height.

## Target and finite hypotheses

Fix one admitted exponent h and write `F=floor(T')`, `U=F+2^h`. Let X be
the exact complement of the fixed safe PINCH classes in the odd slice
`F<x<=U`. A support is `C(a,m;l,u)` with the parent's canonical odd
residue, exact occupancy, and forced-word condition `m>=c_n+1`.

Take `h in {50,54,55}`. Suppose each x in X has a legal pointwise DIP or BUDGET certificate by
depth 3000. Let `n_*(x)` be its first such depth and put

    b(x) = c_(n_*(x))(x)+1.

Classify a tie as DIP. The proof uses uniformity of every DIP word that
could occur in a nonsingleton support. That property is proved below for
these heights. It is not an assumed persistence of the subsequent orbit,
and it need not follow from the same numerical bound at a larger height.

The target is a complete disjoint PINCH/DIP/BUDGET partition with the least
possible number of orbit-certificate objects and the least possible total
number of explicitly stored valuation letters, within this grammar. No ALPHA
annotation contributes to closure. A finite census and pointwise threshold
construction are still discovery obligations.

## A matching incompatible set and clique partition

Join two different candidates precisely when

    x == y mod 2^max(b(x),b(y)).

Every legal uniform certificate is a clique in this graph. Indeed, if it
contains x, its depth is at least `n_*(x)`. Its cumulative valuation is
therefore at least `b(x)-1`, and forcing requires at least b(x) bits.
This applies to each pair of different support members. The singleton case
places no pairwise demand.

Repeatedly choose a remaining representative x of maximal b(x)=m. Remove
all remaining candidates congruent to x modulo `2^m`. They are exactly
its closed neighborhood, because every remaining threshold is at most m.
They form a clique: the difference of any pair is divisible by `2^m`,
which dominates both thresholds. Repeat until there are no candidates.

The chosen representatives form an independent set I. Each later one was
outside the earlier representative's removed neighborhood. If k groups were
removed, they form a clique partition of size k and `|I|=k`. Thus any
clique cover, and hence any complete certificate family, needs at least k
objects. This proves the exact minimum clique-cover size of the necessary
graph without treating a connected component as a clique.

For example, the abstract data `x=(1,5,13,29)`, `b=(1,2,3,4)` give a
four-vertex path. It has one component but needs two cliques. This example
tests the finite graph lemma; these are not production candidates.

There is also a letter lower bound. Distinct representatives require distinct
certificate objects, and the object containing x has at least `n_*(x)`
letters. Every complete family therefore stores at least

    sum_(x in I) n_*(x)

letters. This conclusion counts explicit letters in the prescribed object
format. It does not forbid a different language from sharing word storage.

## BUDGET persists along an exact word

Write `theta=1-2^-100` and

    A_n = W_n + 2 theta(2^c_n-2^n).

The BUDGET lower bound is `A_n/3^(n+1)`. Append a valuation letter
`a>=1` and use `W_(n+1)=3W_n+2^(c_n+a)-2^(n+1)`. Direct subtraction
gives

```text
A_(n+1)-3A_n
  = ((1+2 theta)2^a-6 theta)2^c_n - 2(1-theta)2^n
  >= 2(1-theta)(2^c_n-2^n)
  >= 0.
```

The first inequality is weakest at a=1; the second uses `c_n>=n`.
Consequently the lower bound is nondecreasing. Once BUDGET fires for a
fixed start, it continues to fire at later legal depths. The proper-tail
guard remains necessary; in this cell all depths through 3000 satisfy it.
DIP itself is not being asserted to persist.

## Shallow DIP is uniform above the floor

A support with two members has `m<=h-1<=54`, hence `c_n<=53`.
If its word passes DIP anywhere above F, then `B=2^c_n-3^n>0` and
`3^n<2^53`, giving `n<=33`. Positive valuation letters give

    R_n = sum_(j=0)^(n-1) 3^(n-1-j)2^c_j
        <= 2^(c_n-n)(3^n-2^n)
        < 2^53 (3/2)^n
        <= 2^20 3^33
         = 5829097492636524085248
         < F.

Here `c_j<=c_n-(n-j)` proves the first bound. Since B is a positive
integer, `Bx>=x>F>R_n` for every x above F. Thus this word passes DIP
on its whole in-slice residue class, with either endpoint or any clipping.
The parent uses this same bound through h55. At h=56 the same
coarse estimate would allow `2^20 3^34>F`; it would no longer prove
uniformity. No extension beyond the admitted heights is asserted.

## Turn the greedy groups into legal supports

A representative with `b(x)>=h` has no graph neighbor: two distinct
members of the slice differ by less than `2^h`. Use its pointwise
certificate on the singleton interval `(x-1,x]`, with modulus b(x).

For any other representative, set `m=b(x)<h`, take its first certificate
word w, and let u be the largest member of its removed group. If the
representative fires DIP, shallow DIP uniformity already certifies the whole
in-slice class at w.

Otherwise it fires BUDGET. Every member y of its group has the same word w,
since it agrees modulo `2^m`. Its first firing cannot occur after w:
otherwise its cumulative valuation would exceed `m-1`, contradicting
`b(y)<=m`. If y first fired DIP, shallow DIP uniformity would make the
representative fire DIP at that same earlier depth. This either contradicts
its first-firing depth or, in a tie, its BUDGET classification. Therefore
every member first fires BUDGET. Persistence proves that all of them pass
at w, in particular the largest member u. The extremal check certifies
every member of the class at or below u.

This support belongs to one exact-z PINCH class. To see this, write
`z=v_2(x+1)`. The first `z-1` letters are ones. A word consisting only
of ones has `c_n=n`, `W_n=0` and zero BUDGET lower bound, while its
terminal value `(3/2)^n(x+1)-1` exceeds x. Neither certificate can fire
there. The first certificate word includes a non-one letter, hence
`m=c_n+1>=z+2`. The congruence fixes z. If `theta_z` is the safe keep
cutoff, the provisional support is

    C(x mod 2^m, m; max(F,theta_z-1), u).

It is nonempty, wholly inside X, forced, and passes its certificate. It may include
members assigned by an earlier greedy group. Correct that overlap as follows.
Every earlier nonsingleton support has a modulus exponent at least m. If
its residue class meets the new one, it is a subclass, and both have the
same original PINCH lower clip. The new support takes an initial interval
from the old one. Remove that intersection simply by raising the old lower
clip to the new upper endpoint u when necessary. This leaves one clipped
support, with the same word and valid extremal certificate.

No old representative can be removed. If it belonged to the new support,
that valid uniform certificate would contain two members of I, contrary to
their proved incompatibility. Thus every old support stays nonempty. An
earlier singleton cannot overlap the new support for the same reason.

Inductively, the trimmed old supports and the new support are disjoint and
their union is the old union together with the new support. Every removed
greedy group remains covered. At termination they cover X exactly, and
the fixed PINCH classes cover its complement. There is one certificate
per representative, with exactly its `n_*(x)` letters. The object and
letter lower bounds are both attained.

## What the construction does and does not optimize

The conclusion concerns complete families with the fixed PINCH complement,
exact forced words, legal DIP/BUDGET certificates, and interval clipping.
An accepted positive residual is a different optimization problem. Removing
candidates from the accounted input is not a way to improve either optimum.

The result does not minimize the number of singleton objects among optimal
families, serialized bytes, discovery work, memory, or replay time. A minimum
object family may have more singletons than the number of isolated vertices.
Retained witness traversal required by a consumer contract is a separate
cost even when a compressed mathematical partition has already been checked.
No rate or asymptotic law follows from comparing two or three admitted sizes.

The argument does not consume L620's Haar law or its conditional crossing
certificate. It also gives no lower bound on L718-style finite cylinders
that summarize a tail of possible terminal valuations rather than one fixed
valuation word. Such a language must supply its own exact finite coverage
and soundness argument.

## Retained products and replay

| h | candidates | minimum objects | minimum letters | constructed singletons | decoded manifest bytes | stored manifest bytes | stored basis bytes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 50 | 332 | 153 | 6953 | 112 | 41460 | 41460 | 1417 |
| 54 | 581384 | 27960 | 1362548 | 22717 | 6824897 | 6824897 | 220467 |
| 55 original producer | 3841302 | 122317 | 6045462 | 103896 | 30070426 | 30070426 | 943356 shared |
| 55 clipped alternative | 3841302 | 122317 | 6045462 | 102337 | 30070704 | 3859154 gzip | same basis |

The exact clipped manifests are [h50](evidence/assets/clipped_2e50.json),
[h54](evidence/assets/clipped_2e54.json) and the
[compressed h55 alternative](evidence/assets/clipped_2e55.json.gz).
The original h55 producer family remains in L369's symbolic-certificate
assets. The incompatible bases are [h50](evidence/assets/clipped_2e50.basis.json.gz),
[h54](evidence/assets/clipped_2e54.basis.json.gz) and
[the one shared h55 basis](evidence/assets/clipped_2e55.basis.json.gz).
Only canonical offsets are stored; the checker recomputes every first legal
depth and bit requirement. At h55 it also establishes 86911 isolated vertices
and the depth 177/exponent 261 witness. These force lower bounds; the constructed
singleton counts remain upper examples, not singleton optima.

The [h55 binding record](evidence/assets/clipped_2e55.binding.json) states the
format/input_binding transformation; reversing it recovers the unbound family.
All mathematical fields are unchanged. Its `input_binding` digests are the
SHA-256 values of the h55 input pair the family was cut from, `case_2e55.json`
and `case_2e55.tsv.gz` under L369's
`evidence/bounded_scanner/h55_inputs/assets/`; they are the L369
symbolic-certificate binding named under 'Gold pins' in the verification
contract, the byte pins that bind a certificate to the finite input it
certifies. The
[parent's combined result](../combined_result.md) records the separate input
pair, storage, first-depth, isolation and mandatory traversal costs. The h50
and h54 optimum JSON files still exceed their stored input pairs of 26416 and
4803324 bytes. Compressing one h55 JSON component does not remove its input
pair or establish an encoded-size optimum.

The [exact capped h55 family](evidence/assets/capped_2e55.json) has 5 DIP,
37 BUDGET and 22 residual objects. Both actual production consumers retain
its 2969225 residual occupancy. It is a useful partial partition, outside the
complete-family minimization problem; pointwise input witnesses add no
symbolic exclusion credit to its residual.

Run from the repository root:

```sh
uv run --no-sync python collatz/research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/clipped_partitions/evidence/main.py
```

The default entry point checks all retained h50/h54/h55 complete packages,
recomputes each incompatible basis by a literal block walk using the
normalized-budget increment identity, verifies equality of upper and lower
costs, checks singleton pressure and the h55 depth witness, and calls the
separate symbolic consumer. The h55 alternative uses that same basis. Its
reversible binding and both full production consumers are checked, as are
both consumers of the exact capped partial family. Each full h55 input pass
traverses 3841302 records and 134989325 odd blocks. The expected default runtime
is several minutes; --quick checks h50 and retains structural controls.
The exhaustive 4096 small-graph comparisons and targeted faults test the
implemented mechanism; the general optimum follows from the proof above.
The checker construction did not meet strict construction isolation; these
remain author/shared-premise checks, not independent whole-method examination.

The [constructor](evidence/construct.py) regenerates a manifest and its
compressed incompatible basis. For example, from the repository root:

```sh
uv run --no-sync python collatz/research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/clipped_partitions/evidence/construct.py --h 50 --out /tmp/clipped_2e50.json
```

Discovery traverses the complete candidate set. It skips the initial
`z-1` ones algebraically: their terminal value exceeds the start and their
BUDGET numerator is zero. It then determines the first firing exactly.
Candidate residues are ordered by reversed low bits, so each congruence
class occupies one interval in that order. Successor links remove each
candidate once during the greedy partition. These are descriptions of the
implemented work, not an empirical complexity extrapolation from the three
retained sizes. The h55 CLI requires both caller-supplied immutable input
paths; its binding is identity, and consumer acceptance remains a separate
obligation.
