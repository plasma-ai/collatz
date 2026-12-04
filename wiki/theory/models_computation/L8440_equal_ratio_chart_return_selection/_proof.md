---
name: theory/models_computation/L8440_equal_ratio_chart_return_selection/_proof
desc: "For equal-ratio cycles, one permitted periodic boundary seed supplies the entire affine attachment; the unresolved input is periodic seed selection."
tags: []
sources: []
created: 2026-10-28T12:19:00Z
updated: 2026-10-28T12:19:00Z
---

# theory/models_computation/L8440_equal_ratio_chart_return_selection/_proof

[[theory/models_computation/L8440_equal_ratio_chart_return_selection/_index|claim]]

Suppose X and Y are already supplied native cycles with N_X/K_X=N_Y/K_Y.
Choose positive windings r,s with r(N_X,K_X)=s(N_Y,K_Y). At selected phases
x and y, both full return affine maps then have the same slope A:

    T_X^r(t) = A t+(1-A)x,
    T_Y^s(t) = A t+(1-A)y.

For any affine chart F with F(x)=y,

    T_Y^s F = F T_X^r.

Both coefficients agree. This makes one closed block using that chart, with
no point switches at all. It is native and height-valid exactly when the
supplied Y is. The same argument applies to a smooth or permitted content
chart, to equal or separate anchors, and to rational charts without declaring
any rational output ordinary.

This is a source-conditioned algorithmic interface. It does
not discover a periodic output.

There is consequently an exact restricted supplier equivalence: enumerate
the permitted chart seeds from actual source phases and follow their capped
native futures. A type-preserving closed schedule exists iff at least one
permitted boundary seed is itself periodic with the source's type ratio and
the required strict cap. In the reverse direction choose a boundary of the
supplied schedule; in the forward direction use the one-block identity.
A seed that merely enters a different cycle transiently does not supply that
cycle's boundary chart unless one is separately checked.

For equal anchors and a specified content c, seed generation is exact:

    z = -aq+c*core_6(x+aq)*2^e*3^f,
    e,f>=0, 0<z<M,

with c=1 or an allowed divisor of D. Separate output anchors replace -aq by
-a_o q. This follows by comparing the prime-to-six cores. It retains the
original integer source and the original offset; it does not choose an independent
source lift.

The first test in `util/boundary_checks.py` of the evidence runs the smooth seed selector with only
the source as input: it generates 1278 seeds for q=13 through 131 and finds
seven smaller same-ratio cycles. Each has an allowed equal-anchor chart,
and the full one-block affine return is checked. The corresponding q=5 and
q=71 source-only tests generate 1913 and 2776 seeds and return no same-ratio
certificate. A separate complete bounded-graph check confirms that there
is no smaller cycle of the required ratio in those two controls.
One concrete contracting
seed is source phase 473, anchor -481, slope 8/9, giving output phase 367
on the cycle through 319, whose maximum is 842. The source/output total
types are both (24,15). The q=5 source through 187 and q=71 source through
3985 have no smaller same-ratio cycle in their complete bounded graphs.
Thus the algorithm has actual successful descents and exact offset failures.

## Remaining periodic seed supplier

The open input is the following. The source must force a permitted seed to be periodic with
that ratio and below M. Matching smooth cores, denominator payment, full
cycle integrality, and the available affine conjugacy do not force this.
The q=5 obstruction persists before any chart restrictions because there is
no smaller output of that ratio. Unit divisibility D|c_W distinguishes the
target's closed source from that control, but no proved implication from it
to a periodic smaller seed has been produced. Building a large affine
attachment graph after a same-ratio output is supplied cannot close this gap.


## Verification

[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/guarded_coincidences/evidence/_index|exact re-runnable evidence]] checks every native row, chart, and complete affine return in the named controls. All results are author-recorded.
