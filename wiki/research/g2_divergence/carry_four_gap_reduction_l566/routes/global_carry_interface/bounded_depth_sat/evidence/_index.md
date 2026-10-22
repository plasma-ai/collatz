---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/evidence
desc: |
  Exact finite controls for the bounded-depth SAT sketch: convergent
  completion, capped words, carries and F3, mass tails and floor
  windows, parity spacings, leading-prefix overlap, real-shadow
  rounding, and capped inverse mass. No finite control proves a
  divergent-orbit exclusion.
tags: []
sources: []
created: 2026-10-20T23:14:52Z
updated: 2026-10-20T23:14:52Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/evidence

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/_index|..]]

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root with `uv run --no-sync python`.
The default and `--quick` runs agree, finish in a few seconds and write
no files. Coverage:

- every word of length 1 to 10 without `1^(B+1)`, for `B=1,...,4`,
  completed by the L582 construction, run literally, and checked to end
  at a power of two with every depth at most `B`;
- the block map and the `B=2` map in `e=x+5` for every `x` below `2^14`;
- every cyclic block word of up to ten blocks with runs of `P` at most
  two, against the density cap `5/8`, and the exact supercritical
  comparisons for the code words;
- a prefix of 128 Thue–Morse letters coded by `PPPQ` and `PPPQPPQ`: no
  `111`, no `(110)^4`, decoding back to Thue–Morse, and a bounded
  supercritical deficit from every base;
- the integer of bit length 1920 that realizes the whole coded word:
  it follows the word with every depth at most two, and at each of its
  1216 odd points the carry defect `E` and zero count `Z` lie between
  two fifths and three fifths of the bit length, with pinned minima 828
  and 885;
- the refuel thresholds of the potential neutral on `P`, and the exact
  refuel classes `x=-7 (mod 2^11)` among `x=1 (mod 4)` below `2^16` and
  `x=-10 (mod 2^19)` among even `x` below `2^21`;
- the negative cycle `-5,-7,-10`;
- partial sums of the real remainder on four orbits at three bases;
- the telescope F3 at the moving horizon on 120 odd points of six orbits,
  and the carry-column defect for every odd `x` below `2^14`;
- the rational exponential bound on `F_B(j)` for `B=1,...,8` and
  `j=0,...,256`, and the finite tail below its geometric majorant;
- 32-step actual prefixes from every seed `3 (mod 4)` below `2^12`
  which stay above their seed and have maximum depth at most eight:
  the pd maximizer and relative floor are tested only within the known
  window, never as a certificate of the global future hypothesis;
- transported congruence spacings for past and future lengths zero
  through eight, starting values one through 64, and their paired
  values at spacing `2^(past+future)`;
- all leading/parity cells with bit length `L=2,...,9`, leading length
  `k=1,...,L`, and parity length `m=1,...,L+1`: exact multiplicities
  on both sides of `k+m=L`, with the explicit `L=4,k=3,m=2` control;
- the periodic word `PPPQ`: its eleven real-shadow values over
  denominator 139, the product floor `(257/256)^s`, the distance
  `65/139` from the nearest integer, and its five nonzero rounding
  defects per period with exact weighted sum;
- the least positive integer realizer of each of one through eight
  copies of `PPPQ`: actual parity, depth cap before the endpoint,
  finite linear floor, bit length at most the parity horizon, and the
  exact bounded truncated-product correction;
- every rational `r=p/q` with `q` in `{20,40}` and `1<=p<80q`, under
  each of the two shadow branches: every pair within `1/10` of
  integers obeys the rounded integer transition; the `31/5,44/5`
  control shows why the threshold `1/5` must be strict;
- the nine convergent depth-two roots `(2*4^k-5)/9`, `k=5+9r`,
  `r=0,...,8`, and their odd inverse exponents 1 through 33: all
  allowed branches preserve the full cap, the exponent-one branch
  has depth three, and exact geometric enclosures put their infinite
  one-generation reciprocal mass strictly below the root's mass.

Finite checks illustrate identities proved on the owning pages. A
control whose entire tail reaches the known cycle certifies that
particular convergent survivor. An arbitrary capped prefix does not
certify its infinite continuation. These checks do not decide general
survivor membership or aperiodicity, and exclude no divergent orbit.
