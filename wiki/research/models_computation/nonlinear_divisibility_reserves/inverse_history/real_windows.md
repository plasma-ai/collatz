---
name: research/models_computation/nonlinear_divisibility_reserves/inverse_history/real_windows
title: "One-way real-window reductions for three block languages"
desc: "Native infinite quotient chains imply real windows, but their converses and ordinary-integrality exclusions remain open."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T11:15:59Z
---

# One-way real-window reductions for three block languages

***

**W1: proved.** On an infinite positive GE path let u=t-1, beta=243/128.
Then 128u'=243u+a, a in {106,107}. The convergent positive limit
xi=lim u_k beta^(-k) satisfies

    xi beta^k=u_k+epsilon_k,
    epsilon_k=sum_{m>=1} a_(k+m-1) beta^(-m)/128
             in [106/115,107/115].

The interval lies inside (0,1), so u_k is the floor. M_GE, nonexistence of
a positive real orbit with all these fractional parts, is sufficient for
the bare GE exclusion. The converse is unproved: a real orbit merely in
this window permits integer forcing 105,106,107,108, not just 106,107.

**W2: proved.** Infinite eleven-block paths have u divisible by 128 at
every step, from 2048u'=2187u+128e. With w=u/128>=1,
2048w'=2187w+e. The same limit gives frac(xi(2187/2048)^k) in [0,1/139].
M_11 is sufficient, not proved necessary for the native exclusion. The
window alone permits integer forcing -14,...,15, not only 0,1.

**W3: proved with the eventual-constant guard.** For 8u'=9u+c, c=+-1,
u=n+6>=8, beta=9/8, epsilon_k=sum c_(k+m-1) beta^(-m)/8 lies in [-1,1].
Either endpoint forces the entire future forcing to be constant. Infinite
integrality would then force u=-c by divisibility by every power of 8,
outside the native domain. Thus -1<epsilon_k<1. Since u=1 or 7 mod 8,

    ||xi beta^k/8||<1/4.

The corresponding real nonexistence statement is sufficient, not proved.
This distance window crosses the fractional-part cut at 0. A
factor-9/2 comparison to a limsup-minus-liminf bound is unjustified and does not follow.

**W4: proved at its relaxed scope only.** For GE or eleven normalize the
tail to

    D_(k+1)=beta D_k-(beta-1)b_k,
    D_k=(beta-1) sum_{m>=1} b_(k+m-1) beta^(-m), b_k in {0,1}.

Every binary word defines real tails in [0,1]. This does not provide an
ordinary integer u_0 with those same quotient digits. It neither makes
the original fractional-part problem vacuous nor constructs a full binary
shift of ordinary integer paths.

For beta=p/q, the elementary identity ((beta-1)/beta)/(p-q)=1/p does not imply any entropy restriction or any exclusion of an integer quotient chain. No extension of a published fractional-part range theorem is used as a premise here.

The arrows are M_GE => GE exclusion and COV_U => C => GE exclusion. They
do NOT give COV_U => M_GE or make M_GE necessary for every full-C proof.
The same correction applies to eleven and nine. Existing stopped-ceiling
and Periodicity connections retain only their recorded one-way scopes.

The [[theory/models_computation/L12015_zero_overlap_binary_coding/_index|zero-overlap subsystem]] shows why forced real digits do not by themselves give rotation coding. Counts of surviving finite congruence classes likewise do not contradict one infinite path from a fixed positive integer. Each bare exclusion and each optional all-switch floor remains open separately, with the exact native domains in the [[research/models_computation/nonlinear_divisibility_reserves/source_ordered/block_interfaces|block interface]].


The [exact window counterexample](../source_ordered/continuation_accounting/digit_accounting.md)
has xi=8961/115 and two consecutive GE-window fractional parts, but
integer forcing 105. It refutes the local inference that the real window
forces the two native digits. It neither constructs an infinite real
window nor refutes the global converse, which remains unproved.
