[cut]

Fix a source word `xi`, put `a_j = (-1)^(xi_j)`, `F(z) = T_xi(z)`,
`alpha = 128/243` and `c = (5 log_2 3 - 7)/2`, so that
`2c = log_2(243/128) = 0.9248...`. A **sign run** of `xi` is a quadruple
`(sigma, k, i_0, R)` with `sigma` in `{1, -1}`, `k >= 1`, `i_0 >= 0`,
`R >= 1`, `a_(i+k) = sigma a_i` for `i_0 <= i < i_0 + R`, and
`a_(i_0+R+k) != sigma a_(i_0+R)` (right-maximal). For `sigma = 1` it is a
source agreement `xi_(i+k) = xi_i`; for `sigma = -1` an anti-agreement
`xi_(i+k) = 1 - xi_i`. Its **score** is `7R - 2c(i_0 + k)`. When `xi` is not
eventually periodic, every maximal run is finite and so right-maximal.

[cut]

Write `COL` for the aperiodic pair-balanced germs whose agreement runs (`sigma = 1`)
have unbounded scores, and `ANTI` for those whose anti-agreement runs
(`sigma = -1`) do.

[cut]

> **Proposition AP [cut].**
> Let `xi* = prod_(n>=1) 1^n 0` be PB4's source. Build
> `xi = W_0 C_1 W_1 C_2 W_2 ...` as follows. `W_0 = xi*[0, 64)`. With `P_m`
> the length built before `C_m`, put `L_m = ceil(P_m/7)`, let `C_m` be the
> complement of the last `L_m` letters built (all inside `W_(m-1)`), and let
> `W_m` be the next `P_m` letters of `xi*` after those used by `W_(m-1)`.
> In each `W_m`, optionally flip the middle letter (the earlier middle
> letter for even length) of the first complete `1`-run of `xi*` of length
> at least 21 wholly contained in its first `floor(P_m/2)` letters.
> If none exists, make no flip. Both resulting `1`-runs have length at
> least 10. Every
> such word is aperiodic and lies in `ANTI`

[cut]

*Proof.* *Anti-runs.* The last `L_m` letters before `C_m` and `C_m` itself
form an anti-agreement run of shift `L_m` starting at `P_m - L_m`, of length
at least `L_m`. Its score is at least `7 L_m - 2c P_m >= (1 - 2c) P_m`, and
`1 - 2c = 0.0751... > 0` because `243 < 256`. Since `P_(m+1) > 2 P_m`, the
scores are unbounded. The lengths are consistent: the first copy fits
in `W_0`, and for `P=P_m>=64`,
`L_(m+1)=ceil((2P+ceil(P/7))/7) <= 15P/49+8/7 <= P/2`.
Thus the next copy lies wholly in the last half of `W_m`, beyond its
possible flip in the first half.

[cut]

Outside `W_0` the zeros of
`xi*` are at least 12 apart, so for `m >= 2` the block `C_m` contains at
least `11 L_m/12 - 1` zeros and `W_m` at least `11 P_m/12 - 2` ones; as
`L_m >= P_m/7`, both symbols have positive upper density

[cut]

`W_m` contains `1`-runs of unbounded
length. An eventually periodic word with unbounded runs is eventually
constant, and this word has both symbols with positive upper density, so it
is aperiodic.

[cut]
