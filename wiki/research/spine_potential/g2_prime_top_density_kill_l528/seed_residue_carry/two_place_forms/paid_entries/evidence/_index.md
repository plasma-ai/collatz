---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/evidence
title: Exact evidence for fully paid entries
desc: Portable integer and rational checks replay complete histories, literal entries, bounded prefix searches, all finite small maxima and signed/quinary controls.
tags: []
sources: []
created: 2026-10-28T22:37:28Z
updated: 2026-10-28T22:37:28Z
---

# Exact evidence for fully paid entries

[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/evidence/main.py|main.py]]: ...

***

Run the full entry point from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/evidence/main.py
```

It requires the repository Python package and standard library, uses exact
integers and `Fraction`, and runs sequentially in under one minute on the
declared domains, within 4 GiB. The same command with `python -O` retains
all obligations. No theorem obligation uses `assert`. Helpers live in
`util/`; their deterministic constants and literal words are the exact
inputs. Disposable JSON is written only to ignored `output/`. In each
invocation `finite_maxima.py` recomputes the witness data before
`proof_checks.py` reads it; stale output is never an acceptance input.

The input sources, in head coordinates, are:

| Retained blocks K | Initial m, with original n=36m+31 | Retained supplier price |
| --- | --- | --- |
| 12 | 2920730981538732438103 | 243/64 |
| 24 | 20127668544328291988181674056598127396565591 | 531441/65536 |
| 36 | 174224152747756474283323988432649966342519024263431618650347791831 | 27/16 |

These are the same finite histories used by the
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/evidence/_index|paired-supplier evidence]].
They reach 1 at shortcut times 530,1189,1544. That owner's
`paired_suppliers.py` retains and replays all 18 inherited witnesses and
95 primitive forms; the new driver adds the following checks.

| Helper | Full checked domain and purpose |
| --- | --- |
| carry_graphs | Complete three histories; profitable inverse prefixes through 14 odd steps at three anchors; odd-offset identities; 124 nonidentity carry graphs for -12<=h<=12, 0<=r<=4. |
| comparisons | Forty mixed-family literal members; unchanged-head guards; all 530 aligned offset cases with -26<=s0<=26; 489 reduced ratios 1<=b<a<=40; positive-rational selector countermodel; native controls and the two additional alphabets. |
| lookahead | Nine resonances k=1,23,46,82,105,128,256,512,1024, with actual cylinder replay; first resolved at J=2 for k=1 and J=3 for the rest. Failure to certify by its declared lookahead cap exits nonzero. |
| direct_maxima | Complete ancestor maxima at the two heads for each m=18,87,146,215,343,727,1042,1879; sources at most the target are resolved to target or 1. |
| same_count | All 510 GE words with one through eight blocks, all possible cheaper same-odd-count inverse words; 655497 recursion nodes, zero hits. |
| finite_maxima | Every source 1,...,2100000 and its 3338842-state forward closure resolved to 1; exact dynamic price propagation; 480 head pairs, 29 strict increases, four with a GE past and no increase in those four. |
| entry_states | Intermediate scale cap ten, all literal states at the listed checkpoints of the three originals, greedy extensions through 48 odd steps, no gain above the retained benchmarks. |
| entry_prefixes | All potentially profitable prefixes through 24 odd steps on the 143,145,145 final state sets; exact price pruning, 1604,1145,2543 nodes, no improvement. |
| late_entries | Twelve late anchors with whole original prices; 7861 search nodes, no improvement, and known longer suppliers explicitly retained outside the search cap. |
| proof_checks | All 29 strict finite witnesses through the entry factorization; exact all-one height ingredients, the mixed witness, the 27 counterexample outside GE and native controls; 1312 obligations. |
| mixed_stacks | Six words 1,10,11101,11111010111100,1110110,1101110; all integral positive powers in three successive slots at 75 retained heads; 8896 instances, 2662 nonzero powers, 1298 native-five instances and the signed zero-budget cycle. |

The harness checks both helper failures and required output coverage. A
bounded computation fails on an unresolved trajectory or exhausted cap.
Positive affine prices Q*z<=X justify complete finite maxima by excluding
outside sources from Q>=1. The direct maximum implementation and full
finite graph independently recompute the two maxima used by L4733 within
the same author evidence; this confers no independent verification tier.

The real-power bounds in L4731 and L4732 rest on their written proofs.
Finite searches neither establish infinite ordinary realizations nor
exclude unbounded inverse complexity. The scale cap restricts every
reverse intermediate, not merely the final scale. Forty family examples
verify their displayed words and prices; only the z=0 example is claimed
completely resolved after its displayed endpoint.
