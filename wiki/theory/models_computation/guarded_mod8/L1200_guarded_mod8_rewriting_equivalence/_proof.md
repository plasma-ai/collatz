---
name: theory/models_computation/guarded_mod8/L1200_guarded_mod8_rewriting_equivalence/_proof
desc: "Marker localization, guarded simulation, semantic labels and terminating remainders."
tags: []
sources: []
created: 2026-10-24T11:22:40Z
updated: 2026-10-24T11:27:40Z
---

# theory/models_computation/guarded_mod8/L1200_guarded_mod8_rewriting_equivalence/_proof

All proofs here are author-recorded. They give no independent tier.

## 1. The mod-8 equivalence, including arbitrary strings

Let T7 consist of the following rules, with binary digits f,t, ternary
digits 0,1,2, and markers L,R:

    A: f0->0f, f1->0t, f2->1f, t0->1t, t1->2f, t2->2t;
    B: L0->Lt, L1->Lff, L2->Lft;
    D: fR->R, fftR->0tfR, fttR->1ftR, tftR->2ffR.

Read the numeral from L=1 by f(x)=2x, t(x)=2x+1 and d(x)=3x+d;
R preserves its integer value. Write T(n)=n/2 for even n and
T(n)=(3n+1)/2 for odd n. The A
and B rules preserve numeral value. The four dynamic rules apply T to
an even value or to an odd value 1,3,5 modulo 8. Directly,

    fft: 8p+1 -> 12p+2,
    ftt: 8p+3 -> 12p+5,
    tft: 8p+5 -> 12p+8.

The right sides 0tf,1ft,2ff have precisely these values. No source is
7 mod 8. The values are read from the leading constant L=1.

First prove the two remainders terminate on all strings. Reverse every
rule and interpret letters as strictly increasing functions on N.

- Without B, assign f=t=2x+1, each ternary digit=2x, R=x and L=x+1.
  Each reversed A rule has the comparison 4x+2>4x+1. The even dynamic
  comparison is 2x+1>x; each odd one is 8x+7>8x+3.
- Without D, assign f=t=L=x+1 and each ternary digit=4x.
  A compares 4x+4>x*4+1. The B comparisons are 4x+4>x+2 and
  4x+4>x+3. R may be any strictly increasing map, for example x+1.

These strict integer decreases prove termination, and reversing strings
preserves termination. Ignoring labels lifts the same proof to labelled
remainders. These interpretations are for T7; in particular they are
not the remainder proof for every even-step calibration variant.

Now localize any alleged infinite derivation without appealing to a type
introduction theorem. Every rule preserves the number, order and identities
of the markers L,R; no rule crosses two markers. Split the initial string
at all markers into its finitely many intervening digit intervals. Rules
within an interval act independently of other intervals, with B available
only if its left boundary is L and D only if its right boundary is R.
If infinitely many rewrites occur, one interval is rewritten infinitely
often. An interval missing either of these boundaries is governed by one
of the terminating remainders. Therefore an infinite derivation exists
only if one exists from L w R for a finite mixed-digit word w.

On this interval dynamic rules occur infinitely often, because A union B
terminates. The numeral values at dynamic firings form an actual positive
T-trajectory avoiding class 7. It never reaches 1: the only mixed numeral
of value 1 is LR, which is normal, since every digit map at least doubles
a positive input. Thus it is a nonconvergent positive trajectory.

Conversely, take a nonconvergent positive T-trajectory avoiding 7. It
avoids 1,3,5, because each of these converges. Every odd value on it has
at least three digits below the leading 1 and is 1,3 or 5 mod 8, so one
of the triple-suffix dynamic rules applies to its canonical binary numeral.
For even values fR applies. After that rewrite, normalize by A union B.
A mixed numeral normal under A union B has no ternary digit: a leftmost
one either meets L, where B applies, or is immediately preceded by a
binary digit, where A applies. The normal numeral is therefore binary,
and value preservation makes it the unique canonical numeral of T(n).
Concatenate these finite derivations along the trajectory.

This proves SN(T7) iff no nonconvergent positive T-trajectory avoids 7.
Shortcut T and ordinary C have the same odd elements, so this is exactly
YAH Conjecture 4.13.

## 2. Labels and assembly

For non-L rules, label every letter by its incoming residue starting at
each q mod 16. For B start at L's reset value 1. A and B preserve the
outgoing state; dynamic rules end in R, which resets the semantic state
to 0 on both sides. Every consistently labelled rewrite therefore stays
consistent, including when a right context follows R.

Erasing a labelled rewrite always gives an unlabelled rewrite. Thus SN
of the unlabelled system implies SN of the entire labelled system, even
on inconsistently labelled strings. In the other direction an infinite
unlabelled derivation can be localized as in Section 1, assigned actual
prefix residues starting at L, and lifted. Hence SN is equivalent, with
no extra input-language necessity assumption.

Removing all B or all D by sound weak/strict top interpretations, and
then using the corresponding terminating remainder, proves SN and thus
the conjecture. This is a sufficient proof scheme. Neither its necessity
nor a logical strictness comparison with the conjecture was proved.
