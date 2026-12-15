---
name: theory/g2_divergence/L13884_joint_images_of_affine_inputs
desc: |
  Count joint records from affine functions of one parameter.
  The exponent for one interval suffices for a growing number of
  coordinates with separate dates and finitely many edits per map.
tags: []
sources: []
id: L13884
statement: |
  Let T(2x)=x, T(2x+1)=3x+2 on positive integers. Put
  a=log_3(41/25), f=(1/2)log_2(2307770049/625000000) and
  gamma=24(f-a)/13 < 0.9083. For each s>gamma there are c>0
  and an integer C>0 such that for any fixed integer e>=0 and
  all sufficiently large integers m depending only on s,e the
  following holds. Fix 1<=r<=cm/log_2(m) affine inputs
  x_i(t)=floor(b_i+v_i t)>0 for 0<=t<1 with real coefficients
  and |v_i|<=2^m. For each i fix an integer h_i>=Cm, at most
  e marked positive integers and a map on the positive integers
  agreeing with T off those marks. At most 2^(s m) joint records
  occur as t varies. Each coordinate records the state after h_i
  steps, the odd count in those steps and the first visit time
  to each mark on the full forward path, including time zero
  and infinity. Use the finite-place rational Subspace Theorem.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13630, L13799]
created: 2026-12-15T06:16:09Z
updated: 2026-12-15T06:16:20Z
---

# theory/g2_divergence/L13884_joint_images_of_affine_inputs

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13884_joint_images_of_affine_inputs/_proof|_proof]]: Transfer the count at future minima to intervals at arbitrary
origins by cancelling the translate in signed differences.
One coordinate then bounds the parameter range for all the others.

***

**The exponent for one interval also bounds joint records from one common parameter.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on the positive integers. For a map $G$ let $J_u^G(x)$ count odd inputs in its first $u$ steps from $x$. Write $J_u=J_u^T$ and use binary logarithms. Put
$$
 \lambda=\log 3,\qquad a=\log_3(41/25),\qquad
 f=\tfrac12\log(2307770049/625000000),\qquad
 \gamma=\tfrac{24}{13}(f-a)<0.9083.
$$

For every $s>\gamma$ there are $c>0$ and an integer $C>0$ with the following property. Fix a nonnegative integer $e$. For all sufficiently large integers $m$ depending only on $s,e$, take
$$
 1\le r\le cm/\log m,\qquad
 x_i(t)=\lfloor b_i+v_it\rfloor>0\quad(0\le t<1),\qquad |v_i|\le 2^m .
$$
The coefficients are real. For each $i$ fix an integer $h_i\ge Cm$, a set $S_i$ of at most $e$ positive integers and a map $G_i$ of the positive integers to themselves agreeing with $T$ off $S_i$. Write $\tau_{i,y}$ for the first time the path from $x_i(t)$ under $G_i$ visits $y$, with time zero allowed and $\infty$ for no visit.

As the common parameter $t$ varies, at most $2^{sm}$ distinct tuples occur of the form
$$
 \left(J_{h_i}^{G_i}(x_i(t)),\ G_i^{h_i}(x_i(t)),\
               (\tau_{i,y})_{y\in S_i}\right)_{i=1}^r .
$$
The origins $b_i$, dates $h_i$ and edited outputs need no upper bound. The proof uses the finite-place rational Subspace Theorem. The constants are ineffective. The estimate counts records without controlling their multiplicities.

## What it says

One coordinate pays the full cost of recording an image. Each extra
coordinate costs only a polynomial factor in $m$. The coordinates
can have opposite slopes and different observation dates.

## What it does not give

The date and the map for each coordinate must be fixed throughout
the parameter range. At constant input one, varying the date through
$2n$ already gives all odd counts $n$. There is no bound here on
how many inputs share one record or how many reach one.

## What was on file and what is new

[[theory/g2_divergence/L13799_occupation_at_future_minima/_index|L13799]]
counts single images on an interval starting at one. A separate
single-input argument also treats translates and progressions with
restricted steps. The joint count here uses a common real parameter
and allows separate observation dates and marked sites.
[[theory/models_computation/tao_power_rate/L13862_polynomial_pairs_with_equal_leading_terms/_index|L13862]]
compares laws of polynomial pairs.
[[theory/models_computation/tao_power_rate/L13875_ordered_pair_comparison/_index|L13875]]
compares unequal endpoint masses at fixed spacings. Neither comparison
directly bounds the number of distinct joint records.

## Standing

Tier 0. The argument uses the proof of L13799 with the spectral
estimate from [[theory/spine_potential/L13630_base2_spectral_transfer_operator/_index|L13630]]
and the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].

## How to verify

Check the first crossing with both time and odd count fixed.
Cancel the common translate before clearing denominators. Use
the signed margin in the window count and the
[[theory/g2_divergence/L13799_occupation_at_future_minima/evidence/_index|integer and logarithmic checks for L13799]].
In (3) separate early entries from those at the cutoff. Check
the parameter diameter for both slope signs and a zero threshold.

## Roadmap

The [[theory/g2_divergence/L13884_joint_images_of_affine_inputs/_proof|proof]]
first transfers the one-interval estimate to any positive translate.
It then proves the finite joint bound (3) and absorbs the cost of
additional coordinates into the slack in the exponent.
