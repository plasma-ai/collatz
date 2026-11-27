---
name: theory/g1_tower/L1453_pd_exit_mass_uniformity/_proof
desc: |
  Proof of L1453: Present-dominated runs occupy more than two fifths between their exits.
  A restricted linear term-count loss would exclude H1; all-times density fails.
tags: []
sources: []
created: 2026-10-24T21:10:00Z
updated: 2026-10-24T21:10:00Z
---

# theory/g1_tower/L1453_pd_exit_mass_uniformity/_proof

***

Use the notation of L577: a_t=v2(x_t+1), B_t=3a_t-2t, and pd means
B_t=max_(s>=t)B_s. An anchor c of depth d has exit e=c+d and clearance
Q_c=max(0,max_(anchors r>e)(3d_r-2(r-e))). L577 proves recurrence of
pd anchors, attainment of the future maximum, and H1 iff Q_c tends to
infinity along pd anchors. H1 means that for every V, all sufficiently
late pd times have depth greater than V; mere unboundedness is insufficient.

## Exit endpoints

Take a late pd anchor c_i with Q_i>0. At its exit the future maximizing
score is strictly greater than the even exit's score. Let c' be the first
anchor attaining that maximum. It is pd. No earlier anchor after the exit
can be pd unless it attains the same maximum, contradicting the choice of
c'. Thus c' is the next pd anchor c_(i+1). It follows that

```
Q_i = 3d_(i+1)-2G_i > 0,
G_i < (3/2)d_(i+1),   G_i=c_(i+1)-e(c_i).
```

The interval between these exits has length G_i+d_(i+1), so its final
designated run occupies more than 2/5. Sum the inequalities. Intervening
non-pd runs remain in G_i and cause no omission. This proves the stated
exit inequality, but gives no comparable bound at every intermediate time.

## Counterexample to all-times positional density

Construct the word with deep runs of lengths d_0=7, d_(i+1)=d_i^3 and,
between a deep exit and the next deep anchor, stretch

```
u_i=0(110)^n_i,
G_i=(3d_(i+1)-d_i)/2=1+3n_i.
```

Every d_i is 1 modulo 6, so n_i is a nonnegative integer. Deep-anchor
scores B decrease by 4d_i. The next deep score exceeds the score of the
first intervening depth-2 anchor by d_i-4>0, and intervening shallow
anchor scores decrease. All later deep scores are lower. Thus exactly
the deep anchors are the pd anchors. At a deep exit, the next deep
anchor gives Q_i=d_i; shallow anchors give at most 4. The minimum pd
depth in that block is ceil(d_i/5), tending to infinity. No even gap
time is pd. These facts establish positional H1 directly.

If P_t=3^(number of odd letters before t)/2^t, each 110 block multiplies
P by 9/8 and each deep run by (3/2)^d. Between these factors the downward
change is bounded by a fixed factor. Hence P_t tends to infinity.
At the next deep anchor the fraction of all elapsed time lying in runs
of total depth at least 3 is

```
sum_(h<=i)d_h / sum_(h<=i)(d_h+G_h) -> 0.
```

The first two fractions are 7/518 and 350/60531100. At the deep exits
the preceding exit inequality still holds. This is a word counterexample,
not an integer orbit; L1452's geometric criterion actually excludes an
integer realizer of this word.

## Conditional whole-target closure

Assume the linear bound on the constant in L1452's exact chain inequality,
only for actual integer chains. Enlarge A,B to be nonnegative. Set
epsilon=1/100, choose a sufficiently large depth threshold s, and then fix
one pd anchor c_0 beyond which every pd-anchor depth exceeds s.

Up to a later pd exit e(c_j), select every subsequent anchor whose depth
is at least s, including c_j. If k is their number, F their depth sum,
and N=e(c_j)-e(c_0), then F>(2/5)N by the exit result, and k<=N/s since
their complete runs are disjoint. The concentration proof before division
by alpha=log2 3 gives

```
alpha F-(alpha-1)N
 <= epsilon*alpha*(N+d_0)+(1+epsilon)log2 m_0+A k+B.
```

Since alpha<8/5, the coefficient on the left exceeds 1/25. On the right
the coefficient of N is at most 2/125+A/s. Choose s so that A/s<1/100.
That sum is less than 1/25. The remaining terms are fixed because the
same positive integer and the same initial anchor supply m_0 and d_0.
Let N tend to infinity for a contradiction. In particular no divergent
positive-integer orbit satisfies H1, which is L527.

## Limits and controls

The argument uses multiplier 3 at 2/5>log_3(3/2); the analogous inequality
fails for multiplier 5. Positivity of the offset supplies the positive
height envelope used by L1452. The cyclic controls have bounded pd depths
and do not satisfy H1. The actual-chain constant is unproved; neither the
counterword nor a general positive S-unit construction refutes it.
