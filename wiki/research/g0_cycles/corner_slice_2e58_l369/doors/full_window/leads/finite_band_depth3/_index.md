---
name: research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth3
desc: |
  Lead (tier 0, author-recorded): the depth-three crossing certificate on
  corner band r = 20 counted exactly. Extending L718's depth-two cylinders
  by one run and jump, 137,670 further phase cylinders bring the firing
  count to 501,465,628,781 of 537,027,836,109 candidates, 48,867,509,133 new
  at the third crossing. The threshold H_3 holds throughout the band by
  explicit integer bounds; 35,562,207,328 candidates remain outside this
  certificate event, an exact residual with no omitted tail.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-09-13T04:20:00Z
updated: 2026-10-07T20:50:24Z
---

# research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth3

[[research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/_index|..]]

[[research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth3/evidence/_index|evidence/]]: Exact evidence for the depth-three count: third-level residue classes,
an adaptive cylinder union with sound tail-stopping and exhaustion
identities, a bounded recount, brute-force blocks at three depths,
odd-map walks at every occupied leaf, the uniform threshold bound, the
nu = 3 identity on small cells and endpoint-correction bounds, with five
planted controls.

***

**Standing: author-recorded finite construction and editable proof sketch.**
The exact count, the finite threshold and the cycle-equation implication are
derived below. The implication uses L2 and L369's retained nonnegative
crossing expansion; the local derivation supplies the depth-three instance
of L620(B) without assuming that provisional certificate as another premise.
L620(C) and (D) enter only the separately qualified Haar comparison. This
argument supplies no independent audit of either itself or L620's repaired
whole statement. The event has a nonempty complement, so it does not clear
band 20.

[[theory/g0_cycles/L720_finite_depth_three_corner_band/_index|L720 records
this exact finite theorem and its local exclusion implication at author tier
0]]. Its proof uses L2 and L369 and retains the nonfiring complement; the
probabilistic comparisons below are not premises of that theorem.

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
`u' = (y + 1)/2^h`, `e = v_2(3^h u' - 1)`, as in
[[theory/g0_cycles/L718_finite_depth_two_corner_band/_index|L718, whose
depth-two partition and counts this lead extends and recomputes]], and further

    z = (3^h u' - 1)/2^e,   t = v_2(z + 1),   u'' = (z + 1)/2^t,   f = v_2(3^t u'' - 1).

The first three crossing jumps are `(j_1, delta_1) = (s, d)`,
`(j_2, delta_2) = (s + h, e)` and `(j_3, delta_3) = (s + h + t, f)`, with
`D_3 = d + e + f`, `E_3 = 1 + g + h + t`, and

    alpha_1 = (2^d - 1) q^{1+g},
    alpha_2 = alpha_1 + 2^d (2^e - 1) q^{1+g+h},
    alpha_3 = alpha_2 + 2^{d+e} (2^f - 1) q^{1+g+h+t},
    H_3 = { (3/2)^{K-20} >= (2^{D_3} - 1) 3^{E_3} }.

The third crossing sits at `s + h + t` by the ones-run identity that placed
the second at `s + h`: `z = 2^t u'' - 1` is followed by exactly `t - 1`
letters equal to `1` and then the letter `1 + f >= 2`. The target is the exact
number of candidates of band 20 on which
[[theory/g0_cycles/L620_corner_crossing_survival_density/_index|L620's part
(B) defines the conditional crossing-certificate event studied here]]:
the event
`{alpha_3 > 1} intersect H_3`, counted at the actual integer endpoints, with
the threshold established by the uniform bounds below. The candidates are
first-order candidates; nothing assumes that they lie on a cycle.

## Finite cylinder construction and exact coverage

Every retained set is one residue class of the phase `v`. A chain stops only
when a tail class (`d >= k`, `h >= m`, `t >= p`) is empty in the band; its
deeper members are subsets, so nothing occupied is dropped. An empty exact
class is skipped and never used to stop a chain. The distinction is
load-bearing on this band: stopping the `h` chain at an empty exact
`(g, d, h)` class drops exactly `141` candidates (one depth-two firing, `3`
depth-three firings and `137` residual members) while the residue checks,
disjointness and the `f_0` formula all still pass; the exhaustion identities
below detect it directly, and the evidence plants that defect as a control.
Consequently there is no omitted tail of nonzero occupancy, and the residual
is the exact integer `N_20 - C_3`. No Haar probability is substituted for an
integer count.

**Lemma 1' (profile invariance, third level).** Fix `(g, d, h, e)` exactly.
For `p >= 1`, `t >= p` iff `3^h u' - 1 == -2^e mod 2^{e+p}`: the right side
has 2-adic valuation exactly `e`, so the congruence fixes `e` and says
`z = (3^h u' - 1)/2^e == -1 mod 2^p`. Pulling back through `u' = (y + 1)/2^h` and
`y = (3^s u - 1)/2^d` by L718's unit inversion (`v_2(A u - 1) >= k` iff
`u == A^{-1} mod 2^k` for odd `A`) gives a class of `u` modulo
`2^{d+h+e+p}`, that is of `v` modulo `2^{g+d+h+e+p}`. Fixing also `t`
exactly, for `w >= 1`, `f >= w` iff `u'' == 3^{-t} mod 2^w` iff
`z + 1 == 2^t 3^{-t} mod 2^{t+w}`, with `3^{-t}` taken modulo `2^w` (every
lift gives the same class). Writing `Z` for this value of `z + 1` and pulling
back, `3^h u' == 1 + 2^e (Z - 1) mod 2^{e+t+w}`, then
`y + 1 == 2^h 3^{-h} (1 + 2^e (Z - 1)) mod 2^{h+e+t+w}`, then with `Y` this
value of `y + 1`, `u == 3^{-s} (1 + 2^d (Y - 1)) mod 2^{d+h+e+t+w}`: a class
of `v` modulo `2^{g+d+h+e+t+w}`. The inner values `Z - 1` and `Y - 1` are
odd, so the class fixes `d, h, e, t` exactly and not only from below. The
events `t >= 1` and `f >= 1` are automatic (`z` and `3^t u''` are odd), so
the first level of each new chain does not split the class. These are the
orbit identities; no probability law enters.

**Lemma 2' (shape of the fire set).** At fixed `(g, d, h, e, t)` with
`alpha_2 <= 1`, `alpha_3` increases strictly with `f`, so the depth-three
fire set is the tail `{f >= f_0}`, one class modulo `2^{g+d+h+e+t+f_0}`,
where `f_0` is the least `f >= 1` with `alpha_3 > 1`; explicitly, with
`T = 3^{1+g+h+t}`, `A_2 = T alpha_2` (an integer), `B = 2^{d+e} 2^{1+g+h+t}`
and `m = floor((T - A_2)/B)`, `f_0` is the bit length of `m + 1`.

**Lemma 3' (no ties).** `3^{E_3} alpha_3` is an even integer, every term
carrying the factor `2^{1+g}`, while `3^{E_3}` is odd; so `alpha_3 != 1`,
and `{alpha_3 > 1}`, `{alpha_3 < 1}` partition the depth-two complement.

**Lemma 4 (exact endpoint count).** For a class `v == c mod M` and integers
`a <= b`, the number of members in `[a, b]` is
`floor((b - c)/M) - floor((a - 1 - c)/M)`. Cylinders whose modulus exceeds
the band length (`2^80` against about `2^39` phases) have zero or one member
and are counted by the same formula. Nothing is approximated.

**Completeness of the finite construction.** Inside each depth-two surviving
prefix `(g, d, h, e)`, that is `1 <= d <= dmax(g)`, `h >= 1` and
`1 <= e <= e_0(g, d, h) - 1` in L718's notation, the exact `t` classes,
`t >= 1`, partition the prefix, and Lemma 2' splits each into its firing
tail `{f >= f_0}` and its complement. Together with L718's depth-one tails
`{g, d >= dmax(g) + 1}` and depth-two tails `{g, d, h, e >= e_0}`, these
alternatives account for every phase exactly once. A chain in `t` stops when
the tail `{t >= p}` is empty in the band; Lemma 5' also bounds every actual
`t` by `171`. The evidence checks the identities that make the construction
exhaustive: within every occupied prefix the exact-`t` counts sum to the
prefix count; within every exact `d` class the exact `h` counts sum to its
count; within every delay class the `d` tail and the exact `d` classes sum
to its count; and globally `C_3 + (N_20 - C_3) = N_20` together with
`(C_3 - C_2) + (N_20 - C_3) = N_20 - C_2`. A second implementation visits
the bounded grid `g <= 39`, `d <= dmax(g)`, `h <= 108`, `e <= e_0 - 1`,
`t <= 171` by closed forms alone, skipping empty cells without breaking any
loop, and agrees on every total.

**Lemma 5' (the threshold is automatic on the band).** The starting
bounds reproduce L718's Lemma 5 directly. There is no multiple of `2^40`
in the phase interval, since `floor(v_max/2^40) = floor((v_min-1)/2^40)`,
and the interval contains a phase of valuation 39. Thus `g <= 39`.
Put `X = 3^{21+g}(v/2^g)`. The bounds
`3^{21+g} floor(v_max/2^g)` increase with g: writing
`a = floor(v_max/2^{g+1}) >= 1`, one has
`floor(v_max/2^g) <= 2a+1 <= 3a`. Consequently

    X <= M = 3^60 floor(v_max/2^39) = 413186619708532335653827840410147 < 2^109.

Since `X` is odd and `d >= 1`, `y+1 <= (X+1)/2 <= 2^108`, giving
`d,h <= 108`. Also `y+1 <= X`, so
`2^108 3^h u' = 2^{108-h} 3^h (y+1) <= 3^108 X <= 3^108 M < 2^280`.
Hence `3^h u' < 2^172` and the safe bound `e <= 172` holds for every
candidate. Since `e >= 1`,
`z + 1 <= (3^h u' + 1)/2 <= 2^171`, so `t <= 171`. Then
`3^t u'' = (3/2)^t (z + 1) <= 3^t 2^{171-t} <= 3^{171} < 2^{272}`, so
`f < 272`. Hence `D_3 <= 108 + 172 + 272 = 552`,
`E_3 <= 1 + 39 + 108 + 171 = 319`, and

    (2^{D_3} - 1) 3^{E_3} < 2^{D_3 + 2 E_3} <= 2^{1190} < 2^{(K-20)/2} < (3/2)^{K-20},

the last step because `(3/2)^2 > 2`. Also `j_3 = s + h + t <= 60 + 108 + 171
= 339 < K`, so all three crossings occur at a proper prefix of the word.
These bounds cover every member of every retained tail, not just its least
firing valuation. So `H_3` holds on every candidate of band 20. Among the
retained prefixes in the depth-two complement, the observed maxima are
`t = 36` and `f_0 = 27`. These narrower observations do not bound the
profiles of candidates already firing earlier, and the proof does not
need them.
[[theory/g0_cycles/L719_bounded_start_position_threshold/_index|L719's
position guard gives the same conclusion for `x <= b_20 < 2^75` at
`nu = 3 <= 85`]]; the local bound is used instead because it also supplies
the finite `t` range of the exhaustive recount, and L719 is not consumed.

**The `nu = 3` identity and the exclusion.** With
`G(j) = 2^j 3^{K-j} - 2^K`,

    P_3 = (2^d - 1) G(s) + 2^d (2^e - 1) G(s + h) + 2^{d+e} (2^f - 1) G(s + h + t),
    P_3 - N q^{20} = 2^K ( (3/2)^{K-20} (alpha_3 - 1) - (beta_3 - q^{20}) ),   beta_3 = 2^{D_3} - 1,

by the telescoping `(2^d - 1) + 2^d (2^e - 1) + 2^{d+e} (2^f - 1) =
2^{d+e+f} - 1` and `2^j 3^{K-j} = 2^K (3/2)^{K-20} q^{j-20}`. If
`alpha_3 > 1` then `alpha_3 - 1 >= 3^{-E_3}` (its denominator divides
`3^{E_3}`), and `H_3` makes the right side positive; if `alpha_3 < 1` the
right side is negative because `beta_3 - q^{20} > 0`. **On band 20 the
depth-three certificate fires exactly on `{alpha_3 > 1}`.** The depth-one and
depth-two thresholds hold as well, so `C_1`, `C_2 - C_1` and `C_3 - C_2`
count the firings new at each crossing. This is the author's own derivation
of the `nu = 3` instance associated with L620(B). Together with the next
paragraph it proves the needed implication locally; it confers no tier on
L620.

## The word used in the exclusion

For a candidate `x`, let `w_x = (a_1, ..., a_K)` be the first `K` letters of
its actual odd-map orbit, `c_j = a_1 + ... + a_j`, `c_0 = 0`, and
`S(w_x) = sum_{j=0}^{K-1} 3^{K-1-j} 2^{c_j}`. Since
`N = sum_{j=0}^{K-1} 3^{K-1-j} 2^j`, L369's crossing expansion reads
`S(w_x) - N = sum_{j=0}^{K-1} 3^{K-1-j} 2^j (2^{D(j)} - 1)` with
`D(j) = c_j - j >= 0` the crossing excess after the first `j` letters,
which increases only at the crossings, by `delta_i` at `j = j_i`. Since
`G(j_i) = sum_{m=j_i}^{K-1} 3^{K-1-m} 2^m`, regrouping gives
`P_3 = sum_j 3^{K-1-j} 2^j (2^{min(D(j), D_3)} - 1)`, a termwise lower
bound: `P_3 <= S(w_x) - N`. If the orbit of `x` were a cycle at the cell, its
letter sum would be `A` and
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2's cycle
equation, which any cycle element must satisfy with its own word]] would give
`x Delta = S(w_x)`. For `x <= b_20 <= F(1 + q^{20})`,
`x Delta - N <= N q^{20} < P_3 <= S(w_x) - N` whenever the certificate fires,
so `x Delta != S(w_x)`: `x` is not the minimum of a shortcut cycle with `K`
odd steps and `A` halvings. The argument concerns the actual forced word and
uses no sufficiency claim about an arbitrary parity word.

## The count

Running the partition over the interval retains L718's `3,685` depth-one and
depth-two leaves and `137,670` depth-three leaves `{g, d, h, e, t, f >= f_0}`,
one for each occupied prefix `(g, d, h, e, t)`, inside `19,278` occupied
depth-two surviving prefixes `(g, d, h, e)`; `46,715` of the depth-three
leaves have members in the band and `12,274` have exactly one. The largest
phase modulus is `2^80`. Summing Lemma 4 over the leaves:

| quantity | exact value |
| --- | ---: |
| first-order candidates `N_20` | 537,027,836,109 |
| `C_1 = #{alpha_1 > 1}` (fires at depth one) | 230,153,615,701 |
| `C_2 = #{alpha_2 > 1}` (fires at depth two, L718) | 452,598,119,648 |
| `C_3 = #{alpha_3 > 1}` (fires at depth three) | 501,465,628,781 |
| `C_3 - C_2` (new at the third crossing) | 48,867,509,133 |
| outside this certificate event, `N_20 - C_3` | 35,562,207,328 |
| `C_3 / N_20` | 0.933779582850558... |
| `(N_20 - C_3) / N_20` | 0.066220417149441... |

**Finite-band result (`r = 20`, `nu = 3`; author-recorded).** `H_3` holds on every first-order
candidate of band 20. Exactly `501,465,628,781` of its `537,027,836,109`
candidates satisfy `alpha_3 > 1`, hence belong to the depth-three certificate
event `{alpha_3 > 1} intersect H_3`, and each is excluded as the minimum of a
shortcut cycle with `K` odd steps and `A` halvings. The remaining
`35,562,207,328` are outside this event. The finite count has zero uncounted
firing remainder and an exact residual. Neither survival of the residual
under other certificates nor membership in a cycle is asserted.

*Proof.* Lemmas 1' to 4 give the partition and the exact count of
`{alpha_3 > 1}` on the depth-two complement, added to L718's `C_2`; Lemma 5'
identifies it with the certificate event on the band; the `nu = 3` identity
and the crossing expansion give `x Delta != S(w_x)`, so L2's cycle equation
fails at `x`. The evidence recomputes the finite construction, both
implementations, the identities and the bounds; the soundness of the
crossing expansion and of the band form is L369's. QED (author-recorded).

## Endpoint corrections and the Haar comparison

For the retained depth-three family `L`, `p_L = sum_L 1/M_L =
0.090996230238672...` is an alpha-test mass including empty cylinders. Each
cylinder's exact count differs from `N_20 / M_L` by less than one, so
`|(C_3 - C_2) - N_20 p_L| < 137,670`; the actual sum of absolute corrections
is about `18,560`. Comparison only, under L620(C) and (D) provisionally: the
residual lies about `16.8` below `N_20 sigma_3` at L620's displayed bracket
`[0.066220417180682, 0.066220417180685]`, the analog of the depth-two
lead's comparison, where the residual `N_20 - C_2` lies between `9` and `10`
above `N_20 sigma_2`. The finite residual fraction
`0.066220417149441...` is an integer proportion and `sigma_3` is a Haar
probability; they are not identified, and no Haar mass removes or bounds
the residual.

## Held links, provisional premises and remaining scope

- **Held (tier 1).** L2 supplies the necessary cycle equation for the actual
  forced word, used in the contradiction.
- **Held (tier 0).** L369 supplies the fixed cell, tie-audited band edges,
  first-order class and nonnegative crossing expansion. Its larger-slice
  exclusion is unnecessary here.
- **Author-recorded construction.** The congruence formulas, finite bounds,
  exact partition and depth-three displacement argument are proved locally.
  L718 supplies the depth-two construction being extended and the C1/C2
  comparison targets; its counts and starting bounds are recomputed. No
  independent verification or tier promotion is asserted.
- **Provisional comparison only.** L620(C)'s phase law and (D)'s sigma3
  bracket are used only in the Haar comparison. L620(B) remains provisional
  in the corpus; its needed depth-three implication has a local derivation
  above rather than being assumed here. The
  [[theory/g0_cycles/L620_corner_crossing_survival_density/verification_record|L620
  verification record distinguishes the surviving fragments from the
  repaired whole statement, which two examiner reports have read without
  an accepted grade]].
- **Context only.** L719's position guard corroborates H3 on this finite
  domain. The direct size bound supplies the threshold and finite t range.
- **Remaining scope.** The depth-three event has a complete author-recorded
  finite count. Its 35,562,207,328-member complement remains unexcluded by
  this argument. Higher depth would require its own partition and uniform
  bounds; neither another band nor the whole window follows from this count.

## Exact residual witness and bounded execution

The retained [partition witness](evidence/assets/band20_depth3.json.gz)
contains every firing cylinder, its defining profile, and its exact band
occupancy. Each depth-three record also contains the whole exact-profile
cylinder `W = {g,d,h,e,t}` and its firing subcylinder `J = {f >= f_0}`.
The nonfiring support is `[v_min,v_max] intersect (W \ J)`, with exact
occupancy `count(W)-count(J)`. These supports are pairwise disjoint and
sum to 35,562,207,328. This constructs the residual set as well as counting it.

The union of the early firing supports and all the whole W supports covers
every phase in the interval. Its complement therefore has occupancy zero.
There are 141,355 firing records (3,685 from the first two crossings and
137,670 from the third); storing the whole W supports as well gives 279,025
cylinder descriptions, below the hard limit of 1,000,000. The checker
rebuilds the full construction and compares every retained record, then
checks disjointness, endpoint counts and firing-subcylinder inclusion.
The witness is mathematical data, not a saved success result.

The executable checks the object limit before every record. If the limit or
SIGTERM interrupts it, it exits 2 and writes the completed records and exact
counts to an explicit partial-state file. Only complete records contribute to
that state's counts. Its unclassified set is the full phase interval minus the
union of the processed supports; its occupancy is
`N_20 - known_firings - known_nonfirings`. This retains all unvisited occupied
branches. The file is marked as having incomplete validation, even if
construction happened to finish before later checks were interrupted. A
partial run never supplies the full result's PASS.

The
[[research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth2/_index|depth-two
lead records the predecessor construction and its endpoint comparisons]].

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth3/evidence/main.py
```

Exit 0 means every check passed: the band geometry, Lemmas 1 and 1' on a
grid, the adaptive construction with sound tail-stopping and the exhaustion
identities, the bounded recount, direct odd-map walks at the endpoints of
every occupied depth-three leaf, brute force at both band endpoints and in the
interior at all three depths, Lemma 5' and the parity argument, the `nu = 3`
identity on small cells, and the endpoint-correction bounds. Add `--quick` for
smaller brute-force blocks and a tenth of the walks; the exact whole-band
counts remain in that mode. Each of `--quick --control break-on-exact`,
`--quick --control wrong-residue`, `--quick --control omit-upper`,
`--quick --control small-K` and `--quick --control split-automatic` must
exit 1: they stop a chain at an empty exact class, corrupt the third-level
residue, drop the inclusive last phase, weaken the threshold guard, and split
the automatic first valuation levels, respectively. The evidence page gives the witness-rebuild and bounded-execution commands.
The runtime is approximately a minute, depending on the machine.
