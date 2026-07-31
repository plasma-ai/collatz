# Lot B PERTIF restatement from the frozen page

Freeze: `009a3af42b189bd38eb6cf0a99a102c5c69b9313`.

Let `w` be a binary infinite word consisting of a finite prefix of length
`L >= 0`, followed forever by a block of positive period length `p` containing
exactly `k` ones. Let `O_L` and `C_L` be the one-count and affine conductor of
the prefix, and let `C_p` be the conductor of the period block in tail
coordinates. The page records the following three rungs.

1. For every such `w`, `DIV*(w)` holds if and only if `3^k > 2^p`.
2. On that `DIV*` rung, `D := 3^k - 2^p > 0` and
   `nu(w) = -(2^L C_p + D C_L)/(D 3^{O_L}) < 0`. In the pure-period
   case `L = 0`, this is `nu(w) = -C_p/D`.
3. A 2-adic integer has finite binary support exactly when it is a
   nonnegative ordinary integer; hence a negative rational element of
   `Z_2` cannot have finite binary support.

Consequently every eventually periodic word on the `DIV*` rung satisfies
`TIF*` (its tape has infinitely many nonzero binary digits), without an `H1`
hypothesis. Therefore a counterexample to `TIF*` cannot be eventually
periodic; the page calls such a counterexample aperiodic.

The structured-weld consequence is fenced more narrowly: eventual periodicity
implies a rational tape, but the converse is the open Periodicity Conjecture;
there is no unconditional rational-seed classification and no unconditional
L568 weld. Exact-rational tapes are not disjoint from `TIF*` tapes: the pure
period `1110` has `k = 3, p = 4, C_p = 19, D = 11, nu = -19/11` and satisfies
`TIF*`. Any extension from eventually periodic words to all rational parity
seeds is explicitly conditional on rational-to-eventually-periodic.

Rung/status fences carried from the pinned bytes: this is an open lead and
Tier 0 throughout; parts (1)--(3) claim no novelty; L601 supplies vocabulary
only, not a theorem premise; the result does not bound the aperiodic class and
must not be cited as progress toward `TIF*` itself. The final owner-grade
paragraph nevertheless says that the record excludes eventually periodic
words from the `TIF*` class. That separate consequence sentence is included in
the whole-package restatement rather than silently normalized.
