---
name: research/spine_potential/g1_tower_kill_l527/leads/j_coset_clock_wall/evidence
desc: |
  The full-battery exact checker behind the page's displays: FORM-2
  coset dictionary, J-drop, clock identity (pd-run length = J),
  discounted telescopes, residue transport, and the strict
  conductor-room ratio, on 84,791 positive-demand anchor hops (5,542
  seeds and skeletons) with carry/floor/telescope mutations firing,
  plus the exhaustive cylinder-bijection check through word length 14
  and the conductor-room extract.
tags: []
sources: []
created: 2026-07-30T15:40:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g1_tower_kill_l527/leads/j_coset_clock_wall/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/j_coset_clock_wall/_index|..]]

***

All three scripts use standard-library Python with exact integer or `Fraction`
arithmetic and explicit bounds. `util/full_battery.py` checks the FORM-2 coset
dictionary, J-drop, clock identity, discounted telescopes, residue transport
and conductor-room ratio. `util/extract_r4_r5.py` reads that freshly generated
battery output and checks the conductor-room projection; it does not independently
recompute the battery. Cached counter summaries are not retained as evidence.

From this evidence directory, regenerate the battery before its extract:

```sh
mkdir -p output
python3 util/full_battery.py --seed-start 1 --seed-stop 5000 --skeleton-n-min 20 --skeleton-n-max 200 --orbit-cap 600000 --tail 48 --word-max-length 14 --timeout-seconds 180 --json-out output/full_battery.json
python3 util/extract_r4_r5.py --input output/full_battery.json --output output/r4_r5.json
```

The finite scope described by the research page is 84,791 positive-demand hops,
18,403 exact discounted telescopes and all 32,766 words of length at most 14.
The mutation counts are 84,791 for the carry sign, 75,201 for floor/ceiling,
and every telescope for the dropped `2τ` term. Check completion and each assertion
by rerunning; these recorded counts alone warrant nothing.

The conductor-room projection checks general-gap residue transport, THEOREM U,
and `1/2 < (3^d/2^{d'+1})/(2^{g−1}m'/m) < 1`. Its finite census has 24,274
one-way least-representative faces and 41,407 gap-1 factor-two faces.

`util/probe_coset_dictionary.py` is an independent checker for the FORM-2
dictionary, J-drop pairs, discounted telescopes, pd-run length = J and residue
transport. Its documented finite scope is seeds `[1, 5000)` with skeletons
`N = 20..60`: 42,839 hops, with mutation controls. Use its explicit command-line
bounds to reproduce that scope.
