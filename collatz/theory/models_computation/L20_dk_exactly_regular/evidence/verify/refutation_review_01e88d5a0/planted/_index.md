---
name: theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_01e88d5a0/planted
desc: |
  The seven planted controls of the L20 review as unified diffs against the
  frozen evidence at 01e88d5a0 (main.py and util/dk_dfa.py), each with its
  recorded quick-mode output: a wrong table entry, floor for ceil in M_c, a
  non-strict orbit oracle, N_p off by one, a flipped comparator saturation
  bit, and trie and tail acceptance without canonicity -- every one caught,
  exit 1.
tags: []
sources: []
created: 2026-09-18T11:30:00Z
updated: 2026-09-18T12:01:23Z
---

# theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_01e88d5a0/planted

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_01e88d5a0/_index|..]]

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_01e88d5a0/planted/floor.patch|floor.patch]]: ...

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_01e88d5a0/planted/floor.quick.log|floor.quick.log]]: ...

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_01e88d5a0/planted/offbyone.patch|offbyone.patch]]: ...

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_01e88d5a0/planted/offbyone.quick.log|offbyone.quick.log]]: ...

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_01e88d5a0/planted/oracle.patch|oracle.patch]]: ...

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_01e88d5a0/planted/oracle.quick.log|oracle.quick.log]]: ...

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_01e88d5a0/planted/saturation.patch|saturation.patch]]: ...

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_01e88d5a0/planted/saturation.quick.log|saturation.quick.log]]: ...

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_01e88d5a0/planted/table.patch|table.patch]]: ...

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_01e88d5a0/planted/table.quick.log|table.quick.log]]: ...

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_01e88d5a0/planted/tailnoncanon.patch|tailnoncanon.patch]]: ...

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_01e88d5a0/planted/tailnoncanon.quick.log|tailnoncanon.quick.log]]: ...

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_01e88d5a0/planted/trienoncanon.patch|trienoncanon.patch]]: ...

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_01e88d5a0/planted/trienoncanon.quick.log|trienoncanon.quick.log]]: ...

***

The seven planted controls of the report's attack 9, filed as unified diffs
against the frozen author evidence at `01e88d5a0` rather than as the mutated
copies the reviewer ran. Each `<name>.patch` changes one line of `main.py`
or `util/dk_dfa.py`; `<name>.quick.log` is the reviewer's recorded output of
the mutated copy in quick mode, ending in the harness's own `FAILURES` line
(the reviewer ran the controls in quick mode only). To reconstruct a control,
in an empty folder:

```sh
git show 01e88d5a0:collatz/theory/models_computation/L20_dk_exactly_regular/evidence/main.py > main.py
mkdir util
git show 01e88d5a0:collatz/theory/models_computation/L20_dk_exactly_regular/evidence/util/dk_dfa.py > util/dk_dfa.py
patch -p1 < <record folder>/planted/<name>.patch
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<repository root> python3 main.py --quick
```

The frozen evidence has no `util/__init__.py` and needs none (Python 3
imports `util.dk_dfa` as a namespace package). `main.py` and `util/dk_dfa.py`
import `tools` from the repository root, which is what the `PYTHONPATH`
supplies; the repository's `.venv` has what `tools` needs.

| Control | Edit | Quick mode |
|---|---|---|
| `table` | `main.py`: the recorded minimal count at k = 8 changed from 25 to 26 | FAIL (1 of 22: the k = 8 count), exit 1 |
| `floor` | `util/dk_dfa.py`: M_c computed with floor in place of ceil | FAIL (4 of 22: the M_c census at k = 2, 4, 6, 8), exit 1 |
| `offbyone` | `util/dk_dfa.py`: N_p = floor(rho_p/d_p) in place of floor(rho_p/d_p) + 1 | FAIL (4 of 22: the M_c census at k = 2, 4, 6, 8), exit 1 |
| `oracle` | `util/dk_dfa.py`: the orbit oracle tests T^j(n) <= n in place of T^j(n) < n | FAIL (1 of 22: sigma(1) undefined), exit 1 |
| `saturation` | `util/dk_dfa.py`: the comparator's constant bit beyond M_c's bit length is 1 in place of 0 | FAIL (12 of 22: every DFA-vs-oracle leg and every count at k = 2, 4, 6, 8), exit 1 |
| `tailnoncanon` | `util/dk_dfa.py`: comparator acceptance drops the last-letter-1 condition | FAIL (3 of 22: the counts at k = 4, 6, 8), exit 1 |
| `trienoncanon` | `util/dk_dfa.py`: trie acceptance drops the top-bit canonicity test | FAIL (3 of 22: the counts at k = 4, 6, 8), exit 1 |

Every control is caught: `floor` and `offbyone` only by the census check,
`oracle` only by the sigma(1) check, `table` by the count check,
`saturation` by every DFA-vs-oracle leg and every count, and the two
canonicity mutations only by the count table at k = 4, 6, 8 (at k = 2 both
leave the count at 5), which are the two coverage notes of the report's F5.
At this filing all seven controls were reconstructed by the lines above and
run in quick mode with the repository's `.venv` (Python 3.12): each exited 1
and each output is identical to its recorded file. The diffs were produced
at filing from the reviewer's mutated copies against
`git show 01e88d5a0:<path>`, each a one-line change.
