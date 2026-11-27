---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/source_meetings/ensembles
title: Fixed ordinary-source ensembles and complete prices
desc: A finite bank of original integers admits an exact carry and price test and a conditional all-time transport principle; the tested banks fail on the unchanged GE fixtures.
tags: []
sources: []
created: 2026-10-29T01:18:23Z
updated: 2026-10-29T01:18:23Z
---

# Fixed ordinary-source ensembles and complete prices

***

## Derive the operation before selecting a bank

Advertise a full ratio R=3^h/2^d>1 and select an ordinary positive
integer m near n/R. Align the competitor h odd clocks ahead if h>=0,
or the original -h clocks ahead if h<0. Include all initial even steps
of m. At aligned states x,y, let A,B count the complete halvings from
the unchanged originals, and put

    s=d+A-B,       q=2^(-s)*y-x.

For the actual next odd valuations a,b, direct substitution gives

    s'=s+a-b,      q'=(3q-1+2^(-s))/2^a.

The full prices satisfy Q/P=R*2^s, since the odd-count difference is h.
Thus s=q=0 certifies a literal merger with exactly the advertised
complete ratio R. Every retained hit is replayed from the two originals;
chosen successor digits or formal inverse words are not accepted.

The relative price can be restricted to (1,3/2] when P>=1 by
[[theory/g2_divergence/L4735_full_price_first_meetings/_index|L4735's normalization]].
The [[theory/g2_divergence/L4736_first_sibling_and_small_excess_failures/_index|complete odd-source counterexamples]]
show that this does not justify a small bound on abs(h). Initial alignments
beyond a declared original horizon are explicitly untested, not rejected
using an unobserved suffix.

## A conditional all-time ordinary-source principle

Fix one finite bank of (R,m) and fixed integers C,S. At each horizon
retain only those with |q|<=C and |s|<=S at every inspected aligned
state. After all initial alignments are in range, these survivor sets
are nested subsets of the same finite set. If every horizon has a
survivor, one fixed ordinary m survives forever. This is finite
intersection on actual integers, not a compactness argument whose limit
could be a nonordinary 2-adic source.

For a divergent original, P tends to infinity. At each aligned clock,

    y/Q=(x+q)/(R*P).

A persistent bounded q gives Lambda(m)=Lambda(n)/R. Bounded |s| gives
y>=2^(-S)(x-C), hence divergence. The H2 transport clause of
[[theory/g2_divergence/L4727_signed_carry_transport/_index|L4727]]
also applies to this actual bounded pair; its consumed algebra is as
follows. After discarding the finite alignment prefixes, center the carry

    r=q-1+2^(-s)=(y+1)/2^s-(x+1).

It lies in the fixed lattice 2^(-S)Z and |r|<=C+1+2^S. On a companion
odd run, its internal exponent b=1, so s'=s+a-1 is nondecreasing.
There are at most 2S transitions with a>=2. Between them r'=3r/2;
nonzero lattice blocks therefore have bounded length H, with H chosen
so 3^H>2^H*2^S*(C+1+2^S). There is at most one zero block: negative
r is absorbing within that companion run, and zero exits to negative
at a>=2. With K=(2S+1)H, all but K run vertices thus match one original
odd run, up to K positions.

For shortcut depths d_t=v2(x_t+1), put
W(t)=sup_(u>=t)(3d_u-2(u-t)). H2 is equivalent to bounded W on a
cofinal set: a pd time has W(t)=3d_t; conversely, if W(t)<=D, a maximum
of 3d_u-2u on [t-floor(D/2)-1,infinity) occurs before t and has bounded
depth. The matched-run estimate gives, on the restarted clocks,

    W_y(t+s0+S)<=W_x(t)+5K+4S.

This transfers H2. All runs are finite and the lattice gap uses positive
ordinary integrality. Unbounded positive scale is outside this proof.

A permanent survivor with R>1 would therefore contradict a minimum over
all divergent H2 sources. It need not enter the eventual-GE class, so
it is not a completed GE merger construction. Neither an all-time
survivor nor a guarantee that one of the finite sets is nonempty is
supplied here.

## First tests and their exact domains

Each bank tests actual integers centered at floor(n/R), including even
sources with their initial halvings charged. It uses the fixed complete
originals in [the prefix analysis](prefix_tests.md).

| Bank | Price parameters | Radius | C | S | Candidates per retained original |
| --- | --- | ---: | ---: | ---: | ---: |
| Small | 4/3,3/2,9/8,27/16,729/512 | 32 | 64 | 16 | 325 |
| Signed exponents | all R>1 with abs(h)<=12, abs(d)<=20; 512 prices | 64 | 256 | 32 | 66048 |
| Normalized | all 1<R<=3/2 with abs(h)<=64; 76 prices | 64 | 256 | 32 | 9804 |

For the normalized bank the integer d is selected by exact rational
inequalities; the search abs(d)<=128 contains all possibilities for
abs(h)<=64. Every candidate in every bank leaves its carry/scale box on
each retained GE history. None gives a paid merger or a finite survivor
through the retained original odd horizons 65,132,183. All normalized
initial alignments fit these horizons. The maximum additional matched
clocks to exit are 24,31,44; these are not absolute original times when
h is negative.

The signed-exponent bank misses the known unit and second-sibling
witnesses. The normalized bank recovers 5151 for original 7335, 1055
for 1567 and 1819 for 2247, with their full original prices. Short
calibration horizons mark any later initial original alignment as outside
the tested domain. The radius, exponent range and carry/scale caps are
not theorems about H2 or potential minima.

## Why the target remains open

The construction can be aimed directly at all H2 originals: attain a
minimum, choose an early ordinary source with variable odd excess,
certify a literal first meeting and full gain, and contradict minimality.
The first-meeting algebra and normalization are held at author scope;
existence of a suitable source and meeting is open. No GE-acquisition
assumption is inserted into this arbitrary-source formulation, and no
such acquisition has been proved by changing the formulation.

A meaningful continuation must derive a source-selection or sibling
occurrence mechanism from the hypothetical minimum and H2, with enough
word complexity to escape the finite counterexamples. Increasing an
unjustified finite bank alone does not fill that link. A nonmerging
bounded companion is a separate conditional alternative with its own
ordinary-source occurrence gap.

For native 5x+1 the pair recurrence is
q'=(5q-1+2^(-s))/2^a and the upward price factor is 5/2. For 3x-1,
the constant signs reverse and positive cycles through 1,5,17 remain
valid controls. No general quinary potential convergence or signed
positive-potential minimum is inferred from the pair recurrence.
