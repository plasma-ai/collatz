---
name: theory/g1_tower/L12597_literal_tropical_ties/_proof
title: "Literal determinants can have tied or cancelling minima — proof"
desc: |
  Exact literal contact matrices separate determinant valuation equality from uniqueness and exhibit cancellation of the leading tropical terms.
tags: []
sources: []
created: 2026-10-30T12:15:00Z
updated: 2026-10-30T12:15:00Z
---

# Literal determinants can have tied or cancelling minima — proof

***

For the first prefix, one plus its partial sums is
`2,4,16,64,512,1024`, verifying the entire finite literal law. The matrix is

    [[48,12,2],
     [448,48,12],
     [512,448,48]].

Its six permutation valuations are12,12,12,13,13,14, and its signed
determinant is20480=5*2^12. Thus equality of determinant and tropical
valuation need not imply uniqueness.

For the ordinary positive start27, the literal through index13 is
`(0,0,1,0,0,0,0,2,4,0,8,0,0,16)`. At m7 its matrix is

    [[0,0,0,0,1,0],
     [2,0,0,0,0,1],
     [4,2,0,0,0,0],
     [0,4,2,0,0,0],
     [8,0,4,2,0,0],
     [0,8,0,4,2,0]].

Exactly two nonzero permutation products have least valuation7. Their
leading terms cancel; the determinant is512 and has valuation9. Direct
integer determinant and complete permutation enumeration are reproduced by
the shared evidence, with the ordinary orbit prefix reconstructed.

These controls refute the two stated shortcuts. They do not refute cofinal
normality at H1 pd endpoints, because no infinite H1 endpoint hypothesis is
claimed for either finite control.
