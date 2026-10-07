---
name: lyons_peres_2016_probability_trees_networks
title: "Lyons–Peres (2016): Probability on Trees and Networks"
desc: |
  Lyons and Peres: branching, cutsets, electrical networks, and random walks on trees.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-10-07T13:04:15Z
---

# Lyons–Peres (2016): Probability on Trees and Networks

[[_index|..]]

***

## Source

Russell Lyons and Yuval Peres, *Probability on Trees and Networks*, Cambridge
Series in Statistical and Probabilistic Mathematics 42, Cambridge University
Press, 2016. Inspected online version: **8 November 2016**, 716 PDF pages;
ISBN 9781107160156. [Author book site](https://rdlyons.pages.iu.edu/prbtree/)
provides access and distinguishes versions.

No PDF is bundled. The copyright leaf reserves reproduction permission to
Cambridge University Press; no public-repository redistribution grant was
established.

## Read status

**unread** for result consumption: no theorem is imported or consumed. The title,
copyright leaf, contents, introductory branching/electrical-network discussion
(pp. 5-7), and p. 80 were surveyed. Theorem 3.5 and its neighboring definitions
were inspected as orientation, without auditing their supporting development.
The chapter route below does not imply a complete reading or proof verification.

## Digest

The book relates geometry of an infinite graph to probability through flows,
conductances, random walks, and percolation. Its particularly useful lesson for
inverse-orbit investigations is that counting vertices at a given depth does not
by itself describe how branches survive through all depths. Cutsets and flows
record the compatibility between levels that a raw growth count can overlook.
The branching-number discussion offers a language for this distinction before
one introduces any random selection of edges.

Begin with Chapter 1 for the geometric questions, then Chapter 2 for the precise
electrical-network and random-walk dictionary. Chapter 3, especially Sections 3.1
and 3.2, develops flows, cutsets, and branching number; the discussion culminating
on p. 80 connects this quantity to biased walks on a locally finite infinite tree.
Chapter 5 is a subsequent route for first- and second-moment arguments and
percolation, while Chapter 6 treats isoperimetric estimates. These routes indicate
where to check an eventual imported statement, not a warrant to use an entire
chapter as established input.

For Collatz, one can first specify a rooted predecessor tree, including its map
convention and treatment of cycles, and attach weights representing arithmetic
cost or an explicitly chosen sampling rule. Cutset estimates might then distinguish
many short predecessors from sustained branching, and finite-energy flows could
organize a network question that finite-depth enumeration alone leaves unresolved.
The construction must retain congruence restrictions and specify whether vertices
are integers or symbolic histories. A random walk on that tree is an additional
object: recurrence of that walk does not establish forward convergence of all
integers. Nor does independent percolation model arithmetic admissibility without
a proof of the required independence or comparison. The missing bridge is between
the chosen network observable and a universal statement about deterministic
Collatz trajectories.
