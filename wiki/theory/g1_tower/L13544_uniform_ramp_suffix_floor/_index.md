---
name: theory/g1_tower/L13544_uniform_ramp_suffix_floor
desc: |
  A floor that holds for every binary tape of the ramp with run
  lengths 4j + 5 + w_j: a rational with odd denominator that writes
  the 2n runs from run s on, n = floor(sqrt(s)/20), s >= 1600, has
  height above 2^(s n), so a positive integer that starts there has
  more than s^(3/2)/40 bits. The start is at the cut: for an orbit
  that wrote the earlier runs the value at the cut is far larger
  anyway, and nothing follows for its own start. No tape is excluded.
  An author-recorded proof on one claim of the corpus.
tags: []
sources: []
id: L13544
statement: |
  T is the shortcut map on the rationals with odd denominator:
  T(x) = x/2 when the numerator of x is even and (3x + 1)/2 when it is
  odd. Let w_j in {0, 1} for j >= 0 be arbitrary, d_j = 4j + 5 + w_j,
  and for integers s >= 1600 put n = floor(sqrt(s)/20). The segment at
  s is the parity word of the 2n runs 1^(d_j) 0, s <= j < s + 2n: for
  each j in turn, d_j odd steps and one even step. (a) If a rational
  p/b in lowest terms, with b > 0 odd and p of either sign, has a
  parity word that begins with the segment at s, then
  log2(|p + b| + b) > s n >= s^(3/2)/40. (b) So a positive integer x
  whose parity word begins with the segment at s has
  x + 2 > 2^(s n) >= 2^(s^(3/2)/40); in particular every positive
  integer that writes the runs s <= j < K for some K >= 2s, starting at
  the first odd step of run s. (c) Let T_s = 2n + the number of odd
  steps of the segment, let E >= T_s + s n, and let x be a rational
  with odd denominator whose parity word begins with a word of E + 1
  letters that begins with the segment; put z = x + 1. Then there are
  integers a, c with v_2(a + c z) = E exactly and
  E - log2 max(|a|, |c|) > s n - log2(2 sqrt(2/3)). The start in (a)
  and (b) is at the first step of run s; nothing is asserted about
  the start of an orbit that has written the runs before s.
  [map: shortcut T]
status: proved
tier: 0
depends_on: ["L4787"]
created: 2026-12-02T22:44:57Z
updated: 2026-12-04T04:00:22Z
---

# theory/g1_tower/L13544_uniform_ramp_suffix_floor

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13544_uniform_ramp_suffix_floor/_proof|_proof]]: The proof of L13544. The reset of one run and its telescope along a
segment of 2n runs give a polynomial with a rational point of high
2-adic order; the strict convexity of the exponents makes a Hankel
determinant nonzero for every tape, so the rows of order 2n have
degree at least n and two of them have independent values; a row
with bounded coefficients then gives a nonzero integer divisible by
a large power of 2; and a reduced basis of the lattice of a longer
word carries the bound to every later order.

[[theory/g1_tower/L13544_uniform_ramp_suffix_floor/evidence/_index|evidence/]]: Exact checks for the floor on a suffix of any binary ramp: the
identity of a segment on real followers, integer and rational; the
valuation of the Hankel determinants of the deposits; the rank
statements and the integer of the proof on small segments; the
final inequality and the size of n; and the lattice step on one
small word. The claim itself begins at s = 1600 and no run reaches
it.

***

**This claim bounds a start at the cut, and excludes no tape.** It
says how large a number must be to write $2n$ runs of the ramp
beginning at run $s$. An orbit that has already written the runs
before $s$ is far larger than this at the cut, whatever comes next.
So the claim gives nothing for the start of such an orbit, and it does
not show that any infinite word has no positive integer.

## Statement

The ramp has run lengths $d_j=4j+5+w_j$ with arbitrary bits $w_j$,
each run followed by one even step. For $s\ge1600$ put
$n=\lfloor\sqrt s/20\rfloor$. The **segment at $s$** is the $2n$ runs
$s\le j<s+2n$.

**Claim.**

- **(a) Rationals.** If $p/b$, in lowest terms with $b>0$ odd and $p$
  of either sign, writes the segment at $s$, then

  $$
  \log_2(|p+b|+b)>sn\ge\frac{s^{3/2}}{40}.
  $$

- **(b) Positive integers.** A positive integer $x$ that writes the
  segment at $s$ has $x+2>2^{sn}$: more than $s^{3/2}/40$ bits. This
  holds for every tape with one constant.
- **(c) Every later order.** If $x$ writes a word of $E+1$ letters
  that begins with the segment, with $E$ at least the length of the
  segment plus $sn$, then some integers $a,c$ have
  $v_2(a+c(x+1))=E$ exactly and
  $E-\log_2\max(|a|,|c|)>sn-\log_2(2\sqrt{2/3})$.

## What it says

**One constant for all tapes.**
[[theory/g1_tower/L13539_alternating_ramp_exclusion/_index|L13539 (tier 0) excludes the alternating tape]]
and
[[theory/g1_tower/L13541_periodic_phase_ramp_exclusion/_index|L13541 (tier 0) the tapes of period at most three and two families with long periodic windows]],
each with a bound quadratic in the number of runs for a start of the
whole word. Their proofs use the tape. Here the tape is arbitrary and
the proof never looks at it beyond the fact that a bit changes a run
length by at most one.

**Why every tape.** The deposits of the runs have 2-adic orders
$2j^2+4j-1+B_j$, a strictly convex sequence whatever the bits. A
strictly convex sequence makes every Hankel determinant of the
deposits nonzero, because one term of the determinant has the least
order. That gives two approximating rows of degree $n$ with
independent values, and one of them gives an integer divisible by
$2^{8sn}$ whose size is about $3^{4sn}$ times the height of the start.
Since $2^8>3^4$, the height is large.

**Why the exponent $3/2$.** The cost of the rows is of order $n^3$
and the gain is of order $sn$, so $n$ is taken of order $\sqrt s$. For
these $2n$ runs the exponent is right: the segment has at most
$8sn+8n^2+10n$ letters, and some positive integer with no more bits
writes it.

## What it does not give

- **Nothing for the start of an orbit.** Let a positive integer write
  the runs $0,\dots,s-1$ first. At the cut its value $Y$ has
  $\log_2(Y+1)\ge(\log_23-1)(2s^2+3s)-s$, which is far above
  $s^{3/2}/40$. So clause (b) holds at the cut for free and says
  nothing about the first start.
- **No tape is excluded.** A lower bound for a start that moves with
  $s$ does not show that an infinite word has no positive integer.
- **No persistence.** Consider the statement that, for some $L$, the
  least start of the first $Ls$ runs exceeds the least start of the
  first $s$ runs, for every tape and all large $s$. The reading named
  under Standing shows that it is the same as a quadratic bound that
  is uniform in the tape; that was not derived here. It is open, and
  this claim does not bear on it. Two reports on it follow this list.
- **Not the numerator.** A rational with numerator 1 or $-1$ writes
  the segment; the bound is on $|p+b|+b$ and is paid by the
  denominator.
- **Not small $s$.** The claim starts at $s=1600$, where $2n=4$.

**Reported on persistence, not derived here.** Write $u_s$ for the
least positive integer that writes the first $s$ runs of a tape, each
with its even step. A working text relates the persistence statement
and the quadratic bound as follows. If every positive integer that
writes the first $k$ runs of any tape has at least $\kappa k^2$ bits,
then $u_{Ls}>u_s$ for every tape and all large $s$, for each $L$ with
$\kappa L^2>2$. And $u_{Ls}>u_s$ for every tape and all large $s$
gives at least $(2/L^2-o(1))\,k^2$ bits for every such integer. The
argument of the text is short. The first $s$ runs have
$N_s=2s^2+4s+\sum_{j<s}w_j$ letters, so $u_s$ has at most $N_s+1$
bits. Under the bound $\kappa k^2$ it therefore cannot write $Ls$
runs when $\kappa L^2>2$ and $s$ is large. Conversely $u_{Ls}$ and
$u_s$ are in one class modulo
$2^{N_s}$, so $u_{Ls}>u_s$ gives every integer that writes
$k\ge Ls$ runs at least $N_s$ bits.

*Computed, and not rerun: the program is not in the repository.* Over
every tape and every $1\le s\le48$, $u_s$ does not write the next run
with its even step. The table gives the largest number of letters of
the next run that $u_s$ writes, over all tapes, and the least length
$4s+6$ of that run with its even step.

| $s$ | 40 | 41 | 42 | 43 | 44 | 45 | 46 | 47 | 48 |
|---|---|---|---|---|---|---|---|---|---|
| most letters written | 44 | 38 | 39 | 44 | 41 | 47 | 47 | 48 | 47 |
| letters needed | 166 | 170 | 174 | 178 | 182 | 186 | 190 | 194 | 198 |

A second reader's own computation over all tapes found no $u_s$ that
writes the next run at $s=44$ and at $s=49$.

*A working text states, and no second reader has judged the proof:*
for every $m\ge3$ and every $s\ge3^{19m^2}$ some tape has a $u_s$
that writes at least $m-2$ further odd letters. So the number of
further letters is not bounded over the tapes: at each large $s$ it is
at least $\lfloor\sqrt{\log_3(s)/19}\rfloor-2$ for some tape. The
construction places odd letters only. It never forces the even step
that ends a run, and it gives no start that writes a further run.

[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/reported_determinants_ramps_free_tapes|A page of reports has, in its section on least starts of ramps, a criterion for the persistence statement, as a report that no second reader has read: a least start that persists is the shortest vector of the lattice of every later length]].

## What was on file and what is new

- **On file:** L13539 and L13541, for named tapes and families, with
  quadratic bounds for the start of the word;
  [[theory/g1_tower/L10444_arithmetic_ramp_source_height/_index|L10444 (tier 0), for arithmetic ramps, at any depth]];
  [[theory/g1_tower/L3435_bordered_bit_bank_pairs/_index|L3435 (tier 0), for every tape of this ramp: pairs built from bordered Hankel determinants of the deposits, whose margin is negative once the order is nine times the size]];
  and, for another family of tapes,
  [[theory/g1_tower/L3474_binary_paid_volume/_index|L3474 (tier 0), an estimate uniform in the tape for the volume of a lattice of rows, which prices no single row]].
- **New here:** a positive margin that is uniform over every tape, at
  the price of starting at the cut.

**The search behind "new".** Run on 2 December 2026 over the ledger,
the research pages, the theory pages and the library. Terms:
`s^(3/2)` in both notations, "three-halves", "every tape", the run
lengths `4j + 5 + w_j` and `4j + 5 + b_j`, "suffix" near "ramp" or
"runs", "Hankel" near "nonzero", "uniform over every tape", "start at
the cut", "persistence", and the ids of the claims named here. The
run lengths are on three ledger rows: L3166, L3433 and L13541. "Every
tape" is on ten rows; read as ledger rows: L3166, L3433, L3474, L3477,
L3974 and L11862. `s^(3/2)` is on no ledger row, and "start at the
cut" has no hit. No claim or page found has a lower bound, uniform in
the tape, for a start of a suffix of this ramp.

## Standing

Proved, tier 0: author-recorded. No independent examination in the
corpus's sense is filed, and no Lean declaration covers the claim.

- **Who proved it.** The statement and its proof were written on
  2 December 2026 in one session of the outside model
  `gpt-6.2-astra`.
- **Derived again for this page**, by hand, by the page's author,
  Claude Fable 5.2: every step. Two of the session's three citations
  are replaced by arguments on the page: the reset of one run, and the
  nonzero Hankel determinant, which follows from strict convexity.
- **One adversarial reading of the session's text**, by another
  session of `gpt-6.2-astra` on 2 December 2026, with programs of its
  own. It found the theorem and its corollary for later orders
  correct, and it found that they do not give what the session had
  hoped for, a bound for the first start of an orbit: the first item
  under "What it does not give" is its finding. It computed the least
  positive start of the segment over all tapes at five values of $s$
  from 1600 to 14400; the bit lengths grow with exponent about
  $1.4995$. The reader is independent of this page's author by model
  family and not of the prover. No record of the reading is filed, so
  it gives no tier.
- **Checked by program.** The
  [[theory/g1_tower/L13544_uniform_ramp_suffix_floor/evidence/_index|evidence]]
  checks the identity of a segment on real followers, the valuation of
  the Hankel determinants, the rank statements on small segments, the
  final inequality and the size of $n$.
- **Not checked by program:** the claim itself, which begins at
  $s=1600$.

**Dependency roles.**
[[theory/g2_divergence/L4787_polynomial_approximation_module/_index|L4787 supplies the basis of the module of rows of a given order, with determinant $X^m$ and degrees adding to $m$, from which two rows of degree $n$ with independent values follow]].
It is used by its statement.

## How to verify

Read the proof page. Then rerun the evidence from the repository root:

    uv run --no-sync python \
      wiki/theory/g1_tower/L13544_uniform_ramp_suffix_floor/evidence/main.py

## Roadmap

The stated claim has no open step. Open beside it: the persistence
statement above, and an exponent above $3/2$ that is uniform over
every tape when all the runs up to $2s$ are used.

On the persistence statement, the reports under "What it does not
give" say two things, neither derived here. A least start can write
any number of further odd letters, so a proof has to use the even
step that ends a run. And in the computed range, to 48 runs, no least
start writes a further run.
