---
name: spine_potential/L527_g1_tower_kill/leads/transducer_carry_sustainability/derivation
title: 'Carry sustainability on the AFS halving machine: candidate derivation'
desc: ...
tags: []
sources: []
created: 2026-07-31T19:21:34Z
updated: 2026-07-31T19:21:34Z
---

# Carry sustainability on the AFS halving machine: candidate derivation

Every displayed result below has ladder label **candidate proof awaiting adversarial audit** (tier 0) except where a narrower label is stated inline. The finite checks are support, not substitutes for the quantified arguments. The imported carriers are the candidate C1/C3/C5 package in `halving_realizer_correctness`, the printed append-1 bridge fact on the route page, and L577(E) at tier 1. Put `r = 3/2`, write `ell(x) = len ⟨x⟩`, and keep all AFS words least-significant digit first. Sections are labeled `D1`–`D6` and `N1`–`N21.1`; displayed equations carry plain numeric tags `(1)`–`(5)`.

## Candidate statement

Let `x_0,x_1,...` be a positive shortcut orbit. Let `O(t)` count the odd source indices below `t`. Enumerate the even source indices below `t` in time order. At the `i`-th even pass let `c_i in {1,2}` be the doubling terminal carry at the unique canonical accepting split and put

```
delta_i = len ⟨c_i⟩ in {1,2}.
```

Then, exactly,

```
ell(x_t) = ell(x_0) + O(t) - sum_{i <= E(t)} delta_i.       (1)
```

Moreover

```
log_r(x) - log_r(2) <= ell(x) <= log_r(x) + 1,              (2)
```

so `x_t -> infinity` in the kernel's eventually-always sense if and only if the terminal-carry deficit

```
Delta(t) = O(t) - sum_{i <= E(t)} delta_i
```

tends to infinity. Consequently L527 is equivalent to the assertion that no positive integer orbit has both its printed schedule satisfying H1 in L577(E)'s TENDING form and `Delta(t) -> infinity`. This is an equivalence, not a reduction.

There is also unconditional finite-machine structure. For every divergent realized orbit, delete a finite prefix and read its even passes in order. The terminal-offset word is a path in the exact top-window NFA described below. In particular:

1. At window `k=4` its tail contains no factor `11`: terminal carry 1 cannot occur at two consecutive even passes once the output after the second pass has tape length at least four (N6 makes the consecutive-halving exception set exact — `{4}` — and shows the height fence is necessary across odd steps).
2. At window `k=8`, if `A_N = (1/N) sum_{i<N} delta_i`, then

```
5/3 <= liminf_N A_N <= limsup_N A_N <= 7/4.                 (3)
```

The band (3) is a property of the freed abstraction: it bounds every infinite path of the k=8 NFA. On realized divergent orbits it is true but carries no information beyond (1)–(2), which pin `A_N -> log_r 2 = 1.709511...` there (N4; divergence is the hypothesis — a convergent orbit's mean is governed by its bounded tail, e.g. `A_N -> 1` on the terminal cycle, which lives below the window); `log_r 2` lies strictly inside `(5/3, 7/4)`. The forbidden-factor statements are the half with realized content — `11` (and `121`, `2222` per N3) are not implied by (2).

The exact automata for `k=3,...,8` satisfy

```
L_8 proper-subset L_7 proper-subset L_6 = L_5 = L_4 proper-subset L_3,
```

where `L_3 = {1,2}*`; shortest separating words in the displayed strict inclusions, from right to left, are respectively `11`, `12121`, and `121`. The factor `11` is forbidden at every scale `k=4,...,8`. No stabilization of the whole language beyond `k=8` is claimed.

These constraints do not prove L527. They are necessary conditions on a realized offset tail. The NFA deliberately frees the below-window carry and refill at every pass, so it forgets the cross-time coherence where integrality lives.

## D1. Exact growth law

At an odd source `x`, the printed bridge fact says

```
⟨T(x)⟩ = 1 . ⟨x⟩
```

in LSD-first order: the map's `+1` is the forced new bottom digit 1. Hence `ell(T(x)) = ell(x)+1` exactly. This is the sign-site and supplies one unit of deficit income.

At an even source `x=2n`, C1(G) in `halving_realizer_correctness` says

```
ell(x) - ell(n) = len ⟨c⟩ in {1,2},
```

where `c` is the terminal carry of the doubling run on `⟨n⟩`. Thus the corresponding halving pass changes length by `-delta`, with `delta=len ⟨c⟩`. Summing these one-step equalities for source times `0,...,t-1` proves (1). No approximation or limit interchange occurs. C1 also supplies examples attaining each offset.

The +1 is used here, not merely mentioned: replacing the forced digit 1 by a shift digit 0 destroys the odd increment and the telescope. Mutation `drop_write_one` in the evidence does exactly this and fails `Q1_GROWTH_LAW`.

## D2. Scale is height, with explicit constants

C1(10), for `x>0` and `m=ell(x)`, is

```
r^(m-1) <= x <= 2 r^m - 2.
```

The left inequality gives `m <= log_r(x)+1`. The right gives

```
r^m >= (x+2)/2 >= x/2,
```

and hence `m >= log_r(x)-log_r(2)`. This proves (2).

For any positive sequence `(y_t)`, (2) implies both directions

```
y_t -> infinity  iff  ell(y_t) -> infinity.
```

Indeed an additive bounded error cannot change tending to infinity. Combining this with (1), whose initial length is constant, gives

```
x_t -> infinity  iff  Delta(t) -> infinity.
```

All arrows mean `Tendsto ... atTop atTop`, not unboundedness along a subsequence.

## D3. Exact L527 restatement and the block form

L527 says that there is no divergent positive shortcut orbit satisfying H1. L577(E) identifies H1, in the same eventually-always sense, with `Q_r -> infinity` along pd anchors. Substitution of D2 into L527 therefore yields exactly:

> There is no positive integer orbit whose printed schedule has `Q_r -> infinity` along pd anchors and whose terminal-carry deficit `Delta(t)` tends to infinity.

This changes coordinates only; it leaves L527 exactly as open as it found it.

For the block spelling, discard the finite initial segment before the first anchor as L577 fence (1) requires. Write the successive printed blocks as `(h_j,g_j)`, where `h_j` odd steps print `1^{h_j}` and the following gap contains `g_j` even passes. If `I_j` is that gap's ordered set of even-pass indices and

```
S_j = sum_{i in I_j} delta_i,
```

then at the end of the first `J` blocks

```
ell = ell_at_first_anchor + sum_{j<J} (h_j - S_j).           (4)
```

This is the requested carry-sustainability form: each block earns exactly `h_j` at the +1 sign-site and spends exactly `S_j` through terminal carries. During a block tape length first rises through its odd run and then falls through its even gap, so every intermediate length is at least the minimum of the two endpoint lengths. Thus endpoint tending is equivalent to all-time tending; no quantifier is lost by the block display. The H1 clause remains precisely L577(E)'s `Q_r -> infinity` along pd anchors.

The schedule is supplied, never inferred from the tape. Inferring parity of `[w]` from an arbitrary tape would decide whether the halved output lies in `L_{3/2}` and would smuggle in the integrality oracle that the finite machine does not possess.

## D4. The sound top-window transition law

Fix `k>=3`. Define `W_k` to be the finite set of canonical AFS words of length exactly `k`. If `⟨n⟩=P W` with `len(W)=k`, then `W` is itself the canonical expansion of the integer remainder left after the first `len(P)` digit recursions. Hence the top `k` digits of every canonical tape lie in `W_k`. Conversely every member of `W_k` occurs as such a top window (take `P` empty).

Consider an accepted halving pass from canonical input `B=⟨2n⟩` to canonical output `A=⟨n⟩`. C3's raw inverse run over all of `B` emits exactly

```
A 0^delta,
```

ends in carry 0, and has `delta in {1,2}`. Split `B=P W` with `W in W_k`. The inverse main transition is deterministic, so all information from `P` needed to process `W` is its arriving carry `c in {0,1,2}`. Run the letter-to-letter main rule on `(c,W)` and call its `k` emitted letters `V`. Since `k>=3>delta`, the last `delta` letters of `V` are precisely the terminal zeros and `V[:-delta]` is the top `k-delta` part of `A`. The top window `W'` of `A` is therefore

```
W' = R V[:-delta],                                           (5)
```

where `R` consists of the last `delta` raw output letters generated below the window. Necessarily `W' in W_k`.

This proves the sound over-approximation: make every state in `W_k` initial and final; free `c` over `{0,1,2}`; for every raw run ending in carry zero with exactly `delta in {1,2}` terminal zeros, free `R in {0,1,2}^delta` and retain (5) exactly when `W' in W_k`. Label that edge by `delta`. Every realized pass with output length at least `k` is an edge. Odd steps prepend a digit at the LSD end and therefore leave the top window unchanged whenever its old length is at least `k`. It follows that every sufficiently high realized even-pass offset sequence is an NFA path.

This derivation handles the load-bearing edge cases explicitly:

- A source/output pair is used only when the output has at least `k` letters (equivalently the source has at least `k+delta`), so the `delta` refill letters exist. Divergence makes this true eventually at every time.
- An offset-2 pass consumes both terminal letters; (5) refills two letters and retains `k-2` emitted window letters.
- The raw rule emits exactly `k` letters. Strict sequential output delay changes when letters are released, not the raw word, and C3 identifies its final trimming with deletion of exactly the terminal `0^delta`.
- The accepting split is the unique canonical split by B3/C1. Raw split ambiguity cannot change `delta` here.
- The arriving carry is sufficient because the main inverse rule is deterministic and its carry set is closed.

## D5. The exact `k=4` forbidden-factor proof

The canonical recursion gives

```
⟨4⟩ = 212,
⟨5⟩ = 1012,  ⟨6⟩ = 0212,  ⟨7⟩ = 2212,
⟨8⟩ = 11012.
```

Length is monotone in the represented integer because the next remainder is `floor(2n/3)`. Therefore

```
W_4 = {1012, 0212, 2212}.
```

Exhausting the three arriving carries and the one- or two-letter refills in (5) gives the complete NFA (the brace denotes all three states):

```
1012 --2--> {1012,0212,2212}
0212 --1--> {1012}
0212 --2--> {1012,0212,2212}
2212 --1--> {1012}.
```

For audit, the eight individual edges, their arriving-carry witnesses, raw window outputs, and refills are serialized in `evidence/output/window_automata.json`. They also follow by nine direct applications of

```
a = (2b-c) mod 3,   c' = (2c+2a-b)/3.
```

Every label-1 edge lands at `1012`, and `1012` has no label-1 edge. Thus `11` is forbidden. Conversely, label 2 can reset to any state from `1012` or `0212`, so a direct induction realizes every word avoiding `11`; the NFA language is exactly the binary factor language with forbidden factor `11`.

If two consecutive realized even passes both had offset 1 and the output after the second had length at least four, D4 would turn them into a path labeled `11`, contradiction. Since a divergent orbit's length tends to infinity, terminal carry 1 cannot recur on consecutive even passes in its tail. (N6 below makes the consecutive-halving form exact: exception set `{4}`. Across intervening odd steps the height qualification is genuinely needed — the terminal cycle realizes `2 -> 1`, odd `1 -> 2`, `2 -> 1` with offsets `1, 1` below length four, so the cross-odd ban is a height-four statement, not an unconditional one.) In particular, on any long tail of `N` even passes,

```
sum delta_i >= floor(3N/2) - O(1).
```

This bound is machine-forced and local; as an asymptotic mean statement it is weaker than the realized value `A_N -> log_r 2` that (1)–(2) force (N4). The factor ban itself is not implied by (1)–(2): the scale bounds alone permit up to three consecutive offset-1 passes among consecutive halvings and say nothing across intervening odd steps.

## D6. Exact `k=3,...,8` refinement and cycle forcing

The evidence driver constructs `W_k` by canonical recursion until the first length-`k+1` word (a completeness certificate), constructs every edge by (5), independently reconstructs the same edge set by direct raw-run comprehension, determinizes from the full initial subset, and minimizes by stable partition refinement. The exact counts are:

```
k                  3   4   5   6   7    8
NFA states         2   3   4   6   9   14
NFA edges          6   8  12  18  28   42
reachable DFA      1   3   3   4   6   10
minimal DFA        1   3   3   3   6   10
```

A complete product search of adjacent DFAs proves

```
L_3 strictly contains L_4 = L_5 = L_6 strictly contains L_7 strictly contains L_8.
```

The shortest witnesses lost at the three strict refinements are `11`, `12121`, and `121`. These are exact finite-automaton statements for the displayed scales, not a sampled-prefix inference. The whole languages do not stabilize through `k=8`, even though the core forbidden factor `11` persists from `k=4` onward. The complete minimal forbidden factors of the freed languages through length 12 are: none at `k=3`; `{11}` at `k=4,5,6`; `{11, 12121}` at `k=7`; `{11, 121, 22222, 222212222}` at `k=8`.

For the average-offset statement, exhaust every simple directed cycle of each NFA. The smallest-index-start DFS is complete: every simple cycle has a unique least-index vertex, and no vertex below it can occur. Any nonsimple closed walk decomposes into simple cycles, so its mean label is a convex combination of their means. At `k=8`, all 1305 enumerated simple cycles have mean label in `[5/3,7/4]`; both endpoints are attained, by label cycles `221` and `2221` respectively. As an independent compact certificate, Q5 records rational vertex potentials satisfying, on every edge `u --a--> v`,

```
a - 5/3 + p_-(u) - p_-(v) >= 0,
7/4 - a + p_+(u) - p_+(v) >= 0.
```

These inequalities telescope on every cycle and certify the two extrema without trusting the cycle enumeration. Delete cycles successively from any finite path. The leftover simple path has bounded length (at most 13), so after division by path length its contribution vanishes. Every infinite NFA path therefore satisfies (3).

**Scope of (3), stated honestly.** The band is a theorem about the abstraction — a measure of the over-approximation's quality — not new information about realized orbits: by N4, every realized divergent orbit has `A_N -> log_r 2 = 1.709511... in (5/3, 7/4)`, so no mean-offset band containing `log_r 2` can constrain a realized divergent orbit beyond (1)–(2), and every sound over-approximation's band must contain `log_r 2`. The settled forbidden-factor horn is the half with content; it is not a kill. H1 alone does not bound the ratio of printed odd income to even passes strongly enough to make (4) nonpositive. The exact remaining problem is the coherence deliberately erased by freeing `c` and `R`: which arriving-carry/refill sequences can be produced by one evolving canonical bottom under the forced writes `1^{h_j}`?

## Sign-site, completion pair, and ghost verdict

- **Completion pair.** The archimedean side is exact tape length, tied to height by D2. The finite side is accepted halving with terminal carry, tied to length expenditure by C1(G). D1/D4 is the transfer.
- **Sign-site.** The map's `+1` is the forced LSD digit 1. It contributes the exact `+h_j` income in (4). More subtly, those bottom writes determine the carry arriving at the top window on future passes. Freeing that carry is exactly where the window abstraction discards the sign information that a kill would need.
- **Non-positional input.** At each realized pass the input and output are finite canonical words, hence nonnegative integers. The NFA retains only finite top-window canonicity and independently frees the unseen bottom witnesses. Coherence of those witnesses across infinitely many passes is the surviving integrality channel.
- **Ghost verdict.** The composite tape dynamics with a supplied schedule is faithful, but the freed-window NFA is ghost-admitting. It sees unconditional necessary top-window constraints (`11` forbidden and the k=8 cycle band) and cannot decide whether an allowed infinite offset path comes from a single integral orbit. No factor-language-only conclusion is promoted to an L527 kill.

## N1. The length function is the `ceil(3x/2)` length-class index

> **CANDIDATE THEOREM N1 (candidate proof, tier 0).** Define `n_1 = 1`, `n_{k+1} = ceil(3 n_k / 2)`. Then for every `n >= 1`, `ell(n) = k` where `k` is the unique index with `n_k <= n < n_{k+1}`.

*Proof.* By the digit recursion, `ell(n) = 1 + ell(F(n))` with `F(n) = floor(2n/3)` and `ell(0) = 0`. `F` is monotone nondecreasing, so `ell` is monotone nondecreasing and `{n : ell(n) = k}` is an interval; write its least element `m_k`. Then `m_{k+1}` is the least `n` with `F(n) >= m_k`, i.e. the least `n` with `2n >= 3 m_k`, i.e. `m_{k+1} = ceil(3 m_k / 2)`; and `m_1 = 1`. Hence `m_k = n_k`. ∎

Boundary prefix: `1, 2, 3, 5, 8, 12, 18, 27, 41, 62, 93, 140, ...`. Verified for all `n <= 200000`, with the boundary sequence independently recovered by direct scan (`V1_LENGTH_CLASSES` and `S1_LENGTH_CLASS`, zero mismatches).

**Consequence (the growth law becomes elementary).** D1's two per-step laws are interval arguments on `n_k`:

- odd step: `x in [n_k, n_{k+1})` gives `(3x+1)/2 >= (3n_k+1)/2 >= ceil(3n_k/2) = n_{k+1}`, and `(3(n_{k+1}-1)+1)/2 = 1.5 n_{k+1} - 1 < ceil(1.5 n_{k+1}) = n_{k+2}`; so `ell` rises by exactly 1;
- even step: `ell` falls by `ell(x) - ell(x/2) in {1,2}` (N2).

This is a second, transducer-free derivation of D1. It does not replace D1 — D1's value is that it identifies the offset as `len ⟨c⟩`, the machine's terminal carry — but it removes the carrier dependency from the *length* bookkeeping.

## N2. The exact offset criterion

> **CANDIDATE THEOREM N2 (candidate proof, tier 0).** For even `x` with `k = ell(x)`:
>
> ```
> delta = ell(x) - ell(x/2) = 1   iff   x >= 2 n_{k-1} ,
> delta = 2                        otherwise.
> ```

*Proof.* `delta = 1` iff `ell(x/2) = k-1` iff `x/2 in [n_{k-1}, n_k)` iff `x in [2 n_{k-1}, 2 n_k)`. Since `x < n_{k+1} = ceil(3n_k/2) < 2 n_k`, the upper constraint is vacuous, so `delta = 1` iff `x >= 2 n_{k-1}`. `delta = 2` is the complement, using `ell(x/2) >= k-2` — which holds because `x/2 >= n_k / 2 >= n_{k-2}` (as `n_k <= (9/4) n_{k-2} + 15/4` and `n_{k-2} >= 1`). ∎

Verified on all 100,000 even `x <= 200000`, zero violations (`V4_OFFSET_CRITERION` and `S2_OFFSET_RULE`).

**Sign-site note.** N2 makes the `+1` visible in the length coordinate: the odd step's forced LSD digit 1 is what moves `x` up one length class, and the offset of the *next* even pass is decided purely by where `x` then sits relative to the threshold `2 n_{k-1}`. Reading the offset off the tape's top window is an approximation to reading this threshold test; the exact test is not positional, which is why N3 caps at a computed height range.

## N3. The exact height-indexed window relation

> **CANDIDATE THEOREM N3 (candidate proof, tier 0; computed height range only).** Fix `k >= 3`. For each height `ell > k`, the set of sources at height `ell` with top-`k` window `⟨u⟩` (`u in [n_k, n_{k+1})`) is exactly `R^{-(ell-k)}({u}) ∩ [n_ell, n_{ell+1})`, where `R(m) = floor(2m/3)` and `R^{-1}({u}) = [ceil(3u/2), ceil(3(u+1)/2) - 1]`. On each such set the offset is given by N2, and the output windows attained are exactly the contiguous integer range `[R^j(x_lo/2), R^j(x_hi/2)]` with `j = ell - delta - k`, by monotonicity of `R`. The resulting relation `E_k` contains every realized pass at height `ell` and **no** unrealized pair at that height.

`E_k` is exact where the freed-carry NFA of D4 is an over-approximation: it frees nothing and samples nothing. Computed for all heights `ell in (k, 300]` (the union is already complete by height 10/10/10/15/15/16 for `k = 3..8` and gains nothing thereafter through 300):

```
k   D4 NFA edges   E_k edges   E_k \ NFA   NFA \ E_k
3        6             4           0           2
4        8             6           0           2
5       12             8           0           4
6       18            12           0           6
7       28            18           0          10
8       42            28           0          14
```

**Three consequences.**

1. **D4's soundness is confirmed with zero slack** (`E_k \ NFA = 0` at every probed scale), by a construction sharing no code and no method with D4's. D4's state set is likewise confirmed: `|W_k| = n_{k+1} - n_k = 2,3,4,6,9,14` for `k = 3..8`, matching D4's `nfa_states` exactly. On the evidence corpus the exact relation is also realized-tight edgewise: replayed orbits witness every `E_k` edge at every scale.
2. **The freeing costs real content at every scale.** `E_k`'s complete minimal forbidden factors through length 12 are

   ```
   k = 3,4,5 : {11}
   k = 6     : {11, 121, 22222}
   k = 7     : {11, 121, 22222, 222212222}
   k = 8     : {11, 121, 2222}
   ```

   whereas the freed NFA forbids nothing at `k=3` and reaches `{11, 121, 22222, 222212222}` only at `k=8`. So through factor length 12 the exact relation at `k=7` equals the freed abstraction at `k=8`, and at `k=8` it is strictly stronger (`2222` — at most three consecutive offset-2 passes — versus `22222`), a constraint invisible to the freed abstraction at every probed scale.
3. **Through length 12 the k=8 exact language is exactly the avoidance language of `{11, 121, 2222}`** — its through-12 information is fully carried by three short factors.

**Block form.** `{11, 121, 2222}` forbidden forces an infinite offset word to be a concatenation of `122` and `1222` (no `11` puts a 2 after each 1; no `121` puts a second 2 there; no `2222` forbids an all-2 tail). Verified exhaustively over all words of length `<= 16` in both directions (`BLOCK_CHARACTERISATION`, 72 words checked, zero violations). The two block means are `5/3` and `7/4`, so the band `[5/3, 7/4]` follows combinatorially — an independent re-derivation of D6's cycle-enumeration band.

**Honesty cap (load-bearing).** `E_k` is computed as a union over heights `ell <= 300`. The per-height relations are not all equal; the union is complete by height 16 at every probed scale and no new edge appears through `ell = 300`. Whether it stabilizes for **all** heights is a question about the `n_ell` mantissas, i.e. the route's recorded Z-number calibration wall (the integer-part map of that problem is the same `ceil(3x/2)` recursion as N1's). **Claimed for the computed range only.** No stabilization beyond `ell = 300` is asserted, and no content flows outward into the Z-number problem.

## N4. The mean band cannot obstruct the deficit, at any window scale

> **CANDIDATE THEOREM N4 (candidate proof, tier 0).** Let an orbit be **divergent** (`x_t -> inf` in the kernel's sense), and let `A_N` be the mean of its first `N` offsets. Then
>
> ```
> A_N -> log_r(2) = 1.709511291351...
> ```
>
> Consequently, for every sound over-approximation of the pass relation, the attainable mean-offset interval **contains** `log_r 2` whenever a divergent orbit exists (the horn's own hypothesis — the reductio a mean band would serve supplies it); hence no mean-offset band can contradict an H1-TENDING deficit, at any window scale.

**The divergence hypothesis is necessary.** The terminal cycle refutes the unrestricted statement: on the tail `... 2 -> 1 -> 2 -> 1 ...` every even pass is `2 -> 1` with offset 1, so `A_N -> 1`. Under the conjecture that is every positive orbit. What fails without divergence is exactly the map's `+1`: the identity `x_t = x_0 (3/2)^O 2^{-E}` is false, and the true one carries the drift factor below, which is unbounded on orbits visiting small values infinitely often.

*Proof.* By D1, `sum_{i<N} delta_i = O - ell_t + ell_0` exactly. By D2, `ell_t = log_r x_t + O(1)` with slack width `1 + log_r 2 = 2.7095`. The exact step identity is

```
log_r x_t = log_r x_0 + O - E log_r 2 + sum_{odd j < t} log_r(1 + 1/(3 x_j)),
```

so `sum_{i<N} delta_i = E log_r 2 - D(t) + O(1)` with drift `D(t) = sum_{odd j<t} log_r(1 + 1/(3 x_j)) >= 0`. Group the odd times into maximal runs. Within a run starting at odd `x`, values grow by a factor `>= 3/2` per step, so the run's drift contribution is at most `(1/ln r) sum_{i>=0} (2/3)^i / (3x) = 1/(x ln r)`. Each completed run is followed by at least one even pass, so runs number at most `E + 1`; divergence sends the run-start values to infinity, hence `D(t) = o(E)` (Cesàro: finitely many run-starts below any bound, each later term uniformly small). Dividing by `N = E`: `A_N = log_r 2 - D/N + O(1)/N -> log_r 2`. No `O(1)/N` rate is claimed — the drift `D` is `o(N)` but need not be bounded on slowly divergent orbits. (`E -> inf` holds for every infinite orbit: an all-odd tail from a finite `x` would force `x ≡ -1 (mod 2^d)` for every `d`.) For the consequence: realized divergent orbits are paths of any sound over-approximation, so their Cesàro limit lies in the approximation's attainable interval. ∎

`log_r 2 = 1.709511...` lies strictly inside `(5/3, 7/4)`, so D6's band is consistent with — and strictly weaker than — N4.

**What N4 forbids.** It closes the mean-band family of poses by proof rather than by exhaustion: refining `k` can shrink the band, but never below a set containing `log_r 2`, so the band can never be driven to a contradiction with the deficit demand. Spend on local (forbidden-factor) structure, not on averages.

**Forced density (computational evidence, not proof).** Combining N3's block form with N4: if a fraction `p` of blocks are `122`, then `(7 - 2p)/(4 - p) = log_r 2`, giving

```
p = 0.557525... ,   1 - p = 0.442475...
```

so any divergent orbit whose offsets lie in `E_8`'s language must hit that block density. Labelled computational evidence because it inherits N3's height cap.

**Attribution.** N4's asymptotic content is the classical odd-density/stopping-time accounting (Terras 1976; Everett 1977; the `log 2 / log 3` threshold) written in tape coordinates — stated here so the filing does not present it as novel. What is not classical is N2's exact per-step threshold and N3's local forbidden factors.

## N5. The offset word is the Sturmian coding of one explicit rotation

> **CANDIDATE THEOREM N5 (candidate proof, tier 0).** Let `M = lim_k n_k/(3/2)^k` and `C = -log_r M`, and put `y(x) = log_r(x) + C`. Then along any positive shortcut orbit:
>
> ```
> odd step  x -> (3x+1)/2 :  y -> y + 1 + log_r(1 + 1/(3x))   (frac y fixed up to O(1/x))
> even step x -> x/2      :  frac y -> frac y + alpha,  alpha = 2 - log_r 2
> offset                  :  delta = 1  iff  frac y >= 1 - alpha
> ```
>
> so the offset word is the Sturmian coding of the irrational rotation by `alpha = 0.290488708649...`, with odd steps acting as the identity, exactly when the length function equals `floor(y)`.

*Proof of the limit.* `n_{k+1} = (3 n_k + eps_k)/2` with `eps_k = n_k mod 2`, so `m_k = n_k/(3/2)^k` satisfies `m_{k+1} - m_k = eps_k (2/3)^{k+1}/2 >= 0`, which is summable; hence `m_k` increases to a limit `M = 1.081513668589845...` and `n_k = M (3/2)^k - theta_k` with `theta_k = (M - m_k)(3/2)^k in [0, 1)`. ∎

*Proof of the step laws.* `log_r(x/2) = log_r x - log_r 2` and `- log_r 2 = alpha - 2`, so `frac` advances by `alpha`; `log_r((3x+1)/2) = log_r x + 1 + log_r(1 + 1/(3x))`. N2's test `x >= 2 n_{k-1}` reads, at the ideal boundaries, `frac y >= 1 - alpha`. ∎

**Everything the k-indexed automata computed is the standard theory of this one rotation.** The Sturmian language of rotation `alpha` has factor complexity `n + 1` (measured on the certified coding: exactly `m + 1` factors at every length `m = 1..12`) and, by the three-distance theorem with `1/alpha = 3.442474596`, return gaps `{3, 4}` — so its minimal forbidden factors through length 12 are exactly

```
{11, 121, 2222, 2221222, 1221221221}
```

(computed from a boundary-certified rotation orbit: rational bounds on `alpha` of width `< 5.5e-55`, every point classification certified), and its blocks are `{122, 1222}` with short-block density `4 - 1/alpha = 0.557525`, mean `2 - alpha = log_r 2`, band `[5/3, 7/4]`. These reproduce **every** value D6 and N3 computed, and the containments hold exactly through length 12: Sturmian factors ⊆ `L(E_8)` ⊆ freed `L_8`. **The offset language therefore has linear factor complexity in the limit, and the k-indexed automata are finite approximations to one classical object** (N7 makes the approximation exact through length 12). The Sturmian facts are cited, not claimed.

**Deviation from the rotation, measured (computational evidence, `k <= 59`).** The realized threshold is `2 n_{k-1}`, the ideal one `2 M (3/2)^{k-1}`; they differ by `2 theta_{k-1} < 2`. Hence **at most two even sources per length class** disagree with the rotation coding — a count that does not decay (`theta_k` does not tend to 0) but whose density within the class decays like `(2/3)^k`. Measured: `len⟨n⟩ = floor(log_r n - log_r M)` fails at exactly one `n` per class for `k = 4..44` (41 exceptions total); the offset criterion disagrees at 1–2 even `x` per class for `k = 5..59` (75 total), e.g. 1 exceptional source out of `1.3 x 10^10` at `k = 59`.

**Consequence for (G3).** The residual channel is now named exactly: the deviation of the realized offset word from a rigid rotation *is* the `ceil`-jitter sequence `theta_k` of the `ceil(3x/2)` recursion — the route's recorded Z-number data in its own coordinate — together with the odd step's `O(1/x)` drift `log_r(1 + 1/(3x))`, which perturbs the intercept but no longer the factor statistics once `x` is large. (G3)'s tail-coherence demand becomes: can an orbit persistently occupy the `O(1)`-per-class exceptional sources? Sharp and well-posed, where the previous formulation was not. No kill follows, and none is claimed: a Sturmian offset word is compatible with every deficit behaviour, its mean being pinned to `log_r 2` by N4 (N8 sharpens this to bounded discrepancy). Content flows inward only; nothing is exported to the Z-number problem.

## N6. The `11` ban for consecutive halvings: exception set exactly `{4}`

> **CANDIDATE THEOREM N6 (candidate proof, tier 0).** For even `x` with `x/2` even and `delta(x) = delta(x/2) = 1`, necessarily `x = 4`: among **consecutive halvings**, the run `4 -> 2 -> 1` is the complete exception to the `11` ban, over all positive orbits and at every height.

*Proof.* By N2 the two conditions read `x >= 2 n_{k-1}` and `x/2 >= 2 n_{k-2}`, i.e. `x >= 4 n_{k-2}`, with `x < n_{k+1}` (`k = ell(x)`). From `n_{j+1} <= (3 n_j + 1)/2` twice and once more, `n_{k+1} <= (27/8) n_{k-2} + 19/8 < 4 n_{k-2}` as soon as `n_{k-2} >= 5`, i.e. `k >= 6`. The residual cases `k <= 5` are finite and checked directly; the only survivor is `x = 4` (`ell(4) = 3`, `ell(2) = 2`, `ell(1) = 1`, offsets `1, 1`). ∎

**Across intervening odd steps the ban is D5's height-four statement, and the height fence is necessary.** For consecutive even passes separated by odd steps, D4/D5 forbid offsets `1, 1` once the second output has length at least four (the odd steps are window no-ops at that length). Below that length the ban genuinely fails: the terminal cycle realizes `2 -> 1` (offset 1), odd `1 -> 2`, `2 -> 1` (offset 1) — consecutive even-pass offsets `1, 1` with source `x = 2` twice, not covered by the consecutive-halving form above. So the exact exception structure is: consecutive halvings — exactly `{4}`; across odd steps — none at output length `>= 4`, and the low cases are dominated by the terminal cycle. The realized hunt (51,808 consecutive-pass pairs over 2,004 seeds, orbits truncated at first reaching 1) finds exactly the `x = 4` occurrences and nothing else — consistent with both clauses, since truncation at 1 excludes the cycle tail.

## N7. The window hierarchy converges to the rotation coding through length 12

> **COMPUTED RESULT N7 (computational evidence; heights `<= 300`, factor length `<= 12`, window scales `k <= 14`).** The exact relation's minimal forbidden factors through length 12 are:
>
> ```
> k = 9,10,11 : {11, 121, 2222, 22212221222}
> k = 12      : {11, 121, 2222, 1221221221, 22212221222}
> k = 13, 14  : {11, 121, 2222, 2221222, 1221221221}
> ```
>
> At `k = 13` the list equals the Sturmian minimal forbidden set through length 12 exactly; hence `L(E_13)` and `L(E_14)` agree with the Sturmian language on all factors of length `<= 12`.

Consequence at candidate rung for the computed range: a realized pass sequence whose outputs all have height in `[13, 300]` contains no non-Sturmian factor of length `<= 12` — every Sturmian ban on this horizon is *window-forced*, none needs integrality. The realized census agrees: over 20,002 orbits (617,532 even passes), every occurrence of every Sturmian-forbidden factor is confined to spans with some output height `< 10` (`121`: 38,786 low occurrences, 0 high; `1221221221`: 5,390 low, 0 high; `2222` and the ten shortest words of `L(E_8) \ Sturmian`: 0 anywhere) — `CALIBRATION_NOT_PROOF`.

The conjecture this computes toward — for every factor length `m` there is a finite `k(m)` with `L(E_{k(m)})`'s length-`<= m` factors exactly Sturmian — is **not claimed**; whether the per-height union underlying each `E_k` stabilizes at all heights is the same `n_ell`-mantissa (Z-number-wall) question as N3's cap.

## N8. Bounded discrepancy: the factor-forcing programme has a ceiling

> **CANDIDATE THEOREM N8 (candidate proof, tier 0).** If an infinite offset word is the Sturmian coding of the rotation by `alpha` (any intercept), then its partial sums satisfy `|sum_{i<N} delta_i - N log_r 2| <= 1` for every `N`. Consequently a Sturmian offset word imposes no constraint on the deficit `Delta(t) = O(t) - sum delta_i` beyond the exact mean: the deficit demand `Delta -> inf` is decided entirely by the printed schedule against `E(t) log_r 2 + O(1)`.

*Proof.* With `w_i = 1` iff pass `i` wraps (i.e. `delta_i = 1`), `sum_{i<N} w_i = floor(phi + N alpha) - floor(phi)` for the intercept `phi` — the defining counting identity of the mechanical word — so `|sum w_i - N alpha| <= 1`; and `delta_i = 2 - w_i` gives `sum delta_i = 2N - sum w_i = N(2 - alpha) ± 1 = N log_r 2 ± 1`. ∎

**Programme consequence (conditional, stated as such).** N7 computes the exact window hierarchy converging, on the probed horizon, to precisely the Sturmian language. IF that convergence is the true limit (per factor length — the Z-wall-capped conjecture above), then the entire factor-forcing line has a proven ceiling: its limit object is a language every word of which is compatible with the H1 deficit demand by N8. A kill in this coordinate then cannot come from factor structure at any window scale; it must come from the coherence channel — the intercept dynamics under the forced writes, i.e. which `theta`-exceptional sources an integral orbit can persistently occupy. This extends N4's walling brick from means to all factor-level structure, conditionally; the unconditional parts are N4 (means) and N8's discrepancy identity.

## N9. The exact lifted-phase engine, and the `+1` as a nonnegative drift

Write `beta = log_r 2 = 1.709511...` (so N5's rotation number is
`alpha = 2 - beta` and its threshold is `t = beta - 1 = 1 - alpha`), and let
`M = lim_k n_k/r^k` as in N5, so `n_k = M r^k - theta_k` with
`0 <= theta_k <= 1`.

> **CANDIDATE THEOREM N9 (candidate proof, tier 0).** Enumerate the
> consecutive even sources of a positive shortcut orbit as `x_i`; put
> `y_i = x_i/2`, `k_i = ell(x_i)`, `e_i = ell(y_i)`,
> `delta_i = k_i - e_i in {1,2}`, and let `h_i >= 0` be the number of odd
> shortcut steps between `y_i` and `x_(i+1)`. Define the lifted phase
> `p_i = log_r(x_i / (M r^(k_i)))`. Then
>
> ```
> x_(i+1) = r^(h_i) y_i (1 + (1 - r^(-h_i))/y_i)                    (N9.1)
> p_(i+1) = p_i + delta_i - beta + d_i,
>           d_i = log_r(1 + (1 - r^(-h_i))/y_i) >= 0                (N9.2)
> p_i < 1,        p_i >= -log_r(1 + 1/x_i)                          (N9.3)
> delta_i = 2  =>  p_i < t                                          (N9.4)
> delta_i = 1  =>  p_i >= t - log_r(1 + 1/y_i)                      (N9.5)
> ```
>
> and whenever every participating output has height at least `H`, every
> error term above is at most `eps_H = log_r(1 + 1/n_H)`.

*Proof.* `n_(k+1) = r n_k + (n_k mod 2)/2`, so `n_k/r^k` is nondecreasing,
and the tail of its increment series, multiplied by `r^k`, is at most
`(2r)^(-1) sum_(j>=0) r^(-j) = 1`; hence `0 <= theta_k <= 1` (N15 sharpens
this to `0 < theta_k < 1`; only the two-sided unit bound is used in
N9-N14). For (N9.1): `z -> (3z+1)/2 = r(z+1) - 1`, so `h` odd steps send
`y` to `r^h (y+1) - 1`, and factoring out `r^h y` gives the displayed form.
The append-1 law (D1) gives `k_(i+1) = e_i + h_i = k_i - delta_i + h_i`;
taking `log_r` of (N9.1) then yields (N9.2). For (N9.3): `x_i < n_(k_i+1)
<= M r^(k_i+1)` gives `p_i < 1`, and `x_i >= n_(k_i) >= M r^(k_i) - 1`
gives `x_i + 1 >= M r^(k_i)`, i.e. the lower bound. For (N9.4):
`delta_i = 2` is `x_i < 2 n_(k_i-1) <= 2 M r^(k_i-1)` by N2, and
`2/r = r^t`. For (N9.5): `delta_i = 1` is `y_i >= n_(k_i-1)` by N2, while
`M r^(k_i-1) = n_(k_i-1) + theta_(k_i-1) <= y_i + 1`. For the error cap:
output height `e >= H` means `y >= n_H`, and `d_i <= log_r(1 + 1/y_i)`. ∎

**Sign-site.** The map's `+1` — the forced bottom digit 1 at each odd step
— is exactly the nonnegative drift `d_i`, and it is spent explicitly in
every certificate below: against a final label 2 it works for the
contradiction (N11 and N12 need no drift bound at all), while against a
final label 1 it works for the occurrence, so N10 and N13 must bound its
accumulated product from above. This is the phase-coordinate form of D1's
income/expenditure split.

Exact finite identity check: `P1_PHASE_ENGINE` (25,000 consecutive even
sources; the exact `Fraction` identity (N9.1) plus the height law
`ell(x_(i+1)) = k_i - delta_i + h_i`; the machine leg checks the
multiplicative identity, from which (N9.2) follows by taking `log_r` — no
logarithm is evaluated) and, by a method-disjoint instrument,
`V3_PHASE_IDENTITY` with `V2_STEP_LAWS` (append-1 and the N2 threshold on
all 50,000 even `x <= 100000`, zero failures).

## N10. The realized `121` fence, and its exact source set

> **CANDIDATE THEOREM N10 (candidate proof, tier 0; computer-assisted
> finite residual).** No occurrence of the offset factor `121` on any
> positive shortcut orbit has all three participating outputs at height at
> least 10. The exact set of even sources at which a `121` occurrence
> begins, over all positive shortcut orbits, is
>
> ```
> {6, 10, 16, 24, 26, 40} .
> ```

*Proof.* Let the occurrence have labels `1,2,1` at passes `0,1,2`. By
(N9.2) and `p_0 < 1`, `p_2 = p_0 + 3 - 2 beta + d_0 + d_1 <
4 - 2 beta + d_0 + d_1`, while the final label 1 and (N9.5) force
`p_2 >= t - log_r(1 + 1/y_2)`. Hence

```
256/243 = r^(3 beta - 5) < r^(d_0) r^(d_1) (1 + 1/y_2) .
```

If all three outputs have height at least 10, then `y_0, y_1, y_2 >=
n_10 = 62`, so the right side is at most `(63/62)^3 = 250047/238328 =
1.049171... < 256/243 = 1.053497...`, a contradiction. Otherwise some
`e_j <= 9`; the height recurrence `e_(i+1) = e_i + h_i - delta_(i+1) >=
e_i - delta_(i+1)` gives `e_0 <= 9 + delta_1 + delta_2 = 12`, hence
`k_0 = e_0 + 1 <= 13` and `x_0 < n_14 = 315`. An occurrence is determined
by its starting even source (the even-return map is deterministic), so
replaying every even `x_0 < 315` decides every remaining occurrence:
exactly the six listed sources realize `121`, each with minimum output
height at most 4. The set is therefore orbit-quantified, not a census. ∎

Support: `P3_121_CERTIFICATE`, `P3_121_EXACT`; independently
`V8_CERTIFICATES_DERIVED` (the certificate rebuilt from the boundary
table), `V4_RESIDUAL_ENUMERATIONS`, `V5_RESIDUAL_COMPLETENESS`, and a
third residual enumeration in `R7_RESIDUALS_AND_HEIGHT_LAW`.

## N11. `2222` is globally forbidden

> **CANDIDATE THEOREM N11 (candidate proof, tier 0; computer-assisted
> finite residual).** No positive shortcut orbit realizes the offset
> factor `2222`, at any height — the terminal cycle and `4 -> 2 -> 1`
> included.

*Proof.* With four labels 2, (N9.2) gives `p_3 >= p_0 + 6 - 3 beta` (the
drifts are nonnegative), and the final label 2 forces `p_3 < t`; with
`p_0 >= -log_r(1 + 1/x_0)` from (N9.3), an occurrence requires

```
2187/2048 = r^(7 - 4 beta) < 1 + 1/x_0 .
```

If the first output has height at least 5, then `k_0 = e_0 + 2 >= 7`, so
`x_0 >= n_7 = 18` and `1 + 1/x_0 <= 19/18 = 1.05555... < 2187/2048 =
1.06787...`, a contradiction. Otherwise `e_0 <= 4`, so `k_0 <= 6` and
`x_0 < n_7 = 18`; all eight even sources below 18 are replayed and none
realizes `2222`. Both terminal-cycle sources lie in that interval, and the
cycle's offset word is `1 1 1 ...`, with no letter 2 at all. ∎

Support: `P4_2222_GLOBAL`; independently `V8_CERTIFICATES_DERIVED`,
`V4_RESIDUAL_ENUMERATIONS`, `V5_RESIDUAL_COMPLETENESS`, `R7`.

## N12. `2221222` is globally forbidden

> **CANDIDATE THEOREM N12 (candidate proof, tier 0; computer-assisted
> finite residual).** No positive shortcut orbit realizes the offset
> factor `2221222`, at any height.

*Proof.* The first six labels sum to 11, so `p_6 >= p_0 + 11 - 6 beta`,
and the final label 2 with (N9.3) forces

```
531441/524288 = r^(12 - 7 beta) < 1 + 1/x_0 .
```

If the first output has height at least 9, then `k_0 = e_0 + 2 >= 11`,
`x_0 >= n_11 = 93`, and `1 + 1/x_0 <= 94/93 = 1.010752... <
531441/524288 = 1.013641...`, a contradiction. Otherwise `e_0 <= 8`,
`k_0 <= 10`, `x_0 < n_11 = 93`; all 46 even sources below 93 are replayed
and none realizes the word. The terminal cycle lies inside that
interval. ∎

Support: `P5_2221222_GLOBAL`; independently as for N11.

## N13. `1221221221`, and the through-length-12 corollary

> **CANDIDATE THEOREM N13 (candidate proof, tier 0; computer-assisted
> finite residual).** No occurrence of `1221221221` has all ten
> participating outputs at height at least 14. Exactly 30 even sources
> below `n_30 = 207381` begin an occurrence, and every one has minimum
> output height at most 5 — so the enumeration is complete and the fence
> is the only surviving constraint.
>
> **Corollary (through length 12).** Every realized offset factor of
> length at most 12, all of whose participating outputs have height at
> least 14, lies in the Sturmian factor language of rotation `alpha`.

*Proof.* The first nine labels sum to 15, so with `p_0 < 1` and the final
label 1 against (N9.5),

```
2^27/3^17 = r^(10 beta - 17) < ( prod_(i<9) r^(d_i) ) (1 + 1/y_9) .
```

If all ten outputs have height at least 14, each of the ten right-hand
factors is at most `1 + 1/n_14 = 316/315`, and `(316/315)^10 =
1.032204... < 2^27/3^17 = 1.039315...`, a contradiction. Otherwise some
`e_j <= 13`, and `e_0 <= 13 + sum_(i=1..9) delta_i = 13 + 15 = 28`, so
`k_0 = e_0 + 1 <= 29` and `x_0 < n_30 = 207381`; exhausting all 103,690
even sources in that interval leaves exactly the 30 recorded occurrences.

For the corollary: the minimal forbidden factors of the Sturmian language
of rotation `alpha` through length 12 are `{11, 121, 2222, 2221222,
1221221221}` (N5; recomputed here twice more, by LP feasibility and by
certified sampling). A non-Sturmian word of length at most 12 contains one
of the five as a factor, and each of the five is banned once its own
participating outputs are at height at least 14: `11` by N14's `11` clause
at height 6 (or by N6/D5), `121` by N10 at height 10, `2222` and `2221222`
globally by N11/N12, `1221221221` by the fence above. ∎

**What this upgrades.** N7 had the through-12 Sturmian agreement as
COMPUTED evidence only, capped at heights `<= 300` and window scales
`k <= 14`, the cap resting on the route's recorded Z-number wall (whether
the per-height union underlying each `E_k` stabilizes). N10-N13 establish
the same conclusion **at all heights**, consuming only `0 <= theta_k <= 1`,
the exact orbit recurrence, and rational inequalities. No `E_k`
stabilization is used or implied, and no content flows outward into the
Z-number problem.

Support: `P6_LONG_FACTOR`, `P7_THROUGH12_COROLLARY`; independently
`V4_RESIDUAL_ENUMERATIONS`, `V5_RESIDUAL_COMPLETENESS`,
`V8_CERTIFICATES_DERIVED`, `U1_LP_LANGUAGE` (a second, enclosure-free
computation of the minimal forbidden set, cross-checked by a third,
numeric one), `R4_STURMIAN_THROUGH_12`, `R7`.

## N14. One exact certificate for every non-Sturmian factor at once

For a word `w = delta_0 ... delta_(m-1) in {1,2}^m` put
`S_i = sum_(l<i) delta_l`, `c_i = S_i - i beta`, and

```
A(w) = max( 0, max_{delta_i = 1} (t - c_i) ) ,
B(w) = min( 1, min_{delta_i = 2} (t - c_i) ) ,      g(w) = A(w) - B(w) .
```

Every one of these quantities lies in `Z + Z beta`, so all comparisons are
exact rational tests: `r^(a + b beta) = (3/2)^a 2^b`, and `a + b beta > 0`
iff `(3/2)^a 2^b > 1`.

> **CANDIDATE THEOREM N14 (candidate proof, tier 0).**
>
> 1. **(Language.)** `w` is a factor of the Sturmian coding of rotation
>    `alpha` iff `A(w) < B(w)`.
> 2. **(Realized certificate.)** If `w` occurs on a positive shortcut
>    orbit with every participating even-pass output at height at least
>    `H`, then `g(w) < m eps_H`. Equivalently, `w` is banned at
>    all-output height `>= H` as soon as `(1 + 1/n_H)^m <= r^(g(w))` — a
>    rational inequality.
> 3. **(Diophantine floor.)** For every non-Sturmian `w` of length `m`,
>    `g(w) >= G(m) := min_{1 <= k <= m} || k beta || > 0`, where `||.||`
>    is the distance to the nearest integer.
> 4. **(Uniform fence.)** With `M(H) := max{ m : m eps_H <= G(m) }`:
>    every realized offset factor of length at most `M(H)`, on any segment
>    whose participating outputs all have height at least `H`, is
>    Sturmian; and `M(H) -> infinity` as `H -> infinity`.

*Proof.* (1) The coding constraints on the intercept `u = q_0` are
`u in [0,1)`, `q_i = u + c_i >= t` at each label 1, and `q_i < t` at each
label 2. The label constraints alone keep every `q_i` in `[0,1)`: label 2
gives `q_(i+1) = q_i + alpha < t + alpha = 1` and `q_(i+1) > 0`; label 1
gives `q_(i+1) = q_i - t >= 0` and `q_(i+1) < 1 - t < 1`. So the affine
system without reduction mod 1 is exactly the rotation coding, and it
reads `A(w) <= u < B(w)`: feasible iff `A(w) < B(w)` (`A = B` never
occurs: two candidate endpoints are distinct linear forms in `Z + Z beta`
— equality would force an integer multiple of `beta` into `Z`, against
irrationality — except the pair `0, 1`, which differ outright).

(2) By (N9.2), `p_i = u + c_i + D_i` with `u = p_0` and
`D_i = sum_(l<i) d_l`, where `0 <= d_l <= eps_H` because `y_l >= n_H`.
Each label-2 constraint (N9.4) gives `u < t - c_i - D_i <= t - c_i`, and
(N9.3) gives `u < 1`; so `u < B(w)`. Each label-1 constraint (N9.5) gives
`u >= t - c_i - D_i - eps_H >= t - c_i - (i+1) eps_H >= t - c_i - m eps_H`,
and (N9.3) gives `u >= -eps_H >= -m eps_H`; so `u >= A(w) - m eps_H`.
Hence `A(w) - m eps_H < B(w)`, i.e. `g(w) < m eps_H`. Exponentiating base
`r` turns the ban condition into the displayed rational inequality.

(3) `g(w)` is a difference of two of the quantities `0`, `1`, `t - c_i`,
so it is one of: `c_j - c_i = (S_j - S_i) - (j - i) beta` with
`1 <= |j - i| <= m - 1`; `t - c_i - 1 = (i+1) beta - (S_i + 2)` with
`i + 1 <= m`; `c_j - t = (S_j + 1) - (j+1) beta` with `j + 1 <= m`; or
`0 - 1 = -1` — and the last case is feasible by (1), so it never occurs
for non-Sturmian `w`. In each surviving case `g(w) = ±(N - k beta)` with
`1 <= k <= m` and `N` an integer, so `|g(w)| >= || k beta || >= G(m)`;
and for non-Sturmian `w`, `g(w) >= 0` by (1) and `g(w) != 0` because
`beta` is irrational (classical; equivalently `log_2 3` is irrational).
Note `|| k beta || = || k alpha ||`, since `k beta = 2k - k alpha`.

(4) If `m eps_H <= G(m)` then, `G` being nonincreasing and `m' eps_H`
increasing in `m'`, also `m' eps_H <= G(m')` for every `m' <= m`; so by
(2)+(3) no non-Sturmian word of length at most `m` occurs with all outputs
at height `>= H`. For fixed `m`, `eps_H -> 0` as `H -> infinity` while
`G(m) > 0` is fixed, so `M(H) -> infinity`. ∎

**This subsumes the per-word certificates.** `r^(g(w))` is exactly the
constant each of N10-N13 derived by hand: `32/27` for `11`, `256/243` for
`121`, `2187/2048` for `2222`, `531441/524288` for `2221222`,
`2^27/3^17` for `1221221221` (`U1_GAP_REPRODUCES_CERTIFICATES`,
`R3_LP_GAPS`). The per-word arguments remain sharper — they spend `(i+1)`
error terms at the binding index rather than `m` — so N14 buys uniformity
in the word, not sharpness in one word. It also replaces any compactness
argument for the qualitative statement "every fixed non-Sturmian factor
has some height fence": (2)+(3) give `H(w) = min{ H : m eps_H <= g(w) }`
explicitly, with no limit, no subsequence, and no coding-boundary
perturbation.

**The `11` ban inside the phase engine (self-containment).**
`g("11") = 2 beta - 3`, `r^(g) = 32/27`, and two error terms at
`n_6 = 12` give `(13/12)^2 = 169/144 = 1.17361... < 32/27 = 1.18518...`:
`11` is impossible with both outputs at height at least 6. Residually,
some output at height `<= 5` forces `e_0 <= 6`, `k_0 <= 7`,
`x_0 < n_8 = 27`, and replaying every even source below 27 gives exactly
`{2, 4}`, each with minimum output height 1 (`U3_ELEVEN_BAN_IN_PHASE`).
This re-proves N6's content inside this single instrument — `4 -> 2 -> 1`
and the terminal cycle's `x_0 = 2` are the complete exceptions — so the
through-12 corollary of N13 needs no import from the freed-window
abstraction.

**Computed values (exact; nearest integers in `|| k beta ||` certified by
the integer test, never by float).**

```
G(2) = 2 - beta       G(3) = G(4) = 3 beta - 5     G(7) ... G(20) = 12 - 7 beta
G(24) = 24 beta - 41  G(31) = 53 - 31 beta

fence by length:  m <= 2 : H = 7    m <= 3 : H = 10    m <= 4 : H = 11
                  m <= 7 : H = 16   m <= 12 : H = 17   m <= 20 : H = 18
                  m <= 24 : H = 19  m <= 31 : H = 24

M(10) = 3   M(12) = 6   M(16) = 9   M(17) = 14   M(18) = 21   M(20) = 30
M(24) = 38  M(25) = 57
```

The table's search ceiling is `m < 60`; values reported at 59 by the
evidence are the ceiling, not the true `M(H)` (`U2_UNIFORM_FENCE`,
`R5_G_AND_FENCE_TABLES`).

**Rate (conditional result, labelled as such).** Any effective
irrationality measure `|| k beta || >= c k^(-kappa)` — of the kind
Baker-type theory for linear forms in two logarithms supplies — upgrades
`M(H) -> infinity` to `M(H) >= (c' n_H)^(1/(1+kappa))`, polynomial in the
height scale. No constant is asserted here and none was consulted; the
unconditional content is `M(H) -> infinity` with the exact table above.

### N14.1. The subshift ceiling, unconditionally

> **CANDIDATE COROLLARY N14.1 (candidate proof, tier 0).** Let a positive
> shortcut orbit be divergent (`x_t -> infinity` in the kernel's sense).
> Then every word occurring infinitely often in its offset word is
> Sturmian of slope `alpha`; equivalently, every limit point of the shift
> orbit of the offset word lies in the Sturmian subshift `X_alpha`.

*Proof.* Divergence means only finitely many even passes have output
below any fixed height `H`. Fix non-Sturmian `w` of length `m`; by
N14(2)-(3) every occurrence of `w` has some participating output below
`H(w)`, a pass index from a finite set, and each pass index participates
in at most `m` occurrence positions — so `w` occurs finitely often. Any
word in the shift-limit set has all of its factors occurring infinitely
often in the offset word, hence all Sturmian, hence lies in `X_alpha` (a
subshift is determined by its language). The offset word is infinite
because every infinite orbit has infinitely many even passes (D2/N4). ∎

**Consequence for the programme (the load-bearing use).** N8 proved that
a Sturmian offset word has discrepancy `|sum_(i<N) delta_i - N beta| <= 1`
and drew the factor-forcing ceiling *conditionally* on the window
hierarchy converging to the Sturmian language — a conditional standing on
the route's Z-number wall. N14.1 reaches the ceiling on the integral side
with no such hypothesis:

> **the factor-forcing programme cannot kill L527.** No forbidden-factor
> statement about the offset word — at any factor length, from any window
> scale, exact or freed — can contradict an H1-TENDING divergent orbit,
> because the realized word's shift-limit set already lies in a subshift
> every element of which is compatible with the deficit demand by N8.

This is a walling brick for a pose family, not a kill. It says nothing
about the surviving intercept/jitter channel and claims nothing about it:
no `E_k` stabilization, no Z-number consequence, no Collatz conclusion.

## N15. The rotation-coding discrepancy set is exactly the doubled class boundary

First, the jitter never sits on its endpoints:

> **LEMMA N15.0 (candidate proof, tier 0).** `0 < theta_k < 1` for every
> `k >= 1` (sharpening N5's recorded `theta_k in [0, 1)`).

*Proof.* From `n_(j+1) = r n_j + (n_j mod 2)/2`,

```
theta_k = (1/2) sum_(i>=0) (n_(k+i) mod 2) (2/3)^(i+1)
```

exactly. So `theta_k = 0` iff `n_j` is even for ALL `j >= k` — impossible:
for even `n_j`, `v_2(n_(j+1)) = v_2(3 n_j / 2) = v_2(n_j) - 1` strictly
decreases, so the first odd boundary at or after `k` has index exactly
`k + v_2(n_k)`. And `theta_k = 1` iff `n_j` is odd for ALL `j >= k` —
impossible: on odd `n` the boundary recursion is the shortcut odd step
`n -> (3n+1)/2`, and a forward all-odd run of length `s` forces
`n ≡ 2^s - 1 (mod 2^s)`, so the run starting at odd `n_k` has length
exactly `v_2(n_k + 1)` and the first even boundary at or after `k` has
index `k + v_2(n_k + 1)`. ∎

Machine leg: `THETA_INTERIOR` (both index predictions checked exact for
`k <= 400`; the enclosure `0 < theta_k < 1` at a `K = 300` `Fraction`
`M`-sandwich for `k <= 60`; the tail-sum identity consistent with the
enclosure).

> **CANDIDATE THEOREM N15 (candidate proof, tier 0).** For an even source
> `x` with `k = ell(x)` and `y = x/2`, the realized offset test of N2
> (`delta = 1` iff `y >= n_(k-1)`) and the ideal rotation test of N5
> (`delta = 1` iff `y >= M r^(k-1)`) disagree iff `y = n_(k-1)`. The
> disagreement set over all even sources is therefore exactly
>
> ```
> { 2 n_(k-1) : k >= 2 } ,
> ```
>
> one source in EVERY length class, always in the direction "realized 1,
> ideal 2".

*Proof.* `M r^(k-1) = n_(k-1) + theta_(k-1)` with `0 < theta_(k-1) < 1`
(N15.0). A disagreement of the kind realized-1/ideal-2 means
`n_(k-1) <= y < n_(k-1) + theta_(k-1)`, an interval of length less than 1
containing exactly one integer, `y = n_(k-1)`. The reverse kind is empty:
`y < n_(k-1)` implies `y < M r^(k-1)`. The source `x = 2 n_(k-1)` really
lies in class `k`: `n_k <= 2 n_(k-1)` (from `n_k = ceil(3 n_(k-1)/2)`)
and `2 n_(k-1) < (9/4) n_(k-1) <= n_(k+1)`. ∎

In phase coordinates: the realized threshold is `t - tau_k` with
`tau_k = -log_r(1 - theta_(k-1) r^(-(k-1))/M) > 0`, so the jitter band is
exponentially thin in the height and contains exactly one even source per
class. The two smallest boundary sources are `x = 2` and `x = 4` — the
terminal cycle and its entry head the jitter set, which is consistent
with the `{2, 4}` exception set of N14's `11` clause.

**Consequence (the (G3) demand, sharply posed).** By N9 the realized
offset word is the coding of the drifting phase orbit against the exact
threshold `t`, except at the passes with `x_i = 2 n_(k_i - 1)`. So the
deviation of the realized word from a rigid rotation coding has exactly
two components, and no others:

1. **intercept drift** — the accumulated `+1` income `sum_i d_i`, which
   is `o(E)` on divergent orbits by N4 and summable exactly when
   `sum_i 1/y_i < infinity`;
2. **boundary hits** — the passes with `x_i = 2 n_(k_i - 1)`, one
   candidate source per length class.

The tail-coherence question of (G3) becomes: *can a positive shortcut
orbit hit the explicit thin set `{2 n_(k-1) : k >= 2}` infinitely often,
or accumulate unbounded drift `sum d_i`?* If neither, its offset word is
eventually the coding of a rotation orbit with a convergent intercept,
and N8 pins the discrepancy.

**Not proved, recorded as the surviving obligation.** The Borel-Cantelli
exclusion (the phase bands have widths `~ r^(-k)`, which are summable)
needs equidistribution of the realized phase sequence — the route's
recorded Z-number wall; not claimed. The deterministic alternative needs
a lower bound `|p_i - t| >= c i^(-(1+eps))`, a Diophantine property of
the orbit's *intercept* rather than of `alpha`, which is not available;
not claimed. This is exactly why the coherence channel survives, now as
an explicit proof obligation rather than a vague demand.

**Relation to N5.** N5's measured "1-2 exceptional even `x` per class"
compares the composite ideal instrument (ideal length function AND ideal
threshold); N15 isolates the threshold test at the exact class index and
gets exactly one. A sharpening of N5's residual-channel description, not
a correction of it.

Support: `U5_THRESHOLD_DISCREPANCY` (classes 2..28 scanned whole with the
certified `M`-sandwich: each class's disagreement set exactly
`{2 n_(k-1)}`, direction fixed, none undecidable), `THETA_INTERIOR`, and
independently `R8_U5_EXACT_CLASSES` (classes 2..24, a second exact
implementation).

For the sections below, enumerate the even sources of a positive shortcut
orbit as `x_i` with `y_i = x_i/2`, odd-run lengths `h_i >= 0`, offsets
`delta_i in {1,2}`, lifted phase `p_i`, and drift `d_i >= 0`, all as in N9,
and write

```
D_N     = sum_(i<N) (delta_i - beta),
Drift_N = sum_(i<N) d_i.
```

These sections live on the integral side of the completion pair: their
non-positional inputs are actual orbit integrality, injectivity under
divergence, and the exact integer boundary sequence. A finite positional
window supplies none of these facts.

## N16. Exact discrepancy–drift conservation (derived corollary of N9)

> **CANDIDATE COROLLARY N16 (candidate proof, tier 0; a restatement of filed
> N9, not an independent novelty claim).** For every positive shortcut orbit
> and every `N`,
>
> ```
> D_N + Drift_N = p_N - p_0,
> ```
>
> and, exactly,
>
> ```
> -1 - log_r(1 + 1/x_N)
>       < D_N + Drift_N
>       < 1 + log_r(1 + 1/x_0).                         (N16.1)
> ```
>
> Consequently the two-sided sequence `(D_N)` is bounded if and only if the
> nondecreasing sequence `(Drift_N)` is bounded. On the terminal cycle each
> pass has `delta_i - beta = -t` and `d_i = t`, so equality is balanced term
> by term. On a divergent orbit N16 and filed N4 give the familiar mean pin
> `(1/N) sum delta_i -> beta`.

*Proof.* Filed N9.2 is

```
p_(i+1) - p_i = delta_i - beta + d_i.
```

Summing gives the displayed equality. Filed N9.3 gives

```
-log_r(1 + 1/x_j) <= p_j < 1.
```

Use the lower inequality at `j = N` and the strict upper inequality at `j = 0`
for the left side of (N16.1); reverse the endpoint roles for the right side.
Every even source is at least 2, so each endpoint logarithm is at most
`log_r(3/2) = 1`. Thus `p_N - p_0` always lies in `(-2, 2)` and the displayed
window has length at most 4. Along tail intervals whose two endpoint heights
tend to infinity, its endpoints tend to `-1` and `1`.

Since `|p_N - p_0| < 2`, bounded drift gives bounded `D_N`, and bounded `D_N`
gives `0 <= Drift_N <= |D_N| + 2`. Here and below "bounded discrepancy" means
two-sided bounded partial sums. Finally, on the terminal cycle

```
x_i = 2, y_i = 1, h_i = 1, delta_i = 1,
d_i = log_r(1 + (1 - r^(-1))) = log_r(4/3) = beta - 1 = t.
```

For a divergent orbit, filed N4 says `Drift_N = o(N)`; divide N16 by `N` to
recover the mean pin. This last clause is a consistency check, not new
content — the identity `d_i = sum_(l<h_i) log_r(1 + 1/(3 z_l))` over the run's
odd values `z_l` shows the two drift accountings are the same object. ∎

> **COROLLARY N16.2 (candidate proof, tier 0).** On every positive shortcut
> orbit and for every `N`, `D_N < 2` — unconditionally, with no divergence, no
> H1, and no boundedness hypothesis.

*Proof.* `D_N = (p_N - p_0) - Drift_N` by N16, `p_N < 1` and `p_0 >= -1` by
N9.3 (even sources are `>= 2`, so `log_r(1 + 1/x) <= 1`), and `Drift_N >= 0`
by N9.2. ∎

Consequently the boundedness equivalence of N16 is one-sided in content: the
upper bound is automatic, so "bounded discrepancy" means exactly "`D_N`
bounded **below**", and that is what is equivalent to bounded accumulated `+1`
drift. Recording it this way removes a reading in which the equivalence could
look symmetric.

**Sign-site.** The map's `+1` is all of `d_i`; deleting it sets the drift
factor to 1, makes `D_N = p_N - p_0`, and breaks the exact exponentiated
conservation predicate `A_CONSERVATION_EXACT` in the evidence.

**Novelty diff.** D1–D3 already carry the length telescope, N4 the asymptotic
drift accounting, N8 a bounded-discrepancy identity conditional on an exact
Sturmian word, and N9 both the one-step recurrence and the phase bounds. N16
is exactly N9 telescoped, with its sharp endpoint window and unconditional
boundedness equivalence made explicit. It is filed as a named
corollary/restatement, not as a new engine.

## N17. Boundary excursion and return-set equivalence

Let

```
n_1 = 1,  n_(j+1) = ceil(3 n_j / 2),
B = {n_j : j >= 1},
H = {2 n_j : j >= 1}.
```

A hit of the filed thin source set (N15) is a visit by an even source to `H`
(`ell(2 n_j) = j + 1`, proved inside N15, so `H` is the thin set in its
height-indexed form).

### N17.1. The exact excursion

> **CANDIDATE LEMMA N17.1 (candidate proof, tier 0; corrected at the terminal
> exception).** A thin hit `x_i = 2 n_j` lands at `T(x_i) = y_i = n_j`.
> Starting at `n_j`, put `s = v_2(n_j + 1)`. The boundary values
>
> ```
> n_j, n_(j+1), ..., n_(j+s)
> ```
>
> form the exact consecutive boundary segment of the shortcut orbit: the
> first `s` values are odd, each odd shortcut step is the boundary recursion,
> and `n_(j+s)` is even. The next step halves this even boundary off `B`,
> except for the unique terminal exception `n_2 = 2 -> n_1 = 1`. If `n_j` is
> even then `s = 0`, so the halving exit is immediate.

*Proof.* The landing statement is `T(2 n_j) = n_j`. Filed N15.0 proves that
the first even boundary at or after `n_j` occurs at index `j + v_2(n_j + 1)`;
for every preceding odd value,

```
T(n_l) = (3 n_l + 1)/2 = ceil(3 n_l / 2) = n_(l+1).
```

It remains to identify when halving an even boundary stays in `B`. If
`n_a = 2 n_b`, monotonicity gives `a > b`. If `a >= b + 2`, then

```
n_a >= n_(b+2) >= r^2 n_b = (9/4) n_b > 2 n_b,
```

impossible. If `a = b + 1`, the equation `ceil(3 n_b / 2) = 2 n_b` forces
`n_b = 1`; hence `(a, b) = (2, 1)`. Conversely `n_2 = 2 n_1`. This proves
both the exit and its sole exception. ∎

### N17.2. How an orbit can enter the boundary

> **CANDIDATE LEMMA N17.2 (candidate proof, tier 0).** If `T(z) = n_j`, then
> exactly one of the following holds:
>
> 1. `z` is even and `z = 2 n_j` is a thin source;
> 2. `j >= 2`, `z` is odd, `n_(j-1)` is odd, and `z = n_(j-1)` — the arrival
>    is the next rung of the excursion in N17.1.

*Proof.* The even case is immediate. In the odd case `z = (2 n_j - 1)/3`. If
`n_(j-1)` is odd, the boundary recursion gives exactly
`n_j = (3 n_(j-1) + 1)/2`, hence `z = n_(j-1)`. If `n_(j-1)` is even, then
`2 n_j = 3 n_(j-1)`, so `2 n_j - 1` is not divisible by 3 and no integer odd
predecessor exists. For `j = 1` neither an odd predecessor nor a previous
boundary exists. ∎

### N17.3. The reduction theorem

> **CANDIDATE THEOREM N17 (candidate proof, tier 0).** For a divergent
> positive shortcut orbit, the following are equivalent:
>
> 1. its even-source sequence hits `H` infinitely often;
> 2. after one finite prefix it is the forward orbit of some boundary value
>    `n_j` and it visits `B` infinitely often.
>
> Distinct hits land at distinct boundary values, every later landing lies in
> the forward orbit of every earlier landing, and their boundary indices tend
> to infinity. Therefore the boundary-hit arm of the H1-TENDING obligation is
> exactly:
>
> ```
> no boundary seed n_j has a divergent H1-TENDING forward orbit
> which returns to B infinitely often.                         (N17.1R)
> ```

*Proof.* A divergent orbit repeats no value: a repeat in a deterministic
orbit makes the tail periodic and finite, contradicting eventual tending to
infinity. It also never enters the terminal cycle.

Every thin hit lands at a boundary by N17.1, so infinitely many hits give an
infinite set of boundary visits and the tail after the first landing is a
boundary-seed orbit. Injectivity makes the landed boundary values distinct;
each value is visited at most once, so only finitely many hits sit below any
bound and the hit indices tend to infinity.

Conversely, partition the visits to `B` into maximal consecutive-time blocks.
N17.1 and the exclusion of the terminal cycle make every block finite: an odd
boundary climbs for exactly `v_2(n + 1)` rungs and then exits; a nonterminal
even boundary exits immediately. Infinitely many boundary visits therefore
give infinitely many block entrances. Apart from the first seed entrance,
each entrance comes from outside `B`; N17.2 rules out its odd-predecessor
case (that predecessor is itself a boundary value, i.e. inside `B`), so its
predecessor is the thin source `2 n_j`. Hence there are infinitely many thin
hits. Divergence, H1 in its printed TENDING form, and infinite-return status
are all unchanged by deleting a finite prefix, which proves (N17.1R). ∎

**Terminal witness.** `{1, 2} = {n_1, n_2}` is a forward orbit inside `B` and
returns at every step, but it is not divergent. Thus the divergence
hypothesis is necessary in both directions in which finite excursion blocks
are used.

**Sign-site.** On an odd boundary the equality
`T(n) = (3n + 1)/2 = ceil(3n/2)` is precisely the map's `+1`. Replacing the
boundary recursion by `floor(3n/2)` breaks `B_CLIMB_LAW`.

### N17.C. Finite return census (computational evidence only)

The exact driver (`evidence/util/boundary_return_check.py`) enumerated `n_j`
for `1 <= j <= 10000`, ran each forward shortcut orbit to its first `1` with
a cap of 1,000,000 steps, and recorded every visit to `B` and every maximal
consecutive boundary excursion. All 10,000 seeds reached `1`; the maximum
stopping time in this finite set was 29,130 shortcut steps. The tables
contain 60,854 boundary visits (including the 10,000 seed visits), split
exactly as

```
seed = 10000, ladder_odd = 19955, thin_even = 30899,
```

with 30,900 excursion rows. Every nonterminal thin re-entry in this finite
census has boundary index strictly below its seed index; the largest such
re-entry index is 12. This finite descent pattern is calibration only: it
neither proves return finiteness nor supplies a uniform theorem beyond
`j = 10000` — and it is a statement about the boundary-seeded family only:
nothing is claimed, in either direction, for the thin re-entry indices of
non-boundary seeds. The exact row tables (`boundary_return_census.tsv`,
`boundary_excursions.tsv`, seed values keyed by index in
`boundary_seeds.tsv`) are written to the driver's `--out-dir` on each run;
committed outputs carry no evidentiary weight.

## N18. Drift is exactly non-summable class occupancy

For a divergent orbit define the length class

```
C_k = {n_k, ..., n_(k+1) - 1},
s_k = |C_k| = n_(k+1) - n_k,
W_k = #{i : h_i >= 1 and ell(y_i) = k}.
```

> **CANDIDATE THEOREM N18 (candidate proof, tier 0; strengthened to an
> equivalence).** For every positive orbit,
>
> ```
> d_i = 0 iff h_i = 0,
> 1/(3 y_i) <= d_i < 3/y_i        when h_i >= 1.           (N18.1)
> ```
>
> Hence
>
> ```
> sum_i d_i = infinity
>   iff sum_(i : h_i >= 1) 1/y_i = infinity.               (N18.2)
> ```
>
> If the orbit is divergent, then its `y_i` are distinct and
>
> ```
> sum_(i : h_i >= 1) 1/y_i = infinity
>   iff sum_k W_k / s_k = infinity.                        (N18.3)
> ```
>
> Consequently every divergent orbit lies in exactly one of the two regimes
>
> ```
> (a) (D_N) is bounded and sum_k W_k / s_k < infinity;
> (b) D_N -> -infinity up to a bounded error and
>     sum_k W_k / s_k = infinity.                          (N18.4)
> ```

*Proof of (N18.1)–(N18.2).* Put

```
u_i = (1 - r^(-h_i)) / y_i.
```

It is zero exactly when `h_i = 0`. If `h_i >= 1`, then

```
1/(3 y_i) <= u_i < 1/y_i <= 1.
```

For every `0 <= u <= 1`,

```
u <= log_r(1 + u) < 3u   (u > 0 for the strict upper bound).  (N18.5)
```

For the lower bound, the concave function `f(u) = ln(1 + u) - u ln(3/2)` is
nonnegative at both endpoints of `[0, 1]`, so it lies above their chord. For
the upper bound, `ln(1 + u) <= u` and

```
ln(3/2) = integral_[1, 3/2] dt/t > (1/2)(2/3) = 1/3.
```

Apply (N18.5) to `u_i` to obtain (N18.1). Termwise comparison of nonnegative
series proves (N18.2). This is the exact sign-site: without the odd-map `+1`,
every `u_i` and `d_i` would be zero.

*Proof of (N18.3).* A divergent orbit is injective by N17's argument, hence
its even sources `x_i` and their halves `y_i` are distinct. N1 gives

```
s_k = ceil(n_k / 2),       s_k <= n_k <= 2 s_k.
```

For every `y in C_k`, therefore,

```
s_k <= y < n_k + s_k <= 3 s_k,
1/(3 s_k) < 1/y <= 1/s_k.                                 (N18.6)
```

Sum (N18.6) over the `W_k` distinct visited values in each class and then
over classes. The two positive series diverge together, proving (N18.3).

*Proof of (N18.4).* N16 says bounded `D_N` is equivalent to bounded drift.
Since drift partial sums are nondecreasing, failure of boundedness means
divergence to infinity; N16 then gives `D_N = -Drift_N + O(1) -> -infinity`.
Equations (N18.2)–(N18.3) identify the corresponding occupancy regime. The
alternatives are disjoint as well as exhaustive. ∎

The honest occupancy conclusion is **non-summability of the fractions**
`W_k / s_k`. A uniform positive lower bound along an infinite subsequence
does not follow: a sequence of shares comparable to `1/k` is non-summable and
still tends to zero. No such density strengthening is claimed.

**Terminal witness.** On `1 <-> 2`, every even pass has `y_i = 1`, `h_i = 1`.
Class 1 is visited with infinite multiplicity, so the distinctness used in
(N18.3) fails exactly as divergence requires. The termwise drift statement
(N18.1) remains true.

## N19. The rigorous three-arm composition

> **CANDIDATE COROLLARY N19 (candidate proof, tier 0).** Every divergent
> H1-TENDING orbit satisfies at least one of:
>
> 1. it has only finitely many boundary hits and finite total drift;
> 2. it is a boundary-seed tail returning to `B` infinitely often (N17);
> 3. `sum_k W_k / s_k = infinity` (N18).
>
> In arm 1, restrict to the tail of the pass sequence **after the last
> boundary hit** (finitely many exist, by the arm's hypothesis), and on that
> tail put `s_i = sum_(j >= i) d_j` and `q_i = p_i + s_i`. Then `s_i -> 0`
> and exactly
>
> ```
> q_(i+1) = q_i + delta_i - beta,
> q_(i+1) == q_i + alpha (mod 1),
> delta_i = 1 iff q_i - s_i >= t.                          (N19.1)
> ```
>
> Thus arm 1 is an exact rigid rotation lift observed through a threshold
> perturbation tending to zero.

*Proof.* If boundary hits are infinite, N17 gives arm 2. Otherwise pass to
the tail after the last hit. If drift is unbounded, N18 gives arm 3.
Otherwise its nonnegative series converges and arm 1 holds. From N9.2 and
`s_i = d_i + s_(i+1)`, the first identity in (N19.1) follows; reducing modulo
1 and using `-beta = alpha - 2` gives the second. On the retained tail no
pass is a boundary hit, so N15 says the realized and ideal threshold tests
agree: `delta_i = 1 iff p_i >= t iff q_i - s_i >= t`. ∎

This is deliberately weaker and more exact than calling arm 1 "eventually an
exact fixed-intercept mechanical word." A threshold perturbation tending to
zero can still cross the cut infinitely often without a Diophantine
separation bound; that unavailable bound is precisely the filed frontier. H1
is carried only as the TENDING-form ambient demand and is not used to
manufacture an extra symbolic conclusion.

## N20. The excursion pins the intercept: the boundary-hit arm is an `alpha` problem

Notation as in N9/N15: `n_k = M r^k - theta_k` with `0 < theta_k < 1`
(N15.0), and `alpha = 2 - beta = 1 - t`.

> **CANDIDATE LEMMA N20.1 (candidate proof, tier 0) — exit-side pinning.** If
> an even source satisfies `x_i = n_a`, then `ell(x_i) = a` and
>
> ```
> p_i = log_r(1 - theta_a r^(-a) / M)  in  ( -2 r^(-a) / (M ln r),  0 ) .
> ```

*Proof.* `ell(n_a) = a` by N1, so
`p_i = log_r(n_a / (M r^a)) = log_r(1 - theta_a r^(-a) / M)`, which is
negative because `theta_a > 0` (N15.0). For the lower bound use
`-log_r(1 - z) <= 2z / ln r` on `[0, 1/2]` (from `-ln(1 - z) <= z/(1 - z)`).
Its applicability needs `z = theta_a r^(-a) / M <= 1/2`: an even source
cannot be `n_1 = 1`, so `a >= 2` and `z < r^(-2) / M = (4/9)/M < 1/2` since
`M > 1`. (At `a = 1` the bound would fail — the hypothesis "even source" is
what excludes it.) ∎

The hit side is filed content, restated for use: at a thin hit
`x_i = 2 n_(k-1)` of height `k`, N15 gives `p_i = t - tau_k` with
`tau_k = -log_r(1 - theta_(k-1) r^(-(k-1)) / M) > 0`, and the same lemma
gives `tau_k <= 2 theta_(k-1) r^(-(k-1)) / (M ln r) < 3 r^(-k) / (M ln r)`
(the `z <= 1/2` check passes for every `k >= 2`).

> **CANDIDATE THEOREM N20 (candidate proof, tier 0) — the master relation.**
> Let `i < i'` be even passes with `x_i = n_a` (an even boundary value) and
> `x_(i') = 2 n_(k-1)` (a thin hit of height `k`). Put `m = i' - i` and
> `G = sum_(i <= j < i') d_j >= 0`. Then, exactly,
>
> ```
> (m+1) alpha + G  ==  tau~_a - tau_k   (mod 1),      tau~_a = -p_i > 0 ,
> ```
>
> with `|tau~_a - tau_k| <= C r^(-min(a,k))` for the explicit constant
> `C = 3 / (M ln r) < 8`; and hence, whenever `|tau~_a - tau_k| < 1/2`,
>
> ```
> || (m+1) alpha + G || = | tau~_a - tau_k | ,
> || (m+1) alpha ||     <= G + C r^(-min(a,k)) .
> ```
>
> The guard `|tau~_a - tau_k| < 1/2` holds automatically whenever `k >= 3`:
> `n_j r^(-j)` is nondecreasing with `n_2 r^(-2) = 8/9`, so every jitter term
> entering `tau~_a` (`a >= 2`) and `tau_k` (`k >= 3`) is at most `M - 8/9`,
> giving both quantities `<= log_r(9M/8) < 1/2` — the last inequality being
> the exact rational test `(9M/8)^2 < 3/2`. The sole escape is hit height
> `k = 2`, i.e. the terminal thin source `x = 2`, which a divergent orbit
> never visits. No hypothesis is used in the congruence: not divergence, not
> H1, not bounded drift.

*Proof.* Telescoping N9.2 gives
`p_(i') - p_i = sum_j (delta_j - beta) + G`; the `delta_j` are integers and
`-m beta = m(alpha - 2)`, so `p_(i') - p_i == m alpha + G (mod 1)`.
Substitute N20.1 (`p_i = -tau~_a`) and N15's `p_(i') = t - tau_k`, then use
`t = 1 - alpha`, i.e. `-t == alpha (mod 1)`. For the constant:
`|tau~_a - tau_k| <= max(tau~_a, tau_k) <= max(2 r^(-a), 2r · r^(-k)) /
(M ln r) <= C r^(-min(a,k))` with `C = 3/(M ln r)` (`2r = 3`), and
`C < 8` since `M > 1` and `ln r > 3/8`. For the guard bound:
`theta_a r^(-a) = M - n_a r^(-a) <= M - 8/9` for `a >= 2`, and likewise at
`k - 1 >= 2`; `-log_r(1 - (M - 8/9)/M) = log_r(9M/8)`, and `log_r(9M/8) <
1/2 iff (9M/8)^2 < r`. When the guard holds, the congruence puts
`(m+1) alpha + G` within distance `< 1/2` of an integer shift of
`tau~_a - tau_k`, so the distance to the nearest integer is exactly
`|tau~_a - tau_k|`; the second display is the triangle inequality for
`|| · ||`. ∎

**What this does to the recorded wall.** The route page records the
deterministic half of the surviving obligation as needing "an intercept
Diophantine property that is not available". N20.1 removes the intercept:
every excursion resets the phase to `0` up to `O(r^(-a))`, so the recurrence
condition for the next hit is a statement about `|| M alpha ||` for the
explicit irrational `alpha`, not about an unknown intercept. By the theory of
best approximations, `|| M alpha ||` small forces `M` up the
continued-fraction denominator ladder of `alpha`
(`alpha = 0.2904887086485452230238...`, partial quotients
`[0; 3, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, ...]`, denominators
`3, 7, 24, 31, 179, 389, 9126, 18641, ...`), which is computable to any
range.

> **CANDIDATE COROLLARY N20.2 (candidate proof, tier 0) — gap sparsity.** Let
> a divergent orbit have infinitely many thin hits and `sum_i d_i <
> infinity`. Let `M_l = m_l + 1` be the pass-gap from each excursion exit
> (N17.1) to the next hit. Then `sum_l || M_l alpha || < infinity`.

*Proof.* N17.1 supplies an even-boundary pass after every hit (the climb from
`n_j` terminates at the even boundary `n_(j + v_2(n_j + 1))`, the orbit's
next even source; for even `n_j` the exit is the next pass), so N20 applies
to each consecutive (exit, hit) pair, and on a divergent orbit every hit has
`k >= 3`, so the guard holds. The `G_l` are disjoint blocks of a convergent
nonnegative series. For the error terms use
`r^(-min(a_l, k_(l+1))) <= r^(-a_l) + r^(-k_(l+1))`. Both index families are
distinct across `l`: a divergent orbit is injective (N17), `j -> 2 n_j` is
injective and N15 puts exactly one thin source per length class, so the hit
heights `k_(l+1)` are distinct; the exits are distinct orbit values
`n_(a_l)`, so the `a_l` are distinct. Hence both sums are dominated by
`sum_(j >= 1) r^(-j) < infinity`. ∎

**Rate (conditional result, labelled as such).** Any effective irrationality
measure `|| M alpha || >= c M^(-lambda)` — Baker-type linear forms in two
logarithms, the same generic citation shape N14's rate remark already
carries — upgrades N20.2 to exponential sparsity in the height:
`m + 1 >= (c / (G + C r^(-mu)))^(1/lambda)` for an exit at height `mu`. No
constant is asserted or consumed.

> **N20.3 (candidate proof, tier 0; conditional result where labelled) —
> iterated-exponential sparsity under exponential growth.** Let a divergent
> orbit have infinitely many thin hits and `y_j >= A rho^j` (`rho > 1`) in
> the pass index — a regime with finite total drift, since
> `d_j < 3/y_j <= (3/A) rho^(-j)` sums (N18.1), so N20.2 applies.
> With `i_l` the pass index of the exit following hit `l`, N18.1 gives
> `G_l <= (3/A) sum_(j >= i_l) rho^(-j)` and `r^(-mu_l) = O(1/y_(i_l))`, so
> N20 gives `|| M_l alpha || <= C' rho^(-i_l)` with `M_l = m_l + 1 <=
> i_(l+1) + 1`. Hence, under any effective irrationality measure
> `|| M alpha || >= c M^(-lambda)` (**conditional result**; no constant
> asserted), `i_(l+1) >= (c/C')^(1/lambda) rho^(i_l / lambda)`: the hit
> pass-indices grow iterated-exponentially. Unconditionally (best
> approximations only), `M_l` must exceed the continued-fraction denominator
> of `alpha` at scale `rho^(i_l)`.

**Fence (load-bearing).** N20/N20.2/N20.3 do **not** exclude infinitely many
hits, and they bound the gaps from **below** only: the thin set has one
source per class, so nothing here forbids an orbit from avoiding it for
arbitrarily long stretches, and `sum_l || M_l alpha || < infinity` is
satisfiable (take `M_l` along the `q_n` ladder). The package replaces an
unavailable intercept property with an available `alpha` property and leaves
one sharply posed obligation: an **upper** bound on the pass-gap between
consecutive boundary hits on a divergent orbit — a recurrence statement, of a
different kind from the exclusion statements the route's instruments
otherwise pose. Combined with N20.2, any such bound closes the boundary-hit
arm.

**Sign-site.** The `+1` enters twice and both are essential: as the drift `G`
in the congruence (the only non-integer, non-rotation term), and inside
`theta_k` via N15.0's `v_2(n + 1)` odd-run law, which is what makes both
pinnings one-sided (`p < 0` at exits, `p < t` at hits).

## N21. The drift arm forces a critically slow orbit

> **CANDIDATE THEOREM N21 (candidate proof, tier 0).** Let a divergent orbit
> have `sum_i d_i = infinity`, and let `V_k = #{t : ell(x_t) = k}`. Then for
> every positive summable `(c_k)` infinitely many `k` satisfy
> `W_k >= c_k s_k`; with `c_k = k^(-2)`, infinitely many `k` satisfy
> `V_k >= W_k >= s_k / k^2 >= (M r^k - 1) / (2 k^2)`. Consequently there are
> infinitely many times `t` with `x_t = O(t (log t)^2)`, and
> `liminf_t (log x_t) / t = 0`.

*Proof.* If `W_k < c_k s_k` for all large `k`, then `sum_k W_k / s_k`
converges, contradicting N18.3. `W_k <= V_k` since each counted pass puts a
distinct time at height `k` (the `y_i` are distinct by injectivity). The last
time at height `k` is at least the count minus one; class membership bounds
the value there by `n_(k+1) < M r^(k+1)`; eliminating `r^k` between the two
gives, at those times, `x_t < 3 k^2 (t + 1) + 3/2` with `k = O(log t)`, hence
the display and `liminf (log x_t) / t = 0`. ∎

**Contrapositive (the reading to consume).** A divergent orbit with positive
lower exponential growth rate has finite total drift, hence `D_N` bounded
(N16), hence an offset word that is a rigid-rotation coding up to a summable
threshold perturbation (N19 arm 1). Only critically slow divergent orbits can
pay N18's occupancy bill.

**Fence.** Critically slow divergent orbits are not excluded here; N4's
critical mean already permits them. N21 relocates the drift arm from
occupancy to growth rate, the form the route's other instruments can consume.

### N21.1. The deficit is the height gain, so H1-TENDING is rate-free

> **CANDIDATE LEMMA N21.1 (candidate proof, tier 0).** By D1
> (`sum_(i<N) delta_i = O - ell_t + ell_0`, exactly), the deficit satisfies
> `Delta(t) = O(t) - sum_i delta_i = ell_t - ell_0`. Hence the TENDING form
> of H1 (`Delta -> infinity`) is exactly `ell_t -> infinity` — divergence,
> with no growth rate.

H1 therefore cannot separate N21's two regimes, and no pose should attempt to
buy a rate from it: both the exponential-growth regime (finite drift, N20.3's
iterated-exponential hit sparsity if hits are infinite) and the critically
slow regime (non-summable occupancy) are admissible under the printed `1^d`
schedule.

## N22. Exact high-odd word count

> **CANDIDATE LEMMA N22 (candidate proof, tier 0).** If `s >= 1`, the number
> of binary words of length `s` having at least `3s/5` ones is at most
> `(197/100)^s`. Moreover, in any interval of `L` consecutive integers, the
> number having any one prescribed length-`s` shortcut parity prefix is at
> most `ceil(L/2^s) <= L/2^s + 1`.

*Proof.* Weight a word with `j` ones by `(3/5)^j (2/5)^(s-j)`; the weights of
all words sum to 1, and the weight is increasing in `j` (ratio `3/2`), so for
`j >= 3s/5` it is at least `B^(-s)` with `B^5 = 5^5/(3^3 2^2) = 3125/108`.
Hence the count is at most `B^s`, and the exact integer comparison

```
(197/100)^5 - 3125/108 = 198650580439/270000000000 > 0
```

gives `B < 197/100`. For the second assertion, L601's cylinder residue puts
all integers with a fixed length-`s` parity prefix in one class modulo `2^s`,
and a length-`L` interval meets one class at most `ceil(L/2^s)` times; the
additive `+1` is compulsory. ∎

The Bernoulli step is the classical Terras–Everett coefficient-counting
device; no novelty is claimed for N22. L601 is the carrying claim for the
residue transfer.

## N22.C. The exact constant certificate

Fix `theta = 49/50`, `s = ceil(k/2)`, `rho = 3/5`, `q = 197/100`, `K = 4000`,
and let `L_k` be the least integer with `L^50 >= n_k^49`, so
`n_k^(49/50) <= L_k <= 2 n_k^(49/50)` and `L_k <= n_k`. By induction on the
class recursion, `r^(k-1) <= n_k <= 2r^(k-1) - 1` and
`s_k = ceil(n_k/2) >= r^(k-1)/2`. For every integer `k >= K`:

```
2k <= 3 r^(49(k-1)/50)                                   (C1)
2^(50s) > 4^50 * 2 r^(k-1) * 3^(30s)                     (C2)
4 k^2 (197/200)^s < 1                                    (C3)
8 k^2 (197/100)^s < r^(k-1)                              (C4)
16 k^3 < r^((k-1)/50)                                    (C5)
```

Each is an exact rational test after clearing denominators: check (C1), (C5)
at `k = K` and (C2)–(C4) at `k = K, K+1`, then use the monotone ratios
`r^49 (k/(k+1))^50 > 1`, `2^52 > 3^32`, `(197/200)((k+2)/k)^2 < 1`,
`(197/225)((k+2)/k)^2 < 1`, `r (k/(k+1))^150 > 1`. From (C1) and `s <= k`,
`s/(3L_k) <= 1/2`, so with `u = 1/(3L_k)` and `C(s,j) <= s^j`,

```
(1+u)^s <= sum_(j>=0) (su)^j = 1/(1-su) <= 2.            (C6)
```

(C6) is the exact place where the odd-map `+1` is paid.

## N23. The drift arm is empty

> **CANDIDATE THEOREM N23 (candidate proof, tier 0).** Every divergent
> positive shortcut orbit has `sum_i d_i < infinity`. Equivalently, no
> divergent orbit satisfies `sum_k W_k/s_k = infinity`; N19's arm 3 is empty.

*Proof.* Fix `k >= K` and attach to every value `y` counted by `W_k` the
forward window `y, T(y), ..., T^s(y)`. Since `y >= n_k >= L_k`, exactly one
holds: **no dip** (every `T^j(y) >= L_k`, `1 <= j <= s`) or **dip**.

*No-dip.* The exact shortcut product is

```
T^s(y) = y * 3^O/2^s * prod_(0<=j<s, T^j(y) odd) (1 + 1/(3 T^j(y))),
```

with `O` the number of odd sources among the first `s` steps. Every source is
`>= L_k`, so (C6) bounds the product by 2; with `y < n_(k+1) < 2n_k` and
`T^s(y) >= L_k`,

```
3^O/2^s > L_k/(4 n_k) >= 1/(4 n_k^(1/50)).
```

If `O < 3s/5` then `50 O < 30 s`, and the 50th power gives
`2^(50s) < 4^50 n_k 3^(30s) < 4^50 * 2 r^(k-1) * 3^(30s)`, contradicting
(C2). So every no-dip value has a parity prefix counted by N22, and N22's
residue half gives

```
N_no-dip <= q^s (s_k/2^s + 1) = s_k (197/200)^s + (197/100)^s < s_k/(2k^2)
```

by (C3) and (C4) with `s_k >= r^(k-1)/2`.

*Dip.* A divergent orbit is injective (N17), so it takes fewer than `L_k`
lifetime values below `L_k`. A fixed low visit at orbit time `tau` can be the
selected dip of only the `s` start times `tau-s, ..., tau-1` — a union bound
over orbit times with serve radius `s`, needing no window disjointness. Hence

```
N_dip < s L_k <= 2k n_k^(49/50) < 4k r^(49(k-1)/50) < r^(k-1)/(4k^2)
      <= s_k/(2k^2)
```

by (C5). Adding, `W_k < s_k/k^2` for every `k >= K`. Were `sum_i d_i`
infinite, N18 would make `sum_k W_k/s_k` infinite and N21 would supply
infinitely many `k` with `W_k >= s_k/k^2`, contradicting the display at any
such `k >= K`. ∎

**Terminal witness.** `1 -> 2 -> 1` has positive drift at every even pass and
bounded values; it does not contradict N23 because N23 is
divergence-conditioned, and it fails at the load-bearing place — the same low
value recurs, so the lifetime capacity in the dip count is false without
injectivity.

Exact finite support: `occupancy_pincer_check.py` (P1–P11: the (N22.1)
comparison, the cleared (C1)–(C5) bases and step ratios at both parities, the
sign-site slack, the residue ceiling, small entropy/residue enumerations, the
terminal witness; five mutations rebuilding the certificate and failing
`P1_ENTROPY_BASE`, `P3_PARITY_FORCE`, `P6_DIP_CAPACITY`,
`P7_SIGN_SITE_SLACK`, `P8_RESIDUE_CEILING` by name) and, by
independently written instruments, `occupancy_pincer_recheck.py` (R1–R12,
including the end-to-end display `q^s (s_k/2^s + 1) + s L_k < s_k/k^2` at the
ACTUAL `n_k, s_k, L_k` for `k in {4000, 4001, 4500, 5000}`; five mutations
firing by name), `occupancy_constants_crosscheck.py` (17 checks: exact
binomial tails to `s <= 200`, (C1)–(C5) at `k = 4000..4011` and the 400
indices below `K`, end-to-end at `k` through 8000), and
`occupancy_mechanism_probe.py` (the pincer's implications tested on real
orbits: 493 no-dip windows all satisfy the forced-density display, tightest
ratio `~2.84`; the paid product's observed maximum `~1.0458 < 2`; the
serve-radius bound on 316 orbit-class pairs; the terminal-witness control).

## N23\*. The same count, unconditional, for all class visits

> **CANDIDATE THEOREM N23\* (candidate proof, tier 0).** For every divergent
> positive shortcut orbit and every `k >= 4000`,
> `V_k = #{t : ell(x_t) = k} < s_k/k^2`.

*Proof.* N23's counting never consumes the drift hypothesis — (N23.0) is only
the contradiction target — and never consumes `h_i >= 1` or the oddness of
`y`: the dichotomy at `y` needs only `y in C_k`, and both counts range over
all integers of `C_k`. Every orbit time at height `k` carries a distinct
value (injectivity, N17), so the two counts bound `V_k` verbatim. ∎

N23 is the special case `W_k <= V_k`; the drift statement follows as before.

## N23\*\*. Uniform explicit drift and discrepancy bounds

> **CANDIDATE COROLLARY N23\*\* (candidate proof, tier 0).** Every divergent
> positive shortcut orbit satisfies `sum_i d_i < 6001`, and `|D_N| < 6003`
> for every `N`. Both constants are absolute — independent of the orbit.

*Proof.* N18.1 gives `d_i = 0` when `h_i = 0` and `d_i < 3/y_i <= 3/n_k` for
`y_i in C_k`, so `sum_i d_i < sum_k 3 W_k/n_k`. For `k < 4000`, injectivity
alone gives `W_k <= |C_k| = s_k = ceil(n_k/2)`. For `k >= 4000`, N23\* gives
`W_k <= V_k < s_k/k^2`. Hence

```
sum_i d_i < sum_(k<4000) 3 ceil(n_k/2)/n_k + sum_(k>=4000) 3/k^2
          < 6000.9186... + 3/3999 < 6001,
```

the head being an exact 3999-term rational computation. N16.1
(`|D_N + Drift_N| < 2`, `Drift_N` nondecreasing) gives `|D_N| < 6003`. ∎

Since `D_N = sum_(i<N) delta_i - N beta`, this says the offset word of every
divergent orbit is a bounded-remainder sequence with an absolute bound.
Feeding this into N20.2's proof (whose two error sums are each at most
`C sum_(j>=1) r^(-j) = 2C < 16`) makes that corollary effective:
`sum_l ||M_l alpha|| < 6033` on every divergent boundary-hit orbit, so at
most `6033/eps` hits can have `||M_l alpha|| >= eps`.

Exact finite support: `occupancy_uniform_constants.py` (exact rational
head; printed bound `~6000.919361` through `k = 2*10^5` with the remaining
tail `< 7.5*10^(-4)`) and `occupancy_pincer_recheck.py` R7 (an
integer-certified per-term upper bound for the head, `6000.922619`, plus
the whole tail `3/3999`, total `< 6001`).

## N24. The occupancy bootstrap

> **CANDIDATE THEOREM N24 (candidate proof, tier 0).** With
> `lambda = 199/200`, every divergent positive shortcut orbit satisfies
> `V_k < s_k lambda^k` for every `k >= 4078`.

*Proof.* N23's dip step spends the crude capacity `#{t : x_t < L_k} < L_k`;
N23\* bounds that capacity far better, and the improvement feeds back.
Induct on `k`, with hypothesis `V_j < s_j lambda^j` for `4078 <= j < k`.
Since `L_k <= 4 r^(49(k-1)/50)` and `n_j >= r^(j-1)`, every value `< L_k`
lies in a class `j <= k' := ceil(49(k-1)/50) + 4` — certified by
`r^(50k') >= 4^50 r^(49(k-1))`. Hence

```
Lambda_k <= sum_(j <= min(4000,k')) s_j                      [telescoping]
          + sum_(4000 <= j <= min(k',4077)) s_j/j^2          [N23*]
          + sum_(4078 <= j <= k') s_j lambda^j               [induction],
```

the last sum being at most `(4/3)(597/197)(597/400)^k'` by `s_j <= 2r^(j-1)`
and `r lambda = 597/400 > 1`. Every tier is truncated at `k'`: classes above
`k'` hold no value below `L_k`. With the no-dip count unchanged, requiring
each of the four pieces to be below a quarter of `s_k lambda^k` (using
`s_k >= r^(k-1)/2`) closes for every `k` in the full period `[4078, 4127]`,
and each piece's 50-step growth factor is strictly below the budget's
`(597/400)^50` — over one period `k'` gains exactly 49 — so it closes for all
`k >= 4078`. ∎

> **CANDIDATE COROLLARY N24.1 (candidate proof, tier 0).** For every
> divergent positive shortcut orbit,
> `#{t : x_t < n_(k+1)} <= n_4078 + (796/197)(597/400)^k`. Because
> `(200/199)^81 > 3/2` exactly, `lambda^k <= r^(-k/81)`, so the bound has
> the shape `n_4078 + O(n_k^(1-eta))` with explicit `eta > 1/81`: the
> lifetime occupation of the region below `V` is `O(V^(1-eta))`, strictly
> sublinear against the trivial injectivity bound `V`.

The exponent is sharp for this `lambda`: `(200/199)^80 < 3/2 < (200/199)^81`
by exact integer comparison, so 81 is the least admissible integer exponent.
The rate itself is not optimal — the no-dip term caps `lambda` only by
`lambda^2 > 197/200`, so `lambda = 993/1000` (`eta > 1/58`) also clears it,
at a larger but still explicit threshold that is not computed here.

**Fence on N24/N24.1.** `n_4078` is astronomical, so both statements have
content only asymptotically. That is not vacuity — a divergent orbit is
infinite and always reaches the regime — but no finite computation exhibits
it, and N24.1 must never be quoted without its additive constant. N23\*\*
carries no such caveat: `sum_i d_i < 6001` holds from the first pass.

Exact finite support: `occupancy_bootstrap_check.py` (B0–B5: the `k'`
cover certificate, the least base `K2 = 4078` over the full 50-period, the
`k'` period law, every piece's 50-step growth factor strictly below the
budget's `(597/400)^50`, far spot checks to `2 K2`, the `eta > 1/100`
exponent; three mutations rebuilding and failing by name —
`kprime_pad_zero`, `tiers_untruncated` (the truncation of the middle tier
at `k'` is load-bearing: untruncated, no `K2 < 24000` closes), and
`lambda_nine_tenths` (the no-dip cap `lambda^2 > 197/200` is real)) and,
independently written, `occupancy_pincer_recheck.py` R10–R11 (the cover
comparison at exact `L_k`, and the four-piece closure at exact
`n_j, s_j` for `k in {4078, 4100, 4127, 4158, 4200}` — the tight base, the
interior, and the onset region where the induction tier turns nonempty)
with the sharpened exponent booleans
`(200/199)^80 < 3/2 < (200/199)^81` (R8).

## N23.1. Consequence cascade

> **CANDIDATE COROLLARY N23.1 (candidate proof, tier 0).** Every divergent
> H1-TENDING orbit lies in N19 arm 1 or arm 2; arm 3 is absent. On every
> divergent boundary-hit orbit the finite-drift hypothesis of N20.2 is
> automatic, so `sum_l ||M_l alpha|| < infinity` (and, by N23\*\*, `< 6033`).
> On the finite-hit tail the perturbation `s_i = sum_(j>=i) d_j` is always
> defined and tends to zero.

This consumes no H1 property: N23 holds for every divergent positive shortcut
orbit. H1 remains only the printed TENDING-form ambient demand in the L527
application. **Scope fence:** arm 3 is emptied, but critical slowness is not
excluded — a critically slow divergent orbit could still live in arm 2, and
the boundary-hit arm is untouched.

## Sign-site, completion pair, and ghost verdict (N22–N24.1)

**Completion pair.** Positional completion: all parity words, each occupying
one residue class mod `2^s` (L601). Realized/integral completion: one
injective orbit, hence a finite lifetime capacity below `L_k`. Neither side
alone gives the pincer — the entropy count is positional, the dip count is
orbit-global and non-positional.

**Transfer identities, by carrying claim.** L601 (cylinder residue) carries
the no-dip count; L607/N18 and N21 carry the drift-to-occupancy bill;
L607/N17 carries injectivity; L607/N16 carries the discrepancy translation.

**Sign-site.** The `+1` is exactly the drift `d_i` whose divergence creates
the bill, and it reappears in every factor `1 + 1/(3T^j(y))`; (C6) pays it by
the factor 2. Deleting that factor would make the odd-density threshold
spuriously stronger.

**Ghost verdict.** Not a factor-language instrument: it consumes actual
integer orbit values, injectivity, absolute class capacities, and L601
cylinder residues, so N14.1's subshift ceiling does not apply. It remains
ghost-opaque in the route's sense — a free positional path realizes every
parity prefix but cannot supply the single-orbit lifetime capacity. It says
nothing about realization of the boundary-hit arm and nothing about `alpha`
beyond the N20.2 consequence.

**Novelty diff.** Filed N21 proves only that arm 3 forces critical slowness
and explicitly excludes nothing; N23 excludes the arm. N22 is classical
coefficient counting and claims no novelty. N23\*/N23\*\*/N24 are
strengthenings of N23's own count.

## Ghost verdict and remaining obstruction (N16–N24.1)

The exact rational instrument sees actual integer shortcut orbits, their
injectivity under divergence, the integer boundary sequence with its 2-adic
odd-run law, and the `+1` drift. It proves the conservation law, the
return-set equivalence, the occupancy cost, and the intercept pinning above.
It cannot decide either surviving arm: whether a divergent boundary seed
returns to `B` infinitely often (now priced: the return pass-gaps must climb
`alpha`'s approximation ladder), or whether a divergent H1 orbit can be
critically slow and pay the non-summable occupancy bill. The sharpest
recorded form of the (G3) obligation after this package: either (arm 2) a
divergent orbit hits `{2 n_(k-1)}` infinitely often, with hit pass-gaps
climbing `alpha`'s approximation ladder — iterated-exponentially so if the
orbit grows exponentially — or (arm 3) the orbit is critically slow
(`liminf (log x_t)/t = 0`) with non-summable class occupancy. H1 in TENDING
form is rate-free (N21.1) and cannot choose between them. Two named
instruments would close it, neither available on this route today: an upper
bound on hit pass-gaps (arm 2), or an exclusion of critically slow divergent
orbits (arm 3). The finite census exhibits strict descent of all
boundary-seeded thin re-entries at `j <= 10000`, but exporting that pattern
is exactly the unproved coherence theorem. No factor-language-only or
Z-number export is made.

With N23 (candidate proof, tier 0) the second alternative is EMPTY: no
divergent orbit has non-summable class occupancy, so — at the N22–N24
package's candidate rung — the (G3) obligation is the boundary-hit arm
alone, now with `sum_l ||M_l alpha|| < 6033` absolute (N23\*\*) and the
low-region occupation sublinear (N24.1). The wanted instrument is
unchanged in kind: an upper bound on consecutive boundary-hit pass-gaps.
The occupancy route to that upper bound fails for a nameable reason: the
occupancy budget is a lifetime budget over a region, not a localisation
in time — nothing forbids the inter-hit passes from happening above the
hit's height, so bounding `M_l` needs a re-descent count placed in time,
which N24 does not supply.

## Evidence and adversarial checks

Full rerun command, from the repository root:

```
python3 math/spine_potential/L527_g1_tower_kill/leads/transducer_carry_sustainability/evidence/main.py --out-dir /tmp/transducer-carry-sustainability
```

The executed run reports Q1–Q6 and four subprocess mutations in `output/report.json`; Q4 checked 3,193,745 realized transitions across the exhaustive and calibration corpus. The finite checks make no limit claim. Four mutations fail by the intended named predicates: deletion of the write-1 (`Q1_GROWTH_LAW`), tightening the sharp scale bound (`Q2_SCALE_BOUNDS`), deletion of a rebuilt NFA edge (`Q4_WINDOW_ACTION`), and insertion of an accepted word into the forbidden list (`Q5_OFFSET_LANGUAGE`).

Independent verifier legs under `evidence/util/` (stdout-only; each states what it checks and fails loudly by predicate name): `independent_check.py` (V1–V8: length classes, growth law, scale bounds, offset criterion, realized `11`/`121`/`12121` hunts, mean offset, window states), `compare_artifact.py` (the exact relation `E_k` versus the generated `output/window_automata.json`), `block_density.py` (the block characterisation and forced density), `sturmian.py` and `sturmian_by_height.py` (the rotation identification and its measured deviation by height), `resolve_check.py` (S1–S6: a fourth implementation — length classes, offset rule, exact relation with through-12 forbidden factors, the artifact's `minimal_forbidden_through_12` fields, the boundary-certified Sturmian comparison, and the realized gap-factor census), `ek_probe.py` (N7's `k = 9..14` computation).

The short-factor package N9-N15 carries three further exit-determining
legs under `evidence/util/`, each with its own isolated mutation battery
(run each directly; each prints named predicates with content, then
`STATUS`, and exits nonzero on any failure):

```
python3 math/spine_potential/L527_g1_tower_kill/leads/transducer_carry_sustainability/evidence/util/phase_package.py --out-dir /tmp/afs-phase-package
python3 math/spine_potential/L527_g1_tower_kill/leads/transducer_carry_sustainability/evidence/util/phase_lp_check.py --out-dir /tmp/afs-phase-lp
python3 math/spine_potential/L527_g1_tower_kill/leads/transducer_carry_sustainability/evidence/util/threshold_discrepancy.py
python3 math/spine_potential/L527_g1_tower_kill/leads/transducer_carry_sustainability/evidence/util/factor_package_check.py
```

- `phase_package.py` — the package leg: `P1_PHASE_ENGINE` (exact
  `Fraction` identity (N9.1) on 25,000 consecutive even sources),
  `P3_121_CERTIFICATE`/`P3_121_EXACT`, `P4_2222_GLOBAL`,
  `P5_2221222_GLOBAL`, `P6_LONG_FACTOR`, `P7_THROUGH12_COROLLARY` (a
  boundary-certified rotation computation of the minimal forbidden set,
  55-term rational `atanh` enclosures), and `P8_EXACT_RELATION_PROBE`
  (the exact relation rebuilt at `k = 6, 8, 13, 14, 20`, heights
  `k+1..300` — COMPUTATIONAL EVIDENCE ONLY, per N3/N7's caps; at `k = 20`:
  1,798 states, 3,596 edges, none of the four target words admitted).
  Eight isolated mutations, each failing its named predicate:
  `drop_plus_one -> P1`, `inflate_121_drift -> P3_121_CERTIFICATE`,
  `delete_121_exception -> P3_121_EXACT`, `lower_2222_fence -> P4`,
  `lower_2221222_fence -> P5`, `lower_long_height -> P6`,
  `fake_sturmian_word -> P7`, `shift_relation_threshold -> P8`.
- `phase_lp_check.py` — the method-disjoint leg: no code or method shared
  with the package leg (digit-recursion length function checked against
  the `n_k` table; step-by-step orbit iteration; NO transcendental
  anywhere — every comparison decided in `Z + Z beta` by the exact
  rational test `r^(a + b beta) = (3/2)^a 2^b`). `V1`-`V5`, `V8` (the
  certificates rebuilt from the boundary table at their sharp values),
  `U1_LP_LANGUAGE` (the Sturmian language by LP feasibility, cross-checked
  by 60-digit `Decimal` sampling), `U1_GAP_REPRODUCES_CERTIFICATES` (the
  LP gap `r^(g(w))` equals every hand certificate), `U2_UNIFORM_FENCE`
  (the `G(m)`/`M(H)` tables, exact, with the fences checked against the
  exhaustively enumerated realized occurrences), `U3_ELEVEN_BAN_IN_PHASE`.
  Four isolated mutations: `mut_beta_rational` and `mut_lp_drop_zero_bound`
  (each showing a load-bearing input of `U1_LP_LANGUAGE`),
  `mut_uniform_no_relax -> U2` (the mutated fence is refuted by replayed
  orbits — a check against the theorem, not the code),
  `mut_long_fence_13 -> V8` (fence height 14 is honest).
- `threshold_discrepancy.py` — the N15 leg: `U5_THRESHOLD_DISCREPANCY`
  (classes 2..28 scanned whole; disagreement sets exactly `{2 n_(k-1)}`)
  and `THETA_INTERIOR` (N15.0's two exact 2-adic index predictions,
  `k <= 400`, plus the `(0,1)` enclosure). Two isolated mutations:
  `widen_jitter_band -> U5_THRESHOLD_DISCREPANCY`,
  `shift_first_odd -> THETA_INTERIOR`.
- `factor_package_check.py` — a fourth, from-the-statements
  implementation binding the package's constants together: `R1`-`R8`
  (the `n_k` values; all certificate inequalities sharp and original;
  the symbolic LP gaps; the Sturmian language through length 12; the
  `G(m)`/`M(H)` tables; the theta-interior predictions and enclosure;
  all five residual enumerations by a third orbit stepper plus the
  height recurrence `e_(i+1) = e_i + h_i - delta_(i+1)` on seeds
  3..2000; the exact per-class disagreement sets). No float in any
  exit-determining test.

The finite checks support and never replace N9-N15's quantified proofs;
the computer-assisted parts are exactly the finite residual enumerations
(complete by the proved source bounds) and the displayed exact tables.
