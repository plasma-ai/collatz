---
name: research/record_depth_duality/evidence
desc: |
  Exact finite checks for native languages, odd-count and mechanical
  windows, full guarded maps, gap autocorrelation, and pole resets.
tags: []
sources: []
created: 2026-10-27T13:35:37Z
updated: 2026-10-27T18:57:20Z
---

# research/record_depth_duality/evidence

[[research/record_depth_duality/_index|..]]

[[research/record_depth_duality/evidence/main.py|main.py]]: ...

***

Run the complete finite check from the repository root:

```sh
uv run --no-sync python wiki/research/record_depth_duality/evidence/main.py
```

It uses only integer and rational arithmetic for decisions. The default
run enumerates every binary word of lengths 1 through 12 for each of
$3x+1$, $3x-1$ and $5x+1$, compares endpoint classes through 512 with
independent native inverse trees to depth 12, and computes the exact
suffix-language dynamic programs through depth 200. The minus harmonic
language is checked as a word language; cycle endpoints remain in the
native census and are not asserted to be literal.

The same entry point checks the retained literal, crossing, lane-charge
and return-word witnesses; the finite swap constructions for L7951;
every class of the L7952 block family through 30 blocks for $a=3$ and
12 blocks for $a=5$; and native reset and subcritical-penalty examples
for L7953. For each block minimizer it independently checks every native
bit and the floor or ceiling guard. The saved expected values are compared
with fresh computations, not treated as success receipts.

The same entry point additionally checks the following finite obligations:

- Every literal inverse path with endpoint $2\le y\le256$, including
  empty paths, for the three maps: 479, 491 and 481 paths respectively.
  It checks L7954's code injection and intermediate inequalities.
- The complete residual interval $1\le x\le130$ in the contracting
  $F(8,5)$ reduction, the native control cycles, and the exact invariant
  real interval for $F(5,4)$. It also checks every expanding $F(5,4)$
  starting class through seven blocks, totaling 78125 at the last level.
- L7958's reset cylinders for $N=1,2,3,4,5,8,12,24$, including the
  all-even exit and every periodic pole through six blocks (19530 poles).
  The all-period estimate is supplied by its proof, not this catalogue.
- Full mechanical map composition through 12 blocks for both signs at
  three and five blocks for plus-five: 309, 309 and 86 native classes
  across their respective levels. It checks 3616 CRT joins, exact
  correction polynomials, phase advancement and 120 phase cells at the
  continued-fraction levels $1,2,5,12,41,53$. Large correction sets
  are represented by their factors, not expanded.
- All restricted windows on the retained minimizer paths through the
  existing census ranges, and 426 small ordered composition queries.
  Ordered queries also reproduce the retained plus-three minima at
  $q=5,12,20,30$; the last query uses 1152 component branches and 30281
  certified order jumps, without expanding all 131072 combined branches.
- L7956's gap dynamics on 268 native adjacent pairs and 9982 cyclic
  correlation entries for both signs, plus 56 repeated-window bridges
  on literal paths. The multiplier-five failure is checked explicitly.
- L7957's first test on every gap $1\le d\le2048$ and all 121 exact
  phase cells for length 120, with no output-size cutoff, together with
  the valuation-reset examples $h=1,3,5,9,21,41$. The largest finite
  survival is 21, and 12 at the original phase.

The additional gap and record-return checks have these exact scopes:

- The native gap domain equals the signed direct sum for all 54 critical
  factors through length nine, with all residues modulo $3^k$ tested.
  Forward/backward maps are mutual native inverses through input 9999.
  The recurrence formula is tested on every required phase cell for
  $1\le k\le30$, and each shorter length has a failing factor.
- Every pair of the 70 increasing partial maps on four states is tested
  on all 81 critical length-80 factors. The 3953 pairs with no common
  fixed point have maximum observed survival 19. Negative controls drop
  order, injectivity, irrationality, or the fixed-point exclusion.
- Exact confined gap maxima through $M=8192$ use every length-100 factor
  and every positive input in each declared box. The two native return
  loops at 24 and their exact wider-strip bounds are replayed, including
  200 greedily balanced blocks. The infinite extension has a written proof.
- All critical return words of lengths 1 through 64 are checked over the
  complete word-specific input bound, totaling 366091 inputs. Independent
  signed-pole enumeration checks every factor through length ten. Complete
  forward and backward common-domain periods are tested through length eight,
  together with the finite-fibre and rational-loop counterexamples.
- Every augmented no-$AA$ graph state and edge through 65536 is generated;
  a decreasing acyclic rank is checked on each edge. Exact maximum path
  lengths are checked for six boxes from 64 through 65536. Stronger local
  critical languages of window lengths $3,5,7,8,12,16$ are tested through
  2048. These are finite cycle exclusions, not an all-integer proof.
- The three long-survivor inputs $68132050,76648556,114972834$ are replayed
  over all 121 length-120 phase cells, with exact maximum durations
  $60,62,63$. The length-five palindrome extremizer failure is recomputed
  from its complete residue sets.
- Forty-five native first-record reset paths cover both signs at three
  and plus-five, with $k=1,\ldots,5$ and $B=20,40,80$. A finite set
  of seven rational poles is checked at $B=20,40,80,120$, retaining every
  intermediate value and verifying that the terminal record is the first.

`--quick` reduces only the complete block census to 12 blocks for $a=3$
and 8 for $a=5$; the other checks retain these ranges. The full run takes
seconds to tens of seconds on a typical current machine and uses well
below 1 GiB. The shared `Checker` owns the entry point; every mathematical
obligation uses an explicit exception-producing check, including under
`python -O`. The endpoint modules read `assets/expected.json` for retained minima,
reconstructing their native paths. The gap-return modules generate their
complete finite inputs from exact rational phase partitions and the stated
bounds; the few explicit witness integers and loops are embedded in them. They
read no private discovery files and write no products beside the code.

These checks are author evidence for finite constructions and reported
counts. They do not establish the proposed logarithmic depth or gap-survival
bounds, exponential least-input growth, unbounded gap termination, the
all-integer no-$AA$ cycle exclusion, FAST, or an infinite pole supremum.
The linked claim proofs supply the proved power bounds and other infinite
assertions. All required inputs are retained under this owner.
