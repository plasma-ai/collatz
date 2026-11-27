---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/shadow_limits
title: Real shadows and their exact scope
desc: |
  Real seed identities, the quadratic-drift obstruction, the restricted
  positive-growth repair and the existing modulo-four P5 window.
tags: []
sources: []
created: 2026-10-24T21:29:02Z
updated: 2026-10-24T21:29:02Z
---

# Real shadows and their exact scope

***

Let `S_t=C_t/3^O_t` be the partial real seed sum of a positive
integer orbit. Telescoping its odd multiplicative factors gives

```text
S_t=n[product_(odd s<t)(1+1/(3x_s))-1].                (1)
```

Since x_s>=1, convergence of S_t is equivalent to convergence of the
odd reciprocal sum. When the real seed series converges, write its
value as F_R(w), put `theta=n+F_R(w)`, and let epsilon_t be the real
seed series of the shifted word. Splitting the tail yields

```text
x_t+epsilon_t=theta P_t.                              (2)
```

The two-adic series has value `F_2(w)=-nu`. Convergence in both
places does not identify their values. Requiring all values in (2)
to be the actual integers is precisely the original seed compatibility
condition, not an additional independent rigidity premise.

## Real convergence under a global depth ceiling

For completeness, the part of
[[theory/g2_divergence/L785_bounded_depth_survivor_bounds/_index|L785's bounded-depth survivor argument]]
needed here can be recovered directly. A length-j allowed parity word
avoids `1^(B+1)`. Its generating function for the numbers a_j of
such words is

```text
sum a_j z^j=(1+z+...+z^B)/(1-z-z^2-...-z^(B+1)).
```

This follows by decomposing a word into blocks ending in zero and one
final run of at most B ones. A parity word of length j specifies one
residue modulo 2^j. Hence there are at most a_j global survivors in
`[2^j,2^(j+1))`, and their reciprocal mass is at most

```text
sum a_j 2^(-j)=2^(B+2)-2 < infinity.                 (3)
```

A divergent orbit has no repeated state, since a repetition would
make its tail periodic. If its depths are eventually bounded by B,
its tail values are distinct members of this survivor set. Equation
(3) proves the required reciprocal convergence and then (1) proves
real convergence. H2 alone gives no global depth ceiling.
The general FLOOR claim L683 is not consumed by this argument or the
whole-target sketch.

## The failed positional supplier

[[theory/g2_divergence/L1010_quadratic_drift_unbounded_shadows/_index|L1010's explicit tape]]
satisfies global depth at most two, H2, DIV* and real convergence,
while epsilon_t tends to infinity at every time. Thus those positional
conditions do not supply bounded shadows even after cofinal selection.
Its compatible two-adic seed is not identified as a positive integer.
The exact additional arithmetic premise cannot be silently removed.

A simpler example only defeats an all-anchor assertion: use stages
`(110)^(8s_i) 0^s_i` with s_i=i+3. Since `(9/8)^8/2>1`, its
multiplier grows exponentially across stages and its real series
converges. Even pd anchors at the starts of the zero runs have
`epsilon>=2^s_i/3`. The quadratic construction is stronger because
it also defeats the cofinal repair.

Indeed each whole stage multiplies P by
`[(9/8)^8/2]^s_i`; no interior multiplier is below its stage's
starting value. Stage length is 25s_i, so the real seed series is
bounded by a convergent sum of stage lengths divided by their starting
multipliers. At the specified even anchor the next one occurs after
s_i>=3 zeros and all later depths are at most two, proving pd there.
The first subsequent seed term is exactly `2^s_i/3`.

## A surviving restricted repair

Assume an actual positive divergent orbit has all sufficiently late
depths at most B and
`g=liminf_(t->infinity) log_2(x_t)/t>0`. Fix 0<c<g. The function
`log_2(x_t)-ct` tends to infinity, so its future minima occur at
cofinal times u. At each such u,

```text
x_(u+s)>=2^(cs)x_u for every s>=0.
```

Set `K=1/[3(1-2^(-c))]`. The geometric bound makes the future odd
reciprocal sum at most K/x_u after the factor one third is included.
By (1) on that tail and `exp(v)-1<=v exp(v)`,

```text
0<epsilon_u<=K exp(K/x_u).                           (4)
```

A pd time v occurs in `[u,u+floor(3B/2)]`, by the score-maximizer
argument. The one-step shadow relations are

```text
epsilon_(t+1)=(3epsilon_t-1)/2 at odd t,
epsilon_(t+1)=epsilon_t/2 at even t.
```

Thus
`epsilon_v<=(3/2)^floor(3B/2) K exp(K/x_u)`. This provides cofinal
pd times with bounded shadows on the restricted branch. It re-derives
the relevant combination of
[[theory/g2_divergence/L873_bounded_depth_sat_face_identification/_index|L873's bounded-depth alignment]]
and [[theory/g2_divergence/L876_linear_floor_bases_bounded_shadow/_index|L876's linear-floor shadow bound]].
It leaves both the zero-growth case and unbounded excursions outside
its hypotheses. It also supplies no arithmetic exclusion from the
resulting fixed-width window.

## The modulo-four P5 window

For P5 write `z_j=Theta_j-eta_j` and
`Theta_(j+1)=lambda_d Theta_j`, with
`lambda_2=9/8, lambda_3=27/16`. Summing the inverse multiplier tail
gives

```text
eta_j=(eta_(j+1)+1/2)/lambda_d,
8/11<=eta_j<=4.
```

Equality at either endpoint forces a constant tail; its two-adic
fixed point in z is -8/11 or -4, incompatible with a positive integer
realization. Thus the inequalities are strict there. Since z_j is
a multiple of four, it is the unique such multiple in
`[Theta_j-4,Theta_j-8/11]`, an interval of length `36/11<4`.
The fact that this interval is longer than one is irrelevant to its
actual lattice spacing.

This is the conserved-offset Theorem W on the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/steady_drift_return_residual/_index|steady-drift return page]],
not a new P5 exclusion. With r_j=z_j/4 it gives

```text
r_j=floor(Theta_j/4),
r'=(9r+1)/8,       r==7 mod 8,       at d=2,
r'=(27r+2)/16,     r==10 mod 16,     at d=3.
```

The next exact-depth condition is still required. The fractional
shadow lies in (2/11,1), of width 9/11.

The published
[[../library/flatto_lagarias_pollington_1995_fractional_parts/theorem_1_4|Flatto--Lagarias--Pollington spread theorem]]
concerns every iterate of one fixed multiplier p/q and gives a lower
spread 1/p. The width 9/11 exceeds both 1/9 and 1/27. Their
[[../library/flatto_lagarias_pollington_1995_fractional_parts/theorem_1_1|full-decoupling count theorem]]
also requires interval width at most 1/q. Here the multiplier switches
adaptively between 9/8 and 27/16. These hypotheses do not supply the
missing exclusion. No theorem from that source is imported as a
premise in the whole-target chain.
