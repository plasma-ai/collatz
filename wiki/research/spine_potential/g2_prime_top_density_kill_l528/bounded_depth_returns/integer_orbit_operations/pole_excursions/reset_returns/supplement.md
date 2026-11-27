---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/reset_returns/supplement
title: "Completion identities and complete finite controls"
desc: "Pole pinning, original residue identities, formal matching and exact full-future controls."
tags: []
sources: []
created: "2026-10-27T14:00:00Z"
updated: 2026-10-31T21:28:12Z
---

# Completion identities and complete finite controls

***

All statements here are at author standing. The main argument is the original acquisition and later-exit sketch; identities, rational examples and finite tests do not supply its two open implications.

## Pole pinning and its exact hypotheses

At aligned clocks let $a_s>0$ and $y_s+1=a_s(x_s-c_s)$, and let $\gamma=a_sP_n(s)/P_m(s)$ be constant. Here the input clock may include its fixed initial shift. Set

$$\Delta(s)=K_n(s)-K_m(s)/\gamma.$$

Then $c_s+1=P_n(s)\Delta(s)$. Over a finite interval $[r,s)$,

$$c_s+1=P_n(r\to s)(c_r+1)+\sum_{r\le i<s,\ x_i\ {\rm even}}P_n(i\to s)
-\frac1{a_s}\sum_{r\le i<s,\ y_i\ {\rm even}}P_m(i\to s).$$

This follows by summing the even-step increments of the two $K$ functions and using $a_iP_n(i)=\gamma P_m(i)$. No asymptotic premise is needed for the finite identity.

If both ordinary orbits diverge, their completions are finite by L3924. Define $\sigma_n(s)=P_n(s)(\kappa(n)-K_n(s))$ and similarly for $m$. Under the additional matching hypothesis $\kappa(m)=\gamma\kappa(n)$,

$$c_s+1=-\sigma_n(s)+\sigma_m(s)/a_s.$$

Thus bounded tails can give a bounded pole window, but original payment does not prove either matching or those bounds. Without matching, the finite identity describes the drift; it does not require every exit proof to use a negative-integer stopping-time theorem. Positive-pole short runs and direct full-depth checks can give other certificates.

## Original integrality as a residue identity

Let an ordinary positive $n$ have actual first $t$ input bits with weight $O_t$ and carry $C_t$. If $n<(2/3)2^t$, then

$$0<x_t=\frac{3^{O_t}n+C_t}{2^t}<3^{O_t}.$$

Indeed $C_t/3^{O_t}$ is a sum of $2^i/3^{O_{i+1}}$ over odd positions and is strictly less than $2^t/3$. Consequently $x_t$ is the least positive residue of $C_t2^{-t}$ modulo $3^{O_t}$. It determines the next bit once the whole original word is known. This is an identity for one positive integer, not for an arbitrary 2-adic source and not a statistical independence statement. It does not authorize replacing the original ternary unit by a free unit. The same elementary bound has a $q$-analogue; no Collatz exclusion follows from it alone.

## Formal completion matching need not be an ordinary merge

For a closed pair of words of equal length $L$ and weight $O$, with $3^O>2^L$, their real affine fixed points are

$$r_x=-\frac{C(W)}{3^O-2^L},\qquad r_y=-\frac{C(Z)}{3^O-2^L}.$$

For L4620's retained length-1803, weight-1287 pair one has $64r_y=49r_x+1$. Every pair of real placeholders with $64y=49x+1$ consequently has formal branch completions in ratio

$$\frac{y-r_y}{x-r_x}=\frac{49}{64},$$

whenever the denominator is nonzero. Both periodic 2-adic realizers are negative rationals. The positive integer placeholders $x=47,y=36$ satisfy the affine relation but fail the first prescribed output bit: $36$ is even and the word begins with one. Thus formal matching is not an ordinary source supplier and does not isolate mergers as the only possible structural mechanism. L4623's nonperiodic construction has a corresponding matching conclusion only under its stated speed and summability hypothesis, which is still open.

The dense class also has the explicit confined rational pole cycle

$$-65/49\to-73/49\to-85/49\to-103/49\to-130/49\to-65/49.$$

It has length five, weight four and multiplier $81/32$, in the window $[-1-81/49,-1]$. This explains why the integer-only $S<9$ window proof cannot be transferred to an arbitrary odd-denominator class. No universal negative-cycle classification is used.

## Complete finite histories and raw cycle envelopes

Each row below fixes $n$ once by the retained complete input word and residue 6 modulo 103, then fixes $m=A(T^{36}(n))$. The input and output are followed to one, and the earlier completion is extended on its known 1,2 cycle until both clocks are covered. Complete envelopes are computed backwards; a burst occurring later in either history is not discarded.

| Original fixture | First output cut with D<=12 at or after 996 | First D=0 cut | J at first D<=12 | Pole there |
|---|---:|---:|---:|---|
| L4619 expanding | 1030 | 1041 | 22 | -5 |
| L4618 even clearing | 996 | 996 | 12 | -10 |
| Nested q=32 | 1087 | 1091 | 43 | -5 |
| Nested q=64 | 1183 | 1187 | 75 | -5 |
| Nested q=128 | 1375 | 1379 | 139 | -5 |
| Nested q=256 | 1759 | 1763 | 267 | -5 |

At input time 1032 the four nested rows have ordinary full depth four, whereas their raw full $-5$-cycle shadow envelopes are $288,576,1152,2304$. The raw shadow uses $\max_{z\in\{-5,-7,-10\}}v_2(x-z)$ without a slope-denominator subtraction. This blocks a uniform quantitative deduction from ordinary depth over these finite histories. It does not refute a statement restricted to one minimum-completion divergent source.

For any odd positive $u$ and $k\ge1$,

$$D(2^ku)=\max(0,D(u)-2k).$$

Together with $D(u)\le3\log_2(u+1)$ this gives the sufficient certificate $(u+1)^3\le2^{2k}$ for $D=0$. Its first successful cuts after output time 996 in the six rows are respectively $6370,5982,7293,8166,9607,12581$, much later than the first actual exits. The certificate is not a necessary exit characterization and no delay requirement follows.

For $x=2^H-5$, write $z_s$ for the $-5,-7,-10$ cycle and $O_s$ for its odd count. Through the first $H$ steps,

$$T^s(x)=z_s+3^{O_s}2^{H-s}.$$

The first $H$ bits agree with the negative cycle and the next bit differs. The endpoint's remaining future is the missing input for an all-$H$ bound. The evidence computes exact full depths for every $3\le H\le2048$: they are six except $H=5$, where the depth is nine. In particular $H=80,160$ both have depth six. The computation does not assume convergence: at offset $s$ and current best score $b$, it stops only when $(x_s+1)^3\le2^{2s+b}$ excludes every future improvement using the decreasing factor $27/32$. An exhaustion of the safe cutoff fails the check.

## Symbolic output-power completion at the original guard

For a compatible paired prefix of the 206 class let its output word $Z$ have length $s$, weight $b>0$ and carry $C_Z$, and put $t=s+36$,

$$d_0=9C(B)-3349\,2^{36},\qquad H=206\,2^{36}C_Z+d_0\,3^b.$$

The exact inverse equations are

$$n=\frac{206\,2^tY-H}{3^{b+25}},\qquad m=\frac{2^sY-C_Z}{3^b}.$$

$H$ is a ternary unit, because $C_Z$ is a unit and its second summand is divisible by three. Choose arbitrarily large $M$ with

$$2^M\equiv H(206\,2^t)^{-1}\pmod{3^{b+25}},\qquad Y=2^M.$$

The primitive order of two supplies the exponent class. The formulas define positive ordinary integers for large $M$, and $m/n\to\gamma<3/50$. Compared with any old integral realization of the prefix, the new source differs by an integer multiple of $2^{t+1}$ and retains the residue 6 modulo 103. A longer finite binary guard is also retained when both prescribed terminal outputs are divisible by the required extra power of two.

For the paid 72-block fixture in L4636, the checked exponent has modulus $3^{1204}$, with $b=1179$. The modular evidence retains all 1908 input bits, the original odd-prime guard, and $2^M\equiv-1\pmod{3^{22}}$. Huge powers are stored as exact exponent formulas; no finite-machine approximation to them is used. The output is a power of two at the entrance, so it converges and has full depth zero. This chooses a different source. Moreover L4637 proves that its long zero head cannot retain $P_n\ge1$ throughout. It is local guard feasibility, not a divergent-source exit supplier.

## Mathematical scope of the first tests

The exact residue obstruction removes only the positive-J zero residual. The solved nonzero bridge replaces that construction. The canonical window theorem removes only a bounded-window proof of the terminal tax. The finite pole decompositions remove an asserted necessity of integer clearing and bounded J for successful exits. The formal ratio example removes an inference that formal completion matching can arise only by ordinary merging. None refutes the original target or the later-exit supplier.

No bound on the time to an exit and no exit-payment requirement are introduced. A useful remaining argument must control actual occurrence, complete intervals and the full future on the one original pair. The common-U replenishment family and small-residual bad-depth family are distinct finite controls, with their limits stated in L4638 and L4639.
