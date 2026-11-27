---
name: research/models_computation/recursive_source_guards/_terminal_switch
desc: "A terminal companion exposes an unpaid ternary-power source, allowing a strictly smaller-rank companion and an early merger on an exact exponent guard."
tags: []
sources: []
created: 2026-10-27T07:00:00Z
updated: 2026-10-27T15:07:13Z
---

# research/models_computation/recursive_source_guards/_terminal_switch

***

The local selectors on this page describe the later states. For their
original labels in the terminal family, [the earlier-phase certificate](_preterminal_phase.md)
already supplies a complete merger below the original rank under H(R),
at source clock 58. Local outward closure is therefore not a remaining
coverage obligation for those labels; general source coverage stays open.

The [paired-orbit recurrence](_pair_automaton.md) permits a precise
test of a possible supplier: must the original source pay by the
time its eligible companion reaches one? The answer is no, even on
the carry-43 complement. Nevertheless, the same calculation produces
a different original-rank-eligible companion. The guarded result is
[[theory/models_computation/source_elimination/L5493_terminal_companion_switch/_index|L5493, with its explicit arithmetic proof]].

## Exact failed terminal bound and its repair

Put B=5147983394940318+18530201888518410*j for j>=0 and
A=2B/3+3. The corresponding integral original is

    K=(2^(B+19)-117065)/3^32,    n=2^36*K-5,
    p=(2^(B+14)-4729)/729,      R=n+1.

These formulas describe ordinary finite positive integers. Modular
exponentiation certifies their integrality without allocating an
integer with B bits. The original reaches81*2^B-19 at clock55,
and p reaches2^B at14. During the next B steps the source follows
OEE (OEO)^(B/3-1), whereas p only divides by two. At their endpoints

    source=3^A-7 at B+55,       companion=1 at B+14.

The source has never fallen below R in canonical rank. Thus forcing
payment before the old companion terminates is a false strengthening
of the desired supplier. A finite panel of smaller inputs would
not reveal this compressed family.

At that very endpoint choose

    m=2*3^(A-1)-1,       rho(m)=2^A<rho(p)<R.

This is a genuine strict decrease in the companion's rank, unlike
halving the current source value and comparing only with its current
rank. The odd checkpoints two source steps and two m steps later
are Z=(3^A-7)/4 and X=(3^A-1)/2=2Z+3. Domination has been restored
by a new eligible odd companion. Original clocks are B+57 and2;
the original threshold and atom are unchanged.

When j=5 mod16, equivalently A=35 mod64 within this family, the
source's seven-letter word EEOEEEO and m's eight-letter word
OEOEEOEE meet at (3^(A+2)+13)/128. Their clocks from n,m are
B+62 and8. The proof includes every source rank through this
meeting, so the reassignment occurs before ordinary forward payment.

## Complete first successor partition

For every A=3 mod4 at the new odd interface X=2Z+3, set
g=v2(A+1), h=v2(3^(A+1)-17)-3. Take each odd step and its
actual even gap. The next odd pair Z1,X1 satisfies

    g=2:   h>=2, X1=2^(h-1)*Z1+1;
    g>=3:  h=1, 2^(g-2)*X1=Z1+1.

The first branch retains domination. The second must remain an
unresolved guard with the same m and its accumulated clock. Its
source has the forced odd run of length g-2, since X1 is odd.
It is not a legal absorption, a fresh source, or a justified reset.

Finite local replays at B=42,48,...,180 check both branches. Those
small B do not meet the original integrality congruence and are
explicitly local tests of the interface, not additional originals.
The merger-word tests at A=35,99,163,227,291 likewise check the
affine guard. The infinite original family rests on the compressed
congruence and symbolic argument, not on these panels.

## Role in the whole argument

The exact closed subguard supplies a literal reassignment to rank2^A.
More generally, a switch at a terminating companion can be useful
when the source has exposed a near-ternary-power form whose canonical
companion rank is below the original threshold. This condition must
be proved at every switch. An arbitrary offset in the pair automaton
need not have it.

The [forward macro construction](_terminal_macros.md) gives two
unbounded odd-run terminals, their original-source parameter tail, a
changed-exponent fractional terminal and exact nonterminal folds.
It also shows why neither an offset-sign restriction nor a reset at
every fixed checkpoint closes the successors. The remaining construction
is a variable meeting rule for those signed exits, keeping the companion
clocks or proving new original-rank eligibility. If such rules closed all outward guards, the
[switching consumer](_switching_guards.md) would consume infinite
protected walks. Its unbounded-clock condition remains mandatory.
This precise new interface supplies a continuation, not a general
closure theorem. Extending it to every original is still the hardest
open step of the [whole source-elimination argument](_index.md).

All four complete native control cycles retain their positive mass.
The construction's actual source begins OO at n=3 mod4, while the
first native 3x-1 and5x+1 images there are even. The rank switch is
not absorption; its original mass is conserved until a literal terminal
certificate reaches the absorber with the corresponding signed flux.
