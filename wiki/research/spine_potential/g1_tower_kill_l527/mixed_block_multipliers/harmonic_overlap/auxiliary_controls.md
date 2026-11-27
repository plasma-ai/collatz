---
name: research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/harmonic_overlap/auxiliary_controls
desc: Balanced affine polynomial circuits, residual-one complete returns and a repaired formal H1 word test delimit specific constructions without excluding the cumulative integer-source estimate.
tags: []
sources: []
created: 2026-10-28T17:43:02Z
updated: 2026-10-28T17:43:02Z
---

# research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/harmonic_overlap/auxiliary_controls

***

These tests support [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/harmonic_overlap/_index|the same-source analytic attempt]].
They do not assert a target proof or exhaustion of all corrections.
[Exact inputs and replay](evidence/_index.md) retain the finite witnesses.

## Balanced odd-branch polynomial circuits

Keep odd \(a\ge3\) and toll \(c=\pm1\). Four consecutive odd branches
have \(x_{t+j}=C(a/2)^j-c/(a-2)\). The polynomial

\[
(2z-a)(z-1)(z^2-1)
=2z^4-(a+2)z^3+(a-2)z^2+(a+2)z-a
\]

vanishes at \(a/2\) and has a double zero at \(1\). Hence

\[
2x_{t+4}+(a-2)x_{t+2}+(a+2)x_{t+1}
=(a+2)x_{t+3}+a x_t.
\tag{1}
\]

Both sides have \(2a+2\) summands and equal original time sum. The
ternary relation has eight summands, so pair and three-sum exclusions do
not exclude it. The toll remains in the canceled affine fixed point.

For increasing odd runs, form a circuit from \(a\) edges
\((1,x_{t+1}-x_t)\), two edges \((1,x_{t+4}-x_{t+3})\), two edges
\((-2,x_{t+1}-x_{t+3})\), and \(a-2\) edges
\((-1,x_{t+2}-x_{t+3})\), in that order. Their total is zero by (1).
The positive edges precede the negative edges in each coordinate, so
every vertex lies in the nonnegative quadrant. These vertices and
Minkowski sums of such circuits give growing bidisk polynomial supports.
The signed fixed state \(1\) is treated by its period-one multiplier;
the nonconstant signed and quinary tests use increasing odd runs.

For any chosen support \(\mathcal D\), the *complete* Gram is

\[
G_{\alpha,\beta}=\mathbf1_{\alpha=\beta}+R_N(\alpha-\beta),
\qquad R_N(p,d)=\#\{(i,j):j-i=p,\ x_j-x_i=d\}.
\tag{2}
\]

Fix the origin coefficient to one, solve the finite quadratic problem,
round proposed coefficients to rationals, and price both full convolutions
by integer arithmetic. Include the time spine \((k,0)\), \(k\le N\),
so every fixed periodic multiplier remains available at late cuts.

Separated circuits were repaired first by four overlapping circuits, then
by adding all nonnegative spatial lag directions of time lag at most nine.
The final retained rational trials have complete energies approximately
\(15.447635,31.806137,60.371120,125.382551\) at cuts
\(18,36,66,132\), respectively. The first two use the fixed source
\(9785245695\); the last two use
\(28421783759099645432693444557934690303\). Their complete terminal
times are \(37,55,85,148\). The exact rational values and coefficients,
not these decimal displays, are in `evidence/assets/polynomial_trials.json`.

For the selected three separated circuits at the latter source, cut
\(132\), the origin forcing vector \(b\) has \(\|b\|^2=6\), and
the maximum off-diagonal tangent-Gram row sum is \(6\). Gershgorin and
the Schur complement give the rigorous class bound

\[
E_{\min}\ge133-\frac6{127}.
\tag{3}
\]

This is a failure of the whole selected finite subspace to give much
gain, not just a poor trial. The overlap repairs improve its finite
energy; their all-level payment remains unproved. The difference between
ternary order eight and quinary order twelve gives no norm bound by itself.

## Residual one is compatible with deep integer returns

Set \(y=x+1\). Ternary odd steps send \(y\) to \(3y/2\), even
steps to \((y+1)/2\). For an odd run of depth \(D\), followed by a
complete gap of length \(g\) containing \(e\) odd steps and ending at
depth \(D'\), write its endpoint markings as \(2^Dm,2^{D'}m'\).
Iteration gives exactly

\[
2^{g+D'}m'-3^{D+e}m
=\sum_{\substack{0\le i<g\\\text{even step at }i}}
2^i3^{\#\{\text{later odd gap steps}\}}.
\tag{4}
\]

The first complete returns of the two retained sources satisfy

\[
2^{17}\cdot49036781-3^{16}\cdot149311=1,
\]

\[
2^{65}\cdot143397702209100129805880471045
-3^{64}\cdot1540747984876453119=1.
\]

Their clearances are \(46\) and \(190\). Their core factors outside
\(\{2,3\}\) have bit lengths \(18,26\) and \(59,97\), respectively.
The core coefficients cannot be treated as bounded or as fixed-set units.
For fixed \(A,B\ge1\), any positive odd solution of
\(2^Am'-3^Bm=1\) produces arbitrarily large positive odd solutions by
adding \(3^Bz\) to \(m'\) and \(2^Az\) to \(m\), for positive
even \(z\). With \(g=1,D=D'\) these are actual finite two-run
realizers. An all-level restriction on the moving cores at one original
source is still missing. No unproved Diophantine theorem is used here.

## Repaired formal word and its exact scope

A bounded-run gap appended to a deep run must start with zero. Use stages
\(k\ge1\) with \(D_k=3k+2\), followed by the gap
\(0(110)^k0\), of length \(D_k\) with \(2k\) odd symbols.
Successive anchor scores drop by \(4D_k-9\). Inside a deep run the
score drops by five per step, so its present-dominated offsets are exactly

\[
0\le j\le\left\lfloor\frac{4D_k-9}{5}\right\rfloor.
\]

Their depths are at least \((D_k+9)/5\); every gap time is dominated by
the next anchor. The clearance is \(D_k+9\). Decreasing anchor scores
make future maxima attained, so this *formal word* satisfies tending H1.

The prescribed real affine stage multiplier is
\(\lambda_k=(3/2)^{D_k}(9/8)^k/4\), with logarithmic gain
\((5k+2)\log_2 3-(6k+4)\). During its gap every prefix multiplier
from the stage start is at least \((3/2)^{D_k}/4\). Each even-step
additive toll in \(y\) is \(1/2\), so the total additive term divided
by \(\lambda_k\) is at most \(2D_k(2/3)^{D_k}\). For initial
\(y\ge1\), the logarithmic errors are summable. Consequently a
prescribed-branch real trajectory has logarithmic height of order
\(k^2\), and relative depth of order \(1/k\).

This does not establish that the prescribed branches are parities of that
real trajectory. The finite test realizes the first 24 stages, length
1896, by one positive integer. Increasing the number of stages changes
that integer. Word geometry and real affine growth alone therefore do not
give a positive relative-depth bound; the infinite ordinary-integer version
is neither proved nor refuted by this construction.

## Finite-bank collisions are not an all-level obstruction

For a fixed length-\(N\) parity word, replacing \(n\) by \(n+b2^N\)
changes its \(t\)-th state by \(b2^{N-t}a^{o_t}\). At a fixed time
sum \(i+j\), distinct unordered pairs have different slope sums: for
\(i<j\) their 2-adic valuation is \(N-j\), while a diagonal pair
has valuation \(N-i+1\). Each nontrivial timed-pair collision therefore
forbids at most one bank \(b\); finitely many forbidden banks can be
avoided. This is the pair case of
[[theory/g1_tower/L3721_timed_affine_source_grams/_index|L3721]].
At length 60, source \(27\) has 64 extra ordered quadruples, whereas
\(27+2^{60}\) has none and the same parity word. Signed and quinary
finite lifts are also checked. These move the source and do not disprove
an estimate coupled across infinitely many returns of the original integer.
