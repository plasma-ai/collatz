[cut]

  Put b = 1^1 0 1^2 0 1^3 0 ... and start a binary word with
  W_0 = b[0:64]. At stage m let P_m be the length already written,
  L_m = ceil(P_m/2) + 1, and append C_m, the complement of the last
  L_m letters already written. Append W_m, the next 2P_m unused
  letters of b after those used by the earlier W blocks. In W_m one
  may either make no change or flip the middle letter (the earlier
  middle letter when the length is even) of the first complete 1-run
  of length at least 21 wholly contained in its first P_m letters;
  if no such run exists, make no change. Later C blocks copy the
  actual letters, including any flip. Let AC be the set of infinite
  words obtained by these choices. This construction is well-defined;
  every copied tail lies wholly in the preceding W block.

[cut]

Use zero-based positions and half-open intervals. The source `b` has zeros
at `o_n = n(n+3)/2 - 1`, `n >= 1`, with consecutive gaps `n+2`.
Every `W` block uses fresh consecutive positions of `b`; the optional flip
does not change a position or length. A complete `1`-run means a full run
of `b`, bounded by its adjacent zeros, rather than a run truncated by a
block boundary. The middle flip of a run of length at least 21 leaves
at least ten ones on each side.

## The splice is defined at every stage

The first copy has length 33 and fits in `W_0`, whose length is 64. The
length recursion is independent of all flip choices:

    P_1 = 64,   L_m = ceil(P_m/2)+1,
    P_(m+1) = 3P_m + L_m.

In particular `P_(m+1) > 3P_m`. If `P = P_m`, then
`P_(m+1) <= (7P+3)/2` and
`L_(m+1) <= P_(m+1)/2 + 3/2 <= (7P+9)/4 <= 2P` for `P >= 9`.
Since `|W_m| = 2P_m`, the next copied tail lies wholly in `W_m`.
This proves the assertion inductively. A base position is used in exactly
one `W` block and in at most one `C` block. Each `C` has at most one
flipped letter relative to the complement of its underlying interval of
`b`, including when the preceding flip lies in the copied tail.

[cut]

An interval of the base word below position `O(P)` contains `O(sqrt(P))`
zeros. At the end of `C_m`, at least `L_m-O(sqrt(P_m))-1` output letters
are zero, out of `P_m+L_m`; at the end of `W_m`, at least
`2P_m-O(sqrt(P_m))-1` letters are one, out of `3P_m+L_m`.
It follows that the upper densities of zero and one are at least `1/3`
and `4/7`, respectively.

[cut]

The `W` blocks contain `1`-runs of unbounded length, even after one
isolated flip. Both symbols have positive upper density, so no word of
AC is eventually constant or eventually periodic.

[cut]

[cut] At each
splice an anti-agreement has shift `L_m`, starts at `P_m-L_m`, and has
length at least `L_m`; its score is at least
`7L_m-P_m log_2(243/128) > (5/2)P_m`. Every such run ends because AC is
aperiodic. Hence
[[theory/g2_divergence/L797_sign_run_rational_bound/_index|L797(c)'s rational-value bound]]
proves that `T_xi(128/243)` is irrational. THEOREM U then gives an
irrational seed.

[cut]
