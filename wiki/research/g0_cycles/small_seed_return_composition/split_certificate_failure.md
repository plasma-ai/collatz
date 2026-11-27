---
name: research/g0_cycles/small_seed_return_composition/split_certificate_failure
desc: "All-splits counterwords to the original seed certificate and an exact initial-cell plus delayed-tail repair, with the revised uniform supplier still open."
tags: []
sources: []
created: 2026-10-26T12:38:12Z
updated: 2026-10-26T12:38:12Z
---

# research/g0_cycles/small_seed_return_composition/split_certificate_failure

***

The uniform assertion that every primitive mixed positive-conductor A/B word
has a split satisfying

    2^(95v) > [720^2*K^2*v^30]^30                       (C)

is false. [[theory/g0_cycles/L2270_no_uniform_split_core_certificate/_index|L2270 supplies complete near and far counterwords]],
with every actual cyclic split covered. This is an unconditional
author-recorded refutation of the supplier, not a refutation of
[[theory/g0_cycles/L2906_unequal_seed_regrouping_nonintegrality/_index|L2906's conditional consumer]].
Both counterwords admit an exact initial-cell check followed by an analytic
tail beginning at the next attainable count. That repair excludes their
specified recursive families under the same qualified L328 consequence.

## Why the original uniform bound fails

For F=AB^13 and G=AB^14, construct deterministic words with many distinct
short cyclic token contexts. At any two phases the complete valuations are

    nu_2(D*(Y_j-Y_i))=5+a(common future),
    nu_3(D*(Y_j-Y_i))=2+v(common past).

If every cyclic R-token window is distinct, the combined common macro
context has at most R A letters and 14(R+1) B letters. The total removed
factor is less than 2^ceil((1216R+1161)/5). Exact dyadic intervals can
separate every real phase without storing all enormous cyclic numerators.
Together these give a lower bound on every core, including cuts inside B
runs, rather than a failed test of one promising cut.

The loss in (C) includes the replacement log_2(3)>19/12. Its linear loss
eventually matters even when the two valuations are controlled by short
contexts. The explicit far word has 16384 tokens, v=2408448, and every
K>2^3813815, whereas (C) requires K<2^3813376/(720*v^15). The near
word has 32768 tokens, v=4793996, and every K>2^7590514, whereas
(C) requires K<2^(7590493+2/3)/(720*v^15). This diagnoses this numerical
certificate; it does not rule out using sharper logarithm bounds or a
different conductor comparison.

The first small adversarial controls have opposite biased F/G excursions
and 32, 64 and 128 tokens. Their complete minimum cores have 5601, 12071
and 26534 bits and satisfy (C). Their exact words and full checks remain
with L2270's evidence. The large deterministic construction, not an
extrapolation of these successful finite tests, decides the uniform claim.

## Exact initial cell and the next attainable count

Let P,Q be any nonempty A/B words with nonzero core K. Let b_P,b_Q be
their odd counts, v0=b_P+b_Q>=60, and

    V=v0+min(b_P,b_Q).

Suppose the initial composition PQ=(p0 Y+c0)/q0 has no positive integer
fixed point, as established by D0=q0-p0<0 or D0 not dividing c0. In the
examples below D0>0 and the stronger sufficient condition K<D0 holds.
Assume also

    2^(47V+48v0) > [720^2*K^2*V^30]^30.                (T)

Then every pair generated from P,Q by (F,FG), (F,GF), (FG,G), (GF,G),
followed by any two positive final powers, has no positive integer fixed
point, under the qualified consequence

    2^a-3^v > 3^v/(720*v^14) whenever 2^a>3^v.

The premise is consumed through
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's published measure, whose source remains claims checked and proof unverified]].
This argument does not rederive it.

Here is the complete repair. L2906's core invariance and retained-seed
estimate give, for every positive-conductor output of odd count v,

    D^2/(K^2*E_k*E_l)
      > 2^[(47/30)v+(8/5)v0]/[720^2*K^2*v^30].       (R)

The only output with v=v0 is PQ itself. Any pair operation adds a whole
current component, which contains at least min(b_P,b_Q) odd steps; any
extra final power also adds at least that many. Thus every other output
has v>=V. Condition (T) starts (R) above one at V. Its right side
increases for all integer v>=60, because 2^(47/30)>2 and
(61/60)^30<2. The two ordinary integral centerings would require
D^2<=K^2*E_k*E_l, a contradiction. Outputs with negative conductor have
no positive fixed point because their forcing is positive. The conductor
cannot vanish for these nonempty words. The exact initial-cell check
handles the sole omitted count v0. No finite interval of untested output
counts remains.

## Repairs of both counterwords

Use zero-based macro phase indices in the retained expansions. Set P to the
segment from i to j, and Q to its cyclic complement. The exact choices are:

| Word | (i,j) | (b_P,b_Q) | K bit length | (nu_2(kappa),nu_3(kappa)) | V |
| --- | --- | --- | --- | --- | --- |
| Far | (186758,204036) | (175146,2233302) | 3817256 | (5,122) | 2583594 |
| Near | (102277,302163) | (2026564,2767432) | 7597848 | (230,132) | 6820560 |

For both choices the program computes the full seed maps and proves
0<abs(kappa)<D0, hence K<D0, and also checks D0 does not divide c0
directly. This is ordinary nonintegrality, not just a failure of (C).

It proves (T) using the stronger bound K<2^a, with a the initial word's
binary denominator exponent. After cancelling powers of two it is enough
to compare

    2^(47V+48v0-60a) > (720^2*V^30)^30.

The left exponents are 7986102 and 94779888; the respective right-hand
integers have 19741 and 21001 bits. These exact comparisons certify the
entire delayed tails, with no enumeration of descendants.

## Keeping the exact power of three also repairs both words

There is a second tested repair. In the same seed-length estimate, retain
the exact factor 3^(2v) from the qualified conductor lower bound. The
sufficient initial certificate becomes

    3^(2v0) > 720^2*K^2*v0^30.                       (C3)

Indeed, the lower bound for D^2/(K^2*E_k*E_l) is then

    3^(2v)/[720^2*K^2*v^30*2^((8/5)*(v-v0))].

At v0 this is greater than one by (C3). Its ratio at successive counts is
greater than one for all v>=60: 9/2^(8/5)>2, since 9^5>2^13,
whereas (1+1/v)^30<=(61/60)^30<2. Thus (C3) alone excludes the entire
recursive family, including the initial cell, under the qualified L328
consequence. This changes the sufficient numerical certificate, not the
conclusion or the arithmetic domain of the consumer.

The far word passes (C3) at the actual split (182,196). Its full core has
3814112 bits and valuations (230,1978). The near word passes at its
previously displayed split (102277,302163). Exact comparison gives
left-minus-right binary-length margins of 5721 and 227 bits, respectively.
The evidence recomputes both comparisons from the full seed maps. Neither
split passes (C), as the all-splits lower bounds already prove.

Consequently the counterexamples expose a real loss in the initial
19/12 exponent relaxation. They do not refute a uniform supplier of (C3),
and the fact that these two words pass does not prove such a supplier.

## Corrected sketch and surviving question

The [[research/g0_cycles/small_seed_return_composition/unequal_regrouping|whole-target sketch]]
therefore has the following standing:

1. **[GAP A]** Represent an arbitrary original positive integer cycle by this
   specific macro alphabet, or produce an admissible target of smaller
   original rank. This remains separate.
2. **[FALSE INPUT]** Select an actual split satisfying (C) from every primitive
   positive-conductor A/B word. Both explicit words refute this input.
3. **[GAP B, REPAIRED FORM]** Uniformly select an actual split satisfying (C3),
   or one with an established initial-cell exclusion and (T), or supply another
   proved numerator bound on the residual words. Both displayed words pass
   both repairs. A valid recursive reduction to shorter seeds is also outside
   the all-splits obstruction. For the delayed-tail repair, the initial
   cell is the original cyclic word and its nonintegrality cannot be assumed
   in a putative proof of universal exclusion.
4. **Held conditional consumer.** The initial-cell calculation and the
   next-attainable-count argument exclude every descendant of a fixed
   certified pair. A finite list of such pairs is not uniform selection.

The post-mortem favors changing the seed consumer before further spending on
the false bound (C): retain the exact power of three, or start the tail at the
next count the grammar can actually reach. Both changes have complete
conditional proofs and successful exact first tests. The remaining
construction must supply (C3), or pay for both the initial cell and the
delayed tail, uniformly. No uniform repaired supplier is established here.

The general algebra preserves positive 3x-1 cycles through 5 and 17,
5x+1 cycles through 13 and 17, and negative 3x+1 cycles. The A/B
alphabet and its bounds are not transported to those controls. Neither the
counterexamples nor their repairs close L526, establish a K classification,
or turn finite ordinary shadows into closed integer orbits.
