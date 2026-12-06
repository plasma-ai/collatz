---
name: kari_ollinger_2008_periodicity_immortality_reversible_computing/theorem_3
title: "Theorem 3: periodicity of reversible two-counter machines is undecidable"
desc: |
  No algorithm decides whether a given reversible two-counter machine is
  periodic, every configuration of S × N^2 returning to itself. Proved by
  turning a reversible two-counter machine with mortal reverse into a
  complete one that runs it forwards and backwards, periodic iff the given
  machine is mortal, mortality being undecidable (Theorem 1). Page 5; proof
  sketch read, not verified.
tags: []
sources: []
created: 2026-10-07T02:02:46Z
updated: 2026-11-05T19:33:37Z
---

# Theorem 3: periodicity of reversible two-counter machines is undecidable

[[kari_ollinger_2008_periodicity_immortality_reversible_computing/_index|Source digest]]

***

## Conventions and statement

A k-counter machine (S, k, T) (page 3) has finitely many states and a
transition table T ⊆ S × {0, +}^k × Z_k × {−, 0, +} × S: the instruction
(s, u, i, φ, t) applies to the configuration (s, v), v ∈ N^k with N
including 0, exactly when the zero pattern of v is u, and leads to state t
with counter i changed by φ; no instruction decrements a counter its pattern
reads as zero. The machine is deterministic when at most one instruction
applies to any configuration, and reversible (a k-RCM) when its reverse
machine, whose table consists of the reversed instructions (page 4), is
deterministic too. It is complete when every configuration has a successor.
A complete machine is periodic when every configuration (s, v) ∈ S × N^k
returns to itself after some positive number of steps, and uniformly
periodic when one number of steps returns every configuration (page 2);
Example 1 (page 4) separates the two for counter machines, and Theorem 4
(page 5) decides the uniform property.

Theorem 3 (page 5): it is undecidable whether a given 2-RCM is periodic.

## Proof and role

**Read status: claims checked; proof not verified.** The statement and the
proof sketch were read on page 5 of the preprint, with
Theorem 1, its remark and the appendix proof of Theorem 1 (pages 4 and 14).
The sketch: let M = (S, 2, T) be a 2-RCM whose reverse is mortal, so that M
has no periodic configuration; by the remark after Theorem 1 the machines of
that theorem's proof can be given a mortal reverse, so it is enough to
construct a complete 2-RCM M' that is periodic iff M is mortal. M' has state
set S × {+, −}, the state (s, +) running M forwards from s and (s, −)
running it backwards; at a halting configuration the direction is switched.
The sketch stops there; the two directions, as the corpus reads them: if M
and its reverse are mortal, every orbit of M' sweeps a finite orbit segment
of M back and forth and returns, and if some configuration of M never halts,
its forward copy in M' never returns. Mortality of the 2-RCM is
undecidable by Theorem 1, whose appendix proof (page 14) builds from a
two-counter machine and an initial state a four-counter machine that is
mortal iff the machine halts from (s_0, 0, 0), then makes it reversible and
two-counter by Morita's techniques, which preserve mortality. Morita's
paper is carded, but
[[morita_1996_reversible_two_counter_machine/_index|its card]] finds that its
simulation theorems (Theorems 3.1 and 4.1, pages 308 and 313) relate only
halting runs from designated start configurations and state no preservation of
mortality, so this step rests on properties of Morita's constructions that
the print does not record. Hooper's theorem is cited only by the main-text
sketch, the appendix proof resting on Minsky's halting result instead, and
is not held; nothing was verified here.

What the proof gives beyond its statement, the corpus's own reading
(author-recorded): the constructed instances are complete 2-RCMs, periodic
exactly when the given two-counter machine halts from its initial
configuration, so periodicity of complete 2-RCMs is Σ^0_1-hard under
many-one reduction from the halting problem; no Π^0_2-hardness is shown, and
the property itself is Π^0_2. A periodic machine is a bijection of its
configuration space, and whether a given complete 2-RCM is a bijection is a
finite check on its table: it is injective, its reverse being deterministic,
and it is surjective iff the images of its instructions cover S × N^2, which
is decided over S × {0, 1, ≥2}^2, since whether a configuration has a
predecessor depends only on its state and on whether each counter is 0, 1 or
at least 2 (an increment from pattern 0 lands on 1, an increment from + on at
least 2, a decrement from + on every value, a zero change keeps the pattern);
equivalently, its reverse is complete and every increment (s, u, i, +, t) has
its partner (s, u′, i, +, t), u′ differing from u only at i. Completeness of
the reverse alone is not enough: the reverse of an increment is the decrement
(t, u′, i, −, s) with u′(i) = + (page 4), which applies at every positive
value of counter i, while the increment from pattern 0 lands only on 1. So
periodicity stays undecidable when restricted to complete bijective 2-RCMs: a
machine failing the check is not periodic, and the rest are the restricted
instances.

Role in the corpus: the source theorem of
[[../wiki/theory/models_computation/L977_ct_cycle_finiteness_undecidable/_index|L977
(i), which compiles every complete reversible two-counter machine into a word
in class transpositions with {2,3}-smooth moduli that has only finite cycles
exactly when the machine is periodic, so that Kourovka 21.74 (b), "only
finite cycles", is undecidable]]; L977 consumes the theorem at this page's
grade, claims checked. It was first pinned for
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/_index|the
ct_cycle_finiteness_fence lead, closed by L977, whose route needed the
complete bijective restriction above]]; the lead's gap G1 asked for the
pointwise reading, the model and the hardness, which are the three paragraphs
above. The
Turing-machine form, Theorem 8, is on
[[kari_ollinger_2008_periodicity_immortality_reversible_computing/theorem_8|its
own page]].
