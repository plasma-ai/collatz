---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/evidence
desc: |
  Exact integer and rational replay of ordered, count-changing and time-changing
  joins, including different prefix lifts with long initial odd runs;
  monotone and distributed insertions, exact relative affine states,
  complete endpoint and core-tracking failures, affine reset boundaries,
  point-specific escapes, negative-cycle shadows and their resets,
  mixed same-count exchanges without consecutive source zeros,
  adaptive-period guards and deep-endpoint separation,
  and the finite state/count check for the fixed-count obstruction at 27.
tags: []
sources: []
created: 2026-10-20T22:44:14Z
updated: 2026-10-20T22:44:14Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/evidence

[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/evidence/main.py
```

The entry point uses exact Python integers and fractions and the shared
`tools` checker.
It writes no files. Default and `--quick` have the same finite coverage,
with runtime below one second in the prepared environment. Named witnesses
are literal inputs in the program; no private search output is required.

It checks the two prescribed small joins, the six-step small-displacement
control, the eight-step coordinated exchange, and both 30-step count increases.
It also checks the 34-step count increase whose source has no forward
drop throughout the prefix. Two further members of each new progression
check the lifting formulas. The finite list of 34 exact multiplier
inequalities proves the forward comparison for the entire progression
by the nonnegative-carry formula. The earlier controls' forward drops
and the positive-carry control's smaller direct ancestor are checked
explicitly, along with the 34-step example's larger-neighbor join.
Finally it checks the 34/33-step, equal-count replacement obtained by
deleting the even neighbor's first step. Its base source is divisible
by three and uses the same forward-growth certificate.
Three literal witnesses, at parameters `d=1,3,5`, check the different
prefix lifts: both congruences, integral parameter and seed formulas,
actual words and endpoints, count-time scaling and its sign, exact
initial odd-run length, divisibility by three, and no source forward
drop. The latter two witnesses also have normalized carry below three.
Two further sources have the same binary form but ternary valuation
one. The program checks their actual source words and the unsuccessful
maximal-odd-prefix candidates; the scope-test proof excludes every
choice of the two prefix lengths for these sources.
Three pairs check failure of endpoint-order comparisons. The `27` test
compares every seed `1,...,26` against `27` at every time `0,...,69`,
then checks their entry into the two-cycle. The scope-test proof explains
why phase and count differences thereafter cannot disappear.

The splicing controls check `13 -> 3` by deletion of two zeros,
`298935 -> 147455` by one even insertion after an early odd prefix,
and `20701287 -> 18153471` by two coordinated even insertions.
The last control includes the exact coupled carry defect, the failure
of the earlier site's separate one-insertion congruence, and the
intermediate state after the initial odd prefix. Both larger controls
have sources divisible by three and no forward drop in their displayed
source prefixes. For every odd seed through `255` outside `2 mod 3`,
the program also checks every prefix through length `24` before its
first `00`: the endpoint's `v_3(x+1)` equals the terminal odd-run
length. The fixed domain contains `520` such prefixes.
For source `27`, a separate complete finite enumeration takes every
`1<=m<27`, `1<=e<=4`, and `1<=G<e`, retains only actual initial
odd runs satisfying the proved size bounds, and checks that its two
survivors both fail before the first shared source letter. The proof
below reduces every source length and every zero-insertion position
in that family to this test; it uses no orbit-time cutoff.

The distributed odd-insertion family checks the literal join
`19875 -> 16543`, the progression members with `q=1,2`, its exact
count/time scaling and ternary class, and the fact that its nine new
ones cannot all lie in its initial five-one run. For an alignment
matching the source's one letter at candidate position six, the program
checks every relative affine update against independently computed
prefix carries, including the terminal slope and intercept and the
fifteen distinct slopes at the initial state and fourteen insertion
cuts. The same witness checks the first
extra odd inverse leaving the integral negative shadow.

The `9` control compares every seed `1,...,8` with endpoint `14` at
times `0,...,11`, verifies their entry into `{1,2}`, and uses the
two-cycle identity to exclude later visits. At `495`, it checks the
three exact odd runs of lengths `4,3,3`, both subsequent run starts
and odd cores, no forward drop through the thirteen-step prefix,
and the actual path from its half-neighbor `247` to core `157`.
All 32 steps to that smaller seed's first visit to `1` are recomputed,
with no visit to the next core `265`; the cycle excludes every later
visit. No discovery census is needed for these retained witnesses.

Four exact rational inputs check the forced real escape above `-1`
in the affine-reset argument: source words `1110`, `11111110`,
`11101110`, and `111011110111110`, with the slope parameters stated
in the code. The actual branches are recomputed from reduced rational
numerator parity. The boundary word `100` does admit a reset, and
the slope `2/3` on source `110` admits the actual join `11 -> 7`;
these controls distinguish the hypotheses of the obstruction.
The actual words for `111 -> 55` are replayed to endpoint `167`,
and their independently derived relative affine map is checked to
fix `167` while sending `-1` above `-1`.
Three negative-cycle shadows at `(r,u)=(1,1),(2,3),(3,5)` check
both actual integer words and distinct positive endpoints. The two
rational reset phases `-8/3` and `-23/9`, their four-letter words,
and the natural source controls `615` and `3519` are replayed.
Those controls have depth-four source endpoints, no source forward
drop in the displayed prefixes, and different candidate endpoints.
Independent carry sums check both affine identities. These are
operation checks, not successful whole-H1 constructions. A fifteenth-step
rational path checks the deferred escape after source `1^6 0 1^7 0`;
the exclusion of every prefix of the infinite continuation is proved
in the affine-relay account, not inferred from this one path.

The mixed-exchange checks reconstruct both words from all 22 paired inverse
exponents, replay the exact dyadic offsets through their sign change, and
independently sum the base carries. For `L=0,1,2,3,8` and progression
parameters `q=0,1`, they check both actual words, common endpoints, exact
carry differences, divisibility of the source by three and initial depth.
Every member with `L>=2` also receives a full prefix-growth and actual
no-drop check. The exact base multiplier minimum and its change at `L=2`
are checked separately, as are both signs of displacement and the
normalized-carry formula. The literal `L=2` source is `274954763679`,
whose smaller join is `274954763676` at `565017009356`.
The program also replays the successful rational functional identity and
the contrasting escape for the ramp prefix `111011110`, followed by
the unequal-count natural join `111 -> 108` at `167`. Two terminal
padding exponents check actual binary-cylinder lifting to endpoint `7`.
These are finite controls; the cofinal H1 extra-count bound is an
inequality proved in prose, not a finite-sample conclusion.

The adaptive-pumping checks use every binary period of lengths `1,...,7`,
every seed `1,...,127`, and repetition counts `1,...,4`: `129032` cases
compare the exact binary defect guard with independently iterated parities.
All actual repetitions with nonzero defect receive the stated size bounds,
with the six zero-defect seed/word pairs in this finite domain checked
separately. The inverse grid
uses lengths `1,...,5`, endpoints `1,...,127`, and counts `1,...,3`:
`23622` cases compare the ternary guard with integral positive actual words.
For every period of lengths `1,...,7` containing a zero, depths `l,l+1`
and odd cores `1,3,5,9` give `1976` terminal-valuation cases. These include
cores divisible by three. The zero-sum formula is checked independently.
The single-copy escape and a carry-sign control distinguish the hypotheses.

Four progression members check the mixed-period join, including the exact
depth-twelve source `1293979647` joining `957422367` at `1940969471`.
The fixed-period phase failure is replayed at four odd multiples of nine.
The reset witness `1263 -> 3199` is followed through all 113 distinct states
to the cycle `{2,1}`. Its exact prefix, core equation, and two complete pd
decisions are checked. Periodicity bounds every later score by a score in
the first displayed cycle. This terminating control is not an H1 example.
No finite grid is used to assert the uniform adaptive-period or
bounded-factorization conclusions.

The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/replacement_calculus|replacement calculus proves the operations and all-parameter families]],
and the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/scope_tests|scope tests prove the infinite-word H1 example and structural restrictions]].
The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/monotone_splicing|splicing proofs supply the all-length edit rigidity and fixed-seed insertion bounds]].
The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/distributed_corrections|distributed-correction account proves its family, two-run residue obstruction, exact-state restriction, negative-shadow boundary and half-neighbor identity]].
The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/affine_relays|affine-relay account proves the single-zero and all-prefix reset obstructions and the different-cycle identities]].
The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/mixed_exchanges|mixed-exchange account proves its family, the fixed-shift H1-word failure, the cylinder height limitation and the necessary extra odd-depth bound]].
The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/adaptive_pumping|adaptive-pumping account proves the two exact repetition budgets, the all-period deep-endpoint exclusion, the finite-factor budget and the switching limitation]].
Those infinite deductions are not finite search conclusions. No natural
H1 availability statement, natural realization of the infinite word,
independent review, or verification tier is asserted by a successful run.
