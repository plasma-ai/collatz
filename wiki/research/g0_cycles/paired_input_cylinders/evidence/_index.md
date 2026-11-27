---
name: research/g0_cycles/paired_input_cylinders/evidence
desc: "Exact finite input minima, native prefix lengths, first-contraction words, and shifted cylinders, with all uniform suppliers unproved."
tags: []
sources: []
created: 2026-10-30T05:20:00Z
updated: 2026-10-30T06:21:16Z
---

# research/g0_cycles/paired_input_cylinders/evidence

[[research/g0_cycles/paired_input_cylinders/_index|..]]

[[research/g0_cycles/paired_input_cylinders/evidence/main.py|main.py]]: ...

***

```sh
uv run --no-sync python -O wiki/research/g0_cycles/paired_input_cylinders/evidence/main.py
```

The default and `--quick` both compute every all-phase input-cylinder
minimum through twenty-eight odd rows. At length 28 there are 98289
words and the least nonbase input is 7030501611, with word
`1221122112222221122112222222`, mass 47, and endpoint 1142803729.
The minima all exceed $2^{N/2}$ in this finite range. Direct native
enumeration of odd starts through 20001 independently reproduces the
first twelve minima. This does not establish an asymptotic rate.

Both modes also follow every odd input $3\le x\le2^{22}$ until
its paired factor ends. The 2097151 starts all exit; their largest
prefix length is 21, first at 3968129. The longest prefix staying
above its initial input has length 16, first at 844871. For prefix
maximum/minimum ratios at most 2, 4, and 16 the corresponding maxima
are 6, 18, and 21. Every admitted prefix also satisfies the exact
finite climbing inequality $x2^{6A_j+5}\ge3^{6j}$. The entry point
fails if an exit guard is reached. These checks concern the specified
ordinary inputs only; neither unbounded height nor an untested word
is covered.

The entry point then enumerates every all-phase paired word
through forty odd rows whose proper homogeneous prefixes are at least
one and whose full multiplier is below one. Every terminal least
nonbase cylinder input is replayed using actual valuations. There are
1531 such terminal words, and each tested input strictly descends.
The implementation uses exact Python integers, requires no external
data, runs in tens of seconds, and writes only to ignored `output/`.

The entry point also enumerates compatible pairs of complete-block
cylinders for every shift $1\le d\le128$ and $d=64t$,
$1\le t\le64$: 190 distinct shifts in the coordinate $z=(x-1)/18$.
Each pair tree is empty by depth six. The zero-shift tree survives,
and a shift-13 pair at depth four is replayed on actual positive odd
integers. This checks a finite set of shifts at every input height;
it does not prove termination for arbitrary shifts.

The finite bound is part of this calibration's scope. No statement
about longer words is checked. The universal first-contraction supplier
remains open, including exact zero returns. The all-input narrow-band
theorem has separate evidence at
[[theory/g0_cycles/L13056_paired_band_dwell/_index|L13056]], and the
uniform subcritical height bound is checked at
[[theory/g0_cycles/L13057_paired_subcritical_height/_index|L13057]].
