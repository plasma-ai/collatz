---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/window_obstructions
title: "Aligned windows and the crossing-free closing gap"
desc: "Exact whole-window divisibility, refuted size repairs, a surviving gcd identity and the open ordinary lattice bound."
tags: []
sources: []
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:10:00Z
---

# Aligned windows and the crossing-free closing gap

***

The crossing-free branch of the global shifted-gcd bound remains open. Circle order supplies a balanced word after height normalization, but the forcing depends on those heights. The unrestricted aligned-window size repairs below are false. Their counterexamples have r>1, leaving any theorem that genuinely uses r<1 undecided.

## The full defect and its failed decomposition

Write B=2^delta, M=B-1, e_i=1+delta*k_i, D=2^E-3^K>0,
x_i=W_i/D and T_i=(W_i+D)/(2M). Put h_i=floor(log_B x_i). For circle-adjacent phases s,t let h0=min(h_s,h_t) and

    A=B^(h_t-h0), C=B^(h_s-h0), J=A T_s-C T_t.

The wrapping edge can also use h_t-1. Let P_s(j)=sum_(v<j)k_(s+v) and t_i=(B^k_i-1)/M. The exact expansion is

    J=sum_(j=0)^(K-1) 3^(K-1-j)2^j
      [A B^P_s(j)t_(s+j)-C B^P_t(j)t_(t+j)].

The full J is divisible by tau=gcd(D,T_0). Individual terms need not be. At delta=2, k=(1,0,1,0,1,0,0,0,0,0), D=6487 and tau=13, the adjacent pair s=9,t=6 has heights 3,2. Its j=1 term is 13122=5 modulo 13. Substituting k=b+h-h_next does not turn those terms into separately divisible balanced-word defects.

This control is crossing-free and has minimum 6605/499>1. A second useful control is delta=3,

    k=(1,0,0,1,0,0,0,1,0,0,0,0,1,0,0,0,0,0,0),
    D=985222181, tau=437, d=2254513.

Here an individual term 181398528 is 265 modulo 437. Its least aligned stripped core 34523 does pass D/7, illustrating why the full-defect repair survives some tests despite the false termwise premise.

## Single and double defect repairs

Because tau is prime to six, every nonzero stripped core of J is still divisible by tau. A small core at most D/M would therefore give tau<=D/M and exclude a failure at that word. On the retained 360 crossing-free test words the single-core bound passes; 23 have nonunit tau and individual-term failures. This is a finite first test, not evidence for a universal bound.

[[theory/g0_cycles/shifted_gcd/L2756_aligned_window_supplier/_index|The aligned-window supplier is refuted]] by exact closed words. A primitive 41-phase crossing-free cycle has

    D=420491770248316829,
    min core23(J)=236487613661486539>D/3.

The two-core repair succeeds there. The 15601-phase union witness is also crossing-free, with height range 35 and tau=1, and refutes that repair too. Its 5677 distinct aligned cores have no small point or stripped pair difference. The proof uses a complete residue and ordinary-window cover, with 21056 exceptional comparisons, rather than a bounded rank sample. The same word disproves the specific height guess range(h)<=ceil(log_B K)+1, whose proposed right side is eight.

No failure-cell example appears here: both words have d=D>M. The counterexamples do not prove that alignment is useless when r<1 and shared ordinary integrality are added.

## The gcd repair that survives

Suppose the normalized word b_i=k_i-h_i+h_(i+1) is binary with 0<sum b_i<K, as supplied by [[theory/g0_cycles/shifted_gcd/L2750_crossing_free_rotation/_index|the no-crossing rotation result]]. For all nonwrapping-normalized adjacent defects, including the ordinary choice at the last circle edge,

    gcd(D, all J)=tau.

Indeed if Q divides D and all J, two is a unit modulo Q. Connected circle adjacency forces T_i B^(-h_i)=c modulo Q for one common residue c. Reducing the cyclic recurrence modulo Q gives

    2 B^b_i c=3c.

Some b_i is zero because sum b_i<K, so c=0. Thus Q divides all T_i and hence gcd(D,T_0)=tau. Reverse divisibility is immediate. This recovers the original content; it provides no upper bound for it. Treating the gcd identity as a bound merely repeats the open denominator question.

## Other exact first tests

For fixed K and m=sum k_i, the floor-coded word maximizes the minimum rational cycle value among the compared words. To see the needed inequality, rotate an arbitrary word at a maximum of the periodic discrepancy P_j-jm/K. Every rotated prefix then obeys P_j<=floor(jm/K). Termwise comparison in the positive W sum gives a phase value at most the initial value of the floor-coded cycle. Every rotation of that floor-coded word has prefix sums at least floor(jm/K), so its initial value is its minimum. Consequently

    min_i x_i <= min_i x_i(floor-coded word).

The 360 retained words satisfy this, strictly in 329 cases. The comparison holds without crossing-freeness and gives no bound for tau. The missing content-to-size bridge is open.

A fixed-d, large-delta test of the full cyclic block bound gives the necessary condition

    b F > 2^(delta+1)(2^delta-1)/d,
    F=(1-3^K/2^E)^(-1),

where b is the number of descent blocks. This follows from L2732's bound rho<bF*2^(-L-1), rho=(2^delta-1)/d, and the run L>=delta. There is no established upper bound uniform in b or in the near-neutral factor F. The large descent by itself therefore does not exclude a cycle.

The remaining crossing-free obligation is to use r<1 and the one shared ordinary lattice in the exact equation

    B^b_i V_(i+1)=(3/2)V_i+r/(4B^h_i).

Dropping the height-dependent term or appealing only to circle order does not supply it. The retained window failures explain why a new arithmetic estimate is required; they do not close the branch.
