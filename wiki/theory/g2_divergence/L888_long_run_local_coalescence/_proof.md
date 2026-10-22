---
name: theory/g2_divergence/L888_long_run_local_coalescence/_proof
desc: |
  Carry bounds reduce all same-horizon competitors to finitely many
  rational shadows. A uniform height argument forces each surviving
  shadow to -1, and the final short carry leaves exactly two neighbors.
tags: []
sources: []
created: 2026-10-21T12:39:23Z
updated: 2026-10-21T12:39:23Z
---

# theory/g2_divergence/L888_long_run_local_coalescence/_proof

***

For a binary word `v` of length `t` and weight `k`, with odd positions
`0<=a_1<...<a_k<t`, define

\[
 C_v=\sum_{i=1}^k3^{k-i}2^{a_i},\qquad
 F_v(x)=\frac{3^kx+C_v}{2^t}.
\]

The positional bounds `i-1<=a_i<=t-k+i-1` give

\[
 3^k-2^k\le C_v\le2^{t-k}(3^k-2^k).                 \tag{1}
\]

They include `k=0`, when both bounds are zero. If `m` and `F_v(m)`
are integers, reduction of `3^km+C_v` modulo two forces the first
letter of `v` to be the parity of `m`. Apply that branch and divide
the identity by two; induction gives every remaining parity guard.
If `m>0`, all these actual iterates are positive. We use this
elementary realization fact for the two explicit competitors below.

Fix the data in the statement. For the original word `w=1^d0^e`,

\[
 C_w=3^d-2^d,\qquad
 y=T^{d+e}(n)=\frac{3^du-1}{2^e}.
\]

Let `1<=m<=n` have the same endpoint, and let its actual word `v`
have weight `d+q`, where initially `-d<=q<=e`.

## Reduction to finitely many rational shadows

If `q=-r<0`, (1) and endpoint equality imply

\[
 m=3^rn+\frac{C_w-C_v}{3^{d-r}}
   >3^rn-2^{e+r}.
\]

For every integer `r>=1`, `3^r-1>=2^r`. The stipulated depth gives
`n>=2^d-1>2^e`, so the last bound exceeds `n`. Thus `q>=0`.

For `0<=q<=e`, put

\[
 A=3^qm-n=\frac{C_w-C_v}{3^d},\qquad
 z=\frac{A-1}{3^q}.
\]

Since `A` is integral, (1) gives the finite interval

\[
 2-3^q2^{e-q}\le A\le0.                            \tag{2}
\]

Indeed, `A<1`, and the other bound follows from

\[
 A\ge1-3^q2^{e-q}+(2^e-1)(2/3)^d
   >1-3^q2^{e-q}.
\]

Write `z=a/b` in lowest terms with `b>0`. Its denominator is odd,
and its height `H=max(|a|,b)` is at most `3^e`. This follows from
`1-A<=3^q2^{e-q}-1<3^e` and `3^q<=3^e` before reduction.

Extend `T` to rationals with odd denominator by using the parity of
their reduced numerator. All resulting denominators remain odd. As

\[
 m-z=\frac{2^du}{3^q},                              \tag{3}
\]

`m` and `z` have identical first `d` parities. To see this directly,
their difference initially has two-adic valuation `d`. At each common
branch it is multiplied by `1/2` or `3/2`, dropping that valuation
by one. While it is positive the two parities agree. This proves
agreement for exactly the first `d` steps without any assumption on
the later rational orbit.

## A uniform stopping bound

For any reduced `a/b != -1` with `b` odd, the next odd run has length

\[
 r=v_2(a+b)\le\log_2(2H).
\]

This includes `r=0` at an even numerator. The formula follows by
iterating `T(z)+1=(3/2)(z+1)` along odd steps. One odd step increases
the reduced height by at most a factor of two; one even step does
not increase it. Put `L=log_2(2H)`. A block consisting of this odd
run and its following even step has length at most `L+1` and leaves
a height parameter `L'<=2L`.

Initially `L+1<=2+e log_2(3)<2e+2`. Unless `-1` is reached,
`e+1` such blocks therefore take at most

\[
 (2e+2)\sum_{j=0}^{e}2^j
   =(2e+2)(2^{e+1}-1)=N_e                         \tag{4}
\]

steps and include `e+1` even steps. This proof allows trajectories
which become zero or positive. It invokes no negative-orbit or
rational-orbit convergence assertion.

The whole word `v` has only `e-q<=e` even steps. By (3), its first
`d>=N_e` parities agree with the shadow. The shadow cannot take
`e+1` even steps there, so it reaches `-1` by time `d`.

## Classification by the final carry

Let `E` be the number of even shadow steps through time `d`. After
reaching `-1` all its steps are odd. Equation (3) now gives

\[
 T^d(m)=3^{d-E-q}u-1.
\]

The final `e` letters of `v` have weight `R=q+E`, since its first
`d` letters have weight `d-E`. Their carry must satisfy

\[
 3^R(3^{d-E-q}u-1)+C_{\rm tail}=3^du-1,
 \qquad C_{\rm tail}=3^R-1.                        \tag{5}
\]

If `R>=2`, (5) is impossible. Its right side is even, so the first
odd position in the tail would be at least one. Its least possible
carry is then `2(3^R-2^R)`, which exceeds `3^R-1` for `R>=2`.

If `R=0`, then `q=E=0`. An all-odd rational segment ending at `-1`
starts at `-1`, as the odd branch has the unique preimage `-1` of
that point. Hence `z=-1`, `A=0`, and `m=n`.

If `R=1`, there are two cases.

- `q=0,E=1`. Here `z` is an integer. To reach `-1` with exactly
  one even step it must start at `-2`: that is the even preimage
  of `-1`, and it has no integer odd preimage. Thus `A=-1` and
  `m=n-1`.
- `q=1,E=0`. The same all-odd inverse argument gives `z=-1`,
  hence `A=-2` and `m=(n-2)/3`.

In both cases (5) has weight one and carry two. Its sole odd
position is therefore one, so `e>=2`. The divided neighbor is
integral exactly when `n=2 (mod 3)`, equivalently `3|u`.

Finally, both candidates actually exist under these conditions.
The words

\[
 0\,1^{d-1}01\,0^{e-2},\qquad
 1^d01\,0^{e-2}
\]

have carries `2*3^d-2^d` and `3^(d+1)-2^d`, respectively. Substituting
`n-1` and `(n-2)/3` into their affine formulas gives the original
integer endpoint `y`. Both starting values are positive under the
depth bound, so the realization argument proves every branch guard.
Their weights are `d` and `d+1`, as stated. This completes the proof.
