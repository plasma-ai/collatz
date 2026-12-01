---
name: roosendaal_2026_delay_records
title: "Roosendaal (2026): tables of delay, class and gamma records"
desc: |
  Web tables of a distributed exhaustive search on the 3x + 1 problem: 149 confirmed delay records of the ordinary map, the last near 4.66 x 10^19, the class records, and the records of completeness and gamma. No paper and no verification record; no file held.
tags: []
sources: []
license: unstated
created: 2026-12-01T11:19:04Z
updated: 2026-12-01T11:52:32Z
---

# Roosendaal (2026): tables of delay, class and gamma records

[[_index|..]]

***

Eric Roosendaal, *On the 3x + 1 problem*, web pages at <http://www.ericr.nl/wondrous/>. The index page states that it was last modified on September 28 2026. This card reads four pages as they stood on 2026-12-01: the index page, the page of delay records (`delrecs.html`) with the list of numbers it loads, the page of class records (`classrec.html`), and the page of completeness and gamma records (`comprecs.html`). The tables change as the search advances, so a figure quoted from them needs its reading date.

**Read status: claims checked** for the definitions and for what the tables say of themselves, as listed below. The search behind the tables is not audited here, and the pages give no verification record for it.

## Definitions

The pages use the ordinary map: `n/2` for even n and `3n + 1` for odd n.

- The **delay** `D(N)` is the number of steps to the first 1. `E(N)` and `O(N)` are the numbers of even and odd terms before it, so `D = E + O`. `E(N)` is the total stopping time of the shortcut map.
- A **delay record** is a number whose delay exceeds the delay of every smaller number.
- A **class record** is the least number with a given delay.
- **Gamma** is `E(N) / ln N`, and **completeness** is `O(N) / E(N)`; a record of either exceeds the value at every smaller number.

## What the tables state

- **Delay records.** The page lists 149 delay records and calls them "all currently known and confirmed delay records". It says that a record is confirmed "when all smaller numbers have been checked and found to have a lower Delay", that the records up to number 106 (51,173,735,510,107) were published by Leavens and Vermeulen in 1992, and that the others were found or confirmed by the distributed project. The last two records are 28,019,077,177,231,758,495 and 46,645,791,847,966,786,687.
- **Class records.** The page states that it lists all class records up to `4.85 x 10^19`; the index page says that all class records up to delay 2368 are known as of July 2026.
- **Gamma records.** The page lists 16 confirmed records, the last being 104,899,295,810,901,231 with gamma 35.823841, and three larger candidates that are not known to be records, the largest gamma among them 36.716918 at 7,219,136,416,377,236,271,195.

## What the corpus recomputed

On 2026-12-01 the table of delay records was read in full, and three things were computed from it. Every one of the 149 delays was recomputed; the last is 2480 and the one before it 2456. The delay records below `2^22` found by direct search were exactly the listed ones. And the bound that the table gives on the number of odd terms of a start, at each bit length, was found to be attained at every bit length from 26 to 40 by an exhaustive computation of the corpus's own. The table is not held, so these checks are not repeated by any program of the corpus.

[[../wiki/research/g1_tower/power_saving_count_l13523/_index|The census of the count of L13523]] cites 26 of the records as figures: the last record below `2^b` for each b from 41 to 65, and the last record of the table. Its evidence recomputes their delays and derives its bounds from them. Completeness of the table above `2^40` is not checked anywhere in the corpus.

## Quotations in held papers

- [[rozier_terracol_2026_paradoxical_behavior/_index|Rozier and Terracol]] quote the highest delay of the table as 2456, at a number slightly above `2.8 x 10^19`, from a reading on 21 March 2025. The table has one more record now.
- [[kontorovich_lagarias_2009_stochastic_models/_index|Kontorovich and Lagarias]] print the gamma records in their Table 1, with 15 confirmed and four candidates. The first of those candidates is now the sixteenth confirmed record.
- [[barina_2020_convergence_verification/_index|Barina's verification]] describes the project as one that computes delays, in contrast to its own test of descent.

## What it does not give

The tables are the output of one volunteer search. A bound drawn from them, such as "every start below the last record has delay at most 2456", is conditional on their completeness. They are not a proof and carry no independent check.

No rights notice was found on the four pages (read 2026-12-01). No file of this source is held: no license on record permits its redistribution, and the card cites the pages it names above.
