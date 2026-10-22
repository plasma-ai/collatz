---
name: theory/g0_cycles/L891_thin_balanced_fiber_flattening_bound/_proof
desc: |
  A direct positivity inequality for convolution, together with the
  exact coarse normalization of an entropy-thin balanced fiber,
  rules out any uniform exponential gain on that family.
tags: []
sources: []
created: 2026-10-20T23:19:32Z
updated: 2026-10-20T23:19:32Z
---

# theory/g0_cycles/L891_thin_balanced_fiber_flattening_bound/_proof

***

This is Plasma AI's author-recorded proof of
[[theory/g0_cycles/L891_thin_balanced_fiber_flattening_bound/_index|L891]].

The balanced carry identity is
`S(uv)=alpha*S(u)+W*S(v)`. Hence taking the quotient by `W`
gives exactly `X+Y`. Distinct fixed-weight carries are distinct
integers: their parity recovers the first bit, after which subtraction
and division by two recover the suffix, recursively.
Since `alpha=3^(12n-1)>2^(12n)=W`, the left quotients are
distinct as well. The counts are therefore

\[
 N_u=\binom{12n}{2n+1}>1,\qquad N_v=\binom{12n}{12n-1}=12n>1.
\]

The maximum full carry is obtained by moving all ones to the right,
and satisfies

\[
 S_{\max}=2^{10n}(3^{14n}-2^{14n})<2^{33n},             \tag{1}
\]

because `3^14<2^23`. Thus normalization by `2^M`, followed by
coarsening at `W`, gives grid `2^(-21n)` and no wrap in either
factor or the sum. The window `W` grows exponentially in `A`.
Also `3^15<2^24`, so

\[
 3^{14n}<3^{-n}2^{24n}\le\tfrac13\,2^{24n},\qquad
 D>\tfrac23\,2^{24n}>2^{24n-1}.                        \tag{2}
\]

For any two discrete probability measures `mu,nu` and `q>1`,
positivity gives

\[
 \sum_z\left(\sum_y\mu(z-y)\nu(y)\right)^q
 \ge\sum_z\sum_y\mu(z-y)^q\nu(y)^q
 =\|\mu\|_q^q\|\nu\|_q^q.                            \tag{3}
\]

It holds on the line and on a finite circle. Apply (3) with the two
quotient laws and use `||law(Y)||q=(12n)^(-1/q')`.

For `n>=16`, `log_2(12n)<4+log_2 n<=2 sqrt(n)`; the usual
bound `log_2 n<=sqrt(n)` holds there. If also
`sqrt(n)>=4/(21 epsilon q')`, then

\[
 \frac{\log_2(12n)}{q'}<\frac{21\epsilon n}{2}
 <21\epsilon n.
\]

The lower bound (3) is therefore strictly larger than the proposed
factor `2^(-21 epsilon n)`. There are arbitrarily large `n` divisible
by any specified block length, so requiring `21n` to be a permitted
multiple does not repair the uniform estimate.

The exact hypergeometric weight of this fiber is

\[
 p_n=\frac{12n\binom{12n}{2n+1}}{\binom{24n}{14n}}.     \tag{4}
\]

Its smallness does not justify deletion from a normalized closing
functional, where an unclassified mass `p_n` costs `D*p_n`.
The root rotation cover is a different, exact way to avoid demanding
an estimate on this particular fiber.

For comparison with an inverse theorem's extraction rule, a singleton
in the right factor has mass `1/(12n)`. For any fixed `delta>0`,
that exceeds `2^(-delta*21n)` for all sufficiently large `n`, with
the same displayed threshold calculation. Thus the mere presence of
multiple original atoms cannot force branching in a retained subset.
This observation does not assert a converse to the inverse theorem
or construct all of its regular subsets; (3) independently proves
the failure of the proposed gain.
