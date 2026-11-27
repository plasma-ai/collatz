---
name: theory/g1_tower/L12398_six_grade_wall_acquisition/_refutation
desc: Six grades above a zero-wall length need not contain a rank-two literal image.
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g1_tower/L12398_six_grade_wall_acquisition/_refutation

***

Take the positive integer

    x0=1842465836764186794292516158016124373623671738328078026165286088872886936913790040296352545258658209233663062765858369535.

For its literal shortcut source, c_32 through c_50 are zero and c_51
is nonzero. Thus k=32,d=19,N=k+d+2=53, and k>=d. The complete
integral lattices K(n,53) have rank zero for each n=20,21,22,23,24,25.
Their images therefore have rank zero, contradicting the claimed
existence of a rank-two image among those six grades.

The retained source is the integer source_realizer in the neighboring
direct_confluence/evidence/assets/block_phases.json. The
complete-class evidence entry point reconstructs its orbit and every
convolution row, verifies the zero interval and reset, and checks the
saturated integer kernels by exact HNF and Smith invariants. It locates
the first rank-two image at grade28, illustrating why adaptive grade
selection remains possible. No equation-counting or generic-rank
assumption is used.

**Verification record.** Author-recorded finite refutation. This disproves
the stated universal six-grade acquisition rule. It is not an H1
counterexample, an asymptotic obstruction, or a bound on the price of
an adaptively chosen full contact.
