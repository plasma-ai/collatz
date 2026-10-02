---
name: research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth2
desc: |
  Lead (tier 0, author-recorded): the depth-two crossing certificate on
  corner band r = 20 counted exactly. A finite union of 3,685 phase
  cylinders counts 452,598,119,648 firings among 537,027,836,109 candidates.
  The threshold H_2 holds throughout the band by explicit integer bounds;
  84,429,716,461 candidates remain outside this certificate event.
  The forty-cylinder instance is recovered, while sigma_2, tau_2 and the
  finite firing fraction remain distinct.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-09-11T23:16:00Z
updated: 2026-09-11T23:41:47Z
---

# research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth2

[[research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/_index|..]]

[[research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth2/evidence/_index|evidence/]]: Exact evidence for the finite-band count: an adaptive cylinder union,
a bounded recount with complete candidate accounting, direct orbit walks
at cylinder endpoints, the global threshold bound, the forty-family
reproduction, small-cell identities and the Haar comparison, with three
planted controls.

***

**Standing: lead, tier 0, author-recorded; sustained attack with an editable
sketch. Not a route (ii) instrument and not a clearance of band 20.** The
count below is exact at author-recorded standing. The exclusion uses L620(B)
provisionally; L620(C) and its probability brackets enter only comparisons.
Two examiner reports have read the repaired L620 statement without an accepted
grade, so L620 remains tier 0; this lead does not verify it either.

## Target

Corner cell `K = 205632218873398596256`, `A = 325919355854421968365`,
`Delta = 2^A - 3^K > 0`, `N = 3^K - 2^K`, `F = N/Delta`, `q = 2/3`, band edges
`b_r = floor(F(1 + q^r))`, band `r` the interval `(b_{r+1}, b_r]`, and its
first-order candidates the `x == -1 mod 2^{r+1}` there, as in
[[theory/g0_cycles/L369_corner_slice_2e58/_index|L369, which supplies the
band form, the tie-audited edges and the crossing expansion at tier 0]]. At
`r = 20` the edges are `b_21 = 11237254149094126013277` and
`b_20 = 11238380378094678391265`; writing `x = 2^21 v - 1`, the candidates are
exactly the phases `v` in the integer interval

    5358340334460319 <= v <= 5358877362296427,   N_20 = 537027836109.

For a candidate write `g = v_2(v)`, `s = 21 + g`, `u = v/2^g`,
`d = v_2(3^s u - 1)`, `y = (3^s u - 1)/2^d`, `h = v_2(y + 1)`,
`u' = (y + 1)/2^h`, `e = v_2(3^h u' - 1)`, so that the first two crossing jumps
are `(j_1, delta_1) = (s, d)` and `(j_2, delta_2) = (s + h, e)`,
`D_2 = d + e`, `E_2 = 1 + g + h`, and

    alpha_1 = (2^d - 1) q^{1+g},
    alpha_2 = alpha_1 + 2^d (2^e - 1) q^{1+g+h},
    H_2 = { (3/2)^{K-20} >= (2^{D_2} - 1) 3^{E_2} }.

The target is the exact number of candidates of band 20 on which
[[theory/g0_cycles/L620_corner_crossing_survival_density/_index|L620's part
(B), the depth-two conditional certificate, fires]]: the event
`{alpha_2 > 1} intersect H_2`, counted at the actual integer endpoints, with
the threshold established by the uniform bounds below.

## Finite cylinder construction and exact coverage

The construction retains a finite disjoint family of phase residue classes.
Its intersection with the band is exactly the firing event; every firing
candidate belongs to one retained class. A finite bound on the actual
profiles makes every omitted firing branch empty in the band. Thus the
finite-cylinder truncation has zero uncounted firing remainder. No Haar
probability is substituted for an integer count.

**Lemma 1 (profile invariance).** For an odd unit `A` and `k >= 1`,
`v_2(A u - 1) >= k` iff `u == A^{-1} mod 2^k`. Hence, for phases `v >= 1`:

- `g(v) = g` iff `v == 2^g mod 2^{g+1}`;
- given `g`, `d >= k` iff `u == 3^{-s} mod 2^k`, a residue class of `v`
  modulo `2^{g+k}`; `d = k` exactly is a class modulo `2^{g+k+1}`;
- given `(g, d)`, `h >= m` iff `3^s u == 1 - 2^d mod 2^{d+m}`, a class of `v`
  modulo `2^{g+d+m}`; `h = m` exactly is a class modulo `2^{g+d+m+1}`;
- given `(g, d, h)`, `e >= n` iff `y + 1 == 2^h 3^{-h} mod 2^{h+n}`, that is
  `u == 3^{-s} (1 + 2^d (2^h 3^{-h} - 1)) mod 2^{d+h+n}` with `3^{-h}` taken
  modulo `2^n` (every lift gives the same class), a class of `v` modulo
  `2^{g+d+h+n}`.

The events `d >= 1`, `h >= 1`, `e >= 1` are automatic (the integers whose
valuations they are, are even), so the first level of each chain does not
split the class. The joint density of an exact profile is
`2^{-(g+1+d+h+e)}`; the factors in L620(C) are conditional phase densities.
The residue formulas suffice for the finite count without that probability
law.

**Lemma 2 (shape of the fire set).** `alpha_1` increases with `d` and
`alpha_2` increases with `e` at fixed `(g, d, h)`. Let `dmax(g)` be the largest
`d` with `(2^d - 1) 2^{g+1} <= 3^{g+1}`. Then inside the `g`-class the whole
tail `{d >= dmax(g) + 1}` fires at depth one (one class modulo
`2^{g + dmax(g) + 1}`), and for each `d <= dmax(g)` and each `h` the depth-two
fire set is the tail `{e >= e_0(g, d, h)}`, one class modulo `2^{g+d+h+e_0}`,
where `e_0` is the least `e >= 1` with `alpha_2 > 1`; explicitly, with
`A = (2^d - 1) 2^{1+g} 3^h`, `B = 2^d 2^{1+g+h}`, `T = 3^{1+g+h}` and
`m = floor((T - A)/B)`, `e_0` is the bit length of `m + 1`.

**Lemma 3 (no ties).** `alpha_2 != 1` always: `3^{1+g+h} alpha_2` is an even
integer while `3^{1+g+h}` is odd. The same parity argument gives
`alpha_1 != 1`. So `{alpha_2 > 1}` and `{alpha_2 < 1}` partition the
candidates.

**Lemma 4 (exact endpoint count).** For a class `v == c mod M` and integers
`a <= b`, the number of members in `[a, b]` is
`floor((b - c)/M) - floor((a - 1 - c)/M)`. Nothing is approximated; the
"endpoint error" of L620(D) is the exact difference between this integer and
`(b - a + 1)/M`, and it is simply carried.

**Completeness of the finite construction.** Lemma 5 below gives
`g <= 39`, `d,h <= 108` for every actual phase. For each `g`, count the
depth-one firing tail of Lemma 2. For each remaining `1 <= d <= dmax(g)`
and each `1 <= h <= 108`, its exact `(g,d,h)` class is the `e >= 1` class
of Lemma 1. Split it into the `e >= e_0` firing tail and its complement.
These alternatives account for every phase exactly once. There is no
unexamined infinite `e`-sum: a valuation tail is itself one congruence.

The adaptive implementation drops an empty `g` class and stops a nested
`d >= k` or `h >= m` chain when its exact count becomes zero. All later
members of that chain are subsets of the empty class in the band. Nonempty
chains terminate by the same finite bounds. A second implementation visits
the full bounded `(g,d,h)` grid without such stopping and checks that the
firing and surviving counts sum to `N_20`. The surviving count here is for
the complement of the specified L620(B) event, not for all possible
depth-two exclusion methods.

**Lemma 5 (the threshold is automatic on the band).** Every candidate has
`v < 2^53`. The interval contains no multiple of `2^40`, since
`floor(v_max/2^40) = floor((v_min-1)/2^40)`, and contains a phase with
`v_2(v) = 39`. Thus `g <= 39`. Put `X = 3^s u`. For each such `g`,
`X <= 3^{21+g} floor(v_max/2^g)`. These upper bounds increase with `g`:
if `t = floor(v_max/2^{g+1}) >= 1`, then
`floor(v_max/2^g) <= 2t+1 <= 3t`. Consequently

    X <= M = 3^60 floor(v_max/2^39)
           = 413186619708532335653827840410147 < 2^109.

Since `d >= 1` and `X` is odd, `y = (X-1)/2^d <= 2^108-1`, so
`y+1 <= 2^108` and `d,h <= 108`. Also `y+1 <= X`. Therefore

    2^108 3^h u' = 2^{108-h} 3^h (y+1) <= 3^108 X <= 3^108 M < 2^280.

The last bound is a checked integer inequality. It gives `3^h u' < 2^172`
and the safe bound `e <= 172`. Thus `D_2 <= 280`, `E_2 <= 148`, and both
crossings occur at indices at most `s+h <= 168 < K`. In particular the
crossing expansion is being truncated at proper prefixes. Finally,

    (2^{D_2} - 1) 3^{E_2} < 2^{D_2 + 2 E_2} <= 2^{576} < 2^{(K-20)/2} < (3/2)^{K-20},

the last step because `(3/2)^2 > 2`. These bounds cover every actual member
of the `d`- and `e`-tails, not just their smallest firing valuations.
So `H_2` holds on every candidate of band 20. Combined with L620(B)'s identity

    P_2 - N q^{20} = 2^K ( (3/2)^{K-20} (alpha_2 - 1) - (beta_2 - q^{20}) ),
    beta_2 = 2^{D_2} - 1,

`alpha_2 > 1` gives `alpha_2 - 1 >= 3^{-E_2}` (a positive rational whose
denominator divides `3^{E_2}`) and hence a positive right side, while
`alpha_2 < 1` gives a negative right side because `beta_2 - q^{20} > 0`. **On
band 20 the depth-two certificate fires exactly on `{alpha_2 > 1}`.** The
depth-one threshold also holds, since `D_1 <= D_2` and `E_1 <= E_2` make
its right side no larger. Thus `C_1` below really counts first-crossing
firings, and `C_2-C_1` counts the additional firings at crossing two. The
earlier refuting Haar cylinder with `E_1` of order `K` cannot meet this
band, where `g <= 39`. The bound proves no alpha-only theorem on all Haar
phases or on other bands. On small cells the threshold is load-bearing:
the evidence finds `770` of `23,929` algebraic instances with `alpha_2 > 1`,
a failing threshold, and `P_2 <= N q^r`.

**The four-line check of the consumed identity.** With
`G(j) = 2^j 3^{K-j} - 2^K`, `P_2 = (2^d - 1) G(s) + 2^d (2^e - 1) G(s + h)`;
`2^j 3^{K-j} = 2^K (3/2)^{K-20} q^{j-20}`, so the `3`-power part of `P_2` is
`2^K (3/2)^{K-20} alpha_2` and the `2^K` part is `-2^K beta_2` by the
telescoping `(2^d - 1) + 2^d (2^e - 1) = 2^{d+e} - 1`; and
`N q^{20} = 2^K ((3/2)^{K-20} - q^{20})`. Subtracting gives the identity. This
is the author's own verification of the `nu = 2` instance consumed here; it
does not raise L620's tier.

## The count

Running the partition over the interval gives `3,685` fire leaves (`25`
depth-one tails `{g, d >= dmax(g) + 1}` and `3,660` depth-two tails
`{g, d, h, e >= e_0}`), of which `1,594` have members in the band and `260`
have exactly one. The largest phase modulus is `2^72`; cylinders with a
period longer than the band are still counted by the same exact formula.
Summing Lemma 4 over the leaves:

| quantity | exact value |
| --- | ---: |
| first-order candidates `N_20` | 537,027,836,109 |
| `C_1 = #{alpha_1 > 1}` (fires at depth one) | 230,153,615,701 |
| `C_2 = #{alpha_2 > 1}` (fires at depth two) | 452,598,119,648 |
| `C_2 - C_1` (new at the second crossing) | 222,444,503,947 |
| outside this certificate event, `N_20 - C_2` | 84,429,716,461 |
| `C_2 / N_20` | 0.842783351655046... |
| `(N_20 - C_2) / N_20` | 0.157216648344953... |

**Theorem (finite-band firing bound, `r = 20`, `nu = 2`; author-recorded).**
Every one of the `452,598,119,648` first-order candidates of band 20 with
`alpha_2 > 1` is excluded as the minimum of a shortcut cycle with `K` odd steps
and `A` halvings by the depth-two crossing certificate, whose threshold holds
on the whole band by Lemma 5. The other `84,429,716,461` first-order candidates
are not excluded by this event. This does not assert that they survive other
certificates or belong to cycles.

*Proof.* Lemmas 1 to 4 give the partition and the exact count of
`{alpha_2 > 1}`; Lemma 5 identifies it with the certificate event on the band;
L620(B) (checked above at `nu = 2`) turns `P_2 > N q^{20}` into
`S(w_x) - N >= P_2 > N q^{20} >= x Delta - N` for every `x <= b_20`, using
`b_20 <= F(1 + q^{20})` and the nonnegativity of every term of the crossing
expansion, so `x Delta != S(w_x)` and
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2's cycle
equation, which any cycle element must satisfy with its own word]] fails at
`x`. The evidence recomputes the finite construction; the
soundness of the crossing expansion and of the band form is L369's. QED
(author-recorded).

## Haar probabilities and the finite firing fraction

- `sigma_2 = Pr_Haar[alpha_2 <= 1]`, L620's certified bracket with truncated
  display `0.157216648326405...`; this program's own capped sum reproduces
  `shat_2 = 0.157216648326405912...` and the same bracket display.
- `tau_2 = Pr_Haar[alpha_2 <= 1 or H_2 fails]`. Under L620(C)'s law, if all
  of `g, d, h, e` are below `G = floor(((K - 20)/2 - 2)/6) =
  17136018239449883019` then `D_2 + 2 E_2 < 6G + 2 <= (K - 20)/2` and `H_2`
  holds. The exceptional tails have probabilities `2^{-G}` for `g >= G`
  and `2^{1-G}` for each of `d,h,e >= G`, giving
  `0 <= tau_2 - sigma_2 <= 7 * 2^{-G}`.
- the finite firing fraction is `C_2/N_20 = 0.842783351655046...`. The
  provisional sigma bracket gives the strict rational bounds
  `9 < N_20 (1 - sigma_2) - C_2 < 10`. This is an exact comparison with a
  bracket, not an identification with a Haar mass.

In fact the Haar distinction is strict. The cylinder `(g,d,h,e) =
(0,K,1,1)` has mass `2^{-(K+3)}` under L620(C), has `alpha_1 > 1`, and
fails `H_2`: its threshold right side is `(2^{K+1}-1)3^2 > 2^K`, while
`(3/2)^{K-20} < 2^K`. Therefore

    2^{-(K+3)} <= tau_2 - sigma_2 <= 7 * 2^{-G}.

This argument uses L620(C) provisionally and is unnecessary for the finite
count. No integer of the band realizes this cylinder, because `d <= 108`.

For the retained finite family `L`, write `p_L = sum_L 1/M_L`. Direct
counting gives `p_L = 0.842783351667661...`, including its empty cylinders.
It is an alpha-test mass, not the Haar mass of the threshold-aware event.
The exact signed endpoint correction is `C_2 - N_20 p_L`; the sum of the
absolute per-cylinder corrections is about `601`. Every omitted alpha-test
firing cylinder misses the band. Thus any comparison to `1-sigma_2` has two
terms, `C_2 - N_20(1-sigma_2) = (C_2 - N_20 p_L) -
N_20((1-sigma_2)-p_L)`. Neither term was silently discarded in deriving
`C_2`.

## Comparison with the forty-cylinder worked instance

The
[[research/g0_cycles/corner_slice_2e58_l369/doors/full_window/two_crossing_band_kill|forty-cylinder
instance]] is the sub-family of leaves `(g, d, h)` in
`{(0,1,1..3), (1,1,1), (2,2,1..5), (3,2,1)}`, all with `e_0 = 1` (the whole
`(g, d, h)` cylinder fires on band 20). Refining within the four families
separately gives `7 + 1 + 31 + 1 = 40` classes, with different family
moduli. At the common phase modulus `2^11` they occupy `654` classes,
matching the instance's common `x`-modulus `2^32`. The ten original
cylinders have total periodic mass `327/1024` and exact band count
`171,492,287,507`. Against the finite counts:

| ratio | value | meaning |
| --- | ---: | --- |
| forty / `C_2` | 0.378906319010726... | share of the whole depth-two kill |
| forty / `(C_2 - C_1)` | 0.770944143209130... | share of the kill new at the second crossing |

The 77.09% figure is the share of the additional depth-two kill, whose
Haar alpha-test analog is `sigma_1 - sigma_2`. The family's share of the
total finite event is about 37.89%. The finite count uses Lemma 5's
threshold proof for r = 20, nu = 2, together with exact interval endpoints;
neither an unrestricted alpha-only rule nor another band's firing count
follows from this result.

## Held links, provisional premises, gaps

- **Held (tier 0).** L2's cycle equation, consumed at the last step of the
  proof.
- **Held (tier 0).** L369: the first-order class `x == -1 mod 2^{r+1}` of band
  `r`, the crossing expansion with nonnegative terms, and the tie-audited
  edges `b_20`, `b_21`, whose exactness is the only input to the phase
  interval; only `x <= b_20 <= F(1 + q^{20})` and the two edges enter.
- **Provisional (tier 0).** L620 part (B), the displacement identity and
  conditional certificate: a named surviving fragment of the batch
  fresh-context verification of L620, inside a repaired whole statement that
  two later examiner reports have read without an accepted grade (the focused
  L620(B) assessment reports refutation-failed for (B) under L2 and L369; the
  whole-statement examination returns mixed scope findings; neither is a
  grade, and L620 remains tier 0). Checked here at `nu = 2` by the four-line
  derivation and by the evidence program's word-based recomputation on
  `23,929` algebraic instances; the check is the author's and confers no
  tier. L620 parts (C) and (D) enter only the comparison section.
- **Inherited verification gap.** L620's
  [[theory/g0_cycles/L620_corner_crossing_survival_density/verification_record|verification record documents the earlier verdict, the author-executed repair and the two examiner reports]].
  The named surviving fragments were the beta telescope, displacement
  identity and conditional certificate, fresh-unit phase law, displayed
  decimals, outer depth-three bracket and its stated lower bound, and
  band-population/census-growth laws. Their survival does not verify the
  repaired whole statement.
- **Remaining scope.** The finite construction has no uncounted remainder
  and no unresolved author-level mathematical gap at `r = 20`, `nu = 2`.
  Its argument and code remain open to independent scrutiny. The complement
  of the certificate event has `84,429,716,461` candidates; exclusion of
  those candidates is not supplied by this result.

## Retained result and further use

[[theory/g0_cycles/L718_finite_depth_two_corner_band/_index|L718 is the
canonical finite theorem]], with its proof and executable evidence. The
construction here is an editable sketch for related band calculations;
the retained theorem has precisely the stated r = 20, nu = 2 scope.

A broader application needs bounds for its own finite interval, a complete
cylinder decomposition, and a sound treatment of the candidates outside
the certificate event. The nonempty residual is an obstruction to claiming
whole-band clearance from these counts alone. L719's bounded-start
position threshold can supply H_nu at later crossings under its hypotheses;
it does not construct that decomposition or exclude the residual.

## How to verify

From the repository root:

```sh
uv run --no-sync python collatz/research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth2/evidence/main.py
```

Exit 0 means every check passed: the band geometry, Lemma 1 on a grid, the
adaptive construction and bounded recount, direct odd-map walks at cylinder
endpoints, brute force at both band endpoints and in the interior, Lemma 5's
global bounds, the forty-family reproduction, small-cell identities, and the
Haar comparison. Add `--quick` for smaller brute-force blocks. Each of
`--quick --control split-automatic`, `--quick --control small-K`, and
`--quick --control omit-upper` must exit 1: they damage the automatic first
valuation level, the sufficient threshold guard, and the inclusive endpoint,
respectively. The entry point delegates to L718's retained driver. The full run takes
about twenty seconds; runtime depends on the machine.
