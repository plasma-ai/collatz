---
desc: "Retained frozen-review grade, exact inputs and ordinary-clone reruns"
---

# Frozen L797 review grade

[report.md](report.md) gives the complete contract grade, exact dispositions,
dependency order and isolation ruling. The grade is **PASS** for the
unchanged review at its stated scopes. The infinite verdicts are
**refutation-failed**; the two finite-coverage assertions remain
**refuted-as-stated**. The exact logarithmic slack is between 10 and 11
bits, although the bit-length proxy is 11.

The package contains:

- `report.md`: the complete grade and contract/checklist tables.
- `read_account.md`: the material examined and precise reading limits.
- `assets/frozen_review/`: all 22 original delivery files, unchanged.
- `assets/frozen_review/assets/subject/inventory.json`: original source paths,
  selections and preserved mathematical inputs.
- `assets/frozen_review/independent.py` and adjacent inputs: the reviewed
  keeper, all source-function comparisons, exact finite domains and controls.
- `grade_checks.py`: three additional finite witness checks, with all inputs
  embedded and three controls.
- `assets/l601_at_grading.md` and `assets/l601_at_filing.md`: the permitted
  dependency readings during grading and at final filing, each with two
  private operational identity lines removed.

Private custody, launch and execution receipts are held separately and are
not mathematical inputs. No mathematical rerun below reads those receipts,
the original packet, a live corpus card or a cached result.

## Portable mathematical reruns

Use Python 3.10 or later. Grading used Python 3.14.6. Both keepers use only
the standard library. Run from the folder containing this README:

```sh
python3 -I -S assets/frozen_review/independent.py
python3 -I -S -O assets/frozen_review/independent.py
python3 -I -S grade_checks.py
python3 -I -S -O grade_checks.py
```

Each command must exit 0. Normal and optimized output must agree for the
same keeper. The reviewed keeper reads only its adjacent inputs and named
frozen source functions. It neither imports repository packages nor runs
author module bodies. The grader keeper reads no mathematical input file;
its three exact witness inputs are embedded in its source.

The original keeper's [README](assets/frozen_review/README.md) specifies
its leg selection, domains and expected finite counts. In particular it
recomputes 210 rational cases, 245,550 sign-run checks, 227,274 relation
checks, 510 depth periods, 510 source periods and 42 modular instances.
It also reconstructs the omitted suffixes, all eight AC choice geometries
and the exact minimum ratio over 108,043 positive right-maximal runs in
the specified sample. These counts describe finite coverage, not a proof
of the infinite conclusions.

The grader keeper checks the tiny suffix by direct triple enumeration,
the five AC stage coordinates by lengths and base-run formulas alone,
and the stated slack witness by a geometric sum. Its slack leg does not
independently establish minimality over the whole sample; the reviewed
keeper's full exact enumeration supplies that finite assertion.

## False-input controls

Each following command must exit **1**, with the false predicate named in
stderr. Exit 0 is a failed negative control, not success.

```sh
python3 -I -S -O assets/frozen_review/independent.py --control value
python3 -I -S -O assets/frozen_review/independent.py --control valuation
python3 -I -S -O assets/frozen_review/independent.py --control seed_constant
python3 -I -S -O assets/frozen_review/independent.py --control alpha
python3 -I -S -O assets/frozen_review/independent.py --control pairs
python3 -I -S -O assets/frozen_review/independent.py --control splice
python3 -I -S -O assets/frozen_review/independent.py --control endpoint
python3 -I -S -O assets/frozen_review/independent.py --control coverage
python3 -I -S -O assets/frozen_review/independent.py --control copied_flip
python3 -I -S -O assets/frozen_review/independent.py --control slack
python3 -I -S -O grade_checks.py --control endpoint
python3 -I -S -O grade_checks.py --control copied_flip
python3 -I -S -O grade_checks.py --control slack
```

The report describes each false input. All ten reviewer controls and all
three grader controls failed at those predicates during grading under
optimization. The controls use explicit failure conditions, not `assert`.
No expected output file is an input to these reruns.

## Execution custody and scope

During the sealed examination, supplied Python ran only through the
commissioned current safe launcher, which removed editable repository
paths and provided the frozen runtime. The four original full supplied
entries, the original keeper, and its controls were executed that way.
The grader's new standard-library-only program used isolated no-site
Python. 

The portable commands above are ordinary-clone directions for the same
retained mathematical bytes. They do not authorize bypassing a launch
policy during a sealed examination. Exact sealed commands and statuses
are retained privately.

Replaying the three complete author drivers also needs their frozen
repository runtime and installed environment. Their source snapshots are
retained, and their observed finite executions are reported; a replay with
later repository tools is a different execution. The exact original U
A/B prefix is retained as supplied, with silent success, and no claim is
made to have run its omitted later sections. All verdict-bearing
independent evidence and the infinite mathematical reasoning are portable
without those historical runtime imports.

For adoption, preserve this package's relative layout, including the
unchanged review and its nested input hierarchy. Private administrative
receipts need not be public. No later source correction, standing change,
kernel build, additional claim or tier assertion is implied by this
contract grade.
