---
name: research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/tower_mahler_obstruction/quality
desc: |
  On the literal tower, raw seed truncations have quality tending to
  1/log2(3), while maximal one-tail completions have limsup
  5/(4log2(3)), still below one. Unit zero gaps preclude 3-adic
  height cancellation. Exact finite intervals distinguish the strata.
tags: []
sources: []
created: 2026-10-20T01:14:12Z
updated: 2026-10-20T01:14:12Z
---

# research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/tower_mahler_obstruction/quality

***

This is an author-recorded quality calculation for the tower in the
[[research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/tower_mahler_obstruction/_index|repackaging investigation]].
It uses the
[[research/spine_potential/g1_tower_kill_l527/leads/transfer_gap_complement_atlas/_index|atlas's valuation-to-height dial]],
with the approximants specified explicitly. It assumes no assertion
about the rationality of the seed.

For a reduced rational approximant `A/B`, `B>0` odd, set
`H=max(|A|,B)` and quality `v_2(nu-A/B)/log_2 H`, when `H>1`.
The ordinary height is that of the finite rational approximant. No real
series value is identified with the 2-adic seed.

## Exact approximants and error orders

For a prefix ending at time `N` use

\[
 R_N=-C_N/3^{O_N}.
\]

At the end of a one-run this is reduced, since
`C_N=3C_(N-1)+2^(N-1)` is nonzero modulo 3. The next one occurs at
time `N+1`, so the first omitted term in the seed sum has valuation
`N+1`, and every later term has larger valuation. Thus
`v_2(nu-R_N)=N+1` exactly. At arbitrary large prefixes the error order
is `N` or `N+1`, since every zero gap has length one; a zero step leaves
the same rational approximant.

At a maximal one-run start `t`, with depth `d`, the infinite-one-tail
completion is

\[
 A_t=-\frac{C_t+2^t}{3^{O_t}}.                       \tag{1}
\]

Indeed the seed of an all-one tail is `-1`, and the affine cylinder
identity transports it to (1). At the actual end of the run the tail
seed is even, whereas the completion's is `-1`. Their difference has
valuation zero. Transport through the `d` one-steps and the prefix
therefore gives `v_2(nu-A_t)=t+d` exactly.

Put `G_t=C_t+2^t`. Its one-step laws are
`G_(t+1)=3G_t` at a one and `G_(t+1)=G_t+2^t` at a zero.
At every run start after the first, the preceding completed one-run
makes `G` divisible by 3 and the single intervening zero adds a power
of 2. Thus `v_3(G_t)=0`; the first start has `G_1=2` and satisfies the
same assertion. No cancellation of `3^(O_t)` reduces the height in (1).
Inside a one-run both numerator and denominator multiply by the same
power of 3. The reduced center, its height and its exact error order
therefore stay unchanged. Interior completions create no better stratum.

## Uniform size estimates from the schedule

Let `r_i` and `u_i` be the number of window runs and terminal headroom
in block `i`. The floor recurrence gives
`u_h<=3u_(h-1)/5+6/5`, hence
`u_h<=3+(3/5)^h(3L_i-3)`. It follows that `r_i=O(i)`.
Telescoping the headroom gives the exact number `W_i` of ones in a block:

\[
 W_i=L_i+\frac{3L_i-u_i}{2}-r_i
     =\frac52L_i+O(i),                              \tag{2}
\]

where `0<u_i<=25(i+1)`. There are `r_i+1=O(i)` zeros in the block.
Consequently the number of zeros before any time `N` is
`O((log N)^2)`, uniformly also inside a block. In particular
`O_N/N->1`.

The nonnegative real finite sums `C_N/3^(O_N)` are uniformly bounded:
their terms are `2^p/3^(O_(p+1))`, bounded for large `p` by
`(2/3)^p 3^(O((log p)^2))`, which is summable. Also
`2^N/3^(O_N)->0`. Both types of reduced approximant therefore have

\[
 \log_2 H=O_N\log_2 3+O(1),                         \tag{3}
\]

with `N=t` for (1). The lower bound comes from the unreduced
denominator, and the upper bound from the bounded numerator-to-denominator
ratio. Thus all raw truncations have quality tending to `1/log_2 3`.

For a one-tail completion we must additionally price `d/O_t`.
The ones before block `i` total

\[
 \sum_{h<i}W_h=\frac52(L_i-32)+O(i^2).
\]

Every window run has `d<=D_1<3L_i/5`. Uniformly over such starts,
`d/O_t<=6/25+o(1)`. At the anchor, the preceding window adds
`3L_i/2+O(i)` ones, so `O_t=4L_i+O(i^2)` and `d/O_t->1/4`.
Combining these facts with (3) and `t/O_t->1` proves the sharp uniform
bound over maximal one-run starts:

\[
 \limsup\frac{v_2(\nu-A_t)}{\log_2 H(A_t)}
       =\frac{5}{4\log_2 3}<1.                     \tag{4}
\]

The strict inequality follows from `2^5<3^4`. No numerical estimate of
the logarithm is needed. The anchor subsequence attains the limit in (4).

## The strata have different limits

At the first window run, (6) of
[[theory/g1_tower/L781_tower_mahler_linear_obstruction/_proof|L781's proof]]
bounds its length by `O(i)`;
its completion therefore has limiting quality `1/log_2 3`.
For the run `D_h` with fixed construction index `h>=1` (counted
backwards from the anchor), the recurrence gives
`D_h=(3/5)^h L_i+O_h(1)`. Subtracting the first `h` construction-order
runs from the whole window and using (2) gives

\[
 O_t=\left(\frac52+\frac32(3/5)^h\right)L_i+O_h(i^2).
\]

Writing `a=(3/5)^h`, this stratum's limiting quality is

\[
 \frac{5(1+a)}{(5+3a)\log_2 3}.
\]

In particular `D_1` gives `20/(17log_2 3)`. The anchor gives
`5/(4log_2 3)`, and raw block-end truncations give `1/log_2 3`.
One-density tending to one does not make these limits equal.

The following exact finite intervals come from block 11. Put
`E=v_2(error)` and `h=floor(log_2 H)`; then
`E/(h+1)<quality<=E/h`. Each upper bound is strictly below 1.

| Stratum | Time | Run depth | `E` | `h` | Quality interval |
|---|---:|---:|---:|---:|---|
| First window completion | 81175 | 71 | 81246 | 128552 | `(81246/128553,81246/128552]` |
| `D_1` completion | 110559 | 19660 | 130219 | 175107 | `(130219/175108,130219/175107]` |
| Anchor completion | 130220 | 32768 | 162988 | 206268 | `(162988/206269,162988/206268]` |
| Raw block-end truncation | 162988 | — | 162989 | 258204 | `(162989/258205,162989/258204]` |

The evidence checks all 80 raw and all 80 completion approximants in
eleven blocks by exact integer comparison with `2^E`. All are below
quality 1 except the three completions in block 1. Those finite early
exceptions do not give a cofinal approximation theorem.

## What fails and what remains

If the target were a fixed rational `m/n`, a nonzero integer
`mB-nA` would have valuation at most its ordinary logarithmic size,
which is at most `log_2 H+O_(m,n)(1)`. To contradict rationality using
these approximants, the valuation must exceed that height by an
unbounded margin. The strict asymptotic deficits above provide no such
margin. They also supply no fixed positive excess for the proposed
two-coordinate subspace/Ridout setup. A new approximant construction
would require a new calculation; (4) is not a ban on every subspace
method.

The
[[research/spine_potential/g1_tower_kill_l527/routes/sunit_alignment_bridge/_index|growing-term-count S-unit proposal]]
has a different missing
hypothesis, uniform finiteness across increasing dimension, as its own
page states. Neither failure is a theorem of seed rationality. These
are exact screens of the named instruments on the actual tower, not
an import of the favorable quality of an automatic completion.
