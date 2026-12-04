---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/shadow_boundary_rank
title: "Shadow precision, coalescing covers and the remaining boundary rank"
desc: "Exact shadow horizons, nonzero rational returns, two sibling absorptions and complete exclusions of three residual cylinders."
tags: []
sources: []
created: 2026-10-27T20:32:49Z
updated: 2026-10-28T18:36:03Z
---

# Shadow precision, coalescing covers and the remaining boundary rank

***

The all-level crossing branch of the [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closure_route|coupled closing sketch]] remains open. This approach keeps the actual positive ordinary paths in cell (delta,d)=(3,5), their exact affine prefixes, and every unresolved residue cylinder. A shadow is a local congruence tool; its possible long-term fate does not supply a rank for the actual pair.

## What the shadow forces

At S(l,a), write U_high=8^l U_low-a and n(U)=14U-5. Then

    n_high=14*8^l U_low-14a-5 = -14a-5 modulo 2^(3l+1).

Put H=3l+1. A physical row with exact exponent e<H preserves agreement of the two inputs modulo 2^(H-e), because the multiplier three is odd. Successive permitted shadow rows consume their exponent sum. If the shadow's first forbidden row occurs at cumulative exponent sum S<H, that forbidden valuation is forced for every ordinary pair with this signature. At S=H the valuation is no longer forced; equality does not justify rejection.

This is the information already present when a dyadic cylinder is advanced through all its determined bits. A capped or depth-limited search cannot infer persistent excursions from its unfinished leaves. Likewise finite counts do not establish positive dimension or a universal classification of negative shadows. In physical numerators, -3 -> -1 -> 1 has exact exponents 2,1 under 3n+5; a negative-start census that omits positive exits cannot classify every start by negative cycles.

## Nonzero-shadow recurrence is possible over rationals

At S(4,2586), the exact five-row words are

    low:  (1,1,4,4,1),
    high: (1,4,4,1,1),
    R(u)=(243u+1140)/2048.

The positive rational fixed pair is (12/19,18/19). Its synchronous signatures are

    (4,2586), (4,3879), (3,727), (3,296), (4,1724).

Their first forbidden-shadow margins S-H are respectively 2,1,0,0,3. None of the offsets is divisible by five. An ordinary shifted shadow -a reaching zero would require 5|a, from its exact numerator equation 3^L*a=5S. Thus no such zero shadow accounts for this rational recurrent component. Permitted rows and bounded transient margins alone do not imply reduction to a zero shadow.

The component is reachable from S(5,8048) after 23 synchronous rows and from S(5,10472) after 25 rows, at the respective initial rational coordinates

    23721393855974/1788720397713,
    5965353603266564/16098483579417.

The retained prefix and loop words are exact. For any finite N, choose a positive ordinary u agreeing with that rational center modulo a power of two larger than the total exponent consumed by the prefix and N loops, on each path. Choose its residue modulo five so that both u and 8^5*u-a are nonzero; at most two of the five classes are forbidden. Every prescribed row then has exactly its stated valuation, and every ensuing U remains positive ordinary and nonzero modulo five. The evidence replays N=1,2,5,10,100; the congruence argument supplies arbitrary finite N. No one ordinary input is asserted to realize infinitely many loops.

This is a counterexample only to a supplier based on rational recurrence or arbitrarily long permitted prefixes without an ordinary rank. It is not a counterexample to the global gcd bound, to an ordinary cycle exclusion, or to a theorem restricted to unbounded excursions.

The retained complete cover at S(4,2586) has 227 leaves. Its two same-state returns are

    R(u)=(243u+1140)/2048,
    R'(u)=(6561u+657975)/1048576.

Both satisfy R(u)<u and R'(u)<u for every ordinary u>=1. All five exits go to S(3,168), S(3,232) or S(1,4), whose covers exclude two infinite ordinary paths. Thus arbitrary switching between these two returns is excluded by an ordinary integer rank. This component already belongs to the 59-state certificate; the rational fixed point does not invalidate its rank.

## Coalescence is the right interface for sibling replacement

[[theory/g0_cycles/shifted_gcd/L2766_coalescing_sibling_closure/_index|L2766 proves eventual coalescence for the retained 59-state covers]]: if both ordinary positive paths continue forever, they eventually coincide at equal clock. Rejecting leaves and odd-zero terminals are incompatible with infinite continuation; other terminals coalesce, and every recurrent component has a strictly decreasing ordinary maximum or valuation rank.

The identity

    21(64v-15)-5=64(21v-5),  F(64v-15)=F(v)

therefore transfers these cycle exclusions from S(l-2,a') to S(l,64a'+15). It does not require the replacement predecessor to belong to the original cycle. Every h-fold lift

    (l_0+2h,64^h*a_0+15*(64^h-1)/63)

inherits a base cover's eventual-coalescence conclusion. An arbitrary cycle-only exclusion with no such proof interface need not transfer.

## The exact finite remainder

The retained disjoint covers at three fifth-level roots partition every ordinary input into a rejecting cylinder, a transition to a certified state, or an unresolved 90-bit cylinder. No missing mass is treated as rejection.

| root offset | transition leaves | unresolved before sibling lifting | unresolved after lifting |
|---|---:|---:|---:|
| 11176 | 1 | 37 | 37 |
| 8048 | 6 | 38 | 36 |
| 10472 | 6 | 25 | 25 |

Every possible sibling reduction at every synchronous prefix of each residual word is checked. Two entire cylinders at root 8048, with residues modulo 2^90

    107219026083844020660774022,
    726189045726534158110336134,

have signature S(7,805327) at synchronous row 36. Since 805327=64*12583+15, they reduce to the retained strong exclusion S(5,12583). No other such reduction reaches the retained set or an odd zero-offset terminal. This sibling-only remainder consists of 98 cylinders, with masses 37/2^90, 36/2^90 and 25/2^90 in the three roots. Their prefixes, residues and affine coefficients are in `evidence/assets/residual_pair_frontier.json`; the complete partitions supporting them are in `partial_pair_covers.json` in the same directory.

The [[theory/g0_cycles/shifted_gcd/L10132_three_residual_cylinder_exclusions/_index|complete ten-leaf affine certificates]]
exclude three of those 90-bit cylinders, one at each root. Their low
residues are 48316505212346850350113926 at offset8048,
65892202892652735983540870 at offset11176, and
80519321870048552395243684 at offset10472. Thus 95 of the
original parent cylinders remain not wholly excluded. The exact
first covers of the ten smallest inputs retain 9468 open finer
leaves in the other seven inputs, together with all rejecting and
consumer leaves. No cutoff or missing mass is treated as exclusion.

This is a finite remainder for three of the nineteen unexcluded fifth-level roots. It is not an exclusion of those three roots, a test of all nineteen, or an all-level covering theorem. The ordinary integer closing row remains essential.

## Canonical level does not supply the missing rank

Stripping all sibling factors gives

    h=min(floor(l/2),floor(v2(21a+5)/6)),
    l_c=l-2h,  a_c=((21a+5)/64^h-5)/21.

The offset is integral because 64=1 modulo 21, and (21a+5)/8^l is invariant. But the following exact positive ordinary prefix has all three signatures already canonical:

    (6,185432) -> (9,278148) -> (2,417222),
    exponents       (1,1)          (4,1),
    signatures (5,11176), (5,16764), (6,107066).

Both paths are nonzero modulo five. The canonical levels are 5,5,6 and their actual maxima grow. This refutes a rowwise decreasing canonical-level or maximum rank. It does not refute a rank on complete returns. A sibling replacement changes the predecessor and lowers its next exponent by six; its apparent level drop cannot be counted as progress of the actual future orbit, which is unchanged.

The tested repair is a rank on complete returns or recurrent switches at the precision boundary, allowing these transient increases and retaining nonzero rational return components. The complete S(4,2586) cover and the two sibling absorptions show that this mechanism can close components; the 95 parent cylinders not wholly excluded, including the retained finer open leaves, are its unfinished inputs. Neither an exhaustive continuation classification nor a uniform rank across unbounded levels is supplied. Increasing a bit cutoff alone would not prove either implication.

The separate [[theory/g0_cycles/shifted_gcd/L2761_mixed_return_nondivisibility/_index|integer-cell mixed-closing problem]] and [[theory/g0_cycles/shifted_gcd/L2750_crossing_free_rotation/_index|crossing-free height reduction]] retain their own open inputs. The present partial cover resolves neither. All conclusions here have author standing, with exact replays under [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|the shared evidence entry point]].

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/guarded_returns|Complete guarded-return tests]] refine this exact remainder: they give forced funnels, a bounded expanding-component consumer, two new crossing exclusions and a local bound on exponent jumps. They also refute finite first-crossing closure on the three roots. The unresolved construction is a complete ordinary return to an original signature, with new intermediate crossings allowed; it does not assume a fixed finite boundary alphabet.
