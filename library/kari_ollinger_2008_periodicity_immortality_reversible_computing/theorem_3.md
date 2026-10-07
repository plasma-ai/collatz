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
created: 2026-10-07T00:00:00Z
updated: 2026-10-07T00:00:00Z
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
proof sketch were read on page 5 of the held preprint on 2026-10-07, with
Theorem 1, its remark and the appendix proof of Theorem 1 (pages 4 and 14).
The sketch: let M = (S, 2, T) be a 2-RCM whose reverse is mortal, so that M
has no periodic configuration; by the remark after Theorem 1 the machines of
that theorem's proof can be given a mortal reverse, so it is enough to
construct a complete 2-RCM M' that is periodic iff M is mortal. M' has state
set S × {+, −}, the state (s, +) running M forwards from s and (s, −)
running it backwards; at a halting configuration the direction is switched.
If M and its reverse are mortal, every orbit of M' sweeps a finite orbit
segment of M back and forth and returns; if some configuration of M never
halts, its forward copy in M' never returns. Mortality of the 2-RCM is
undecidable by Theorem 1, whose appendix proof (page 14) builds from a
two-counter machine and an initial state a four-counter machine that is
mortal iff the machine halts from (s_0, 0, 0), then makes it reversible and
two-counter by Morita's techniques, which preserve mortality. Morita's
conversion and Hooper's theorem are cited and not held; nothing was verified
here.

What the proof gives beyond its statement, the corpus's own reading
(author-recorded): the constructed instances are complete 2-RCMs, periodic
exactly when the given two-counter machine halts from its initial
configuration, so periodicity of complete 2-RCMs is Σ^0_1-hard under
many-one reduction from the halting problem; no Π^0_2-hardness is shown, and
the property itself is Π^0_2. A periodic machine is a bijection of its
configuration space, and whether a given complete 2-RCM is a bijection is a
finite check on its table (every state and zero pattern has an instruction
in the table and in the reversed table), so periodicity stays undecidable
when restricted to complete bijective 2-RCMs: a machine failing the check is
not periodic, and the rest are the restricted instances.

Role in the corpus: the source theorem of
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/_index|the
ct_cycle_finiteness_fence lead, which proposes to compile a complete
bijective reversible two-counter machine into a permutation of Z inside
Kohl's group CT_{2,3}(Z) whose cycles are copies of the machine's orbits, so
that this theorem would make Kourovka 21.74 (b), "only finite cycles",
undecidable there]]; the lead's gap G1 asked for the pointwise reading, the
model and the hardness, which are the three paragraphs above. The
Turing-machine form, Theorem 8, is on
[[kari_ollinger_2008_periodicity_immortality_reversible_computing/theorem_8|its
own page]].
