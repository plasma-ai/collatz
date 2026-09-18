---
name: theory/g1_tower/L579_bounded_recycling_exclusion/evidence/verify
desc: |
  The keeper harness of the independent verification pass whose
  adversarial pass adjudicated the pre-repair statement
  refuted-as-stated -- the literal ~0.42 asymptotics fail by integer
  certificates and the counterinventory B = 1, G -> infinity -- while
  sparsity, depth pinch, window exclusion, bounded-tail exclusion, and
  the exact telescope survived; the repaired card consumed those
  findings.
tags: []
sources: []
created: 2026-07-29T23:30:00Z
updated: 2026-09-18T08:43:14Z
---

# theory/g1_tower/L579_bounded_recycling_exclusion/evidence/verify

[[theory/g1_tower/L579_bounded_recycling_exclusion/evidence/_index|..]]

[[theory/g1_tower/L579_bounded_recycling_exclusion/evidence/verify/README|README]]: Run sheet for the independent L579 attack harness: the exact rerun
command, structural disjointness from the author route (Cartesian
(a,b) carry grid covering both signs, exact-fraction telescope
product), the per-leg mutation failing inputs, and the
integer-power certificate refuting the statement's literal 0.42P
asymptotic.

[[theory/g1_tower/L579_bounded_recycling_exclusion/evidence/verify/main.py|main.py]]: ...

[[theory/g1_tower/L579_bounded_recycling_exclusion/evidence/verify/refutation_review_0633fa431/_index|refutation_review_0633fa431/]]: Independent refutation-charge whole-claim review of L579 at 0633fa431 from
a frozen extraction: the reviewer's report (refutation-failed) with five
exact-arithmetic attack scripts and the separate grader's grade (WITHHELD
on part (e) alone, with a conversion condition to tier 1), by
fresh-context sessions named by role and model, and a second grader's
ruling that the read-set exposure was immaterial; the condition met at
this landing in the order L29, L379, L579; the record L579's tier 1 cites.

***

Two things are retained here. `refutation_review_0633fa431/` is the record
of standing: the graded fresh-context refutation-charge review of the whole
statement, proof and evidence as they stood at `0633fa431` (verdict
refutation-failed; grade WITHHELD on part (e) alone, with a conversion
condition met at this landing in the order L29, L379, L579), whose filing
page names the subject revision and paths, quotes the verdict and the
grade, identifies the reviewer and the grader by role and model, records
the dependency rows as read at review, at grading and at filing, gives the
rerun line of each of the five scripts, and discloses the filing edits; the
card records tier 1 citing the grade and asserts none of its own. `main.py`
with its run sheet [README](README.md) is the keeper harness of the earlier
pass that adjudicated the pre-repair statement refuted-as-stated; it is a
leg against a superseded text, not a record of the current one, kept
because the repaired card consumed its findings. Exact rerun of the harness
from the repository root:

```sh
python3 collatz/theory/g1_tower/L579_bounded_recycling_exclusion/evidence/verify/main.py \
  --seed-limit 1500 \
  --hop-cap 20000 \
  --a-max 60 \
  --b-max 60 \
  --odd-max 15 \
  --carry-max 15 \
  --threshold-search-cap 1000 \
  --output /tmp/L579_verify_results.json
```

GREEN prints the signed-type census (162 inhabited types, 26 recurrent
pairs: 11 positive-carry, 15 twin-sign), orbit counts seeds=1513 and
hops=22724, all twelve saturation skeletons 2^N-1, 2^N-3, 2^N-5 for
N in {32, 64, 128, 256}, the d* upper certificates 17, 28, 261, the
asymptotic attack certificates, and every mutation failing input, and
ends

```text
PASS all L579 finite arithmetic, hop, threshold-upper, and telescope checks
REFUTATION witness: the two advertised ~0.42 asymptotics fail as literal ~ claims
```

with exit code 0.
