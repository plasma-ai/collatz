---
name: theory/g1_tower/L3921_pd_geometry_completed_mass/_proof
desc: Proof and scope of L3921.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g1_tower/L3921_pd_geometry_completed_mass/_proof

***

## Growth and suffix maxima

The native positive coordinate satisfies Y_(t+1)<=3Y_t/2 at both
parities. Ordinary integrality gives d_t<=log_2 Y_t, hence

```text
f_t <= 3 log_2(n+1) - (5-3alpha)t.
```

The coefficient 5-3alpha is positive because 3^3<2^5. Thus f_t
tends to minus infinity, so S(t)=max_(j>=t) f_j is finite and attained.
At an odd input f_(t+1)=f_t-5; at an even input
f_(t+1)-f_t=3d_(t+1)-2>=-2. Consequently f_(t+1)>=f_t-5.
The difference S(t)-S(t+1) is zero unless t is pd and always lies
between zero and five. Sum for t=0,...,T, use S(0)>=f_0>=0 and
the displayed upper bound for S(T+1), to obtain the stated N_pd bound.

## Consecutive pd times

For consecutive pd times t<t', one has f_(t')=S(t+1).
Indeed the earliest maximizer of S(t+1) is pd and no earlier pd
lies between t and t'. Thus f_t-5<=f_(t')<=f_t when d_t>0.
If t' is in the same odd run, f_(t')=f_t-5(t'-t), which forces
t'=t+1. Otherwise substitute t'=t+E+g to obtain the formula for eta.
If t'>t+1, time t+1 is not pd, so f_(t+1)<S(t+1) and eta<5.
Its integrality gives eta<=4.

If one point of a maximal odd run is pd, its anchor and all earlier
points in that run are pd: their scores are larger, while all later
scores are bounded by the chosen pd score. Thus pd points within
one run form an initial segment. Under H1, late run blocks have last
pd residual depth E tending to infinity. With anchor depth D,
last pd index r, E=D-r and next selected anchor depth D', the law is
3D'=5E+2g-eta, with eta in{0,1,2,3,4}.

## Completed-run correction

Under H1 only finitely many pd times have depth zero. If T is inside
an unfinished odd run, let c be its anchor; otherwise put c=T.
Every positive-depth pd time before c belongs to a run completed by T.
Hence, after subtracting a fixed initial constant,

```text
M(T) >= N_pd(c-1)-O_n(1) >= kappa*c-O_n(1).
```

In the unfinished-run case, its full depth D_c obeys
D_c<=log_2(n+1)+(alpha-1)c. Since T<c+D_c,

```text
T <= alpha*c+log_2(n+1).
```

The same weaker inequality holds when c=T. Substitute its lower bound
for c to obtain M(T)>=(kappa/alpha)T-O_n(1).

This proof uses one ordinary positive integer orbit, especially the
floor d_t<=log_2 Y_t. A formal or 2-adic cofactor has no such positive
ordinary size floor. The signed map has a similar positive-chart
growth estimate, but its bounded cycles do not satisfy H1; its
zero-chart fixed point remains allowed. For the quinary multiplier
5-3log_2(5)<0, so this positive-density deduction is unavailable.
The seed-seven admissible zero is not removed.

## Scope of the resource

This elementary mass does not replace
[[theory/g1_tower/L3598_short_reset_phase_mass/_index|the short-reset phase resource]].
That comparison result consumes
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|fixed-term concentration]]
to control reset phase, aspect ratio and cofinal shortness.
Those are not premises of this proof and are not conclusions of it.
The shared
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/evidence/_index|finite evidence]]
checks the exact block relation on twelve ordinary orbits; the
arbitrary-time bounds are supplied by the written argument.
