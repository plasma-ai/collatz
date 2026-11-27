---
name: theory/models_computation/L5121_xor_fold_integer_obstruction/_proof
title: "Parity words defeating every nonidentity XOR window"
desc: "Three eventually periodic itineraries give the obstruction for all widths by their residues modulo four."
tags: []
sources: []
created: 2026-10-26T08:11:11Z
updated: 2026-10-26T08:11:11Z
---

# Parity words defeating every nonidentity XOR window

Write (w)^infinity for the periodic repetition of the finite bit word w.
The itinerary of 1 is (10)^infinity. When k is even, every width-k
window contains k/2 ones. Its XOR output is therefore constant zero if
k=0 modulo 4 and constant one if k=2 modulo 4. The realizations are
respectively 0 and -1: they are the fixed points of the even and odd
shortcut branches. Both fail positive-integer membership.

For k=4t+3 with t>=0, the itinerary of 4 is 00(10)^infinity. Summing
each window modulo two gives 11(01)^infinity. The tail (01)^infinity
starts at 2. Undoing the two initial odd branches by y -> (2y-1)/3
gives first 1 and then 1/3. Thus H_k(4)=1/3.

For k=4t+1 with t>=1, the itinerary of 8 is 000(10)^infinity. Its
window XOR is 100(10)^infinity. The tail starts at 1; undo the two
zero branches to get 2 and 4, and the initial odd branch to get 7/3.
Thus H_k(8)=7/3.

These cases cover every k>1. The inverse branches are taken in the
odd-denominator rationals, where their parity itineraries are well-defined.
The failed division by 3 is the exact point at which ordinary integer
membership is lost. No assumption about arbitrary integer trajectories
or the existence of a nontrivial integer cycle is used.
