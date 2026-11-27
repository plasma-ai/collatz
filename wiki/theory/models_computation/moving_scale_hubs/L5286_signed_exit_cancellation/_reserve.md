---
name: theory/models_computation/moving_scale_hubs/L5286_signed_exit_cancellation/_reserve
title: "Signed reuse, negative reserves and common-exit comparisons"
desc: "A zero positive certificate cannot be negated for free; exact incremental and common-exit identities retain the negative charge needed by a valid repair."
created: 2026-10-27T16:57:36Z
updated: 2026-10-27T16:57:36Z
---

# Signed reuse, negative reserves and common-exit comparisons

***

All statements here have author standing only. The
[complete exit construction](_proof.md) is the starting point. Write
\(e_H(n)\) for the unit vector at the first exit of \(n\) from \([1,H\)),
or zero when its orbit cycles internally. Sources already at least \(H\)
exit immediately. For both ternary signs put

\[
a=\lfloor x/2\rfloor,\quad b=\lfloor(3x+1)/2\rfloor,\qquad
d_{x,H}=\sum_{n\le b}\bigl(3\mathbf1_{a<n\le x}-1\bigr)e_H(n).
\]

Thus \(d=3D\), and the normalized positive mass is \(C=\|d_+\|_1/3\).
Every coefficient refers to an original ordinary source, counted once.

## Both orientations have a price

Exact plus-map witnesses are

\[
d_{27,81}=-\delta_{89},\qquad d_{86,1024}=-\delta_{1457}.
\]

Both have zero positive mass and a nonzero negative mass. Negating a
one-sided zero certificate therefore creates an unpaid positive term.
For any finite collection of signed vectors, the valid triangle price is

\[
\left\|\left(\sum_j c_jD_j\right)_+\right\|_1
\le\sum_{c_j\ge0}c_j\|(D_j)_+\|_1
+\sum_{c_j<0}(-c_j)\|(-D_j)_+\|_1.
\]

Joint grouping may improve this price; it must retain the actual common
exits. It cannot replace a negative-orientation cost by the positive one.

The [halving profiles](_profiles.md) also give a support obstruction. For
every \(x\equiv3\pmod4\), \(x\ge3\), their first plus odd image satisfies
\(A_x(b(x))=2\), while every untransported \(w_y\) with \(y<x\)
vanishes there. Indeed, the image of \(x\) is \(b(x)\), its coefficient
is 2, and every other odd preimage of that point lies beyond the original
support. No signed combination of strictly smaller untransported profiles,
plus nonpositive error, can dominate this first image. Allowing the same
index, growing support, or further actual transport is outside this result.

A separate finite test allows growing raw dictionaries and charges both
orientations by their own positive masses, deleting the known odd fixed
point 1. Retained rational duals give these lower bounds in integer units:

| \(x\) | Initial positive mass | First-image positive mass | Dictionary | Price lower bound |
|---|---:|---:|---|---:|
| 27 | 13 | 10 | \(2\le y\le81\) | \(421937062/2000001>210\) |
| 31 | 14 | 12 | \(2\le y\le93\) | \(824620296/4000003>206\) |
| 86 | 38 | 32 | \(2\le y\le258\) | \(3404817913/1750001>1945\) |
| 288 | 126 | 108 | \(2\le y<288\) | \(46587610214/1000001>46587\) |

The evidence recomputes every column and tests each dual inequality using
rational arithmetic. No numerical optimizer verdict or unchecked primal
solution is consumed. These results reject contraction by the specified
raw dictionaries and price; they do not reject joint exit pricing.

## The exact incremental reserve

For \(H>x\), the ternary-plus increments are

\[
d_{2u,H}=d_{2u-1,H}-e_H(3u),
\qquad
d_{2u+1,H}=d_{2u,H}+2e_H(3u+2)-e_H(3u+1).
\]

For the even increment, subtract source vectors to get
\(3(\delta_{2u}-\delta_u)-\delta_{3u}\); the first two sources have
equal exits. For the odd increment subtract to get
\(3\delta_{2u+1}-\delta_{3u+1}-\delta_{3u+2}\), and use the
actual odd step. For the minus map the even formula is unchanged and the
odd formula is \(d_{2u+1,H}=d_{2u,H}+2e_H(3u+1)-e_H(3u+2)\).

Assume the old even vector is nonpositive. Let \(z\) be the exit of the
new positive image, and \(y\) that of the other negative source. If the
positive source cycles, the new vector stays nonpositive. Otherwise the
necessary and sufficient condition is

\[
-d_{2u,H}(z)+\mathbf1_{y=z}\ge2.
\]

Every other coordinate stays nonpositive. This is a joint reserve test,
not an independently renewed supply of negative sources.

At \(H=81\), both new states 27 and 31 have a previous nonpositive
vector and a new positive exit 107. The old reserve there is respectively
2 and 0; neither other negative matches it. Thus the first insertion is
paid and the second is not. More precisely

\[
d_{30,81}=-\delta_{89}-\delta_{98}.
\]

The paths from 89 and 98 first meet the path from 107 at 20. The latter
path has already reached 4616 before that meeting. Thus both automatic
reserve coverage and universal pre-peak payment are false. A higher
ceiling resolves this particular bounded example; no formula here proves
that a resolving ceiling exists at every state.

The native odd-\(q\) vector has \(q-1\) middle-band units. Its odd
insertion needs \(q-1\) reserve units, retaining \((q-1)/2\) other
negative sources. The finite evidence checks all increments and the
conditional criterion through \(x=64\), at \(H=128,512,8192\), for
\(3x+1\), \(3x-1\) and \(5x+1\), with every finite-box cycle resolved.

## A cone after common transport

Fix \(K\) above every source support. If \(s_j\in\{-1,1\}\),
\(\lambda_j\ge0\), and

\[
s_0d_{x,K}\le\sum_j\lambda_js_jd_{y_j,K}
\]

coordinatewise, then the same inequality holds for every \(H\ge K\).
The further first-exit transport is a positive linear map: it groups old
exit labels by a later exit, and kills internal cycles. Thus it preserves
the inequality and gives

\[
\|(s_0d_{x,H})_+\|_1
\le\sum_j\lambda_j\|(s_jd_{y_j,H})_+\|_1.
\]

The rank price \(\sum_j\lambda_j(y_j+1)/(x+1)\) is a proposed way to
organize such comparisons, not a proved induction. A cheap isolated row
can point to an equally difficult opposite-orientation obligation.

For every \(H\ge81\), \(d_{31,H}\le-d_{21,H}\). For
\(256\le H\le4616\) there is equality, with
\(d_{31,H}=2e_H(27)\). Every source through 47 except 27, 31, 41 and
47 has maximum at most 152. Those four paths merge before the first
exit at 81 and have maximum 4616. Their total coefficients are 2 at
\(x=31\) and \(-2\) at \(x=21\).

At each \(K=512,1024,4096\), with dictionary \(2\le y\le128\),
the negative \(x=21\) row has exact minimum rank price 1. Its own
column attains 1. The dual equal to \(1/2\) at the exit of 27 and
zero elsewhere is feasible because the recomputed finite vectors satisfy

\[
11\,|d_{y,K}(\operatorname{exit}_K(27))|\le y+1
\quad(2\le y\le128).
\]

For the \(x=31\) target, scaling this dual by \(11/16\) proves
the exact price \(11/16\), attained by \(-d_{21,K}\). The smaller
index does not eliminate its negative core.

Other exact comparisons are \(d_{31,4096}=d_{109,4096}/4\),
\(d_{127,4064}=d_{167,4064}/2\), and
\(d_{511,16352}\le-d_{341,16352}/2\). Their rank prices are
\(55/64,21/32,171/512\). They persist at all higher common ceilings,
but do not form a closed system. The
[variable-length source transport](_coalescence.md) offers a different
operation while retaining the same signed-future obligation.

## Verification scope

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]]
with `--packet-only` recomputes the displayed vectors, reserve paths,
raw rational duals, common-exit comparisons and all columns of the small
core duals. These are complete finite checks of the stated witnesses.
They prove no uniform upper norm, no asymptotic rate and no divergence of
any control orbit. The all-state certificate supplier remains open.
