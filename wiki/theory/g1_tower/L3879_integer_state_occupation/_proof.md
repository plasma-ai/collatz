---
name: theory/g1_tower/L3879_integer_state_occupation/_proof
desc: Proof of the weighted integer-state occupation estimate and the record-bank phase consequence.
tags: []
sources: []
created: 2026-10-28T23:04:43Z
updated: 2026-10-28T23:04:43Z
---

# theory/g1_tower/L3879_integer_state_occupation/_proof

***

The [[theory/g1_tower/L3879_integer_state_occupation/_index|claim card]] states the full hypotheses and scope.
Write alpha=log2 3. The complete row, its source and endpoint are those
of the one fixed positive integer in the statement. H1 rules out a
periodic orbit: a periodic orbit has bounded checkpoint depths and has
cofinally recurring pd times. Thus full integer states are distinct.

The proof uses [[theory/g1_tower/L3865_pd_chain_clock_budget/_index|L3865's
complete ordered toll]] and [[theory/g1_tower/L3863_future_minimum_state_scale/_index|L3863's
unbounded-bank consequence]]. Their standing is retained; no variable-count
version of the fixed-term arithmetic theorem is used.

## Complete toll decay


Keep all the complete-row data of the [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/integer_source/sketch|whole sketch]]. Put

```text
a_i=3^D_i/2^k_i,
b_i=A_i/2^k_i,
u_(i+1)=a_i u_i+b_i,
Gamma_N=log2(3) P_N-K_N,
S_N=C_N/3^P_N.
```

Here S_N is the normalized positive source sum, not the primitive height
sum of the transport operation. This account writes the latter
as `S_height` when it occurs.

On the sufficiently late H1 tail, `3d_(i+1)>2G_i`. L3865's *complete*
ordered-toll bound gives, with `alpha=log2 3`,

```text
0<b_i<(3/2)^o_i 2^(-d_(i+1))
       <=(3/2)^G_i 2^(-d_(i+1))
       <2^(-d_(i+1)/10)<w^d_(i+1),     w=15/16.             (P1)
```

The penultimate inequality uses `3^5<2^8`, hence `alpha-1<3/5`,
and `G_i<3d_(i+1)/2`. The final inequality follows from
`2*15^10>16^10`. This summable rational weight is chosen for exact
checking, not for a sharp constant. It retains every intervening odd
letter and even source injection. Merely using k_i>=d_(i+1) in the [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/integer_source/source_drift|real-source identity]]
would give slower, but still sufficient, summable decay in that depth.

## Occupation and integrality

On a nonperiodic positive integer orbit, all full states are distinct.
Consequently no selected pair `(d_i,u_i)` repeats: the pair determines
the ordinary integer `x_i=2^d_i u_i-1`. This does **not** say that a bank
cannot recur at different depths.

For any finite segment with destination depths at least h, define

```text
U=max of its banks,
T_h=sum_(d>=h)w^d=w^h/(1-w).
```

Distinct pairs and positive odd integer banks give the elementary bound

```text
sum_(destinations i) w^d_i/u_i
 <= sum_(d>=h) w^d sum_(odd 1<=u<=U) 1/u
 <= T_h (1+(ln U)/2).                                      (P2)
```

For the last inequality, bound each term after the first by the integral
of `1/(2t+1)` over the preceding unit interval. The infinite sum over
depths is legitimate because its terms are nonnegative and it converges.
This is the integer input. A real or 2-adic bank does not belong to
the discrete set being counted. A finite-prefix family cannot substitute
a newly chosen starting integer into an infinite use of (P2).

The exact additive correction from the [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/integer_source/source_drift|real-source identity]] is

```text
r_i=b_i/u_(i+1),
eta_i=-log2(1-r_i)>0,
log2 u_N=log2 u_0+Gamma_N+Z_N,
Z_N=sum_(i<N)eta_i=log2(1+S_N/u_0).                         (P3)
```

Since `r_i<=w^d_(i+1)/u_(i+1)<=w^h<1`,

```text
sum eta_i
 <= [1/((1-w^h)ln 2)] sum w^d_(i+1)/u_(i+1)
 <= T_h/((1-w^h)ln 2) + theta_h log2 U,
theta_h=T_h/[2(1-w^h)] -> 0 as h -> infinity.               (P4)
```

The logarithm estimate is just `-ln(1-r)<=r/(1-r)`. Nothing about
outside factors, rank or source capacity is inferred from it.

For one H1 orbit, fix its original u_0 once. For each h, omit a finite
initial portion solely when counting (P2); include its finite sum of
eta in the constant in (P4). This is not a bank restart in (P3). Let
`U_N=max_(0<=i<=N)u_i`. If U_N tends to infinity, first let N tend to
infinity in (P4) at fixed h and then let h tend to infinity. The result is

```text
Z_N=o(log2 U_N),
log2(1+S_N/u_0)=o(log2 U_N).                               (P5)
```

This proof also shows that bounded U_N would make Z_N bounded. To
exclude bounded U_N on H1, the already held L3863 suffices: its original
banks tend to infinity on future-minimum-depth anchors. That use retains
L1452's fixed-dimensional arithmetic premise and its author-recorded
standing. No growing-dimensional constant or new external theorem is
introduced. The occupation lemma itself is elementary and independent
of that premise.

## Consequences for the cumulative multiplier phase

Put `M_N=max_(0<=i<=N)Gamma_i` and `H_N=log2 U_N`. Since eta is positive,
(P3) gives the two exact inequalities

```text
H_N-log2 u_0-Z_N <= M_N <= H_N-log2 u_0.                    (P6)
```

Use (P5) and the held unbounded-bank consequence just stated. Then

```text
M_N/H_N -> 1,      M_N -> infinity,
Z_N=o(M_N),        Gamma_N>=-log2 u_0-Z_N=-o(M_N).           (P7)
```

At each record-bank index, `Gamma_N/log2 u_N -> 1`. Thus an actual H1
orbit cannot have Gamma_N bounded above. In particular, bounded phase
oscillation or bounded forward phase excursions are excluded. The last
inequality in (P7) only bounds negative excursions relative to the
largest positive excursion so far. It does not prove `Gamma_N -> infinity`,
`Gamma_N>=cK_N`, or `S_infinity<infinity`.

This advances a live part of the repair: H1's additive drift cannot
produce a substantial fraction of record-bank growth. It does not
settle the positive-phase case that can already dominate the real scale.


## Controls and limits

The discrete sum uses positive odd ordinary integer banks from one orbit.
It is unavailable for arbitrary real or 2-adic banks, or for sources
changed between prefixes. Repeated full states invalidate the sum; the
legitimate cycle at 1 is an explicit countertest in the
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/integer_source/occupation|applications]]. A bank may recur at different depths.

Negative toll retains its x-1 chart and gives a negative additive log,
so the positive drift argument is not transferred. For multiplier five,
the source chart is 3x+1 with 2^d u=1 modulo 3, and the inequality
log2(q)-1<3/5 used in the decay estimate fails. The exact source identity
still holds in both charts. Delta(u)=9(u-7)/4096 retains its zero at 7.
The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/integer_source/evidence/_index|finite checks]] exercise these controls but
are not an independent verification or a finite reduction of H1.
