---
name: research/spine_potential/reachable_pair_potential/boundary_counts/renewal
desc: "A finite inverse-block bound pays the early horizon; actual future incidence and the common suffix remain unbounded."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/spine_potential/reachable_pair_potential/boundary_counts/renewal

***

## The fixed-anchor consumer

Use T(n)=n/2 on even n, (3n+1)/2 on odd n, and
W_N={p odd:(2N-1)/3<p<=N}. Let pi_p(N) count distinct original
sources y<=N that ever visit p. By
[[theory/models_computation/pair_trace/L7842_top_window_ancestor_concentration/_index|L7842's fixed-anchor argument]],
a divergent integer forces a noncyclic p_N in W_N with
pi_p_N(N)>=N^(21/25), eventually in N. Its literature input is the
single-target Krasikov-Lagarias Theorem 6.1, with the held source
record's qualifications. L83(b)'s statement about the whole bad set
alone would not imply the chosen-root bound.

[[theory/models_computation/pair_trace/L7843_top_window_moment_consumer/_index|L7843 turns a subcritical q-moment into a sufficient no-divergence condition]].
The requested estimate is sum pi_p(N)^q<=N^(21q/25-delta), for
fixed delta>0 at arbitrarily large N; summing only over noncyclic
p suffices. Its necessity or strict weakness relative to L529 is
not proved. The all-W_N q=1 version is false because pi_p>=1 and
|W_N|>=N/6-1.

## The early horizon is paid

[[theory/models_computation/pair_trace/L7844_inverse_block_early_moment/_index|L7844 proves the complete inverse multiplicity bound 64*2^(8t/15)]].
Its only computational premise is the exact depth-12 congruence table,
whose maximum is 84. For h=floor(log2 N), the sources reaching p by
time h therefore have second moment at most
64(h+1)^2 N^(23/15). The gap below 42/25 is 11/75.
This settles the early part without mixing or a fresh parity window.

## Exact late incidence

Set k=floor(log2 N), retain Z=T^k[1,N] and
m_z=|{y<=N:T^k y=z}|. Let P_N be the noncyclic subset of W_N.
For p in P_N, put b_pz=1 when the actual future of z hits p,
a_p=|{y<=N:first_hit(y,p)<k}|, and ell_p=sum_z m_z b_pz.
L7843 proves pi_p=a_p+ell_p. It also gives

    r_p=sum_z b_pz,  g_qp=sum_z m_z^q b_pz,
    R=max_p r_p,  G_q=sum_p g_qp,
    sum_p ell_p^q <= sum_p r_p^(q-1)g_qp <= R^(q-1)G_q.

Take R=0 when P_N is empty. The zero-support term is zero, including
q=1. These quantities retain the original source law and full future.
The exact remaining sufficient estimates are **[GAP LATE]**
R G_2<=N^(42/25-delta), or R^2 G_3<=N^(63/25-delta), along an
unbounded sequence of N. No useful uniform bound on R or G_q is proved.

The image is not a smaller spatial interval: at N=2^k,
T^k(2^k-1)=3^k-1. A block iteration that replaces Z by [1,N'] with
N'<N discards actual original sources. On the other hand low image
points can carry large multiplicities, so keeping only their maximum
also loses information.

Put d_z=sum_p b_pz, E=sum_(z:d_z>0)m_z^2 and I=sum_p r_p.
The Frobenius estimate sum ell_p^2<=E I is valid. Unit contraction
sum ell_p^2<=E is false at N=1024: the two sides are 245013 and 2015.
This does not refute every constant multiple or every asymptotic
bound on E I. The pointwise incidence estimate retains more structure.

Exact selected first tests are:

| k, N=2^k | R | G_2 | R G_2 | late second moment | R^2 G_3 |
| --- | --- | --- | --- | --- | --- |
| 16 | 222 | 101530 | 22539660 | 4977606 | 52771040136 |
| 18 | 296 | 334386 | 98978256 | 14609880 | 396994754816 |
| 20 | 400 | 1439597 | 575838800 | 71272621 | 3969891680000 |
| 22 | 762 | 5520032 | 4206264384 | 279887744 | 51046551971208 |

At k=22 the sharper sum r_p*g_2p is 741536980. At these four
scales, integer comparisons (R G_2)^25<N^42 and
(R^2 G_3)^25<N^63 hold. At k=10,12 the constant-one second-moment
threshold fails. The table supplies no uniform estimate or tail bound.
The [[research/spine_potential/reachable_pair_potential/boundary_counts/evidence/_index|complete census and direct original-source comparison]]
abort rather than truncate an unresolved return. The finite tested
return graphs have only cycle vertices 1 and 2, outside W_N.

## Why a fixed-anchor depth bound does not settle the late term

The source Theorem 6.1 states no orbit-time bound. Its logarithmic
size induction and deletion of advanced terms do not directly apply
to predecessor functions whose branches each spend a different time
budget. A logarithmic path-length strengthening is unproved here,
not refuted by this observation.

Even grant such a bound at a fixed divergent anchor a. If
p_N=T^(s_N)(a) is the selected first-exit predecessor, then for every
y hitting a, injectivity of the divergent tail gives

    first_hit(y,p_N)=first_hit(y,a)+s_N.

The suffix is not controlled by a depth bound to a. For a concrete
guarded example, 41 reaches 3077 in 43 steps within [1,4096], and
T(3077)=4616. Its depth to itself is zero.
Moreover T(x)+1<=(3/2)(x+1), giving

    s_N >= log_(3/2)((p_N+1)/(a+1))
        > log_(3/2)(2(N+1)/(3(a+1))).

The necessary coefficient of log2 N is 1/log2(3/2). The proved
inverse-block method allows total horizon C log2 N only when
C<51/40 for q=2, C<57/40 for q=3, and C<63/40 in its limiting
maximum-count form. All are smaller than that necessary suffix
coefficient. Increasing the horizon within this method cannot close
the gap. A sharper time-sensitive arithmetic estimate is not excluded.

The surviving next estimate concerns the same actual future incidence
r_p and g_qp. No independent block law, smaller image, or omission of
the common suffix pays it. The
[[research/spine_potential/reachable_pair_potential/boundary_counts/forest|finite first-exit forest]]
is a distinct tested repair that keeps every confined time but needs
its own thickness premise.
