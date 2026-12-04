---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/evidence
desc: Exact finite cycle replay, complete small refinement censuses, word-boundary optimization and terminating radix first tests.
tags: []
sources: []
created: 2026-10-27T23:44:25Z
updated: 2026-10-27T23:44:25Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/evidence

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/evidence/main.py|main.py]]: ...

***

This is author evidence for L8480 through L8484 and the linked
construction sketch. It does not establish an asymptotic statement,
certify the imported analytic theorems, or provide independent review.

From the repository root, run:

    uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/evidence/main.py

The default is the full finite computation. It uses exact integers and
rational logarithm enclosures, runs in a single process, and takes
several minutes on a typical workstation. A 4 GiB memory ceiling is
sufficient for the declared inputs. The optional reduced pass is:

    uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/evidence/main.py --quick

That pass omits ordinary radix exponents above 256 and prescribed-prefix
exponents above 1024; it does not verify the full finite coverage.
Validation uses explicit checks and remains active under Python -O.

## Inputs and coverage

- **finite_cycles.json:** seven exact edge lists, including the five-,
  seven- and seventeen-edge inputs, the paid three-edge cycle and the
  larger-floor witnesses. Every bank, toll, exponent floor, return and
  composite closure is checked. Strict mean margins reduce to integer
  power comparisons; decimal bounds are rational enclosures.
- **refinement_cases.json:** six complete positive refinement censuses
  at $(D,K,h,q)=(4,8,1,3),(6,10,1,3),(8,13,1,3),(8,16,1,3)$,
  $(12,20,2,3),(4,12,1,5)$. The finite recursion enumerates all
  positive intermediate unit banks. These are bounds only at the
  stated totals and floors.
- **endpoint_cases.json:** twelve fixed-exponent counterexamples,
  four per native or control domain. A full two-bank census computes
  the minimum without endpoint pruning. Both ordered endpoint-tree
  shapes are enumerated separately. Fixing the minimizing middle
  toll and optimizing the whole bank class recovers every minimum.
  Three further embeddings use three-edge interior words.
- **radix_cases.json:** all 192 native and 264 control inputs declared
  in the word-selection page. Cycles are regenerated, not accepted
  from cached verdicts. Every integer equation, natural coprimality,
  stopping condition, period and rational mean enclosure is checked.
  The native positive-shift uniqueness inequalities are also checked.
- **prefix_cases.json:** all 70 feasible prescribed-prefix inputs
  up to closing exponent 65536. The exact discrete-log calculation
  regenerates the input set and identifies 73 larger omitted
  candidates. The entire computed residual path is verified.
- The program also constructs 24 arbitrary-height one-step examples
  for $q=3,5$, $h\in\{1,2,4,10\}$ and $L/2^h\in\{1,2,4\}$,
  and fifteen endpoint-price path counterexamples across the three
  domains with $K\in\{4,8,12,16,20\}$.

The utilities implement the exact formulas in the proofs. The full
two-bank census does not rely on the boundary optimizer it tests.
Both are author calculations; different algorithms do not create an
independent verification tier.

No input is read from a revision, private scratch file or saved success
log. The retained JSON consists of mathematical inputs, witnesses and
expected finite quantities, all recomputed by the entry point.
