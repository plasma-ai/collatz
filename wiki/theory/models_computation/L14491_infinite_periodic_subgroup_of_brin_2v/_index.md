---
name: theory/models_computation/L14491_infinite_periodic_subgroup_of_brin_2v
desc: |
  Three involutions in Brin's 2V generate an infinite group
  in which every element has finite order. A reversible
  machine and a local color test realize a ternary tree action
  on uncut lines. A uniform bound at the cuts handles all
  binary streams, including those encoding invalid colors.
tags: []
sources: []
id: L14491
statement: |
  For each integer n>=2 the Brin-Thompson group nV contains
  three involutions a,b,c generating an infinite subgroup G
  such that every element of G has finite order. Here nV acts
  on n binary streams by coordinatewise prefix replacement on
  a finite partition into products of prefix cylinders. The
  example already acts on two coordinates. Thus nV fails
  torsion local finiteness for n>=2. [map: binary prefix replacement on the Cantor square]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T06:28:49Z
updated: 2026-12-23T07:42:06Z
---

# theory/models_computation/L14491_infinite_periodic_subgroup_of_brin_2v

[[theory/models_computation/_index|..]]

[[theory/models_computation/L14491_infinite_periodic_subgroup_of_brin_2v/_proof|_proof]]: A weighted reversible machine gives a ternary coordinate.
Its finite color words transfer the relations of an infinite
periodic tree group away from the cuts. Bounded endpoint sets
give a common power on all remaining components.

[[theory/models_computation/L14491_infinite_periodic_subgroup_of_brin_2v/evidence/_index|evidence/]]: Check the machine, the two rectangle partitions, local
translations, tree relations and an eight-point component.

***

**Three involutions in Brin's $2V$ generate an infinite periodic group.**

## Statement

For every integer $n\ge2$, let $nV$ act on $n$ binary streams
by replacing prefixes coordinatewise on a finite partition into
products of prefix cylinders. There exist involutions $a,b,c$ in
$nV$ such that $\langle a,b,c\rangle$ is infinite and every
word in the generators has finite order. Two coordinates suffice.

## What it says

This contradicts the assertion of torsion local finiteness for
$n\ge2$ in Theorems 1.1 and 3.11 of Kojima and Sheng,
[On subgroups of Brin-Thompson groups, version 3](https://arxiv.org/pdf/2603.18410v3#page=1).
A group is torsion locally finite if every finitely generated
periodic subgroup is finite.

## What it does not give

The construction requires two streams. It does not decide
whether every finitely generated periodic subgroup of
the class transposition group $\mathrm{CT}(\mathbb Z)$ is
finite when arbitrary moduli are allowed. The dyadic example in
[[theory/models_computation/L14480_three_order_three_words_in_dyadic_class_transpositions/_index|L14480]]
contains an element of infinite order, although the two
specified generators and their product all have order three.
For the group constructed here, restriction to the valid tapes
has a nontrivial kernel. Section 7 of the [proof](_proof.md)
exhibits a word in it.

## What was on file and what is new

A three-word order test can fail even for a group containing
elements of infinite order. Here a single exponent for each word
works on the entire square. The two mechanisms are an exact
three-step simulation after insertion of a zero and a bound on
the number of points close to a deleted edge in each component.

The construction uses the
[SMART transition rules](https://www.univ-orleans.fr/lifo/membres/Nicolas.Ollinger/talks/2013/06/smart.pdf#page=15)
of Cassaigne, Ollinger and Torres-Avilés, with a choice of
durations. Compare
[[../library/belk_bleak_2017_undecidability_torsion_brin_thompson_2v/theorem_1_1|Belk and Bleak on reversible machines in the Cantor square]]
and [Matte Bon on actions associated to subshifts](https://arxiv.org/abs/1408.0762).
The ternary tree recursion and the argument at deleted edges
adapt earlier working notes on periodic groups.

**The search behind "new".** The corpus and proposed additions
were checked for periodic subgroups, torsion local finiteness,
Brin-Thompson groups, class transpositions and reversible machines.
The comparison concerns those records. It makes no priority claim.

## Standing

Proved at tier 0. The machine, coloration and action come from
working notes on periodic subgroups. The derivation here includes
the insertion calculation for both directions, a realization of
each finite word by positive integers and the finite-order proof
on every component. Separate readers checked the machine and
the periodic group argument. A further reader checked the two
parts together. Their models and independence from the writers
are unrecorded. An independent mathematical reader (Codex, GPT
family) checked the statement, proof and finite counts on this card.
The [finite checks](evidence/_index.md) derive
the tables from the tick rules. There is no formal proof.

**Dependency roles.** No external theorem is needed. The
preprint supplies the assertion tested. The tables, induction
and prefix maps specify the entire construction.

## How to verify

Check the two displacement tables and the color translation in
Sections 2 to 4. In Section 5 first derive finite order on the
tree. Fix a word before bounding its effect at every cut. In
Section 6 check that the two untouched suffixes start at the same
bits on both sides of each prefix substitution.

## Roadmap

An adaptation to $\mathrm{CT}(\mathbb Z)$ would need a way
to store and move both sides of the tape in one coordinate.
