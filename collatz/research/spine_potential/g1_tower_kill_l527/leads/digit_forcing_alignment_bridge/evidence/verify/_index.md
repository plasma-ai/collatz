---
name: research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/evidence/verify
desc: |
  Two records. (1) The package's first COMPLETED independent
  verification cycle, graded ASSERTED by a non-author grader: six keeper
  legs adopted verbatim, named for what they reproduce (subjects 1/2/4/6
  refutation-failed; 3/5 refuted-as-stated, repaired on the page).
  (2) A verifier-filed, UNGRADED verdict on the M-plus component and
  N-family: refuted-as-stated, carrying the N1(5) limit correction the
  page now displays; N1(1)-(4), N2's recursion and the toll rent-floor
  upgrade survived.
tags: []
sources: []
created: 2026-08-04T23:27:19Z
updated: 2026-09-17T13:24:44Z
---

# research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/evidence/verify

[[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/evidence/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/evidence/verify/README|README]]: Verdict summary, grading and dependency-audit record, rerun
commands, and provenance for the six adopted keeper legs of the
bridge package's first completed independent verification cycle
(frozen pin 402c91c3, the durable reference).

[[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/evidence/verify/audit_author_gating.py|audit_author_gating.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/evidence/verify/check_n_family.py|check_n_family.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/evidence/verify/corollary_b_reproduce.py|corollary_b_reproduce.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/evidence/verify/exact_deficit_probe.py|exact_deficit_probe.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/evidence/verify/package_head_reproduce.py|package_head_reproduce.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/evidence/verify/resolution_probe.py|resolution_probe.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/evidence/verify/theorem_a_reproduce.py|theorem_a_reproduce.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/evidence/verify/theorem_n1_reproduce.py|theorem_n1_reproduce.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/evidence/verify/theorem_n2_reproduce.py|theorem_n2_reproduce.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/evidence/verify/theorem_r2_reproduce.py|theorem_r2_reproduce.py]]: ...

***

Two records live here. The completed cycle's record — verdicts, the
dependency audit, rerun commands, and the grader's re-run record —
is
[[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/evidence/verify/README|README]],
beside the six adopted `*_reproduce.py` keeper legs it documents.
The verifier-filed UNGRADED record below is a separate record at its
own standing, not part of that cycle's grade.

## Verifier-filed record (UNGRADED)

**Standing: verifier-filed, UNGRADED.** An isolated fresh-context
verifier filed this verdict at commit
`aca633b3f2da7d2e677e98f97ccf10bf3372f157`; no grading iteration ran
on it, so it stands at verifier-filed standing only — never as an
accepted grade.

**Mathematical refutation against displayed page content, since
repaired.** The review found N1(5)'s claimed limit
`hat-delta(t_i, L_i)/L_i -> 4/3` **FALSE**: the true limit is
`4·log2(3) − 5`, strictly greater than `4/3` by the exact integer
comparison `3^12 = 531441 > 524288 = 2^19`. Exact block-20
recomputation gives 22,477,159 against the printed 22,465,548
(discrepancy 11,611). The lead card was corrected after the review and
now displays `4·log₂3 − 5 = 1.33985…`, with the earlier `→ 4/3` reading
marked corrected.

**Verdict as filed: refuted-as-stated**, on these surfaces:

1. **Name resolution (as-filed defect).** The commissioned `M-plus`
   component resolves to no object at the pin (the sole `M_+` hit is
   L333's unrelated map-notation pair).
2. **Mathematical (on the N-family plausible referent).** N1(5)'s
   `4/3` limit is false as flagged above.
3. **COROLLARY N1-prime's universal classification of archimedean
   arguments is unproved** — N1(4) classifies one lacunary functional,
   not all.
4. **The `flog` fixed-point floor routine is false at `k = 53`**
   (returns 83; the exact floor is 84: `2^84 < 3^53 < 2^85`), with no
   failure path.
5. **Evidence gating:** four scope/result channels stay green after
   corruption, and `deficit_trend.py` has no failure gate at all.
6. **Citation-scope nick:** a later consumer cites N1(3) at
   `hat-delta >= 0` while the displayed hypothesis is
   `hat-delta >= 1`.

Also filed: the cited THEOREM T/T5 source
([[research/spine_potential/g1_tower_kill_l527/leads/reanchor_realizer_pinch/_index|reanchor_realizer_pinch]],
an author-labeled candidate lead) proves only
`margin >= (4/3)·L_i − O(i^2)`, not the asserted limit.

**Surviving, as filed:** N1(1)–(4) including the `−3` constant; the
nine exact delta values (−17, 1, 57, 192, 491, 1125, 2435, 5105,
10505) as finite values; `t_i/L_i -> 4`; the corrected limit
`4·log2(3) − 5`; N2's congruence/affine recursion with exact toll
index `2^{g_i + d_{i+1}}`; the pure-zero-gap identity (= the
positive-term hit law); and the toll rent-floor upgrade `H >= r`.

The verifier's instruments are adopted unchanged beside this record.
Rerun from the repository root:

```sh
python3 collatz/research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/evidence/verify/check_n_family.py
python3 collatz/research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/evidence/verify/exact_deficit_probe.py --block 20
```

Named failing inputs, each deliberately red:

```sh
for CASE in identity n1 boundary; do
  ! python3 collatz/research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/evidence/verify/check_n_family.py \
    --negative-control "$CASE"
done
```

`resolution_probe.py` is the bounded name-resolution probe of the
pinned surfaces; `audit_author_gating.py` is the pinned-defect gating
reproducer (it exits 0 exactly while the ungated channels reproduce).

`theorem_r2_reproduce.py` checks the lead page's definition sentences as
they stood on 2026-08-01; it is declared historical and is not rerun.
