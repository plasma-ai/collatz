---
name: theory/g0_cycles/nonlinear_supported_generation/L9115_two_atom_substitution_ascent/_proof
desc: "Three exact substitutions on words in12 and122 always increase the maximum, and their mixed image languages cannot be reparsed into one another."
tags: []
sources: []
created: 2026-10-28T19:10:00Z
updated: 2026-10-28T19:10:00Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9115_two_atom_substitution_ascent/_proof

***

Direct affine composition verifies the three atom identities. Let B be
the largest atom-entry value. An alpha at B would end at(9B+5)/8>B,
so B starts a beta. Inside either atom the largest value is its first
successor(3x+1)/2: its second successor(9x+5)/8 is smaller for x>=5,
and a beta's last successor(27x+23)/32 is below its entry. Thus the source
maximum is M=(3B+1)/2. The three target beta packets contain respectively

    (81B-59)/32,   (33B+5)/16,   7(B+1)/4.

Their excesses above M are(33B-75)/32,(9B-3)/16,(B+5)/4, all positive
for B>=5. This proves ascent at all word lengths. The common maps
(9x+5)/8 and(3x+1)/2 instead rotate the source and preserve its maximum;
there is no claim here that these five exhaust all possible maps.

For reparsing, each symbol2 marks alpha and each3 marks beta. The gaps
of1s between successive markers are:

| Image | alpha-alpha | alpha-beta | beta-alpha | beta-beta |
| --- | ---: | ---: | ---: | ---: |
| 21,113 | 1 | 3 | 0 | 2 |
| 21,131 | 1 | 2 | 1 | 2 |
| 21,311 | 1 | 1 | 2 | 2 |

Every mixed cyclic atom word has an alpha-beta transition. Its gap
distinguishes all three languages. Rotation or repetition preserves this
test. Thus an image under one substitution cannot be decoded under a
different one to obtain an inverse descent. The
[[theory/g0_cycles/nonlinear_supported_generation/L9113_rotation_splice_barrier/_index|whole-cycle splice barrier]]
also prevents repairing ascent by concatenating entire image cycles.

For the primitive family, the atom word has exactly one beta-beta
transition. Atom boundaries are recoverable from the1s and intervening
runs of2s, so a nontrivial exponent-word repetition is impossible. Each
atom contributes one local minimum, giving2n+3. Regard the word as n
macroblocks alpha beta followed by alpha beta beta. These two affine
maps are contracting with fixed points319/13 and14501/1631. All cyclic
macroblock entries lie between their fixed points: a cyclic composition
is a positive weighted average of those centers, and this holds at
every rotation. Within alpha all states exceed the entry; within beta
the endpoints decrease when its entry exceeds23/5, while its interior
states exceed its entry. Consequently every state is at least the lower
macroblock boundary14501/1631>5.

**Verification and scope.** The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/evidence/_index|exact checks]] replay
712 eligible atom words through nine atoms and the first seven primitive
families. The proofs give the all-length conclusions. No bounded search
classifies arbitrary substitutions or forces an ordinary source word.
