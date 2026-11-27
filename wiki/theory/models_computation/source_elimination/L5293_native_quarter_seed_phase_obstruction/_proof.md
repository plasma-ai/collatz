---
name: theory/models_computation/source_elimination/L5293_native_quarter_seed_phase_obstruction/_proof
title: "Proof of the native quarter phase obstruction"
desc: "Two exact terminal traces have opposite synchronous phases; literal source paths distinguish seven-letter meetings from later odd-head normalization."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Proof of the native quarter phase obstruction

## Fixed positive sources and the overlapping seed

Use S on shifted inputs a=n+1, and write E(a)=(a+1)/2 and O(a)=3a/2
with their native parity guards. A canonical rank R=2^i w, i≥1 and
gcd(w,6)=1, has physical head R−1 and shifted odd-run endpoint U=3^i w:
O^i takes R to U. Here

\[
R=32896=2^7\cdot257,\quad U=562059,\qquad
Q=8224=2^5\cdot257,\quad V=62451=U/9.
\]

Both are literal positive canonical sources and Q<R. The actual shifted
states through seven letters are

```text
562059, 281030, 421545, 210773, 105387, 52694, 79041, 39521.
```

Their word is EOEEEOE. The endpoint satisfies U≡11 mod128; the quarter
has native prefix EOEOOEO. After six letters, the original and quarter
shifts satisfy a=3b−3. Their respective six-letter affine constants are
93 and 95, with odd counts two and three. This places the fixture in the
interacting seed without selecting a relaxed word family or a 2-adic input.

## The all-clock obstruction

Exact native iteration gives the first shifted terminal-cycle entries

\[
S^{96}(562059)=3,\qquad S^{115}(62451)=3.
\]

Every earlier state in each of the two finite traces lies outside {2,3}.
The retained input certificate and checker regenerate all states and verify
both first-entry clocks using integer arithmetic.

The terminal cycle is 3→2→3. The entry-clock difference 115−96=19 is
odd, so the two trajectories have different states at every common clock
k≥115. If they had met at some earlier equal clock, determinism would
force agreement at every later equal clock. Thus they never meet at an
equal clock, for any k≥0.

Suppose a length-L actual word has shifted affine data (o,B), and a
length-L alternative has (o+2,B). Equality of constants would give

\[
\frac{3^o U+B}{2^L}
=\frac{3^{o+2}(U/9)+B}{2^L}.
\]

The final integrality congruence forces each intermediate native branch,
by reducing the numerator modulo two and inducting through the word.
Both inputs are positive and native steps preserve positivity. Therefore
such a word pair would be an equal-clock meeting of the two actual endpoints,
contradicting the phase argument. No number of intermediate formal word edits
can change this obstruction while the final quarter and equal clock remain
fixed.

## Incoming fibers and lookahead normalization

At a positive shifted state a that is even or divisible by three, its direct
incoming canonical odd-fiber source has rank

\[
\kappa(a)=2^{v_3(a)}a/3^{v_3(a)}.
\]

The corresponding source head reaches the physical state a−1 by exactly
v_3(a) odd steps. The direct incoming ranks present at clocks zero through
seven are, in clock order,

```text
32896, 281030, 281030, 70258, 52694, 52694.
```

Their minimum is R. Clocks three and seven have odd shifts prime to three,
so are not incoming states of these odd fibers. This establishes exactly
the seven-letter incoming-fiber scope; it does not exclude all other
co-orbit sources.

At clock eight the shift is 19761, whose rank is 13174<R. The physical
source 13173 reaches physical 19760 in one odd step. This is the first
smaller direct incoming-fiber payment in the displayed scan.

At clock six the physical state is 79040=2^6·1235. Its odd head is 1235,
with shift 1236 and canonical rank 824. The physical source 823 reaches
1235 in one odd step. However, the original requires six further even
steps from clock six to reach that head: the meeting is at clock twelve.
Calling this a meeting by clock six or seven would discard the normalizing
halving cost. The exact literal paths verify the later meeting without
using it as an earlier certificate.

## Tested repairs and limits

The same quarter endpoint meets the original at shifted state 183 with
original clock 37 and quarter clock 56. The source Q=2, whose shifted
endpoint is 3, meets at the original clock 96 using (EO)^48 from that
endpoint. In the latter equal-clock repair, the actual and alternative
constants are respectively

\[
103184145854761354716759390111,
\qquad 237684248243463782163102260925.
\]

The checker verifies the full changed-constant numerator, both positive
canonical source guards, and Q<R. Both repairs occur later than the direct
payment at clock eight. They demonstrate the scope of the obstruction, not
a new universal supplier or earlier coverage of this fixture.

The native 3x−1 and 5x+1 control cycles are replayed by the shared evidence.
The terminal-phase reasoning is a statement about two specified deterministic
orbits; it does not assert convergence of every orbit for any of the maps.
This proof and its finite calculations remain author-recorded at tier 0.
