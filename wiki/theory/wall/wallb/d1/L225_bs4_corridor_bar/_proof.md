---
name: theory/wall/wallb/d1/L225_bs4_corridor_bar/_proof
desc: |
  Proof of L225: the corridor inequality from the value identity,
  value distinctness, and the packing cap with the exact
  e-enclosure; the value-floor corollary and profile minimality;
  the decade-staircase construction; the NOT-KILLED verdict legs;
  the truncation-kill mechanism (the gate's teeth); and the band
  confrontation arithmetic that names the corridor band.
tags: []
sources: []
created: 2026-07-24T01:33:10Z
updated: 2026-07-24T21:55:27Z
---

# theory/wall/wallb/d1/L225_bs4_corridor_bar/_proof

[[theory/wall/wallb/d1/L225_bs4_corridor_bar/_index|..]]

***

Throughout, orbits are positive and prefixes are read in the Syracuse
frame: x_0, x_1, ... are the odd points, S_j is the total number of
halvings through odd step j, and R_j = 3^j / 2^{S_j} is kept as an
exact rational. "Divergent" means the orbit is not eventually periodic
and its odd values are unbounded; only non-eventual-periodicity is used
in part (A).

## A. The corridor inequality

**Inputs.** Three proved rows, consumed as stated on their pages:

- L92 (renormalized value identity): the renormalized values
  y_j = x_j / R_j satisfy the exact telescope
  y_{j+1} = y_j + 2^{S_j} / 3^{j+1}, hence
  y_p = x_0 + (1/3) sum_{j < p} 1/R_j, and y is strictly increasing.
- L29 (value-repeat dichotomy): a positive orbit that is not
  eventually periodic has pairwise-distinct odd values.
- L63(ii) (packing cap): on such orbits the renormalized growth is
  packed — P_p = y_p / x_0 <= e^{1/2} p^{1/6} (in the Syracuse frame
  the step count k_p equals p, so the cap applies with exponent p).

**Enclosure.** 3 e^{1/2} < 4947/1000. Since 1649^2 = 2719201, it
suffices that e < 2719201 / 10^6; that bound is certified by exact
rational partial sums of sum 1/n! with the standard factorial tail
majorant (a geometric bound on the remainder), all in Fractions. Then
e^{1/2} < 1649/1000 and 3 e^{1/2} < 4947/1000 =: c.

**Assembly.** From the identity, dropping all terms of the telescope
except the p smallest reciprocals against the maximum,

y_p = x_0 + (1/3) sum_{j < p} 1/R_j >= x_0 + p / (3 max_{j < p} R_j).

From the packing cap, y_p <= e^{1/2} p^{1/6} x_0. Combining and
rearranging,

max_{j < p} R_j >= p / (3 (e^{1/2} p^{1/6} - 1) x_0)
> p^{5/6} / (3 e^{1/2} x_0) > p^{5/6} / (c x_0),

which is the corridor inequality. Every comparison in the chain is
between exact rationals; the machine leg checks the bar in the
denominator-cleared integer form (max R_j * c * x_0)^6 > p^5 at every
p on each committed prefix.

**Value floor (x_0-free corollary).** y is increasing, so
y_j >= y_0 = x_0 and R_j = x_j / y_j <= x_j / x_0. Substituting into
the corridor inequality, max_{j < p} x_j > p^{5/6} / c — no x_0 on the
right.

**W-capped schedules.** If a schedule keeps R_j <= 6^W for all j, the
corridor bar max_{j<p} R_j > p^{5/6}/(c x_0) fails exactly at the
integer contradiction point PSTAR := the least p with
(6^W c x_0)^6 <= p^5, and not before (x_0 = 27, W = 2: PSTAR = 26207;
x_0 = 3, W = 4: PSTAR = 138319). Meanwhile the minimal-S capped
schedule realizes linear y-growth y_p >= x_0 + p/(3 · 6^W) against the
cap's p^{1/6} allowance, so past PSTAR a divergent orbit under the cap
contradicts part (A): bounded division depth is impossible on a
divergent orbit — the quantitative form of the corridor's demand.

## B. The profile and its minimality

The corridor demands max_{j<p} R_j to grow like p^{5/6}; the
value-minimal way to meet it at decade marks is a staircase whose
anchor depths grow logarithmically. Take marks p_k = p_0 10^k. Meeting
the demand at p_k needs max R_j > p_k^{5/6} / (c x_0); realizing R by
anchor members x = 2^{t}(2w+1) - 1 (whose climb realizes division
depth t) prices the demand in integer bits: d_k = min{ d : 2^{6d} >=
10^{5k} } is the exact per-decade bit increment (increments alternate
in {2, 3} since 10^{5/6} is between 2^2 and 2^3), and t_k = 30 + d_k
are the anchor depths, up to t_55 = 183. The base mark is the largest
p the base depth can serve: p_0 = max{ p : p^5 <= (c 2^30)^6 } =
468047722515. Members live on grids 2^{t_k}(2w+1) - 1 up to 187 bits.

Minimality is the value floor read backwards: ANY corridor-meeting
shape has max_{j<p_k} x_j > p_k^{5/6} / c at every mark, and the
staircase's peak at mark k is within 2 bits of that floor (checked
exactly at every k). So no profile with materially smaller values can
meet the corridor at decade sampling — the staircase is the
value-minimal mark-wise shape, and any kill verdict read on it prices
the weakest terrain a divergent orbit can present at the marks. The
claim is mark-wise only: within a decade the staircase's flat depth
loses to the demand's continuous growth (the exact crossing is at
p = 5675421495475), so pointwise domination inside decades is provably
false and never asserted.

## C. The NOT-KILLED verdict

**C1 (climbs are the absorbed face).** Each sampled member
x = 2^{t_k}(2w+1) - 1 opens an all-ones climb: v_2(x_i + 1) = t_k - i
exactly for i < t_k. On every sampled window the tail is quiet
(S3 <= 3t - 5K, verified member-by-member by direct evaluation of the
post-climb tail sup), so L194's Lemma W1 gives Delta D3 = -3K exactly,
and the response 24 Delta log2 x + 5 Delta D3 is negative by the exact
integer comparison — the climb gain +K(L3 - 1) is absorbed by the
depth-ledger drop, exactly the admission-bar mechanism. The
generalization "exponential spacing with logarithmic depth growth
forces tail-quietness" is interpretive and not claimed; what is proved
is the verified quietness of every committed member.

**C2 (soundness on the profile).** On corridor members, every sampled
pd-pair window whose ledger criterion certifies descent (criterion
< 0) indeed responds negatively — no claimed-coverage window fails on
corridor terrain. The rebuilt sweep covers 382 such windows.

**C3 (the gate has teeth — the truncation kill).** Let D3M be the
fixed-scale truncation of D3 that reads v_2 data only up to scale M.
Deep in a climb, v_2(x_i + 1) = t_k - i > M for every i with
t_k - i > M, so the truncated read saturates at the constant M: D3M is
flat (Delta D3M = 0 per step), the window's increment vector is
CONSTANT in (t, w), and the truncated response is affine plus the
climb gain — precisely the increment-vector-constant shape the kill
program's LP consumes. Hence every fixed-M truncation is killed by the
corridor profile at the first decade where t_k > M + 8; the committed
kill table is M = 8 and 16 dead at k = 0, M = 32 dead at k = 4
(t_4 = 42). Since t_k grows without bound along the schedule, no fixed
M survives. R_A1 itself reads Delta D3 = -3 per climb step — an
increment that varies with t_k, i.e. visible increment-vector
NON-constancy — and that unbounded-scale reading is exactly what
escapes the kill: the same exit coordinate the admission-bar row
exhibits.

Together C1-C3 give the verdict: the corridor profile does not kill
R_A1, and it does kill every fixed-scale surrogate — the pre-gate
separates genuinely.

## D. The corridor band

The profile's divergence-consistent statistics locate it. On the
N-grid, funding the ledger (Delta R_A1 >= 0) at the profile's own
density ceil(N / L3)/N with depth increment +3 per decade has
criterion >= 0 (allowed), while funding at density 1/2 has
criterion < 0 (certified descent, per-step certificate 3^12 < 2^24).
The corridor cadence also violates the delta = 1/2 cascade rate floor:
the floor is (8/5)(1 - (1/2) log2(10/3)), and since the L142
quarter-bit wedge 10^4 < 3^4 2^7 certifies log2(10/3) < 7/4, the floor
exceeds (8/5)(1 - 7/8) = 1/5 exactly, while the staircase runs at
5 d_k < p_k from k = 1 on — depth cadence Theta(log p) against the
horn's linear demand.

So the corridor-extremal shape lives at densities in
(delta*_3, ~1/L3] with checkpoint-depth cadence Theta(log p) — outside
the cascade horn's hypothesis (density < delta*_3). The cascade
dichotomy's kill face therefore does not see this shape; it localizes,
and what sits outside its horn is the CORRIDOR BAND. That band is the
named open face: the divergence-side object that R_A1's ledger theory
must confront lives there. Whether the band is realizable by an
integral orbit, or empty, is not decided by anything on this row —
either resolution is future content, and the bar itself remains
kill-only per the binding rider.
