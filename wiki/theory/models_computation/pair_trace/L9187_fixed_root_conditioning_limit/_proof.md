---
name: theory/models_computation/pair_trace/L9187_fixed_root_conditioning_limit/_proof
desc: "Complete argument and precise scope for L9187."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L9187_fixed_root_conditioning_limit/_proof

***

The phrase "stopped depth-t predecessors" does not specify which paths
to suppress. The test keeps two explicit versions rather than conflating
them. For N=2^16 and selected positive roots e, it enumerates every original
source 1<=y<=N until its orbit closes, and records every first hit of e:

    (y, t, odd count, maximum along the whole y-to-e path).

There are no depth caps on these completed finite orbits. The first law
keeps the source cut only; the second also requires every intermediate
value <=N. Both are weighted by the exact squared clocks. Tests are made
both at fixed depth t and after grouping all first-hit depths. All paths
and weights are exact; FFT values are diagnostic. The test also runs
N=4096,e=3077, and sparse roots as explicit controls.

Representative fixed-depth results, at the depth of the least source:

| N | e | least y | t | source-cut sources | also confined | largest primitive magnitude mod 59049 |
| --- | --- | --- | --- | --- | --- | --- |
| 4096 | 3077 | 27 | 44 | 24 | 20 | 0.999932 |
| 65536 | 50165 | 703 | 62 | 20 | 0 | 0.998817 |
| 65536 | 55667 | 703 | 46 | 20 | 0 | 0.998817 |
| 65536 | 52487 | 1819 | 11 | 8 | 7 | 0.999977 |
| 65536 | 63665 | 871 | 16 | 11 | 11 | 0.999721 |

The least-source path to 55667 peaks at 74222, and the path to 50165
peaks at 125252. Confining either to [1,65536] removes precisely the
retained source. That operation cannot establish its last-exit payment.
These are convergent finite excursions, not divergent witnesses.

### Two exact reasons the normalized comparison is wrong

First, on any actual fixed-root word with at least j odd steps,

    (B/Q) mod3^j = e mod3^j,

because A y+B=Qe and 3^j divides A. Thus the offset law, *conditional
on that root*, is a point mass modulo 3^j. Its characters have magnitude
one. The unconditional offset law is a different object.

Second, changing the Fourier variable to the original source does not
repair the missing boundary. Let a finite or summable first-hit family
at e contain one source n, at normalized completion L_t(n). For the
normalized squared-clock source law p_y, positive carry gives

    p_y <= L_t(n)^2/y^2.                               (4.1)

Indeed c(y -> e)<=e/y, while the denominator contains the term
(e/L_t(n))^2. Consequently, at modulus q>=2,

    |1-sum_y p_y exp(2 pi i y/q)|
      <= L_t(n)^2 [2 pi (1+log q)+2]/q.                (4.2)

Split y<=q and y>q, use |1-exp(iu)|<=min(2,|u|), the harmonic sum,
and the inverse-square tail. On a hypothetical divergent fixed source,
a finite-completion hypothesis makes the constant uniform along its path. The primitive frequency
one then tends to one, not zero. This does not refute a source-specific
estimate that would itself exclude divergence; it shows why an
unconditional mixing theorem cannot simply be substituted for it.

**Standing.** The unqualified root-conditioned identification is false.
A quantitative, source-preserving absolute estimate remains unknown. A
conditional law, even if accurately normalized, still needs its normalizing
mass, which is the unpaid original boundary.

## 5. Second repair: a tempered exponent

For 1<p<2, the accelerated p-clock operator has Haar multiplier

    Z_p = 3^(p-1)/(2^p-1).

After normalization the branch probabilities are
(2^p-1)2^(-pa). At p=5/4, Z_p<1; the exact enclosure in the checks is
Z_p<13161/13784<1. The input entropy is above log3, so the particular
entropy obstruction in the squared-law argument L9184 does not apply. This is an actual repair
of that objection, not a claim of mixing.

For an exact entropy check, H(b)=b log(b)/(b-1)-log(b-1) decreases for
b>1. Here b=2^(5/4)<12/5, and H(12/5)>log3 follows from
12^12>21^7*5^5. Both algebraic comparisons are checked as integers.

**First test.** The same exact-residue recursion, with this normalized
law, gives at k=10 numerical fine-digit oscillation 0.348687 and largest
primitive Fourier magnitude 0.0985151.

**Failure point.** To recover the original squared-clock term, each word
needs the factor c^(2-p). This factor is unbounded along a hypothetical
divergent fixed source, and an unguarded norm bound cannot pay it. The
actual all-odd family y=2^k-1 -> 3^k-1 already has c=(3/2)^k, with all
full conductors valid. Moving p below two alone is therefore not the
needed comparison. Source-normalized p-laws also retain the analogue of
(4.1), so the fixed-source conditioning issue persists. This repair
returns to the open Green/potential boundary of L7800-L7801; it does not
close it or refute all such estimates.

## Verification and scope

This argument is author-recorded. The [[research/spine_potential/reachable_pair_potential/trace_laws/evidence/_index|shared evidence recomputes the exact finite witnesses and labels floating diagnostics]]. Neither an asymptotic positive-head estimate nor independent verification is claimed.
