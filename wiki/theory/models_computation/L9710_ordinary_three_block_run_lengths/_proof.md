---
name: theory/models_computation/L9710_ordinary_three_block_run_lengths/_proof
title: "L9710 proof"
desc: "Actual native B-input congruences and a maximum bound force one A-run of length at least eight, while positive expansion forces one of length at most seven."
tags: []
sources: []
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:00:00Z
---

# L9710 proof

***

Every macro cut begins with 12, hence $x\equiv11\pmod{16}$.
Write $x=16w-5$ with positive integer $w$. Direct composition gives

$$
A:w\mapsto9w/8,\qquad B:w\mapsto(27w+13)/64.
$$

The successor cut must again be in the macro-cut class. Thus A requires
$8\mid w$ and B requires $w\equiv9\pmod{64}$. A positive cycle
cannot consist solely of A, since A strictly increases positive cuts.
Between successive B cuts the map is

$$
F_r(w)=(9/8)^r(27w+13)/64,
$$

where $r\geq0$ is the intervening A-run length.

Suppose all $r\leq7$. If $W$ is the greatest B cut, monotonicity
in both $r$ and $w$ gives $W\leq F_7(W)$. The slope of $F_7$
is below one, so

$$
W\leq\frac{13\,9^7}{64\,8^7-27\,9^7}
=\frac{62178597}{5077565}<13.
$$

Every positive integer B cut is $9\pmod{64}$, so every such cut
would be 9. But B maps 9 to 4, which permits neither A (eight does
not divide four) nor B (four is not nine modulo 64). This contradicts
the cyclic macro word. Some run therefore has length at least eight.

If all $r\geq8$, every $F_r$ has positive offset and slope at least
$3^{19}/2^{30}>1$. Each successive B cut would strictly increase,
contradicting positive cyclic closure. Some run has length at most seven.

Ordinary integrality is essential in the first direction. The second
direction also excludes positive rational cycles with every run long,
but does not replace the ordinary step. Neither restriction forces any
particular transient-module parse or opens an affine residue gate.
