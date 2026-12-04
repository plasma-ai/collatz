---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/twin_signed_sums
desc: "The source conductors and target share one signed-sum formulation, but corner, sign-side and endpoint-order selectors fail at changed forcing."
tags: []
sources: []
created: 2026-10-27T21:55:03Z
updated: 2026-10-27T21:55:03Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/twin_signed_sums

***

Use the source notation of the [integer-transport sketch](_index.md).
Put w_i=c_i*(2^H_i-1), sigma_i=sgn(h_i), and
tau_i(q)=2^(q+1)-1-2^H_i. The conductor identities give

```text
D*S_0=2*N(0)+sum_i w_i,
M*U_0=sum_i sigma_i*w_i,
2*N(q)=D*S_0+sum_i c_i*tau_i(q_i).
```

These follow by expanding {ell_i,r_i}={0,H_i}; they make no selection.
For an actual reduced forcing f, put f_D=gcd(f,D) and G=D/f_D.
The number D*S_0 is integral and divisible by G, so legal q is a target
at actual forcing exactly when G divides sum c_i*tau_i(q_i). A corner
q_i in {0,H_i} has tau_i equal to a signed (2^H_i-1). Full U says
that the source's own sign vector solves its M congruence. Its corner
q=r carries the antiperiodic source seam, not a periodic target seam.

Equivalently the ordinary source's off-diagonal pair (N(r),N(ell)) lies
in the integer lattice

```text
{(u,v) in Z^2: D divides u+v and M divides u-v}
    = (2^a I-3^t J) Z^2, where J swaps coordinates.
```

To see the reverse inclusion, the inverse coordinates are
(u+v)/(2D) plus or minus (u-v)/(2M). The two integer numerators after
division by D and M have the same parity, since D and M are odd.
Thus those coordinates are integers. The target would supply a diagonal
point (N(q),N(q)) from the legal word set. Lattice membership of the
source pair alone provides no such diagonal point.

## Tested restrictions

The following exact assertions concern only the stated forcing-agnostic
selectors. The sources are ordinary cycles at changed forcing, and the
listed target sets are exhaustively enumerated in their legal strips.

| Restriction on a proposed target | Counterexample sources | Exact failure |
| --- | --- | --- |
| Every height is a corner 0 or H_i | forcing 47, 5063; corridor 233; projection 233 | Respectively 7,1,12,26 targets, none a corner |
| Every active sign of tau agrees with sigma, or every one disagrees | forcing 47, 103427, 2617, 5063; corridor 233 | Neither sign choice supplies any target |
| N(q)/D lies strictly between P_0 and Q_0 | forcing 103427, sparse 62167915; corridor 233 | Respectively 6,27,12 targets, none in that interval |

The last restriction would be needed by a naive continuous interpolation
of the literal map's swapped source pair. The discrete integer map need
not place a fixed point between that pair. The exact list refutes this
location rule at changed forcing, without refuting any source-conditioned
ordinary-unit selection theorem.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/_index|shared evidence]]
checks the twin identities on all sixteen native sources and completely
re-enumerates the seven named selector controls. The source-sign M test
uses the entire U condition; it does not use a proper M cofactor. These
identities also have natural changed-sign and changed-multiplier versions,
so they supply no global control separation.

The remaining link is to use both conductor conditions, every ordinary
phase and leastness to select a periodic legal D-solution. Choosing a
different sign restriction without such input would leave the same gap.
The [ordered-cut alternative](ordered_cuts.md) seeks an incompatible
ordinary seam directly, while retaining this source-conditioned obligation.
