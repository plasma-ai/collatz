---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/finite_controls
desc: "Exact minimum bounds, reduced-cell deduplication and bounded first tests, with their exploratory limits explicit."
tags: []
sources: []
created: 2026-10-27T12:59:00Z
updated: 2026-10-27T12:59:00Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/finite_controls

***

These controls test the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/_index|joint-defect sketch]].
None is a premise establishing a nonzero unit target count. The durable
inputs retain exact words or starting triples; no saved search success is
read as a certificate. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/evidence/_index|default evidence]]
checks every accepted counterexample, the source collection and the
reduced target cells. Larger searches have an optional replay mechanism.

## Minimum bounds and forcing coprimality

For a positive ordinary $mx+d$ cycle with $k$ odd steps, total $K$
and minimum $y$, the product identity implies

$$
m^k<2^K=\prod_i(m+d/x_i)\le(m+d/y)^k.
$$

Consequently an integer cutoff $B$ excludes every minimum greater than
$B$ once the exact inequality

$$
(m(B+1)+d)^k<2^K(B+1)^k
$$

holds. A floating-point proposal is harmless only after this integer
certificate is checked. The implementation increases a proposed cutoff
until the inequality holds. No decision depends on rounded logarithms.
For each period the least possible total is
$K_{\min}=\lfloor\log_2(m^k)\rfloor+1$, computed by integer bit length.
Its cutoff bounds minima for every larger total as well.

The changed-forcing collection consists of 504 explicit source triples
$(d,y,k)$ with odd $d\le3000$, $3\nmid d$, found by scanning minima
through $40d$ and periods through 600 and selecting candidate least
cycles coprime to the forcing. The retained checker reconstructs every
cycle from its literal map, checks first-return period, forcing
coprimality, nonconstant height, even-even totals and the slope range.
It also certifies all 13884 cutoffs used for their shorter-period and
half-cell tests. It does **not** use the collection's global leastness
as a premise. Replaying every complete shorter-period search is the
optional `least` mode and can be expensive. Coprimality to $d$ is
distinct from primitive word period throughout.

By
[[theory/g0_cycles/L2835_forcing_conductor_reduction/_index|L2835]],
a source's half target set is determined, up to scaling, by
$(d_D,t,a)$. Among the 504 source witnesses, the mixed cases with
$d_D>1,d_M>1,D/d_D>1$ give 190 rows but only 82 distinct reduced
target cells. The default checker completely enumerates these 82
half cells using the integer minimum bounds. Exactly 29 are occupied:
13 only by repetitions of shorter-period cycles and 16 by a cycle of
primitive period $t$.

These observations invalidate treating the 190 source rows as independent
Bernoulli trials. For comparison only, the sum of the naive distinct-cell
predictions
$1-\exp[-\binom{a-1}{t-1}/(t(D/d_D))]$ is about 17.408.
This is a heuristic, not a probability theorem or a test of proved
source-to-target independence. The repeated targets are a structural
feature that the random-word picture ignores. No claim of statistical
significance or absence of arithmetic correlation is justified here.

## Finite path tests

The pair search evolves every odd start from three through a given bound.
For a pair at length $t$, its $2t$ initial values must be distinct and
greater than one, but its endpoints may equal one, meet the other path
or close a source. A repeated endpoint is included at that length and
only then removed from future active states. The search groups by exact
exponent totals and the identity $x-2^hX=Y-2^hy$, then checks word
primitivity and nonconstant height. It does not discard $\delta=0$.

The following are exploratory first-test outcomes, with exact replay
parameters. Their empty crossing lists prove no universal exclusion.

| Forcing and range | Sum-matched pairs | Pairs after all filters | Length at empty active set | Endpoint or internal sign crossing |
| --- | ---: | ---: | ---: | ---: |
| $d=1$, starts through 20000, $t\le120$ | 418 | 203 | 102 | 0 |
| $d=1$, starts through 200000, $t\le160$ | 450 | 221 | 141 | 0 |
| $d=7$, starts through 2000000, $t\le120$, no letter two | 9 | 7 | 39 | 0 |

At the listed final length the active set is empty; admissible shorter
pairs have already been checked. The $d=7$ restriction is the remaining
changed-forcing branch of L2839. The known $5\to11\to5$ cycle has
word $(1,3)$, constant half-height and mean exponent two, so is outside
this test's commissioned class. Without the no-letter-two restriction,
the finite search gives the exact L2837 counterexample.

For example, from this page's `evidence/` directory, relative to the
repository root, the discovery program accepts:

```text
produce.py pairs --forcing 1 --bound 200000 --max-t 160
produce.py pairs --forcing 7 --bound 2000000 --max-t 120 --forbid-b 2
produce.py pairs --forcing 7 --bound 20000 --max-t 60
produce.py wedge --forcing 1
```

Invoke it with the repository's Python environment, as in the full
command below. It writes proposed output only under `evidence/output/`
unless an explicit output path is supplied. The default `main.py`
checks the selected counterexample directly, without replaying its
discovery. It does not use these empty search counts as theorem premises.

## Multiplier control and the omitted-total trap

Testing only total $K_{\min}$ at a given period is not a complete
return-cell search. The genuine $5x+1$ return word $(1,4)^3$ has
$(k,K)=(6,15)$ while $K_{\min}=14$. Its primitive period is two,
so it refutes completeness of the return-cell enumeration, not a
claim about a new primitive six-cycle.

The repaired method uses $K_{\min}$ only to bound the minimum, then
iterates every positive odd start through the maximum certified
cutoff without any total-exponent filter. A minimum root can be
stopped upon going below its start or on its first return. This
enumerates every primitive cycle up to the specified period.
For $d=1$, a cycle minimum is coprime to $m$, so that filter is valid.
Periods with $2^{K_{\min}}>(m+1)^k$ contain no positive unit cycle.

The exploratory complete run over odd $3\le m\le20001$ and primitive
period at most 400 used 292368 exact cutoff certificates and 1109426
candidate minima, with largest cutoff 305130 at $(m,k)=(931,182)$.
It found nonconstant positive cycles only at $m=5$ and $m=181$.
The exact cycles are retained as inputs and checked by the default
driver. At five they are rooted at $1,13,17$; at 181 they are rooted
at $27,35$, with words $(3,12),(6,9)$. The least primitive totals
are respectively $(2,5)$ and $(2,15)$, outside even-even.
The default checker validates those witnesses, not the entire
absence calculation. Its complete replay is:

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/evidence/produce.py multipliers --max-m 20001 --max-period 400
```

The range-limited outcome gives no multiplier-uniform exclusion outside
the tested range. No proof here relies on the absence of such a control.
The small replay uses `--max-m 2001 --max-period 120`. The optional
`least` mode instead rechecks forcing-coprime leastness for the source
collection using all certified minima; it does not strengthen the
source-to-target sketch merely by passing.
