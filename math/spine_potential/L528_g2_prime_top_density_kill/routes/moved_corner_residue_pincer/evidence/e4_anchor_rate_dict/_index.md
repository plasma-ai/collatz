---
name: spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence/e4_anchor_rate_dict
desc: |
  The DICT/anchor-rate dictionary leg: the exact augmented-minimum
  shift checked by the producer driver and two further
  implementations (7,172 separator + 179 band prefixes; a
  2,372,088-check independent sweep with orbit realization and brute
  minimality), the exact c-range certificates, the individual-code
  complexity dictionary (4,036 identities), the seed-window digit
  checks with the t = 0 censuses and N8 stress runs, and the
  Theorem P periodic-class certificates (15,812 words at per-period
  clock <= 18, 0 undecided; the three joint-period-unwalkable
  separator words decided COVERED). main.py exit 0 = green.
tags: []
sources: []
created: 2026-07-31T12:28:37Z
updated: 2026-07-31T12:33:20Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence/e4_anchor_rate_dict

[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence/e4_anchor_rate_dict/anchor_rate_composition.py|anchor_rate_composition.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence/e4_anchor_rate_dict/cv_attack.py|cv_attack.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence/e4_anchor_rate_dict/cv_n6_stress.py|cv_n6_stress.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence/e4_anchor_rate_dict/cv_nt_side.py|cv_nt_side.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence/e4_anchor_rate_dict/cv_periodic_cert.py|cv_periodic_cert.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence/e4_anchor_rate_dict/main.py|main.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence/e4_anchor_rate_dict/output/_index|output/]]: Generated finite-scope verdicts of the e4 gate's attack pair:
the DICT/intersection census JSON and its second-implementation
validation transcript. Regenerate-on-demand via the leg's
main.py; zero evidentiary weight.

[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence/e4_anchor_rate_dict/rv_dict.py|rv_dict.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence/e4_anchor_rate_dict/rv_digit_spot.py|rv_digit_spot.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence/e4_anchor_rate_dict/rv_periodic_t.py|rv_periodic_t.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence/e4_anchor_rate_dict/rv_sep_periodic.py|rv_sep_periodic.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence/e4_anchor_rate_dict/validate_anchor_rate_composition.py|validate_anchor_rate_composition.py]]: ...

***

Contents. `main.py` (the exit-determining gate: the six-stage bounded
battery below, about half a minute; exit 0 = green).
`anchor_rate_composition.py` (the producer driver: DICT at every
prefix of every separator terminal code through horizon 8 — 7,172
checks, 630 coincidences, 6,542 nonzero shifts — plus 179 `c = 2`
band prefixes; the exact `c`-range certificates — dyadic harmonic
blocks against `c = 1`, telescoped p-series for `c = 2`, the
`c >= 1` mutation rejected at the boundary; the individual-code
complexity dictionary `p_W(2m) = 2 p_u(m)`,
`p_W(2m+1) = p_u(m) + p_u(m+1)` on 4,036 identities with the wrong
odd-length formula rejected on 1,556; three mutation teeth per
prefix — omit `+M`, shift sign, halved `2^d` scale; JSON verdict to
`output/`). `validate_anchor_rate_composition.py` (second
implementation by per-shortcut-step affine updates, reading the JSON
verdict — an author-side cross-check, explicitly not an independent
tier; 1,403 checks). `rv_dict.py` (the independent DICT
implementation from the statements alone — 2,372,088 checks: the
D1–D5 identities, direct orbit realization of every congruence
minimum and augmented minimum, brute-force minimality at small
clocks, the nesting inequality, the A1 wrap margin, edge cases
E1–E6 with the full CA/CB code tree to 18 macros — max
`n_min`-unchanged run 4 —, the exact `c`-range, four mutation
teeth). `cv_attack.py` (the seed-window checks: N1's window
decomposition and N2's `Z` closed form at every prefix of separator
and band words, the seed-truncation reading, the N3 density bound,
and the N7 maximal-odd-run greedy trace — the dead lever pinned:
`d_next = 1`, `rho -> -infinity`). `cv_nt_side.py` (the `t = 0`
census split by NT shape: separator codes at `m = 4..10`, exhaustive
`d ∈ {1..4}`, `g ∈ {1,2}` words at 5–6 blocks, the `c = 2` band).
`cv_n6_stress.py` (the N8 stress test: longest `t = 0` run anywhere
against the independence baseline over ~6.1 million prefixes —
separator codes through length 14 and all NT-shaped 7-block words —
plus three deep single words). `cv_periodic_cert.py` (the finite N9
certificates: `(CA)^infinity` certified — tail `t`-period 10, no
zero — and the three long-joint-period words honestly reported "not
detected" in the walked range). `rv_periodic_t.py` (the Theorem P
machine leg: Lemma P0 seed identification per word, N1 value-level
walks, the exact INT/COVERED/DIGIT/NONE certificate sweep, the
`(CA)^infinity` cross-record, three mutation teeth; the clock bound
is `sys.argv[1]`). `rv_sep_periodic.py` (Theorem P on the periodic
separator-code words: the three words whose joint `t`-periods —
166 / 131,696 / 238,843,660 blocks — put a direct walk out of reach
are decided COVERED by one `ord` and one `gcd`; all eight
code-period-3 words certified; imports `rv_periodic_t.py`).
`rv_digit_spot.py` (six DIGIT-class words walked 400 blocks by
direct congruence: `t_j` matches the digit prediction at every block
and `t_j != 0` recurs through the walk's end; imports
`rv_periodic_t.py`). `output/` (regenerated JSON/text verdicts;
regenerate-on-demand).

Re-run (from anywhere; every command exits 0 = green):

```sh
python3 main.py                # the bounded gate battery, ~half a minute
python3 rv_periodic_t.py 18    # the full Theorem P sweep, ~3 minutes:
                               # 15,812 words, 8 INT / 11,106 COVERED /
                               # 4,698 DIGIT / 0 NONE / 0 SKIP
python3 cv_n6_stress.py        # the N8 stress census, ~20 seconds
python3 cv_attack.py           # seed-window N1/N2/N3 + the N7 trace
python3 cv_nt_side.py          # the t = 0 census by NT shape
python3 rv_digit_spot.py       # DIGIT certificates vs 400-block walks
```

Scope: the sweeps and censuses are exact finite computations; nothing
here proves an asymptotic statement. The gate bounds the Theorem P
sweep at per-period clock 14 for runtime; the full-sweep command
above reproduces the recorded horizon-18 verdict.
