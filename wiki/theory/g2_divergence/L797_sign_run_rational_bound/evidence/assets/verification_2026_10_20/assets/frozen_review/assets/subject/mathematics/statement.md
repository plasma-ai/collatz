[cut]

  Let a_j in {-1, 1} for j >= 0, alpha = 128/243, and let
  F_2 = sum_{j>=0} a_j alpha^j in Z_2 (convergent since |alpha|_2 = 2^-7).
  A relation run is given by integers 0 <= i_1 < ... < i_T, nonzero
  integers eps_1, ..., eps_T of weight W = sum_t |eps_t|, and an integer
  R >= 0 such that sum_t eps_t a_{i_t+m} = 0 for 0 <= m < R, while
  c_R := sum_t eps_t a_{i_t+R} is nonzero with v_2(c_R) <= 6 (automatic
  when W <= 127).
  (a) If F_2 = u/v with integers u, v and v != 0, then every relation
  run satisfies
  115 * 2^(7R + v_2(c_R)) * 128^(i_T) < W * 243^(i_T) * (115|u| + 243|v|).
  (b) A right-maximal sign run is given by sigma in {1, -1}, a shift
  k >= 1, a start i_0 >= 0 and a length R >= 0 with
  a_{i+k} = sigma a_i for i_0 <= i < i_0 + R and
  a_{i_0+R+k} != sigma a_{i_0+R}. If F_2 = u/v as in (a), every
  right-maximal sign run satisfies
  7R - (i_0 + k) log_2(243/128) < log_2(|u| + (243/115)|v|).
  (c) Consequently, if the scores 7R - (i_0 + k) log_2(243/128) of the
  right-maximal sign runs of a (both signs together) are unbounded above,
  then F_2 is irrational.

[cut]
