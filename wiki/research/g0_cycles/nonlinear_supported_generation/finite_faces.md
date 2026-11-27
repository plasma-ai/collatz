---
name: research/g0_cycles/nonlinear_supported_generation/finite_faces
desc: "Exact finite-pool generation faces and native conductor/block tests, with no neighbor completeness claim."
tags: []
sources: []
created: 2026-10-28T02:33:56Z
updated: 2026-10-28T02:33:56Z
---

# research/g0_cycles/nonlinear_supported_generation/finite_faces

***

All pools below are retained explicitly in `evidence/assets/faces.json`.
Every member is rechecked as an actual supported integer neighbor. Each
reachable index has an integer positive-product certificate, and each proper
face has an integer exposing character zero on the source and face and
strictly positive on every excluded pool row. L9085 therefore identifies
exact reachability **within those finite pools**, at every arity.

These are not asserted here to exhaust $N(S)$, the set of all supported
neighbors. Extending a finite-pool exclusion to that set requires a separate
completeness theorem and its premises. The certificates establish positive
identities without that premise. They were obtained by rational feasibility
search; replay uses only exact integer equations, without a solver or a
saved success verdict.

The source names designate actual native cycles or the following positive
ordinary paths: P7 is $7,11,17,13$; P31 is $31,47,71,107,161$; P7five
is $7,11,17,13,5,1$ with no fixed row in its initial family. Each path
support includes all its listed endpoints. Native means eligible for the
source's own multiplier and sign; unrestricted means all the supplied
integer neighbors, including ineligible or opposite-sign intermediate factors.

| source | native pool / face | unrestricted pool / face |
|---|---:|---:|
| positive fixed 1 | 1 / 1 | 4 / 1 |
| native M5 | 3 / 2 | 23 / 23 |
| native M17 | 25 / 25 | 240 / 240 |
| native F13 | 7 / 3 | 36 / 11 |
| native F17 | 6 / 3 | 20 / 9 |
| positive P7 | 5 / 4 | 38 / 38 |
| positive P31 | 5 / 4 | 34 / 28 |
| positive P7five | 11 / 11 | 108 / 108 |

For F13, weights $(9,13,21,30,31,55)$ at $(2,3,5,11,13,83)$
vanish on the three native source ratios and are positive on the other
four native pool rows. For F17 the corresponding weights at
$(2,3,5,17,43)$ are $(6,9,14,23,31)$. These exclude every arity within
the native pools. They do not exclude ineligible intermediate factors.
The unrestricted F13 face has indices
$65,80,120,143,165,242,351,415,675,1079,6655$; the F17 face has
$50,80,85,128,135,215,255,288,1376$. The asset carries their distinct
dual certificates; larger faces do not alone give a different native cycle.

For P31, weights $(5,8,14,23,25,28,31,34)$ at
$(2,3,7,23,31,47,71,107)$ vanish on 28 pool rows and are positive on
exactly $1,2,3,6,7,8$. The actual source entries 94 and 141 nevertheless
give the gcd seed $(2,3)$, an operation outside pure factorization. On
adding that seed the face is the entire supplied 34-row pool.

The dyadic face is the whole supplied unrestricted pool for all seven
sources above other than P7five, which is not a separate dyadic test.
The asset gives a positive identity expressing a power of 2 using every
pool ratio, which certifies that claim directly. For F13 and F17 this is
only a statement about admitting ratio 2; the positive unit-3 source gcd
argument does not supply it for multiplier five. On the pool
$\{1,2,3,8,23\}$ with $S=\{2,3,23\}$ the dyadic face instead excludes
23, as L9086 explains.

The positive five-row path has the particularly short certificate

$$
(\rho(21)\rho(33)\rho(51)\rho(39)\rho(15))^8
=\rho(3)^2\rho(15)^7\rho(21)^6\rho(51)^7
 \rho(195)^7\rho(1155)^6\rho(2499)^5.
$$

There are forty factors on each side. The fixed row it supplies is a
literal positive row, not a nontrivial cycle or periodicity of the source.

## Proper matched blocks and conductor domains

For each phase of each control, the test takes every proper contiguous
source block of length $1\le\ell<k$ and every positive exponent word
with that block's exact length and sum. It checks the boundary scale
$C(w')/C(w)$, denominator cancellation in the endpoint gcd, every ordinary
unit equation and all state primes. The controls and all integral
support-leaking alternatives are retained in `evidence/assets/controls.json`.

| control | candidate block words | supported ordinary blocks |
|---|---:|---:|
| positive fixed 1 | 0 | 0 |
| M5 | 2 | 2 |
| M17 | 1151 | 42 |
| F1 | 2 | 2 |
| F13 | 14 | 6 |
| F17 | 14 | 6 |
| offset47 at 65 | 45 | 12 |

Every supported entry is its original source block. F13 has the integral
replacement $33\to83\to13$ by $99\to31\to39$, which leaks prime
31. Offset47 has three integral changed two-row blocks, all with unpaid
primes; the forcing remains 47. These are finite-domain results, not a
universal no-cancellation theorem.

A separate M17 conductor test takes all 210 exponent words of length seven
and sum eleven. For one, two and three concatenated blocks, the respective
domains have $210,44100,9261000$ tuples. An exact residue join tests the
full domains without walking every tuple. The only integral words are the
seven rotations of repeated M17. There is no cancellation of an individually
rejected block in these domains. Allowing every word of doubled totals,
without prescribed block boundaries, gives 203490 words and again only
those seven rotations. No inference to arbitrary counts or positive
periodic sources is made.

The checker also exercises the matched two-row criterion on every odd
multiplier-free start through 501 for native $(m,c)=(3,1),(3,-1),(5,1)$,
all exponent splits of that actual two-row path, and all divisors $rs=UV$.
This finite stress test supports the exposed algebra; it is not its proof.
