---
name: research/models_computation/nonlinear_divisibility_reserves/joint_energies/evidence
desc: "Exact native replay of returns, separable balances, finite prototypes, transport, scoped payment and block-word arithmetic."
tags: []
sources: []
created: 2026-10-28T12:55:00Z
updated: 2026-10-28T17:57:18Z
---

# research/models_computation/nonlinear_divisibility_reserves/joint_energies/evidence

[[research/models_computation/nonlinear_divisibility_reserves/joint_energies/_index|..]]

[[research/models_computation/nonlinear_divisibility_reserves/joint_energies/evidence/main.py|main.py]]: ...

[[research/models_computation/nonlinear_divisibility_reserves/joint_energies/evidence/produce.py|produce.py]]: ...

***

## Contract

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/joint_energies/evidence/main.py
```

Default and `--quick` both run every component. `--part` may select
`dominance`, `hinges`, `transport`, `paired`, `mixed`, `diagnostics`,
`returns`, `separable`, `adjacent`, `global_pieces`, `creation`,
`block_prefixes`, `block_words`, `switch_words`, `profile_switch` or
`switch_contrasts`.
The complete replay takes several minutes and less than 2 GiB. All
mathematical checks use Python integers and Fractions; the checker uses
no optimizer, network, scratch file or cached success receipt. Failed
checks exit nonzero, including with `python -O`. The shared terminal
machine is read by repository path from L9883's evidence utility.

The proofs in L9897-L9907 and the linked research arguments supply each
finite-to-universal implication. Finite clock bounds and fits retain their
finite scope; no global lower bound or descent is inferred.
Execution verifies exact inputs and algebraic certificates, not global
Collatz payment or independent mathematical review. All results are tier 0.

## Retained inputs

- `w_minimal.json`, `w_strong.json`, `w_lookahead.json`, `w_deep.json`
  specify actual integers by their literal path parameters. The strong
  witness also supplies rational symmetric-hull coefficients, each checked
  against recomputed rows. `w_shadow.json` and `w_shadow_s5.json` specify
  the two nested variants. The checker independently rebuilds all endpoints,
  native parities, local data, window counts and stated PSD differences.
- `height_chain.json` supplies four literal matching/dominating pairs.
  The checker verifies their individual paths and linked heights; it
  does not infer an infinite chain.
- `hinge_dual_exact.json` and `joint_fit_dual_exact.json` supply 18 and
  17 positive rational source weights. Every native even exit, local
  cancellation, clock, threshold breakpoint and tail sign is recomputed.
  `joint_hinge_small.json` and `joint_hinge_common.json` supply escaping
  mixed directions and exact gains, not a claimed global candidate.
- `hinge_return.json` and `shadow_return.json` contain the 25- and
  50-step returned-data paths. Every macrostep is expanded into native
  steps and all endpoint observations are independently evaluated.
- `finite_sources.json` contains the base native sample, exposed failures
  and all 191 literal packet sources. The source generator adds every
  interior and continuation of the six long paths. The two finite source
  sets are reconstructed, rather than inferred from cached source counts.
- `joint_full.json` and `joint_full_regression.json` contain 372 and 384
  rational coefficients respectively. Every declared finite payment and
  retained small failure is recomputed. `mixed` also checks the positive
  height-floor modification and its long-run counterexample.
- `global_piece_repair.json` supplies the exact three-source balance
  against the frozen fit, H and G=[3HQ0-H^3]_+. Both weighted columns
  and the positive odd-clock demand are recomputed from literal integers.

`transport` verifies the common-trunk formula on 683 actual run domains,
the all-state reset, and the small energy-update counterexample. Its
all-input warrant is the floor identity in L9899. `paired` constructs
the whole reachable long-division product, checks closure and actual
canonical representatives, and compares its counts to the stated exact
relation. This is complete finite state exploration, not a height scan.
`diagnostics` checks repeated-run valuation identities and the adaptive
taper fixtures; their universal statements are proved in L9902-L9903.
The four required signed control cycles are replayed as literal cycles.

## Optional finite discovery

`produce.py` reconstructs the mixed-direction arrangement for its finite
endpoint set and proposes a nonnegative fit with SciPy. Its numerical
optimizer is a discovery tool only. It reconstructs rational coefficients
and checks them on the chosen finite set before writing a candidate into
ignored `output/`. `--regressions` adds the stated small regression inputs.
No retained theorem depends on rerunning that optimizer or reproducing a
particular optimizer basis. The deterministic `main.py` is the evidence
entry point and verifies the committed rational lists directly.


## Information and arithmetic refinements

The exact input `separable_integer_groups.json` groups positive integer
weights and their2713 sources. `separable` recomputes every indicator
balance, all 6300 native steps, and the uncanceled adjacent coordinates.
The certificate was obtained by exact rational reconstruction and
back-substitution of a discovered support; no optimizer participates
in replay. Its algebraic bridge is L9905.

`two_edge_returns.json` supplies nineteen actual three-integer paths
and Q2 distinctions. `returns` checks every native step, F0 equality and
Q2 inequality, and pins the two observations used in L9904. It also
compares `terminal_transitions.txt` against the canonical product machine.
The reported census is discovery metadata, not a default absence check.

`adjacent_profile_fit.json` supplies2231 positive integer coefficients
and 2792 even sources. `adjacent` checks their exact 6482 native payments,
the 191 packet edges, the four initial failures,2->1, all control cycles,
and the global failure at 2^128->2^127. The input is a finite natural
prototype, not a global reserve. `global_pieces` rebuilds the two long
creation witnesses and all 288 homogeneous adjacent-piece drops.
`creation` checks 10773 instances of the proved creation-domain lemma,
683 divisible-eight unit halvings, both native failures and all four
control cycles. The universal inequality is proved on the
[information-refinement page](../information_refinements.md).

`block_prefixes` reconstructs every compatible word through twelve blocks
and literally replays each level's least positive source. `block_words`
checks 2048 native conjugate edges, exact interval-pruned inverse-clock
certificates at the thirteen stated depths, and 504 repeated-word cases.
Their arithmetic reductions and the open uniform lower bound are on the
[block-word page](../block_words.md). No SMT solver or floating result
is used by these components. The refinement components together take
seconds on an ordinary workstation; no search over 400 million sources
is part of the default check.

`switch_words` reconstructs all 8190 words of lengths 1 through 12,
their least positive compatible sources, and every native block guard.
It checks the switch identity, gcd bounds, elementary switch estimate,
nondegeneracy through length seven, and the two failed switch budgets.
The integer clock has minimum tested drop 2 and minimum tested value
317, neither a claimed global minimum. An exact residue tree exhausts
sources below 2^28: prefix counts at depths 1 through 4 are
4194304,65536,1024,16, and no source continues to depth five. This
finite census does not prove a uniform lower bound. L9906 supplies the
universal fixed-switch argument using its explicitly stated published
premise; L9907 proves all-edge signed clock payment directly.

`profile_switch` recomputes the eight gradient columns on the retained
positive balance, the escaping guarded adjacent indicator, all 21846
even unit sources through 65536, and the native four-step obstruction
14->7->11->17->26. It also replays the original regressions and all four
signed control cycles. `switch_contrasts` tests 109 nonnegative features
on 21864 even sources, including long-creation inputs. It verifies the
six natural-contrast payments, failures at 16->8 and 178->89->134,
the escaping threshold 17 and its separate failure, and strictly
negative weighted drops for all eighteen directed-gradient pieces.
The [switch-reserve argument](../switch_reserves.md) states the exact
scope of each finite certificate; the general adjacent class stays open.

## Optional structured return search

`util/two_edge_search.cpp` exhausts the stated two-edge parameter family,
using the retained canonical table. To repeat the 400-million-source
finite discovery, compile the single-threaded C++17 program into an
ignored output directory and run it with `assets/terminal_transitions.txt`
and bound 200000000 as its two arguments. Run from this evidence folder:

```sh
mkdir -p output
c++ -O3 -std=c++17 util/two_edge_search.cpp -o output/two_edge_search
output/two_edge_search assets/terminal_transitions.txt 200000000
```

This optional search takes several minutes. It reports tested and eligible
counts and emits every return; it is not a proof about larger inputs.
The default entry point checks the retained witnesses independently with
Python integer arithmetic and does not trust a saved success banner.
