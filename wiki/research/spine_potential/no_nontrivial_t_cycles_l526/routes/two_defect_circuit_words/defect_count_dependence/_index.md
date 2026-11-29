---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/defect_count_dependence
desc: |
  A closed attempt to make the integral r-defect cycle bound subexponential
  in r. The target implies a subexponential m-cycle ceiling. Non-integral
  tower words meet every integrality input of the bound's proof, and the
  two-point separation through r = 8, with K near alpha^(2r). A short-defect
  bound and a two-point inequality survive.
tags: []
sources: []
created: 2026-11-29T07:38:36Z
updated: 2026-11-29T08:29:37Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/defect_count_dependence

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/defect_count_dependence/evidence/_index|evidence/]]: Exact checks of the relaxed tower words at entrances and at all
positions, the failing two-point pairs, the controls, the thresholds of
Lemma A and of the short-defect bound, and the census for Proposition S
on cycles of x -> (3x+c)/2.

***

**Standing.** Author-recorded work by Plasma AI; nothing on this page has
independent review. The page records an attempt to remove the factor
`(64/25)^r` from the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/integral_cycle_bound|integral
entrance bound (G) for cycle words with r defect circuits, the bound this
attempt aimed at]]. That bound has a whole-conclusion independent review with
a pass grade and no claim ID. The attempt failed the test it set itself. It
established the following, each at the standing stated where it appears:

- the target implies a ceiling subexponential in `m` for every cycle with `m`
  circuits, so it is at least as hard as the open problem of removing the
  exponential from the Simons-de Weger ceiling (Lemma A, proved on this page);
- the proof of (G) uses integrality only through two inequalities, (E) and
  (W); explicit non-integral tower words satisfy both, and through `r = 8`
  also the two-point separation (S) at every pair of positions, with `K`
  between about `alpha^(2r)` and `3.1 alpha^(2r)` (computed, finite);
- a short-defect bound polynomial in `r` (Proposition S, proved on this page)
  and a two-point inequality (proved on this page), which every larger
  entrance-level tower word found here fails (computed).

The obstruction to the attempted lemma is a tentative judgment, resting on
finite computation and a heuristic mechanism. It is not a proof that the
target is false, and the target stays open. This page proves nothing about
(G), about
[[theory/g0_cycles/L717_one_defect_uck_exclusion/_index|L717, the exclusion of
one-defect words (proved, tier 0)]], or about
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, the
no-nontrivial-cycles target (open, no tier)]], beyond what it states.

## Conventions

The notation is that of the bound's page. A circuit `(k,h)`, with
`k,h>=1`, is the exponent word `(1^{k-1},h+1)`; under the shortcut map,
`x -> (3x+1)/2` for odd `x` and `x -> x/2` for even `x`, it is the parity
word `1^k 0^h`. An r-defect word and its quantities are

```
w=C_0 C^{s_0} ... C_(r-1) C^{s_(r-1)},  C=(k,h),  C_i=(k_i,h_i)!=C,
s_i>=0, n=sum s_i>=1, m=n+r, S=sum k_i, H=sum h_i, K=nk+S,
A=A(w), Delta=2^A-3^K>0, B=2^A/Delta,
a=k+h, N=2^a, T=3^k, D=N-T, b0=N-2^k, rho_C=T-2^k, p=T/N,
N_i=2^(k_i+h_i), T_i=3^k_i, p_i=T_i/N_i, c_i=1-2^(-h_i),
tau=max(N,T)/|N-T|, alpha=log2 3, beta=alpha-1,
L=10+14 log2 K, lambda=log2 r, ell_i=s_(i-1) (indices cyclic).
```

The defects may equal each other. The word has the positive rational cycle
`x=rho(w)/Delta`, the fixed point of its composite affine map, followed
through its `A` parity letters; position 0 is the entrance of `C_0`. Write
`y=x+1`. A circuit `(k',h')` acts on `y` by `y -> (3^k'/2^(k'+h')) y+1-2^(-h')`,
so each odd step multiplies `y` by `3/2`. Let `y_i` be the height at the
entrance of `C_i`. The word is **integral** when `Delta | rho(w)`; then `x`
lies on a genuine positive cycle with exactly these parities, as the bound's
page proves. That page proves, for every integral word,

```
K < 11 (64/25)^r L.                                       (G)
```

For `r=1` there is nothing to bound: L717 excludes every integral
one-defect word.

Three inequalities recur. Every integral word satisfies all three.

```
(E)  y >= 2^k' at the entrance of every circuit (k',h'),
     background copies included;
(W)  |D y_i - b0| >= T^ell_i at every defect C_i;
(S)  |x_t - x_t'| >= 2^l whenever the parity words read from
     positions t != t' share their first l letters.
```

(E) and (W) are the bound page's (1) and its statement that each `j_i` in
its (2) is a nonzero integer. For (S):
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118 (proved, tier 0)
shows that the first l parities of an integer determine it modulo 2^l]], and
the values at distinct positions of a primitive cycle are distinct. The
same separation is the cycle reading of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/repeated_factor_selector|repeated-factor
selector's identity (1), which divides the difference of two rotated
numerators by the power of 2 fixed by their common factor and keeps the
whole gcd]]. Write (S-ent) for (S) over pairs of circuit entrances and
(S-all) for (S) over all pairs of the `A` positions. (S-all) also contains
the 3-power conditions: if `t` and `t'` are preceded by the same `l`
letters, `j` of them odd steps, then
`|x_t-x_t'|=(3^j/2^l)|x_(t-l)-x_(t'-l)|>=3^j`.

Since `b0/D` is the fixed point of `C`, each copy of `C` multiplies
`y-b0/D` by `p`. If the run before `C_i` starts at height `y_s`, then
`D y_i-b0=p^ell_i (D y_s-b0)`, so (W) is equivalent to the run law

```
|D y_s - b0| >= N^ell_i.                                  (R)
```

For an integral word, `D y_s-b0=N^ell_i j_i` with `j_i` a nonzero integer.

## The statement attempted

**Target (T).** For some `f` with `log f(r)=o(r)`, for instance
`f(r)=11 r^c` with a fixed `c`, every integral r-defect word, for every
`r>=1` and `n>=1` and with every circuit parameter and run unbounded, has
`K < f(r) L`.

The first step was to be a bound on heights:

**Lemma T (tower-position lemma).** There is an absolute constant `c` such
that every integral r-defect word has `log2 y_max <= r^c L`, where `y_max`
is the largest height at a circuit entrance, background copies included.

The proposed mechanism was that between defects the background acts
affinely, so a background run moves heights geometrically rather than by
compounding exponents. Then only `O(log r)` defects could sit at positions
where exponents compound. A second, smaller aim was a bound polynomial in
`r` when every defect is short; Proposition S below is that bound.

**Lemma T implies (T)** (proved on this page). Every integral r-defect word
has

```
K < r (1 + (2+alpha) log2 y_max).
```

*Proof.* Put `Y=y_max`. By (E), `k_i<=log2 Y`, so `S<=r log2 Y`. Take a
nonempty run of `s` copies of `C` starting at height `y_s`, so
`2^k<=y_s<=Y` by (E) and `N^s<=|D y_s-b0|` by (R). If `D>0`, then
`|D y_s-b0|<max(D y_s,b0)<N Y`, so `(s-1)a<log2 Y` and
`sk<=k+(s-1)a<2 log2 Y`. If `D<0`, then `|D y_s-b0|=|D|y_s+b0<TY+N<2TY`,
so `sk<=sa<1+alpha k+log2 Y<=1+(1+alpha) log2 Y`. In both cases
`sk<1+(1+alpha) log2 Y`. At most `r` runs are nonempty, so
`nk<r(1+(1+alpha) log2 Y)`, and `K=nk+S` gives the bound. ∎

So Lemma T with exponent `c` gives (T) with `f(r)=(3+alpha) r^(c+1)`, since
`r<r^(c+1) L`.

## What the target contains

**Lemma A** (proved on this page). Let `f` be nondecreasing, and suppose
every integral r-defect word, for every `r>=1` and `n>=1`, has
`K < f(r) L`. Then every nontrivial positive cycle of the shortcut map
with `m>=2` circuits has `K < f(m-1) L`, where `K` counts its odd steps.

*Proof.* The cycle's parity word is primitive with `m>=2` circuits, so it
has at least two circuit types: a word `C^m` with `m>=2` is not primitive.
Take any type occurring in it as the background `C`; it occurs `n>=1`
times. Read from an entrance of another circuit, the word has the form
above with `r=m-n<=m-1` defects, possibly equal to each other. Its
`Delta` is positive because the cycle is positive, and the value at that
entrance is the integer `rho(w)/Delta`. So `K<f(r) L<=f(m-1) L`. ∎

Consequences:

- With `f` subexponential, every nontrivial cycle would satisfy a ceiling
  `K<f(m-1) L` subexponential in `m`. The corpus has no such ceiling.
  [[theory/g0_cycles/L116_sdw_ceiling_anatomy/_index|L116 (proved, tier 0)
  locates the exponential in the Simons-de Weger ceiling family
  K < c m alpha^m]] in the real admissibility of `alpha`-geometric towers of
  minima. Removing it is the
  [[research/g0_cycles/sdw_ceiling_anatomy_l116/doors/tower_kill/_index|open
  tower-kill problem, whose page records that any solution must consume the
  closure congruence]]: L118 shows that the local 2-adic layer cannot do it
  and [[theory/g0_cycles/L5_real_relaxation_barrier/_index|L5 (proved, tier
  0) that the real layer cannot]]. So (T) is not a restricted, easier form
  of the tower problem: because (G) and (T) are uniform in `n>=1`, (T) gives
  that problem's payoff for every `m`.
- For scale, suppose (T) held with `f(r)=11 r^c`. Take the published all-m
  floor of more than `7.20*10^10` odd steps for every nontrivial cycle,
  which the bound's page takes from the
  [[../library/hercher_2023_no_mcycles_91/_index|Hercher card, at claims
  checked with its computation unverified]]. Since `K/L` increases beyond
  that floor, Lemma A would exclude every nontrivial cycle with at most
  12711055 circuits for `c=1`, at most 3566 for `c=2` and at most 234 for
  `c=3`. Every `c<=18/5` would reach `m=92`, past the 91 local minima of
  Hercher's Theorem 23. These figures are conditional on that published
  computation and on the hypothetical `f`.
- Taken with the background occurring once, (G) itself gives only
  `K<11 (64/25)^(m-1) L`, weaker than the Simons-de Weger ceiling, since
  `64/25` exceeds `alpha`. (G) is strong only when one circuit type fills
  most of the cycle.

## The decisive test

**What the proof of (G) consumes.** In the proof on the bound's page,
integrality enters at two places only. The entrance depth (its (1), and
`y>=2^k` at entrances to `C`) is (E); it feeds (3), (4), (6), (7) and the
bound for empty runs. The integer `j_i` of its (2) is used only through
`|j_i|>=1`, which is (W); positivity of `x` then fixes the sign of `j_i`.
The affine actions, the cyclic normalization, the Wronskian expansions and
the L328 width bounds `log2 B<L` and `log2 tau<L` hold for every positive
rational cycle with `Delta>0`. Hence (G) holds for every positive rational
cycle of an r-defect word that satisfies (E) and (W). This is a reading of
that proof; each word below satisfies (G), as it predicts.

**The test.** If non-integral words satisfying (E), (W) and (S) reach `K`
of about `(64/25)^r`, then (G) is sharp in rate for what its proof uses, and
an improvement must use `Delta | rho(w)` itself. The test words are towers.
The background has `3^k>2^(k+h)`, so `D<0`: this is the (N) branch of
(G)'s proof, where `(64/25)^r` arises. From a base height, each rising
defect takes `k_i` within 7 bits of `log2 y_i`. In the family with runs,
rising defects are followed by runs of `C`, and every nonempty run is at
least a quarter as long as the longest that (R) permits from its start
height. One closing defect with large `h_i` brings the height back down.
The cell `(K,A)` has `A` the least integer with `2^A>3^K`, chosen so that
`B` exceeds the base height. The words were found by a heuristic search;
their `K` are lower bounds for the largest `K` the relaxed conditions allow
at each `r`, not that largest value.

**Tower words with runs** (computed; every one satisfies (E), (W), (S-ent)
and (S-all), and none is integral; decimals truncated):

| r | C | K | A | n | log2 y_max | K/alpha^(2r) |
| -: | :-: | --: | --: | --: | --: | --: |
| 3 | (6,1) | 41 | 65 | 3 | 18.7 | 2.58 |
| 4 | (6,1) | 41 | 65 | 3 | 18.3 | 1.02 |
| 5 | (9,1) | 306 | 485 | 15 | 136.7 | 3.05 |
| 6 | (7,1) | 306 | 485 | 13 | 108.0 | 1.21 |
| 7 | (9,1) | 1636 | 2593 | 65 | 588.3 | 2.59 |
| 8 | (11,1) | 4296 | 6809 | 150 | 1680.2 | 2.70 |

The words, with `C` as in the table:

```
r=3  (6,2) C (10,3) C^2 (7,16)
r=4  (4,1) (5,2) C (8,3) C^2 (6,15)
r=5  (9,2) C (16,3) C^2 (31,1) C^4 (65,2) C^8 (50,156)
r=6  (5,1) C (10,2) C (16,3) C^2 (29,1) C^3 (54,2) C^6 (101,157)
r=7  (9,2) C (16,3) C^2 (31,1) C^4 (65,2) C^8 (135,3) C^16 (279,1) C^34
     (516,880)
r=8  (10,2) C (19,3) C^2 (38,1) C^4 (81,2) C^9 (175,3) C^18 (372,1) C^37
     (790,2) C^79 (1161,2349)
```

The smallest, at `r=3`, is a six-circuit word with `(K,A)=(41,65)` whose
cycle has a reduced denominator of 59 bits. From `r=3` to `r=8` the growth
is the fifth root of `4296/41`, which is `2.535...` per defect. For
comparison `alpha^2` is `2.512...`, within 2% of `64/25`. The values of `K`
are lumpy because `B` must be large, which forces `A/K` to be a close upper
approximation of `log2 3`: 41, 306, 15601 and 79335 are convergent
denominators of `log2 3`; 29, 147, 971, 1636 and 4296 are intermediate
ones; 31202 is twice 15601. At `r=8`, `log2 y_max` is 1680.2 while
`log2 B` lies between 10 and 11.

**Pure towers** (`n=1`, `r+1` circuits; computed, all positions): `K` is
29, 41, 41, 147, 306 and 306 for `r=3,...,8`, and `K/alpha^r` runs from
about 4.09 to about 12.17. This is the rate `alpha` of the Simons-de Weger
tower, as Lemma A leads one to expect.

**One long defect** (the first `r-1` defects have at most four parity
letters each; computed, all positions): `K` is 41, 306, 971, 1636 and 1636
at `r=6, 8, 12, 13, 14`. From `r=6` to `r=14` the growth is the eighth root
of `1636/41`, which is `1.585...` per defect. At `r=14` the background
carries 1120 of the 1636 odd steps. So one long defect is enough for `K` to
grow with `r` over this range. This suggests, as a judgment from a finite
range, that magnitude arguments will not extend Proposition S below to
words in which all defects but one are short.

Every word of the three families, the entrance-level words below included,
lies in the cell where `A` is the least integer with `2^A>3^K`. Every reduced
denominator has between 41 and 125725 bits, at most 5 bits fewer than
`Delta`. Scaling a word's cycle by its reduced denominator `c` gives an
integer cycle of `x -> (3x+c)/2`, `x -> x/2`. Every word satisfies (G),
with `K` below `1/300` of its right side.

**Entrance-level words fail (S-all)** (computed). Five larger words from
the same search satisfy (E), (W) and (S-ent) but fail (S-all). Each fails
the two-point inequality below at the pair of positions shown, whose parity
words share the number of letters shown:

| family | r | C | K | n | positions | shared letters |
| :-- | -: | :-: | --: | --: | :-: | -: |
| runs | 9 | (13,1) | 31202 | 901 | 15, 1 | 41 |
| runs | 10 | (16,1) | 79335 | 1969 | 0, 17 | 47 |
| one long defect | 15 | (12,1) | 15601 | 865 | 0, 29 | 30 |
| one long defect | 17 | (12,1) | 31202 | 1818 | 29, 1 | 29 |
| one long defect | 18 | (16,1) | 79335 | 3332 | 37, 1 | 37 |

So these words are not relaxed counterexamples to (S); their larger `K`
(`K/alpha^(2r)` is `7.83...` at `r=9` and `7.92...` at `r=10`) is not
evidence about words that satisfy (S). They do bear on (E) and (W) alone:
the two runs words have `K>11 r L`. So no argument that uses only (E) and
(W), the inputs of (G)'s proof, can give `K<11 r L`. An `r=8` tower with
`K=8951` likewise passes (E), (W) and (S-ent) and fails (S-all), at 45
pairs of positions, one of them a pair of the two-point form.

**What the test shows, and what it does not.** By the test's own criterion
the attempt failed: through `r=8`, words that satisfy every input of (G)'s
proof and (S) at every pair of positions reach `K` between about
`1.02 alpha^(2r)` and `3.05 alpha^(2r)`, and `alpha^2` is within 2% of
`64/25`. These are finite computations. A finite list of words cannot
refute any bound `K<f(r) L` with `f` subexponential; every word above that
satisfies (S-all) even has `K<11 r L`. The judgment that the largest
relaxed `K` grows exponentially in `r` rests on the pattern through `r=8`
and on the mechanism in the next section, not on a proof. The test words
all have `D<0`; the (P) branch of (G), with `D>0`, was not tested.

## Why the tower-position lemma did not yield

**Runs compound exponents.** For `D<0`, (R) permits a run of `ell` copies
with `ell a` about `log2 y_s+alpha k`. Such a run multiplies the height by
`p^ell=2^(ell a delta)`, `delta=(alpha k-a)/a`, which is about `y_s^delta`
up to a factor `2^(O(k))`. So a run of a fixed fraction `theta` of that
length multiplies `log2 y` by about `1+theta delta`, and `delta` tends to
`beta` as `k` grows with `h=1`. The proposed premise, that a background run
moves heights geometrically, holds for a run of bounded length. It fails
because the admissible length is proportional to the log-height (heuristic
estimate).

**Both per-defect losses of (N) occur together.** The bound page's step
`u_i<(1/2) R_i^beta p^(alpha ell_i)<(1/2) R_i^(gamma-1)` uses
`p_i<=y_i^beta/2`, which is (E), and `p^ell_i<R_i^delta`, which is (R).
The tower words take `k_i` within 7 bits of `log2 y_i` and nonempty runs
of at least a quarter of the longest (R) permits (computed). So both losses
are incurred at a fixed fraction of their maximum, and each rising defect,
with its run, multiplies `log2 y` by a factor bounded above 1 (heuristic
estimate). In the page's step the exponent per defect is
`gamma=alpha^2 k/a`, which tends to `alpha^2`; the page rounds it up to
`(8/5)^2`.

**What is missing.** A tower word differs from an integral cycle only in
`Delta | rho(w)`, a condition on one point. The two-point separation (S)
holds on the words through `r=8`. The Wronskian concatenation identity does
not add the missing input. For every positive rational cycle of an
r-defect word put `j_i=(D y_i-b0)/T^ell_i`. Then (proved on this page)

```
N_i N^(s_i) j_(i+1) = T_i T^(ell_i) j_i + W(C,C_i),
W(C,C_i) = b0 T_i - D 2^k_i - rho_C N_i.
```

*Proof.* The height after `C_i` is `z_i=p_i y_i+c_i`, and the run of `s_i`
copies gives `D y_(i+1)-b0=p^(s_i)(D z_i-b0)`. So
`N^(s_i) j_(i+1)=p_i(D y_i-b0)+p_i b0+D c_i-b0`. Multiply by `N_i`, and use
`N_i c_i=N_i-2^k_i` and `D-b0=-rho_C`. ∎

The tower words satisfy `|j_i|>=1` at every defect, and the identity holds
on each of them exactly (computed). For integral words the `j_i` are
integers. The identity is an r-step cyclic problem of the same kind as the
original and supplies no new condition. The missing input is an instrument
that reads `rho(w)` modulo `Delta` on tower words. That is the kind of
object the
[[research/g0_cycles/joint_local_blindness_l118/doors/closure_coupled_profile_constraint/_index|closure-coupled
profile constraint, open, asks for: a coupling of a word's 2-adic class to
the size of its forced solution through the closure congruence]]; L5 rules
out the real layer.

Retrying the magnitude approach with sharper constants would not help: the
all-position words above satisfy every inequality such an approach derives
from (E), (W) and (S). The quantity with no bound is `log2 y_max`.

## What survives

### Proposition S: a short-defect bound

Put `Phi+=sum_i max(0,log2 p_i)` and `Phi-=sum_i max(0,-log2 p_i)`. Since
`log2 p_i=beta k_i-h_i`, `Phi+<beta S` and `Phi-<H`.

**Proposition S** (proved on this page). Every integral r-defect word
satisfies:

```
D>0, bplus=b0/D:
  K < S + r [log2(r B 2^Phi+ + 1) + log2(r B bplus 2^Phi+ + 1)];
D<0:
  K < S + r [(1+alpha)(lambda + log2 B + Phi-) + alpha log2 tau].
```

With the width bounds `log2 B<L` and `log2 tau<L`, and `bplus<tau`, which
the bound's page derives from
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (proved, tier
1), its effective measure for log2 3 with Rhin's published source
qualification]]:

```
D>0:  K < S + r (3L + 2 lambda + 2 + 2 Phi+),
D<0:  K < S + r ((1+2 alpha) L + (1+alpha)(lambda + Phi-)).
```

*Proof for `D>0`.* Here `p<1`. The bound's page shows that the block
`C_i C^(s_i)` acts by `y -> q_i y+e_i` with `q_i=p_i p^(s_i)` and
`0<e_i<bplus`. The product of all `q_i` is `3^K/2^A=1-1/B`, so solving the
cyclic return gives

```
y_i = B sum_(j<r) e_(i-1-j) prod_(l=1)^j q_(i-l).
```

Each factor satisfies `q_l<=max(1,p_l)`, and the products run over distinct
indices, so each is at most `2^Phi+`. Hence `y_i<r B bplus 2^Phi+`. The
height after `C_i` is `y_s=p_i y_i+c_i`; in the expansion of `p_i y_i` the
indices `i, i-1, ..., i-j` are again distinct for every `j<r`, so
`y_s<r B bplus 2^Phi+ + 1`. If the run after `C_i` is nonempty, (R) and
`D bplus=b0<N`, `D<N` give

```
N^(s_i) <= |D y_s-b0| <= D max(y_s,bplus) < N (r B 2^Phi+ + 1),
```

so `(s_i-1)a<log2(r B 2^Phi+ +1)`, and (E) at its first copy gives
`k<=log2 y_s<log2(r B bplus 2^Phi+ +1)`. Summing `s_i k<=k+(s_i-1)a` over
the at most `r` nonempty runs and adding `S` proves the first line. ∎

*Proof for `D<0`.* Here `p>1` and `tau=T/(T-N)`. Put `V=y+b0/|D|`, the
distance from the fixed point of `C`. A copy of `C` multiplies `V` by `p`,
and `C_i` acts by `V -> p_i V+d_i` with `d_i=c_i+(b0/|D|)(1-p_i)<tau`.
Let `V_i` be the value at the start of the run before `C_i` and
`u_i=p_i p^ell_i`. Then `V_(i+1)=u_i V_i+d_i`, and the product of all
`u_i` is `P=1-1/B`, so `V_i<B tau F_i` with
`F_i=sum_(j<r) prod_(l=1)^j u_(i-l)`. For `1<=j<=r-1` the product equals
`P` divided by the product of the other `r-j` factors, and
`1/u_l<=1/p_l<=2^max(0,-log2 p_l)`, so it is below `2^Phi-`. Hence
`V_i<r B tau 2^Phi-`. Now `|D|V_i=|D y_s-b0|`, so (R) gives

```
N^ell_i <= |D| V_i < r B T 2^Phi-,
ell_i a < lambda + log2 B + alpha k + Phi-.
```

At a nonempty run, (E) gives `2^k<=y_s<V_i`, so
`k<lambda+log2 B+log2 tau+Phi-`. Summing over `i`,
`na<r(lambda+log2 B+Phi-)+r alpha k`; multiply by `k/a<1`, insert the
bound on `k`, and add `S`. ∎

**Corollaries** (proved on this page). Let `Dlen=sum(k_i+h_i)` be the total
length of the defects. For both signs of `D`,

```
K < (1 + (1+alpha) r) Dlen + r ((1+2 alpha) L + (1+alpha) lambda).
```

For `D<0` this follows from `Phi-<H` and
`S+(1+alpha) r H<=(1+(1+alpha) r) Dlen`. For `D>0` it follows from
`Phi+<beta S`, `2 beta<1+alpha` and
`3L+2 lambda+2<(1+2 alpha) L+(1+alpha) lambda`, which holds because
`(2 alpha-2) L>11>2`. If every defect has length `k_i+h_i<=M`, then
`Dlen<=rM` and

```
K < (1+alpha) r^2 M + r (M + (1+2 alpha) L + (1+alpha) lambda).
```

With the published floor of more than `7.20*10^10` odd steps (conditional on
that computation, as above) and `M=50`, an integral word must have
`r>=23594`. The right side grows in `K` more slowly than `K` beyond the
floor, so checking at the floor suffices (computed with exact log2
enclosures).

**How much is new.** For `D>0` the statement is the first line of (P) on
the bound's page, `K<rk+rL+(1+r beta)S`, with `k` bounded through the
closure instead of through its tower estimate (4). For `D<0` that page has
`N^ell_i<R_i=BT F_i` and bounds `F_i` by chaining heights; Proposition S
bounds `F_i<=r 2^Phi-` through the closure. That one line is the whole
difference. The same closure principle, that a height is at most `B` times
the largest expansion of a cyclic factor, is
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/mixed_return_capacity|inequality
(1) of the mixed-expansion page, stated there for exponent words]].
Proposition S is a corollary of recorded lines, not a new method.

**Computed check.** For odd `c` prime to 3, a positive cycle of the map
`x -> (3x+c)/2` (x odd), `x -> x/2` (x even) is a rational cycle of the
shortcut map after division by `c`. Its integrality inputs hold with the
factor `c`: `2^k'<=c y` at entrances and `|D y_s-b0|>=N^s/c` in (R). The
height bounds in the proof use no integrality. The evidence finds every
positive cycle of that map reached from odd starts below 20000, for odd
`0<|c|<10^4` prime to 3. There are 34147 cycles with at least two circuit
types, 284465 pairs of a cycle and a background type, `r` up to 559 and `K`
up to 1136, and 653416 nonempty runs, 66247 of them with `s>=2`. The run
law and the run separation `2^(a(s-1))<x_max` hold for every `c`, which
includes the `3x-1` cycles at `c=-1`. For `c>0` every height and run
inequality of the proof holds in its `c`-adjusted form. There is no
failure. This tests the derivation on integer cycles of related maps; it
adds nothing to the proof.

### A two-point inequality

Index all `m` circuits of the cycle in cyclic order, background copies
included, and let `y_i` be the height at the entrance of circuit `i`.

**Two-point inequality** (proved on this page). For an integral word, let
circuits `i!=j` have `h_i=h_j=h` and `k_j>k_i`. Let `l` be the number of
letters shared by the parity words read from the entrance of circuit `i`
and from the position `k_j-k_i` odd steps into circuit `j`. Then

```
|y_j (3/2)^(k_j-k_i) - y_i| >= 2^l >= 2^(k_i + h + min(k_(i+1), k_(j+1))).
```

*Proof.* Both positions read `1^k_i 0^h` and then the start of the next
circuit, so their parity words share at least
`1^k_i 0^h 1^min(k_(i+1),k_(j+1))`. The height at the second position is
`y_j (3/2)^(k_j-k_i)`. Apply (S). ∎

The scalar height iteration in the proof of (G) discards this condition.
It is what the entrance-level words fail: each pair in the table above is
of this form, with two circuits of equal `h` whose `k` differ by 1 or 3
(for example the background `(13,1)` and the first defect `(14,1)` at
`r=9`), and the first inequality fails there with the shared length shown.
For the two runs words the weaker right side `2^(k_i+h+min(k_(i+1),k_(j+1)))`
fails as well, and so it does for the `K=8951` tower at its background
`(10,1)` and first defect `(11,1)`. For a tight tower with `y_i` about `2^k_i`,
`k_(i+1)` about `alpha k_i` and `k_(i+2)>=k_(i+1)`, equal `h` on consecutive
circuits makes the left side about `2^((alpha+beta^2) k_i)`, near
`2^(1.93 k_i)`, against a right side near `2^((1+alpha) k_i)` (heuristic
estimate). The pure tower `(5,2) C (7,2) (9,2) (13,2) (18,2) (25,37)`,
with `C=(5,1)` and `K=82`, fails the inequality at `(7,2)` and `(9,2)`
(computed). The words that pass (S-all) vary `h` between defects, so the
inequality does not stop their growth through `r=8`.

## What remains open

- Target (T) itself. By Lemma A it implies a subexponential ceiling for
  every m-cycle.
- Lemma T for integral words. Nothing here bounds `log2 y_max` beyond (E),
  (W) and (S).
- Whether, for every `r>=3`, there is a non-integral r-defect word
  satisfying (E), (W) and (S-all) with `K>=c(alpha^2-eps)^r`. The family
  with runs reaches this, with (S-all), only through `r=8`; its larger
  words fail (S-all), so it is not known whether (S) cuts the rate beyond
  `r=8`.
- Whether the proof of (G), run with `alpha` in place of `8/5`, gives the
  base `alpha^2` for words satisfying (E) and (W). Not checked.

## What would reopen this

An instrument that consumes `Delta | rho(w)` on tower words, the
closure-coupled profile constraint above, would reopen (T) and the
tower-kill problem together. A proof that words satisfying (E), (W) and
(S-all) have `K` subexponential in `r` would put a magnitude-and-congruence
proof of Lemma T back in play. The failures of the entrance-level words are
consistent with that, but the all-position words through `r=8` keep the
growth. A family of words satisfying (S-all) for every `r` would settle
that question the other way. Finally, a structural restriction on actual
cycles, bounding the number or the length of their long defects, would
compose with Proposition S, which is polynomial in `r` once the total
defect length is bounded.

## Evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/defect_count_dependence/evidence/_index|The exact evidence]]
reruns every word and number on this page. Run from the repository root:

    uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/defect_count_dependence/evidence/main.py

The program holds every word above exactly and rebuilds each cycle from
its word in exact integer arithmetic. For each word it checks the 2-adic
realization as a control, `D<0`, (E) at every entrance, (W) and the
Wronskian identity at every defect, the depth of each rising defect and the
length of each run, non-integrality and the reduced denominator, (G), and
(S) at entrances by an exact close-pair scan over the rotation order. For
the words marked as all-position it checks (S) at every pair of positions
by the same scan, and by brute force over all pairs when `A<=2600`. For the
entrance-level words it checks the failing two-point pair. It also checks
the printed decimals, which are truncated, the statements about the
families, the control tower with `K=8951`, the `K=82` pure tower, the
thresholds of Lemma A and of the corollary, and the census for
Proposition S, whose search finds exactly the `3x-1` cycles with minima 1,
5 and 17 at `c=-1` as a control. The full run takes under a minute;
`--quick` omits the entrance-level words and the large brute-force passes
and runs a smaller census.
