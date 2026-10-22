---
name: theory/g2_divergence/L797_sign_run_rational_bound/_proof
desc: |
  Proof of L797: the peel w_j = v T_{sigma^j}(alpha) is an integer
  sequence growing at most like (243/128)^j, a relation run makes a
  weight-W combination of it have valuation v_2(v)+7R+v_2(c_R), and
  the two facts give the displayed bound; sign runs are the case
  T = 2, W = 2, v_2(c_R) = 1.
tags: []
sources: []
created: 2026-10-20T03:30:00Z
updated: 2026-10-20T03:30:00Z
---

# theory/g2_divergence/L797_sign_run_rational_bound/_proof

[[theory/g2_divergence/L797_sign_run_rational_bound/_index|..]]

***

Notation is that of the statement. For `j >= 0` put
`T_j = sum_{m>=0} a_{j+m} alpha^m`, a 2-adic integer, so that `T_0 = F_2`
and `T_j = a_j + alpha T_{j+1}`. Assume `F_2 = u/v` with integers `u, v`,
`v != 0`, and put `kappa = 243/115`.

**Step 1 (the peel is integral).** Put `w_j = v T_j` in `Z_2`. Then
`w_0 = u`, and `T_{j+1} = (T_j - a_j)/alpha` gives

    128 w_{j+1} = 243 (w_j - v a_j).

By induction `w_j` lies in `Z[1/2]`: it is an integer combination of
`u` and `v`, divided by `128^j`. It also lies in `Z_2`. Since
`Z[1/2]` meets `Z_2` in `Z`, every `w_j` is an integer.

**Step 2 (growth).** From the recursion,
`|w_{j+1}| <= (243/128)(|w_j| + |v|)`. Because `243 + 128 kappa = 243 kappa`,
this gives `|w_{j+1}| + kappa|v| <= (243/128)(|w_j| + kappa|v|)`, and so

    |w_j| + kappa|v| <= (243/128)^j (|u| + kappa|v|)      for all j >= 0.

**Step 3 (valuation of the relation combination).** Let a relation run be
given and put `S = sum_t eps_t w_{i_t}`, an integer. Then

    S = v sum_t eps_t T_{i_t} = v sum_{m>=0} c_m alpha^m,
    c_m = sum_t eps_t a_{i_t+m} in Z,

where rearranging is allowed because every series converges 2-adically. By
hypothesis `c_m = 0` for `m < R`. The term `m = R` has 2-adic valuation
`7R + v_2(c_R) <= 7R + 6`; every term with `m > R` has valuation at least
`7m >= 7R + 7`. The first nonzero term is therefore the unique term of least
valuation, so

    v_2(S) = v_2(v) + 7R + v_2(c_R) < infinity.

Hence `S` is a nonzero integer divisible by `2^(7R + v_2(c_R))`, and
`2^(7R + v_2(c_R)) <= |S|`.

**Step 4 (size).** By Step 2, each `|w_{i_t}|` is at most
`(243/128)^(i_t)(|u| + kappa|v|) - kappa|v|`, which is less than
`(243/128)^(i_T)(|u| + kappa|v|)` since `v != 0` and `i_t <= i_T`. Therefore

    2^(7R + v_2(c_R)) <= |S| <= sum_t |eps_t| |w_{i_t}|
                       < W (243/128)^(i_T) (|u| + kappa|v|).

Multiplying by `115 * 128^(i_T)` gives clause (a).

**Clause (b).** A right-maximal sign run is the relation run with `T = 2`,
positions `i_1 = i_0`, `i_2 = i_0 + k`, weights `eps = (1, -sigma)` and the
same `R`: the relation `a_{i_0+m} - sigma a_{i_0+k+m} = 0` holds for
`m < R`, and right-maximality gives `c_R = a_{i_0+R} - sigma a_{i_0+k+R}`
equal to `2` or `-2`, so `v_2(c_R) = 1` and `W = 2`. Clause (a) reads
`115 * 2^(7R+1) * 128^(i_0+k) < 2 * 243^(i_0+k) (115|u| + 243|v|)`; divide by
`2 * 115 * 128^(i_0+k)` and take `log_2`.

**Clause (c).** If `F_2 = u/v`, clause (b) bounds every score by the fixed
number `log_2(|u| + kappa|v|)`. Unbounded scores therefore exclude every
rational value. ∎

**Remarks.** No right-maximality is needed in (a) beyond `c_R != 0`; it is
what makes the leading term exist. For a sequence that is not eventually
periodic every maximal sign run is finite, hence right-maximal, so (c)
applies to all maximal runs. For an eventually periodic sequence the runs
whose shift is a multiple of the eventual period are infinite and are not
covered; such a sequence has a rational value, and (b) bounds its finite
runs, consistently with the evidence driver.
