---
name: theory/spine_potential/L606_halving_realizer_correctness/derivation/derivation
title: The five-state halving realizer, candidate proofs
desc: |
  The self-contained candidate proofs behind the halving realizer:
  doubling on every canonical word via the carry invariant
  N' = 2N + c (A1-A3); inversion, the accepting-split telescope
  [in] = 2[out], split uniqueness, odd-input exclusion (B1-B4);
  length offset, right-subsequential extension, the strict 9-state
  no-final-function machine, delay-2 optimality, split window
  (C1-C5). Author-recorded candidate proofs throughout;
  canonical-language restrictions stay external to the machine.
tags: []
sources: []
created: 2026-07-31T17:30:00Z
updated: 2026-10-07T20:22:45Z
---

# The five-state halving realizer, candidate proofs

***

Everything on this page is tier 0 (author-recorded); the ladder label
for every theorem below is **candidate proof awaiting adversarial
audit**. The executable checks cited beside the statements are finite
consistency tests; they support but never replace the quantified
proofs.

## Statement and conventions

Put `r = 3/2`. Words are written least-significant digit first
throughout. For `u = a_0 ... a_{m-1}` over the alphabet `{0,1,2}`, set

```
[u] = sum_{j<m} (a_j / 2) r^j .
```

The empty word represents zero. A nonempty word is **trimmed** when its
last digit is nonzero. Write `⟨n⟩` for the unique canonical base-3/2
word of the nonnegative integer `n`, in LSD-first order, and
`L = L_{3/2}` for the set of canonical words.

The doubling main transition, in carry `c`, reads `a`, writes `b`, and
moves to `c'`, where

```
b = 2(a + c) mod 3,      c' = (2c + 2a - b) / 3 .            (D)
```

The inverse main transition reads `b`, writes `a = (2b - c) mod 3`, and
uses the same displayed formula for `c'`. The raw inverse relation `R`
may leave the main run in carry `c` precisely when the unread input is
`⟨c⟩`, consuming that suffix with epsilon output. Since

```
⟨0⟩ = ε,      ⟨1⟩ = (2),      ⟨2⟩ = (1,2),                    (T)
```

the raw presentation has three carry states, one auxiliary state for
the two-letter terminal path, and one accept state: five states. This
is a realization count, not a minimality claim. The raw relation may
have several accepting splits; trimmedness and integer-canonicity enter
only through the external intersection with `L`, never through hidden
states.

> **CANDIDATE THEOREM (candidate proof, tier 0).**
>
> 1. For every `n >= 0`, the forward machine sends `⟨n⟩` to `⟨2n⟩`,
>    without normalization. Its reachable carry set is exactly
>    `{0,1,2}`. (A1–A3)
> 2. Externally restricting both tapes to `L`,
>    `R ∩ (L × L) = {(⟨2n⟩, ⟨n⟩) : n >= 0}`: the relation realizes
>    division by two on every canonical even-integer input, and no
>    canonical odd-integer input has an output in `L`. (B1–B4)
> 3. The restricted function `⟨2n⟩ ↦ ⟨n⟩` is right-sequential in the
>    strict sense: it is the restriction of a total 9-state
>    deterministic sequential transduction with **no final-output
>    function** (LSD-first scan), of output delay 2, and delay 2 is
>    optimal. A 39-state right-subsequential realization with an
>    explicit final function also exists and is the weaker statement.
>    For `n > 0` the length offset **equals** `len ⟨c_m⟩ ∈ {1,2}`,
>    `c_m` the doubling run's terminal carry; both values occur.
>    (C1–C4)

Both restrictions to `L`, including output trimmedness, are external.
In particular the five-state machine does **not** decide membership in
the non-context-free language `L_{3/2}` (AFS).

## A1. Canonical digit recursion

For an integer `N >= 0`, let

```
a = 2N mod 3 ∈ {0,1,2},      F(N) = (2N - a) / 3 .
```

Then `a ≡ -N (mod 3)`, `F(N) = floor(2N/3)`, and

```
N = a/2 + r F(N) .                                            (1)
```

Iterating with `N_0 = n`, `a_k = 2 N_k mod 3`, `N_{k+1} = F(N_k)`,
equation (1) gives

```
n = sum_{j<k} (a_j / 2) r^j + r^k N_k .                       (2)
```

For `N > 0`, `F(N) < N`, so the recursion terminates; at each step the
residue condition forces the unique digit. The recursion therefore
produces `⟨n⟩` (its output is well defined, with the empty expansion
for zero). Nothing below needs uniqueness of `⟨n⟩` among all trimmed
integer-valued words — the proofs use only that members of `L` have
integer value and are trimmed.

## A2. One-step carry invariant and closure

Equation (D) is equivalent to the exact identity

```
3c' + b = 2a + 2c .                                           (3)
```

Suppose before a transition that

```
N' = 2N + c .                                                 (4)
```

If `a = 2N mod 3`, then `2N' ≡ 4N + 2c ≡ 2(a + c) ≡ b (mod 3)`, so `b`
is the canonical next digit of `N'`. Moreover, using (3),

```
(2N' - b)/3 = (4N + 2c - b)/3 = 2 (2N - a)/3 + (2c + 2a - b)/3
            = 2 F(N) + c' ,                                   (5)
```

so (4) propagates to the successor remainders. For `c, a ∈ {0,1,2}`,
direct substitution in (D) gives the next-carry table

```
c \ a :   0  1  2
  0   :   0  0  1
  1   :   0  1  2
  2   :   1  2  2
```

so the carry set is closed. Starting at zero, digit 2 reaches carry 1,
and from carry 1 digit 2 reaches carry 2: the reachable closure is
exactly `{0,1,2}`.

## A3. Doubling on every canonical word

Start (4) at `N'_0 = 2n`, `N_0 = n`, `c_0 = 0`. By A2, after reading
the first `k` canonical digits of `n` the emitted symbols are the first
`k` canonical digits of `2n`, and (4) still holds. If
`m = len ⟨n⟩`, then `N_m = 0`, so

```
N'_m = c_m .                                                  (6)
```

Consequently the unprocessed canonical suffix of `2n` is exactly
`⟨c_m⟩`, by (T). This proves the output **word** is `⟨2n⟩`, not merely
a word of the same value.

For `n > 0` the last positive remainder satisfies `N_{m-1} = 1` (since
`F(N_{m-1}) = 0` forces `N_{m-1} <= 1`). Hence `N'_{m-1} = 2 + c_{m-1}
>= 2`, and monotonicity of `F` along the `N'` recursion (which by (5)
is the canonical recursion of `2n`) gives `c_m = N'_m = F(N'_{m-1}) >=
F(2) = 1`. Thus

```
c_m ∈ {1,2} :                                                 (6')
```

the terminal suffix is nonempty and ends in 2, the concatenation is
trimmed, and no normalization is needed. When `n = 0`, both words are
empty.

## B1. Transition-level inversion and existence

If a double transition sends `(c, a)` to `(b, c')`, then
`b ≡ 2(a + c) (mod 3)`, and multiplying by 2:

```
2b - c ≡ 4(a + c) - c ≡ a (mod 3) ,
```

so the inverse rule recovers the same `a`, and the shared carry formula
then recovers the same `c'` — inversion in all nine cases, with no
assumption on the input word. The inverse transition is moreover
**total** on `{0,1,2}^2` with `c' ∈ {0,1,2}` in every case (needed for
C2/C3 totality).

Applied to the run of A3: on input `⟨2n⟩`, the inverse main run follows
the first `m` transitions, writes `⟨n⟩`, and is left with input suffix
`⟨c_m⟩`; the terminal gadget consumes that suffix, so this is an
accepting split. The case `n = 0` is the empty split.

## B2. Value identity at an arbitrary accepting split

Consider any input word `b_0 ... b_{L-1}` and any raw accepting split
after `k` main transitions, with output `a_0 ... a_{k-1}` and carry
`c_k`. Divide (3) by 2 and multiply its instance at step `j` by `r^j`:

```
(b_j / 2) r^j = a_j r^j + c_j r^j - c_{j+1} r^{j+1} .
```

Summing over `j < k` with `c_0 = 0` telescopes to

```
sum_{j<k} (b_j / 2) r^j = 2 [a_0 ... a_{k-1}] - c_k r^k .     (7)
```

Acceptance says the unread suffix is `⟨c_k⟩`; its shifted value is
`c_k r^k`. Adding it to (7) proves, at **every** accepting split,

```
[b_0 ... b_{L-1}] = 2 [a_0 ... a_{k-1}] .                     (8)
```

This is the terminal/integrality check in machine form.

## B3. Uniqueness of the accepting split

The main inverse transition is deterministic. Suppose two distinct raw
splits `k < k'` both had output words in `L`. Their output words are
nested prefixes of one deterministic output run. By (8) they have the
same value, so

```
sum_{j=k}^{k'-1} (a_j / 2) r^j = 0 .
```

Every summand is nonnegative, so all extension digits are zero. The
longer output is nonempty (`k' >= 1`) and ends in zero, contradicting
the trimmedness of `L`-words. So at most one split has its output in
`L`; B1 supplies one on every even canonical input, and the externally
restricted relation is single-valued there with output `⟨n⟩`.

Dropping the external trimmed-output restriction is fatal exactly here:
for input `⟨2⟩ = (1,2)`, the splits after one and two main transitions
output `(2)` and `(2,0)` respectively — two raw acceptances of equal
value.

## B4. Odd inputs and boundary cases

If a canonical input represents an odd integer `N'`, (8) forces every
raw accepted output to have value `N'/2`, not an integer; such an
output cannot belong to `L`. Combining with B1–B3 gives the asserted
identity for `R ∩ (L × L)` by cases on the input.

The restricted relation sends `ε` only to `ε`. The smallest odd input
is `⟨1⟩ = (2)`: its raw accepted output is `(1)`, of value `1/2`,
excluded only by the external `L`-restriction. This example makes the
honesty clause load-bearing rather than cosmetic.

## C1. Length bounds and the exact offset

Let `m = len ⟨n⟩` for `n > 0`. From `F(x) = floor(2x/3)`,

```
(2x - 2)/3 <= F(x) <= 2x/3 ,
```

and iterating along `N_k = F^k(n)`:

```
(2/3)^k (n + 2) - 2 <= N_k <= (2/3)^k n .                     (9)
```

Since `N_{m-1} = 1` and `N_m = 0`, (9) yields the two-sided bounds

```
r^{m-1} <= n <= 2 r^m - 2 .                                   (10)
```

Sharper, and what actually carries the offset claim: A3 gives
`N'_m = c_m ∈ {1,2}` by (6'), so the remaining canonical suffix of `2n`
has length `len ⟨c_m⟩`, and

```
len ⟨2n⟩ - m = len ⟨c_m⟩ ∈ {1,2} .                            (G)
```

The offset is not merely bounded — it **equals** `len ⟨c_m⟩`. Both
offsets occur: `n = 1` gives lengths 1 and 2; `n = 4` gives lengths 3
and 5 (`⟨4⟩ = (2,1,2)`, `⟨8⟩ = (1,1,0,1,2)`). Hence no unbounded-offset
witness family exists: the one escape hatch a sequentiality refutation
could hide in is closed by proof, not by sampling.

## C2. Explicit right-subsequential determinization

Run the deterministic inverse main transition through the **entire**
input `⟨2n⟩`, including the terminal suffix of A3. Formula (T) and the
inverse table give

```
1 --2/0--> 0 ,      2 --1/0--> 1 --2/0--> 0 ,                 (11)
```

so the full-run raw output is exactly

```
⟨n⟩ 0^d ,      d = len ⟨2n⟩ - len ⟨n⟩ ∈ {1,2} ,               (12)
```

ending in carry 0. An explicit subsequential machine and final
function: state `(c, s)` with `c ∈ {0,1,2}` and a buffer
`s ∈ {0,1,2}^{<=2}`, so `3 · 13 = 39` states suffice. Initial state
`(0, ε)`. On input `b`, compute the inverse main step `(a, c')` and put
`t = s a`; if `len t <= 2` emit `ε` and move to `(c', t)`; if
`len t = 3` emit the first symbol of `t` and move to `(c', t[1:])`. At
end of input the final-output function emits `s` with its trailing
zeros deleted (defined at every state). This is a total finite-state
subsequential extension on all input words; on the external
even-canonical domain, (12) proves the final trimming removes exactly
the terminal zero block and the complete output is `⟨n⟩`. After `k`
input letters it has emitted `max(k - 2, 0)` symbols, so it withholds
at most two. Reading ordinary MSD-first notation from its right end,
this is right-subsequentiality with an explicit final function.

No finite-state domain-recognition claim is implicit: the extension is
total finite-state, and agreement is asserted only after both tapes are
externally intersected with `L`.

## C3. Strict right-sequentiality: no final output function is needed

C2's final function is avoidable, and the state count drops from 39 to
9. Let `S` be the deterministic LSD-first transducer with state set
`{0,1,2} × {0,1,2}`, written `(c, z)` — `c` the carry of the inverse
main rule, `z` a count of withheld zeros — initial state `(0, 0)`,
**no final-output function**, every state final. On input digit `b`,
put `(a, c') = half(c, b)` and:

```
a ≠ 0            : emit 0^z a, go to (c', 0);
a = 0 and z < 2  : emit ε,     go to (c', z+1);
a = 0 and z = 2  : emit 0,     go to (c', 2).                 (S)
```

> **CANDIDATE THEOREM C3 (candidate proof, tier 0).** For every
> `n >= 0`, `S(⟨2n⟩) = ⟨n⟩`. Hence `⟨2n⟩ ↦ ⟨n⟩` is right-sequential in
> the strict sense — the restriction of a total 9-state *sequential*
> transduction, no final-output function — with output delay 2.

*Proof.* By (12) the raw inverse run on `⟨2n⟩` emits the letter
sequence `⟨n⟩ 0^d` with `d = len ⟨c_m⟩ ∈ {1,2}`. Write
`a_0 ... a_{L-1}` for that raw sequence, `L = len ⟨2n⟩`, and let `t_k`
be the number of trailing zeros of `a_0 ... a_{k-1}`, `t_0 = 0`.

**Invariant:** after reading `k` input letters, `S` has emitted exactly
`a_0 ... a_{k-1}` with its last `min(t_k, 2)` letters withheld, and its
second component equals `min(t_k, 2)`. The invariant holds at `k = 0`;
for the step, note the withheld letters are always zeros (trailing
zeros of the raw prefix):

- `a_k ≠ 0`: then `t_{k+1} = 0`, and the whole prefix must be out. `S`
  emits `0^z a_k` with `z = min(t_k, 2)` — exactly the withheld block
  followed by `a_k`.
- `a_k = 0`, `t_k <= 1`: then `min(t_{k+1}, 2) = t_k + 1`, so the
  emitted length stays `k - t_k`; `S` emits `ε`.
- `a_k = 0`, `t_k >= 2`: then `min(t_k, 2) = min(t_{k+1}, 2) = 2`, so
  the emitted length grows by exactly one, and the new letter —
  `a_{k-2}`, inside the trailing zero block — is a zero; `S` emits one
  `0`.

At `k = L` the raw word is `⟨n⟩ 0^d`. For `n >= 1` the word `⟨n⟩` ends
in digit 2 (A3), so `t_L = d <= 2` and `min(t_L, 2) = d`: the emitted
word is `⟨n⟩`, and the `d` withheld zeros are discarded when the input
ends — no final function acts. For `n = 0` both words are empty. ∎

**Where C1 is consumed.** The cap 2 in (S) is legitimate exactly
because `d = len ⟨c_m⟩ <= max(len ⟨1⟩, len ⟨2⟩) = 2`: a pending zero
block longer than 2 is provably internal to `⟨n⟩` and safe to emit. C3
consumes C1 in its **exact** form (offset `= len ⟨c_m⟩`), not merely
its bounded form.

**Why some cap is needed.** The naive machine that withholds every
trailing zero is not finite-state: for `n = 3^j` the recursion of A1
gives `N_k = 2^k 3^{j-k}` for `k <= j`, so `a_k = 0` for all `k < j`
and `⟨3^j⟩` opens with `j` zeros. Zero runs in `L` are unbounded, so an
uncapped pending counter is unbounded (at `n = 3^40` it reaches 40).

## C4. The delay is optimal

> **CANDIDATE PROPOSITION C4 (candidate proof, tier 0).** No sequential
> realization (no final-output function) of `⟨2n⟩ ↦ ⟨n⟩` has output
> delay `<= 1`; delay 2 is optimal.

*Proof.* With no final function, the total output must have been
emitted when the input ends, so at that moment the lag between input
consumed and output emitted is exactly
`d = len ⟨2n⟩ - len ⟨n⟩`. By C1, `d = 2` occurs — e.g. `n = 4`,
`⟨8⟩ = (1,1,0,1,2) ↦ ⟨4⟩ = (2,1,2)`. A machine with lag `<= 1` on
every prefix cannot end at lag 2. ∎

## C5. The accepting splits live in a two-letter window

> **CANDIDATE PROPOSITION C5 (candidate proof, tier 0).** For an input
> word of length `L`, every raw accepting split occurs at
> `k ∈ {L-2, L-1, L}`; the raw relation has at most three accepting
> splits.

*Proof.* Acceptance at `k` requires the unread suffix to equal `⟨c_k⟩`,
and `len ⟨c⟩ <= 2` for every `c ∈ {0,1,2}` by (T); hence `L - k <= 2`.
∎

This is why B3 has so little to separate: uniqueness of the `L`-output
is a statement about at most three candidates confined to a two-letter
window at the LSD end, never about unboundedly many splits. (Observed
census: every even input tested has exactly `d + 1 ∈ {2,3}` raw
splits.)

## Lens and sign-site record

- **Completion pair.** The main arithmetic is at the LSD/finite
  completion end; tape length is the archimedean scale. The proof links
  them only through the exact terminal carry and the length offset (G).
- **Carrier.** The transfer identity minted here is `N'_k = 2N_k + c_k`
  propagated by (5); its telescoped form is (8).
- **Sign-site.** This correctness theorem uses no Collatz dynamics.
  When the machine is composed into the shortcut orbit, the map's `+1`
  enters exactly as the forced prepended digit 1 at every odd node
  (`[1·w] = 1/2 + r[w]`, the recorded EVG25 Cor. 3.2 convention, carded at
  [[../library/eliahou_verger_gaugry_2025_cras/corollary_8|Corollary 8 of the version of record]]
  -- statement checked against the print, proof not verified; Cor. 3.2 is
  the arXiv label, renumbered to Corollary 8 in the version of record;
  the print appends the 1 on the right, so in this page's LSD-first
  notation the "prepended" digit is the same digit); the
  following even step feeds that digit into (D), and the carry state
  retains its effect. The terminal condition (8) is where a failed
  integrality transfer is rejected. Any later carry-sustainability
  argument that omits the append-1 transition is sign-blind.
- **Non-positional input.** The intended orbit instrument consumes
  realized whole-orbit integrality through the carry/terminal
  condition, not a factor language alone. This lemma itself is the pure
  arithmetic correctness leg; it supplies no H1 or divergence
  conclusion.
- **Ghost verdict.** The machine sees the stateful realized tape, so it
  is not factor-language-only; nevertheless this lemma by itself is
  ghost-opaque rather than a ghost killer — it proves no separation
  until the realized-orbit integrality input is used in a
  sustainability theorem.

## Adversarial checks performed

B3 was attacked by deleting the trimmed-output condition: the explicit
double split at `n = 1` appears (mutation M4 of `evidence/main.py`),
confirming the condition is essential and external. C1 was attacked by
exhaustive and banded searches for offset 0 or `>= 3`: none occur, and
(6') rules both out by proof. C3's cap was attacked by lowering it:
cap 1 fails at `n = 4` (emitting `(2,1,2,0)`), cap 0 fails at `n = 1` —
both are armed mutation legs (`M7`, `M8` of
`evidence/util/strict_sequential_audit.py`).

## Attribution

The doubling direction instantiates the Akiyama–Frougny–Sakarovitch
addition/digit-set-conversion carry mechanism (Israel J. Math. 168
(2008); carded at
[[../library/akiyama_frougny_sakarovitch_2008/_index|AFS (2008)]]: Proposition
13 with Figure 4 (a) for addition by digit-set conversion; Section 3.2.3
for the odometer); the determinization technique in C2–C3 — bounded-delay
output with capped withholding of trailing symbols — is standard
transducer theory, and sequentiality results of this shape are printed in
the AFS numeration setting (the odometer is sequential — a prose
construction in §3.2.3, not a numbered statement). What is new as filed
is the halving package for `L_{3/2}`: the inverse terminal relation
with its accept condition, uniqueness of the accepting split after
external restriction, odd-input exclusion, the exact offset
`len ⟨c_m⟩`, the 9-state sequential realization with optimal delay 2,
and the identification of the cap with `max_c len ⟨c⟩`. Subject to
independent literature audit (AFS is carded and Eliahou–Verger-Gaugry
held in `library/` on the cards cited above; the bibliographic frontier
rides the route page's recorded survey), no stronger novelty claim is
made.
