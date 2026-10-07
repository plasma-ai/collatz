---
name: research/spine_potential/g1_tower_kill_l527/leads/tape_bit_dictionary
desc: |
  The exact tape-bit dictionary: a new inverse-cylinder bit is written
  exactly when the demanded parity disagrees with the read prefix's own
  orbit parity — η_N = ω_N ⊕ (y_N mod 2) — plus the orbit decomposition
  and closed anchor-block form. Tape exhaustion (η_N = 0 past the
  bitlength) kills branch (i)-via-the-tape as posed. Carries the exact
  G/DIV decomposition, schedule ones-density record, and coupling
  refutation. No novelty claim: (D) is classical parity-vector
  substance.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T05:55:00Z
updated: 2026-10-07T20:36:50Z
---

# research/spine_potential/g1_tower_kill_l527/leads/tape_bit_dictionary

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/tape_bit_dictionary/evidence/_index|evidence/]]: Independent re-derivation of the dictionary and block form:
exhaustive word sweep with residue uniqueness proved by search,
orbit sweep, 144-case local-A brute force, naive-law refutation,
and two mutation controls, at a bounded default with the full-run
counts pinned.

***

**Status: open (tier 0, author-recorded; candidate proof, verified
within the author's own chain — not tier 1). Prior-art verdict of
record: the ν series is verbatim in Bernstein 1994,
Bernstein–Lagarias 1996, and Rozier 2019 — no novelty is claimed for
any component; per L601's prior-art pass, the content new to this corpus
is exactly the DIV*/H1 positional cut and the access-zero composition.
See the classical-contact note below.**

## Vocabulary and statement

Let `w = (ω_k)_{k≥0}` be a parity word, `O_N = Σ_{k<N} ω_k`, and let
`R_N ∈ [0, 2^N)` be the unique residue realizing the first `N` letters
(the read prefix). Write

    R_{N+1} = R_N + η_N·2^N,   η_N ∈ {0, 1},        y_N := T^N(R_N),

and for the 2-adic seed `n = ν(w)` (the
[[research/spine_potential/g1_tower_kill_l527/leads/tape_infinitude_form/_index|tape_infinitude_form]]
lead's vocabulary) put the unread tail `t_N := (n − R_N)/2^N ∈ Z_2` —
for a nonnegative integer seed this is the ordinary nonnegative integer
quotient.

**Dictionary (candidate proof).** For every `N ≥ 0`:

    T^N(n) = y_N + 3^{O_N}·t_N,        t_N ≡ η_N (mod 2),

and hence

    η_N = ω_N ⊕ (y_N mod 2).                                   (D)

A new inverse-cylinder bit is written exactly when the word's demanded
next parity disagrees with the parity produced by the integer orbit of
the prefix residue already read.

*Proof.* The affine cylinder identity applied both to `n` and to `R_N`
(which realizes the same `N`-letter prefix) gives
`2^N·T^N(n) = 3^{O_N}·n + C_N` and `2^N·T^N(R_N) = 3^{O_N}·R_N + C_N`;
subtract and use `n − R_N = 2^N·t_N`. Prefix compatibility modulo
`2^{N+1}` gives `t_N ≡ η_N (mod 2)`. Since `3^{O_N}` is odd, reducing
the decomposition modulo two yields `ω_N ≡ y_N + η_N (mod 2)`, which is
(D). The argument is valid in `Z_2`; for an integer seed every displayed
orbit value is the ordinary shortcut orbit value. ∎

**Genuine-prefix lemma (candidate proof).** `T^N(R_N)` is always the
genuine integer iterate of `R_N`, never merely an affine formal value:
if `a ≡ b (mod 2^h)` their parities agree and, after the common shortcut
branch, `T(a) ≡ T(b) (mod 2^{h−1})`; induction shows every
representative of `R_N mod 2^N`, including `R_N` itself, follows the
prescribed first `N` branches. ∎

**Corners.** `N = 0` has `R_0 = y_0 = 0`, so (D) says `η_0 = ω_0`. If
`R_N = 0` the prefix is necessarily all-even and the same proof applies.
No positivity assumption on `R_N` is used; `T(0) = 0` is the natural
integer extension of the shortcut formula.

## The anchor-block form

Let `r < r' = r + d + g` be consecutive anchors, so the intervening word
is `u = 1^d 0^g`. Let `H := (R_{r'} − R_r)/2^r = Σ_{j<d+g} η_{r+j}·2^j`
in `[0, 2^{d+g})`. The unique local residue realizing `u` is
`A_{d,g} ≡ −1 + 2^d·3^{−d} (mod 2^{d+g})`, `0 ≤ A_{d,g} < 2^{d+g}`, and
the entire tape word written across the block is given at once by

    H ≡ 3^{−O_r}·(A_{d,g} − y_r)   (mod 2^{d+g}),              (B)

an equality of least residues. *Proof.* Lifting the seed by `2^r·H`
lifts its time-`r` endpoint by the odd factor `3^{O_r}·H`. A number `z`
begins with `1^d 0^g` exactly when `3^d(z+1)/2^d ≡ 1 (mod 2^g)`,
equivalently `z ≡ A_{d,g} (mod 2^{d+g})`; substitute
`z = y_r + 3^{O_r}·H`. ∎ Formula (B) uses exactly the hop data `(d, g)`,
the prefix odd count `O_r`, and the read-prefix state `y_r`.

**Composition with L577's vocabulary, stated honestly.** The clearance
recursion of
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]](C) constrains
the sequence `(d_r, g_r, d_{r'}, Q_r)`, while (B) turns each anchor
block into an exact binary tape block. It does **not** imply a local
relation between `Q_r` and the Hamming weight of that tape block —
post-tape universality forbids such a relation. The honest composition
with H1 is: along the eventually-all high-clearance pd-anchor suffix,
the blocks (B) concatenate; tape termination is exactly an eventually
infinite run of zero blocks, equivalently eventual agreement in (D).

**Sign-site.** The `+1` creates the cylinder recursion
`C_{N+1} = 3^{ω_N}·C_N + ω_N·2^N`; over `1^d` it sums to
`C_d = 3^d − 2^d`, producing the `−1 + 2^d·3^{−d}` residue in (B).

## Classical contact (honesty note; no novelty claim)

(D) is the standard bit-by-bit parity-vector solution in `Z_2` —
**published in substance** (Terras/Everett lineage; Lagarias's 2-adic
conjugacy; cited at statement level on
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]], the row the
tape_infinitude_form lead was minted as).
The XOR form and the anchor-block closed form are corpus assembly on top
of that classical fact. **No novelty is claimed for any component**; the
prior-art pass is discharged with attribution — the ν series appears
verbatim in Bernstein 1994, Bernstein–Lagarias 1996, and Rozier 2019;
what L601's pass records as new to this corpus is the DIV*/H1 positional
cut and the access-zero composition, and nothing else.

## The tape-exhaustion statement

For an **integer** seed of bitlength `B`: `R_N = n mod 2^N`, so for
`N ≥ B`, `R_N = n`, `η_N = 0`, and `t_N = 0` — the dictionary carries
exactly `B` bits, all written at positions in `[0, B)`. Past exhaustion
`T^N(n) = y_N`, and (D) degenerates to the tautology
`ω_N = parity(x_N)`: **the tape is content-free exactly where the tail
lives.** Consequence, recorded on
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|the
rank-1 door]]: branch (i) — consuming the infinite tail *through the
tape* — is dead as posed; any instrument that consumes the tail must
read something other than fresh tape bits there.

## The growth-rail record

**The exact G/DIV decomposition (candidate proof).** For a positive
integer orbit `x_k = T^k(n)`, with `A_j := O_j·log₂3 − j` and
`E_j := Σ_{k<j, x_k odd} log₂(1 + 1/(3x_k))`, multiplication of the
one-step ratios gives the exact identity

    log₂(x_j/n) = A_j + E_j.                                    (G1)

Verified as an exact rational identity on 13,498 checks, with the
`+1`-dropping mutation control firing 13,101 times. If
`x_0, …, x_{j−1}` are distinct positive integers then
`0 ≤ E_j ≤ H_j/(3·ln 2) = O(log j)` (a `j`-element set of positive
integers has reciprocal sum at most the harmonic number `H_j`), so on an
infinite distinct-value orbit

    limsup_j log₂(x_j)/j = limsup_j (O_j·log₂3 − j)/j =: G.     (G2)

A divergent orbit is distinct (a repeat would make it periodic and
bounded), hence `G ≥ 0`. The correction sum is the logarithm of the
odd-step dividend bounded more sharply by
[[theory/g2_divergence/div/L326_mod3_sieved_packing_cap/_index|L326]] (tier
0), whose global cap carries the mod-3 sieve constant — the
harmonic line above is a self-contained weaker check, and no consumer
should replace L326 by it.

**Discipline (the door's clause 2).** `G = 0` is not disposable: it
contains the subexponential and possible linear-growth corner, and a
limsup enforces no eventually-always lower floor. **`G > 0` must NEVER
be substituted for DIV\*** — every composition retains the exact
gauge `P_N(1 + S_N)`.

**Schedule ones-density record (finite templates, growing seed
bitlength; not evidence about tape termination).** The minimal cylinder
lifts of the structural schedules write roughly half-density: the
`g = 1` escape writes 872 one-bits on a 1,704-bit lift, the
record-margin forward template 885 on 1,802, the near-critical staircase
195 on 369.

**The coupling refutation (executed witnesses).** Eight Mersenne
witnesses (four 8-letter words, representatives `t = 0, 1`) realize
their entire windows after tape exhaustion, so their access density is
exactly zero, while the exact positional DIV gauge stays large
throughout each window. **Finite-window supercriticality does not force
bit production**: the naive coupling between the finite-prefix `G`/DIV
margin and contemporaneous tape-bit density is refuted with witnesses.

| `q` | `t` | seed bits | window start | `min⌊log₂Δ⌋` | access |
|---:|---:|---:|---:|---:|---:|
| 185 | 0 | 370 | 373 | 213 | 0 |
| 441 | 1 | 882 | 885 | 512 | 0 |
| 211 | 0 | 422 | 425 | 244 | 0 |
| 467 | 1 | 934 | 937 | 544 | 0 |
| 63 | 0 | 126 | 129 | 71 | 0 |
| 319 | 1 | 638 | 641 | 370 | 0 |
| 51 | 0 | 102 | 105 | 55 | 0 |
| 307 | 1 | 614 | 617 | 354 | 0 |

These are genuine positive-integer orbit prefixes hundreds of steps
long, not abstract words. This is why the SUST design
([[research/spine_potential/g1_tower_kill_l527/leads/sustainability_finitization_gap/_index|the
companion lead]]) uses a whole fixed-bitlength class plus an
infinite-tail onset, never a local statistic.

## Evidence

`evidence/main.py` runs the independent checker at a bounded default
(every word of length `≤ 8` with residue existence and uniqueness proved
by exhaustive search, a 300-seed orbit sweep replaying every prefix, the
144-case local-A brute force, and the naive-law refutation with two
mutation controls) and exits 0. The full-run counts are pinned on the
[[research/spine_potential/g1_tower_kill_l527/leads/tape_bit_dictionary/evidence/_index|evidence
index]]: 8,191 words of length `≤ 12`, a 3,000-seed / 143,849-letter
orbit sweep, 4,448 naive-law refutations. Of record besides the
checker: the design pass's own probe (all 2,047 words of length `≤ 10`,
a 100,000-seed census with 1,681,165 complete anchor blocks) was
byte-reproduced independently, and the checker itself was re-run one
word-length deeper (all 16,383 words of length `≤ 13`, a strict
superset) with an identical PASS and identical length-independent
counters. The growth-rail record's figures — the (G1) check and mutation
counts, the ones-density record and the eight coupling witnesses — are
author-recorded; no checker beside this page re-runs them.

## What this does NOT establish

Nothing about any divergent orbit and nothing about L527's truth. The
dictionary is bookkeeping made exact; its value is that the door's
access currency is a theorem-grade object (η is a function of word
and read prefix), that tape exhaustion is a one-line consequence, and
that the growth rail G is exactly separated from DIV\*.
