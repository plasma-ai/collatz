---
name: kari_ollinger_2008_periodicity_immortality_reversible_computing
title: "Kari–Ollinger (2008): periodicity and immortality in reversible computing"
desc: |
  Kari and Ollinger, *Periodicity and immortality in reversible computing*,
  MFCS 2008, LNCS 5162, 419–430. No file held: HAL record hal-00270815 read
  2026-10-06, full text not retrievable by script. The abstract claims
  periodicity and immortality undecidable for reversible counter machines,
  Turing machines and one-dimensional cellular automata, and a periodic orbit
  undecidable for moving-tape Turing machines; recorded as claims, unread; the
  counter-machine theorem must be pinned from the body.
tags: []
sources: []
created: 2026-10-06T00:00:00Z
updated: 2026-10-06T00:00:00Z
---

# Kari–Ollinger (2008): periodicity and immortality in reversible computing

[[_index|..]]

***

## Source and access

Jarkko Kari and Nicolas Ollinger, *Periodicity and immortality in reversible
computing*, in Mathematical Foundations of Computer Science 2008 (MFCS 2008),
Lecture Notes in Computer Science 5162, Springer, 2008, 419–430. No source
file is held. The public full-text reference is the HAL record
[hal-00270815](https://hal.science/hal-00270815), whose metadata and abstract
were read on 2026-10-06; the file it serves could not be retrieved by script
on that date, and the Springer chapter is not open access. Nothing is held, so
the card carries no license key and records no term. Belk–Bleak cite the paper
as their reference [21] ("Mathematical Foundations of Computer Science (2008),
419–430, Springer") and restate its Turing-machine periodicity theorem as
their Theorem 2.4
([[belk_bleak_2017_undecidability_torsion_brin_thompson_2v/_index|held and
claims checked there]]).

## Digest and reading status

The abstract, as read on the HAL record, claims three results, recorded here
as claims and not as read statements. (1) Periodicity, which the abstract
glosses as "always eventually returning back to the starting configuration"
(quoted from the abstract as read on the HAL record, 2026-10-06), is
undecidable for reversible counter machines, for reversible Turing machines
and for reversible one-dimensional cellular automata. (2) Immortality, the
existence of a configuration whose computation never halts, is undecidable
for the same three classes. (3) Whether a (not necessarily reversible)
moving-tape Turing machine has a periodic orbit is undecidable. Belk–Bleak's
restatement of (1) for Turing machines reads it as uniform periodicity
(some power of the transition bijection is the identity) for complete
reversible machines; this card does not confirm that the body states it in
that form, since the body is unread.

What must be pinned from the body, for the consumer below. (i) For counter
machines, whether periodicity is the pointwise property over all of Q × N^k
(every configuration lies on a finite cycle), the uniform property (one period
for every configuration, which differs from the pointwise notion on the
non-compact space N^k), or a property restricted to reachable or well-formed
configurations. (ii) The machine model: the number of counters, the
instruction format, and whether the machines are complete (every
configuration has a successor) and bijective on the configuration space.
(iii) Whether the proof gives Π^0_2-hardness or only undecidability. (iv) The
exact form of the immortality theorem for reversible counter machines and
Turing machines, for the census question on the lead below.

**Read status: unread.** Only the abstract was read, on the HAL record (its
metadata interface, re-read on 2026-10-07) on
2026-10-06. No statement of the paper is consumed at claims-checked grade; a
consumer relying on the counter-machine periodicity theorem is blocked on
this card until the body is read and (i)–(iv) are recorded here.

**Bears on.**
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/_index|The
ct_cycle_finiteness_fence lead reduces reversible counter-machine
periodicity to Kourovka 21.74 (b), the question whether an element of Kohl's
class-transposition group has only finite cycles; the counter-machine
periodicity theorem is its one pinned premise, and the lead is blocked on this
card's unread body]].
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/immortality_tradition_citations/_index|The
immortality_tradition_citations lead cites this paper as the modern edge of
the mortality tradition, undecidability of immortality pushed into reversible
machines and one-dimensional cellular automata, and names it as the technique
inventory a census extension would consult first]]; that lead's acquisition
row is this card, held without a file.
