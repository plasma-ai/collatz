---
name: kari_ollinger_2008_periodicity_immortality_reversible_computing/theorem_6
title: "Theorem 6: a periodic configuration is undecidable for complete reversible three-counter machines"
desc: |
  No algorithm decides whether a given complete reversible three-counter
  machine has a periodic configuration, nor whether a given, not necessarily
  complete, reversible two-counter machine has one. Proof: a reversible
  two-counter machine without periodic configurations runs forwards and
  backwards between two marked states, with a third counter counting every
  direction switch outside them, so a cycle exists iff one marked state
  reaches the other. Pages 5–6; proof sketch read, not verified.
tags: []
sources: []
created: 2026-10-07T02:02:46Z
updated: 2026-11-05T19:33:37Z
---

# Theorem 6: a periodic configuration is undecidable for complete reversible three-counter machines

[[kari_ollinger_2008_periodicity_immortality_reversible_computing/_index|Source digest]]

***

## Conventions and statement

Counter machines, determinism, reversibility and completeness are as on
[[kari_ollinger_2008_periodicity_immortality_reversible_computing/theorem_3|the
Theorem 3 page]] (pages 3–4). A configuration is periodic when it returns to
itself after some positive number of steps; the question here is whether at
least one periodic configuration exists, not whether all do. Theorem 5 (page
5), cited to Blondel, Cassaigne and Nichitiu, states the case without
reversibility: it is undecidable whether a given complete deterministic
two-counter machine admits a periodic configuration.

Theorem 6 (page 5): it is undecidable whether a given complete 3-RCM admits a
periodic configuration, and it is undecidable whether a given, not
necessarily complete, 2-RCM admits a periodic configuration. Conjecture 1
(page 6) asks the same for complete 2-RCM: the two-counter machine the proof
produces is not complete, and the authors expect but have not worked out a
complete one.

## Proof and role

**Read status: claims checked; proof not verified.** The statement and the
proof sketch were read on pages 5–6 of the preprint. The
sketch: Morita's construction shows that for a given 2-RCM M = (S, 2, T)
without periodic configurations and two given states s_1, s_2 it is
undecidable whether (s_1, n_1, m_1) reaches (s_2, n_2, m_2) for some counter
values; removing the transitions out of s_2 and into s_1 makes the
s_1-configurations halting for the reverse and the s_2-configurations halting
for M. The 3-RCM M' = (S × {+, −}, 3, T') simulates M forwards in the states
(s, +) and backwards in the states (s, −) on counters 1 and 2, switches
direction at halting configurations, and increments counter 3 at each switch
except in the states s_1 and s_2. M' is reversible and complete, and since M
has no periodic configurations the only periodic configurations of M' are
those on which M is simulated back and forth between s_1 and s_2, which exist
iff s_1 reaches s_2. Morita's construction then converts the three-counter
machine into a 2-RCM preserving periodic orbits, but not completeness.
Morita's paper is carded, but
[[morita_1996_reversible_two_counter_machine/_index|its card]] finds that it
states neither the undecidability of reachability nor a conversion that
preserves periodic orbits: its theorems relate only halting runs from
designated start configurations, so both steps rest on properties of Morita's
constructions that the print does not record. Nothing was verified here.

Read beside the statement, the corpus's own observations (author-recorded):
the periodic configuration exists iff a reachability condition holds, so the
problem is Σ^0_1-hard as the proof reads; and M' is not surjective, since a
configuration that can be entered only by a direction switch that
incremented counter 3 has no predecessor when its counter 3 is zero, so M'
is a complete injective transformation of its configuration space and not a
bijection.

Role in the corpus: the source theorem of
[[../wiki/theory/models_computation/L977_ct_cycle_finiteness_undecidable/_index|L977
(ii), which compiles every complete reversible three-counter machine, through
the odd payload 2x + 1 and two interleaved copies, into a word in class
transpositions with {2,3,5,7}-smooth moduli that has a finite cycle exactly
when the machine has a periodic configuration, so that Kourovka 21.74 (c),
"no finite cycle", is undecidable]]; the two copies absorb the
predecessor-less configurations noted above, so no bijective completion is
needed, and L977 consumes the theorem at this page's grade, claims checked.
It is the source that
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/_index|the
ct_cycle_finiteness_fence lead's gap G2 lacked]], whose route asked for that
completion; the proof's direction-switch simulation with a counter counting
the switches is the shape of the construction that gap describes.
