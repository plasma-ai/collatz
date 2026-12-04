---
name: theory/g1_tower/L11117_initial_phase_clock_counterexample/_proof
desc: Modular construction and global pd proof for the uncharged initial-phase counterexample.
tags: []
sources: []
created: 2026-10-28T23:04:43Z
updated: 2026-10-28T23:04:43Z
---

# theory/g1_tower/L11117_initial_phase_clock_counterexample/_proof

***

The [[theory/g1_tower/L11117_initial_phase_clock_counterexample/_index|claim card]] states the exact uniform estimate
being refuted. Define T(x)=(3x+1)/2 at odd x and x/2 at even x.
Write a_t=v2(x_t+1), B_t=3a_t-2t. A time t is pd exactly when
`B_t=max_(s>=t)B_s`. An anchor begins a maximal odd run. A run of
depth d has exactly d odd letters in y=x+1, since each odd letter
changes y to 3y/2 and decreases its binary valuation by one.

## The modular source

Repeated squaring gives `v2(9^(2^j)-1)=j+3`: the initial valuation is
3, and the other factor in each square difference has valuation one.
Odd powers do not change this valuation, so
`v2(9^r-1)=3+v2(r)` for r>=1. Consequently 9 has order 2^(m-3)
modulo 2^m for m>=3, the cardinality of the residues 1 modulo 8.
Its powers therefore exhaust that subgroup.

For any g>=3 the target `1-2^g+2^(2g)` is 1 modulo 8. Choose a
positive exponent r representing it modulo 2^(2g+1), and put d=2r.
The target minus one has valuation g, hence
`v2(d)=v2(r)+1=g-2` and d>=2^(g-2). Starting at x_0=2^d-1 gives
the fixed bank u_0=1 and first exit x_d=3^d-1. The congruence gives

```text
v2(3^d-1)=g,
v2((3^d-1)/2^g+1)=g.
```

Thus the first even gap has exactly g letters and the next raw anchor
has depth exactly g, at time d+g.

## Global pd endpoints and the complete clock

At every positive state, each y=x+1 letter increases y by at most 3/2.
Since y_0=2^d, for all t>0,

```text
B_t<=3 log2(y_t)-2t<=3d+(3log2(3)-5)t<3d=B_0.
```

The strict sign follows from 3^3<2^5. Hence the initial anchor is
globally pd. The same bound makes B_t tend to minus infinity, so its
future integer maxima are attained; no termination assumption is used.

At the first exit e=d, the depth-g raw anchor supplies relative score
`3g-2g=g`. The exit clearance Q is therefore at least g. A maximizing
time for this positive clearance is an anchor: even times have relative
score at most zero, and the score falls by five per letter inside an
odd run. Let c be the earliest anchor attaining it. Every intervening
anchor has a strictly lower score than c and is not pd; c is globally
pd. Thus c is the next pd anchor after the initial odd run.

Put G=c-d and d'=a_c. There is no raw anchor before the g even
letters, so G>=g. The maximizing equality gives

```text
3d'-2G=Q>=g,
d'>=g,                 k=G+d'>=2g.
```

The source row retains the full stretch of G letters. In y coordinates
its carry is `A=sum_(even t)2^t 3^(odd letters after t)`, giving
`3^(d+o)u_0+A=2^(G+d')u_1`. It neither drops shallow runs nor assigns
a new source bank. The endpoint depth d and d' both exceed any fixed
D_0 once g is sufficiently large.

For this one-row stretch the proposed estimate reduces to
`k<=C log2(2+k)`, since u_0=1. But k>=2g tends to infinity and
`k/log2(2+k)` tends to infinity. This proves the failure of every
choice of C,D_0 at the displayed finite scope.

## Controls and limitations

The proof uses the positive x+1 run law and its exact initial source.
It does not assume that the source lies on an infinite H1 orbit.
The initial d is a real cost: including d_0+log2 u_0 on the right
escapes this counterexample. Nor does the construction transfer to
the negative-toll x-1 or multiplier-five 3x+1 charts without changing
their native source and run equations.

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/integer_source/initial_phase|finite witnesses]] verify modular parameters
through g=96, and whole positive terminating orbits for g=3,...,7.
The general proof does not infer global pd status from a finite scan.
The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/integer_source/evidence/_index|combined control suite]] keeps the negative
cycle, the five-chart congruences and Delta(7)=0; none is excluded.
