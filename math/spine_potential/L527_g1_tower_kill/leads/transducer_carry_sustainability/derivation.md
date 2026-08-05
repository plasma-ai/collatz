---
name: spine_potential/L527_g1_tower_kill/leads/transducer_carry_sustainability/derivation
title: 'Carry sustainability on the AFS halving machine: candidate derivation'
desc: Candidate proofs D1-D6 and N1-N8 -- the exact growth and scale laws, the L527 restatement in L577 block coordinates, the sound freed-carry top-window NFA and its exact k=4 forbidden-factor theorem, the k=3..8 refinement census, the length-class/offset laws and height-indexed window relation, the pinned realized mean and mean-band wall, the Sturmian rotation identification, the computed convergence through length 12, and the bounded-discrepancy ceiling. Author-recorded throughout.
tags: []
sources: []
created: 2026-07-31T19:21:34Z
updated: 2026-07-31T19:21:34Z
---

# Carry sustainability on the AFS halving machine: candidate derivation

Every displayed result below has ladder label **candidate proof awaiting adversarial audit** (tier 0) except where a narrower label is stated inline. The finite checks are support, not substitutes for the quantified arguments. The imported carriers are the candidate C1/C3/C5 package in `halving_realizer_correctness`, the printed append-1 bridge fact on the route page, and L577(E) at tier 1. Put `r = 3/2`, write `ell(x) = len ⟨x⟩`, and keep all AFS words least-significant digit first. Sections are labeled `D1`–`D6` and `N1`–`N8`; displayed equations carry plain numeric tags `(1)`–`(5)`.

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
> Consequently, for every sound over-approximation of the pass relation, the attainable mean-offset interval **contains** `log_r 2`; hence no mean-offset band can contradict an H1-TENDING deficit, at any window scale.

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

## Evidence and adversarial checks

Full rerun command, from the repository root:

```
python3 math/spine_potential/L527_g1_tower_kill/leads/transducer_carry_sustainability/evidence/main.py --out-dir /tmp/transducer-carry-sustainability
```

The executed run reports Q1–Q6 and four subprocess mutations in `output/report.json`; Q4 checked 3,193,745 realized transitions across the exhaustive and calibration corpus. The finite checks make no limit claim. Four mutations fail by the intended named predicates: deletion of the write-1 (`Q1_GROWTH_LAW`), tightening the sharp scale bound (`Q2_SCALE_BOUNDS`), deletion of a rebuilt NFA edge (`Q4_WINDOW_ACTION`), and insertion of an accepted word into the forbidden list (`Q5_OFFSET_LANGUAGE`).

Independent verifier legs under `evidence/util/` (stdout-only; each states what it checks and fails loudly by predicate name): `independent_check.py` (V1–V8: length classes, growth law, scale bounds, offset criterion, realized `11`/`121`/`12121` hunts, mean offset, window states), `compare_artifact.py` (the exact relation `E_k` versus the generated `output/window_automata.json`), `block_density.py` (the block characterisation and forced density), `sturmian.py` and `sturmian_by_height.py` (the rotation identification and its measured deviation by height), `resolve_check.py` (S1–S6: a fourth implementation — length classes, offset rule, exact relation with through-12 forbidden factors, the artifact's `minimal_forbidden_through_12` fields, the boundary-certified Sturmian comparison, and the realized gap-factor census), `ek_probe.py` (N7's `k = 9..14` computation).
