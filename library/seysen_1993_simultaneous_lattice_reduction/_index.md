---
name: seysen_1993_simultaneous_lattice_reduction
title: "Seysen (1993): Simultaneous reduction of a lattice basis and its reciprocal basis"
desc: "Published simultaneous reduction bounds a lattice basis and its reciprocal basis; statement checked, proof not independently audited."
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: 2026-12-04T02:17:36Z
---

# Seysen (1993): Simultaneous reduction of a lattice basis and its reciprocal basis

[[_index|..]]

***

## Source and access

M. Seysen, *Simultaneous reduction of a lattice basis and its reciprocal
basis*, Combinatorica 13 (1993), 363-376,
[publisher record and abstract](https://link.springer.com/article/10.1007/BF01202355).
No file of this source is held. The publisher abstract states the
simultaneous reduction bound. The theorem statement is also checked
in Theorem 3 and section 2.6.2 of Bennett, Dadush and Stephens-Davidowitz,
*On the Lattice Distortion Problem*, ESA 2016,
[published text](https://drops.dagstuhl.de/storage/00lipics/lipics-vol057-esa2016/LIPIcs.ESA.2016.9/LIPIcs.ESA.2016.9.pdf).
This is statement-level reading of a published result; the 1993 proof
has not been independently audited here.

## Imported result and use

For every Euclidean lattice of rank r>=2, there is a basis b_i with
reciprocal basis b_i* for which max_i ||b_i|| ||b_i*|| is at most
exp(C(log r)^2), with a universal constant C. Rank 1 has product 1.
The theorem concerns the intrinsic Euclidean metric; it places no
integrality requirement on ambient coordinates.

[[../wiki/theory/g1_tower/L10584_directional_constant_price/_index|The directional constant-price argument]]
uses this basis theorem after proving its two inequalities for an
arbitrary basis. The application leaves its source-specific dual span
bound open and makes no fixed-tape exclusion claim.
