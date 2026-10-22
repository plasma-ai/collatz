---
name: research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/recurrence_gluing
title: The overlap needed to glue short orbit recurrences
desc: |
  Two attempts to turn the actual carry rule into a short nonzero
  certificate. Polynomial elimination loses more of the overlap than
  the current kernels guarantee. The second evaluation at one gives
  an exact dyadic constant but no height gain before twice the degree;
  beyond that horizon the rank-two pencil is impossible. Both
  suppliers remain unproved, with their missing estimates explicit.
tags: []
sources: []
created: 2026-10-21T13:13:57Z
updated: 2026-10-21T13:13:57Z
---

# The overlap needed to glue short orbit recurrences

***

The
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/orbit_value_certificate|orbit-value
certificate]] reduces its branch of the threading sketch to an
affordable nonzero vector. The
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/pade_pair_lift|minimal
pair construction]] describes all its possible vectors, but bounds no
useful lift. The first attempt here instead tries to join recurrences
at several levels into one recurrence of the infinite word. The
second uses the actual dyadic prefix sums at a second evaluation
point. Neither attempt supplies the missing vector. The exact
calculations and finite controls are author-recorded by Plasma AI.

## The intended cross-level implication

Keep a fixed positive realizer `N` and the series `f` and `W` of the
orbit-value page. At level `L`, set `s=floor(L/10)` and `M=2L-s`.
An integer polynomial `A` of degree at most `L` belongs to the kernel
when `[Af]_n=0` for `L<n<=M`. Corollary O3 shows that every sufficiently
late such vector with

    H(A) <= 2^((37/20-log2 3)L)

must have a zero certificate at a positive realizer with distinct
values. By O1--O2 this says exactly

    [A W]_n = 0 for L <= n <= M.                           (1)

The attempted supplier was to use the recurrences (1) at many levels,
and the long runs supplied by TENDING, to construct a single nonzero
polynomial `D` with `D W` eventually zero. That would make `W` and
`f=(2-3q)W-N` rational. Unbounded odd runs and infinitely many even
steps make `f` nonrational by Lemma 4 of the kernel-certificate page.
Thus this construction, if proved with the stated height and coverage,
would contradict the fixed positive realizer.

The important additional obligation is recurrence agreement. Existence
of one short vector at every level is not that obligation's solution.
Even proving common factors between successive vectors would still
need a bounded-degree factor that persists and an eventual covering
of recurrence intervals. Neither is assumed here.

## What polynomial elimination actually gives

For a polynomial `A=sum a_i q^i` and a sequence `u`, write
`(A*u)_n=sum a_i u_(n-i)`. Suppose `A*u` vanishes on `[a,b]` and
`B*u` on `[c,d]`, with all used sequence indices nonnegative. If

    U A + V B = G,

then `G*u` vanishes on

    [ max(a+deg U, c+deg V), min(b,d) ].                    (2)

A zero multiplier contributes no lower-end constraint. To prove (2),
expand `U*(A*u)` and `V*(B*u)`: every index read by the first sum lies
in `[a,b]`, and every index read by the second in `[c,d]`. Their sum
is `G*u`. This is an exact finite-interval statement, not a
stabilization theorem.

In particular, if `A` and `B` are coprime of positive degrees `a_0`
and `b_0`, Bezout gives `G=1` with
`deg U<=b_0-1` and `deg V<=a_0-1`. A nonempty interval (2) would
contradict `u_n>0`. Hence a sufficiently long common recurrence
interval forces a common polynomial factor.

For the guaranteed degrees `L` and `L+Delta`, however, and their
natural intervals in (1), these degree bounds give only

    [ 2L+Delta-1, min(2L-s_L, 2(L+Delta)-s_(L+Delta)) ].    (3)

For `Delta>=1` and `s_L>=1` this is empty. For two vectors at the
same level it is empty once `s_L>=2`. Actual degrees or Bezout
degrees could be smaller, but the kernel construction supplies no
such saving. At neighboring levels it would need at least `s_L`
fewer degrees in both relevant endpoint costs to leave even one
guaranteed index. A positive slack proportional to `L` therefore
leaves a proportional deficit, not a bounded endpoint error.

**A finite control on an actual orbit.** Leg 20 of the
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/evidence/_index|route
evidence]] retains explicit polynomials `A,B` of degrees `20,21`
for the orbit starting at `x_0=27`. They satisfy (1) on `[20,38]`
and `[21,40]`, respectively, and are coprime. Their Bezout
multipliers have degrees `20,19`, so (2) starts at `40` while its
right endpoint is `38`. The first recurrence fails beyond its
checked interval. Thus positive values, overlapping intervals and
local recurrences do not alone imply a common factor. The polynomials
are not asserted to satisfy the asymptotic height budget. The control
refutes only this bare gluing inference, not a theorem using further
height information or TENDING.

*Post-mortem.* The proposed cross-level step breaks before it can
stabilize a factor: the available windows are shorter than the
elimination cost. Enlarging their number does not fill these missing
constraints. A repair would need actual lower-degree recurrences,
longer recurrence intervals at the same degree and height, or another
mechanism forcing persistent factors. H1 gives long odd runs but
does not supply any of those statements here. Replacing the
eventually-every-pd-anchor condition by unbounded runs would leave
this attempted argument unchanged; it has not obtained a
TENDING-specific estimate.

## A second endpoint using the actual carry coefficients

A distinct repair retains more arithmetic than an arbitrary sparse
series. Put `G(q)=sum 2^(E_n) q^n`; then `(1-q)G=1+f` exactly.
For any integer kernel vector `A` of degree at most `L`, define

    Z_n(A) = [A G]_n,    B_A=[A f]_(<=L).

For `L<n<=M`, the coefficient identity gives
`Z_n-Z_(n-1)=[Af]_n=0`. Consequently

    Z_L = ... = Z_M = A(1)+B_A(1),
    2^(E_(M-L)) divides Z_L,
    |Z_L| <= (L+1) H(A) 2^(E_L).                            (4)

The equality at `1` follows by truncating
`(1-q)AG=A+Af` through degree `L` and evaluating the resulting
polynomial identity. The divisibility follows termwise at the far
endpoint: each `2^(E_(M-i))`, `i<=L`, contains the stated power of two.
The size estimate follows termwise at the near endpoint. No
realizer assumption is needed for (4).

The intended gain was a second, source-arithmetic constraint on a
short vector whose certificate at `2/3` vanishes. As a standalone
size/divisibility argument, (4) gives for `Z_L!=0` only

    H(A) >= 2^(E_(M-L)-E_L)/(L+1).                         (5)

When `M<=2L`, its right side is at most `1/(L+1)`. It gives no
restriction beyond integrality of a nonzero `A`, and its divisibility
cannot force `Z_L=0` using the displayed size bound.

There is a precise tradeoff if the horizon is moved. For two kernel
pairs of degrees at most `L`,

    A_1 B_2 - A_2 B_1 = 0 mod q^(M+1),
    deg(A_1 B_2 - A_2 B_1) <= 2L.                          (6)

If `M>=2L`, this determinant vanishes identically. Evaluation at
`2/3` then has rank at most one for every height bound: the (Pencil)
hypothesis cannot hold at that level. Thus extending the horizon
past twice the degree to gain precision in (5) loses the rank-two
certificate mechanism. It also loses the underdetermined linear
system that guaranteed a nonzero kernel vector. Exceptional words
can still have a kernel there; none is excluded by this observation.

*Post-mortem.* The actual dyadic-prefix rule produces an exact second
constant, but its standalone bound has the wrong precision/size
balance on the existing degree window. Increasing the horizon does
not repair this version of the two-vector construction. A new
inequality linking the two evaluations could still use (4); neither
their individual divisibilities nor the summation transform supplies
one. This is a scoped failure of the proposed estimate, not a claim
that every two-endpoint construction fails.

## Scope, contribution and next obligation

The positive seed, record margin `Q_r<=5d_r`, interior-run condition
`5a>=Q_r` and H1's eventual **every** pd-anchor quantifier remain as
in the threading sketch and L577. They have not been converted into
a degree saving in (3), a height bound, or a joint estimate beyond
(4). None of the identities above consumes TENDING. The intended
rationality contradiction uses only its weaker consequence of
unbounded odd runs, and thus remains on the H2-overlap ledger.

These calculations supply no new exclusion on any of the four
mandatory schedules: backward record separation remains outside H1;
forward separation and the dense H1 control retain shallow non-pd
filler; the escape word has no short-witness theorem here; finite
near-critical staircases remain legal positive prefixes. The finite
orbit control tests an algebraic gluing inference only. Hop autonomy
and saturated cosets are retained, with no claimed local toll.

No lower payment is delivered to L578 or L579(vi), and no all-scale
Psi or binding time before `n*(K)` is proved. If the original
short-witness target were supplied, O3 would give

    N(t_L+1) > (2/3) 2^(L/20+E_(L-s)),

contradicting `t_L=O(L+log N)` at a fixed positive seed. That
conditional composition remains valid. Neither replacement above
proves its missing premise. No concrete estimate that closes this
step is currently supplied; another basis calculation, overlap
count, or second-endpoint divisibility alone is not a proposed
solution. The F(V) route retains its separate, unproved
TENDING-dependent discrepancy obligation.
