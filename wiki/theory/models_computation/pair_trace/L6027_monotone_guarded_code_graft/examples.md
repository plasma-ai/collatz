---
name: theory/models_computation/pair_trace/L6027_monotone_guarded_code_graft/examples
desc: "A guarded 30-symbol internal graft preserves old heads and recovers the unequal-count gain from 1567 to 703."
tags: []
sources: []
created: 2026-10-27T02:50:00Z
updated: 2026-10-27T02:50:00Z
---

# theory/models_computation/pair_trace/L6027_monotone_guarded_code_graft/examples

***

The base certificate in `evidence/assets/base_code.json` consists
of the 36 rows displayed in Table 2, preprint p. 11, of
[[../library/applegate_lagarias_2003_total_stopping_time/_index|Applegate--Lagarias's inverse-code construction]].
The residue digits, depths and paths were checked against that page
image. The evidence independently checks the entire unit partition,
full guards, prefix exclusions and one-third count bounds. It consumes
no theorem about the paper's predecessor counts or total stopping times.

The chronological word 1111101 takes 1567 to 8930 with clock 3^6/2^7.
The chronological donor word is

~~~text
11111101011111101101011100100011110111110111011100101001110111100001111100
~~~

It takes 703 to 8930 in 74 symbols with 49 odds. Both sources are
units, all their displayed prefix clocks are at least one, and the
relative gain is 3^43/2^67>1.

The old code already accepts the inverse prefix

~~~text
b=00111110000111101110010100111011101111101111
~~~

of length 44 and count 29. It takes 8930 to 2287. At 2287 the
selected old row is {00011,010001}, on the cell 19 modulo 27.
The remaining inverse word to 703 is

~~~text
v=000100111010110111111010111111
~~~

of length 30 and count 20. It is incomparable with both old words.
Refine that cell to 2287 modulo 3^21 and add v as a third word.
The resulting whole code has 72 ternary cells and retains all old
accepted heads. It now accepts b*v at 8930.

The local threshold is not one: the incoming prefix carries it to
\(A/K(b)=2^{37}/3^{23}\). The head v has clock
\(3^{20}/2^{30}>2^{37}/3^{23}\). Retaining the full incoming
guard requires depth 29+21=50. For every integer u>=0,

\[
 x=8930+3^{50}u,\quad
 n=1567+2^7 3^{44}u,\quad m=703+3\,2^{74}u.
\]

These two fixed words reach x from the positive units n and m;
m<n and the gain stays 3^43/2^67. This family keeps both original
and donor conductors. The compact internal graft does not enlarge it
by dropping the original 29-odd incoming condition.

A direct monotone graft of the whole 74-symbol inverse word at 8930
instead expands 16 old terminals, yielding 19 words on the depth-50
target cell and 132 ternary cells in total. Simply replacing the old
word 001 by the long donor, keeping its sibling 1, is a valid
one-donor graft but loses the old accepted word 00110 from source
31750, clock 9/32. This is a lost old head, not a lost strict gain.
Unrolling all siblings is what guarantees cumulative inclusion.

The construction changes a given finite certificate. It does not
prove that every source supplies a donor, and its Haar partition
is not an estimate for the original annular survival weights.

There is an all-length certificate for the old code's miss at 2287.
Every head with clock above one has source below 2287. Completing
all 1524 positive unit sources in that range gives exactly these
high-clock heads, listed as (source,length,odd count):

~~~text
(703,30,20), (937,32,21), (1055,29,19), (1249,34,22),
(1406,31,20), (1583,28,18), (1874,33,21), (2110,30,19),
(2111,30,19).
~~~

Their maximum is 3^20/2^30, from 703, and every inverse word begins
00010. Neither old initial block 00011 nor 010001 agrees with that
prefix, and every proper prefix of either old block has clock at
most one. Thus the old code's full accepted maximum at this endpoint
is one, even with arbitrary concatenation and mid-block stopping.
The source trajectories terminate at the trivial cycle, which does
not contain 2287; later visits cannot add another head. This is a
complete finite-source proof, not a bounded inverse-depth search.
