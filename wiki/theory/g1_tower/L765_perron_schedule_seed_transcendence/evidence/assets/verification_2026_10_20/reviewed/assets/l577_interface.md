[cut]

statement: |
  THE ANCHOR-CLEARANCE REDUCTION — H1 restated exactly on THEOREM U's
  anchor stream. Setting: positive shortcut-T orbit x_k = T^k(n)
  (T(x) = (3x+1)/2 at odd x, x/2 at even), checkpoint depth
  a_k = v_2(x_k + 1), score B_k = 3a_k − 2k; D3(x_k) = max_{j>=k} B_j
  + 2k, an ATTAINED max (kernel-held on L527's statement module:
  d3_isGreatest), pd at k iff B_k = max_{j>=k} B_j; pd times recur
  beyond every index (exists_isPd_iterate_ge). THE RUN LAW (the
  sign-site): for odd x, v_2(T(x)+1) = v_2(x+1) − 1, so depth
  decrements by exactly one through an odd run; an ANCHOR is a
  maximal-odd-run start (a_r >= 1 and r = 0 or a_{r−1} = 0),
  occupying times r, …, r+d−1 at depths d, …, 1 with even exit
  e(r) = r + d; anchors are infinite and their blocks tile the times
  from the first anchor on. Then: (A) PD IS AN ANCHOR-ONLY RECORD:
  pd(k) iff B_k >= B_rho for every anchor rho > k; hence D3(x_k) =
  max(3a_k, max_{anchors rho>k}[3a_rho − 2(rho−k)]) — no non-anchor
  time carries information about D3, pd, H1 or H2. (B) CLOSED ANCHOR
  FORM OF THE CLEARANCE: for an anchor r with depth d and exit
  e = e(r), the clearance Q_r := D3(x_e) satisfies Q_r = max(0,
  max_{anchors rho>e}[3a_rho − 2(rho − e)]); restricted to anchors
  the pd predicate is POSITIONAL: rho_i is pd iff 3a_{rho_j} −
  3a_{rho_i} <= 2(rho_j − rho_i) for every later anchor rho_j. (C)
  ONE-BLOCK RECURSION (inclusive max; the branches can coincide): for
  consecutive anchors r < r' with d' = a_{r'}, gap g = r' − e(r) >= 1:
  Q_r = max(0, 3d' − 2g, Q_{r'} − 2(d' + g)) — the clearance RESETS to
  the next block's own demand, or is CARRIED with
  Q_{r'} = Q_r + 2(d'+g) exactly (two units per elapsed step); the two
  branches are NOT exclusive (they attain together at seed 27, anchor
  r = 18: d = 4, g = 1, d' = 1, Q_r = 1, Q_{r'} = 5, reset = carry = 1),
  so any argument splitting on cases gives reset tie priority — no
  statement here asserts "exactly one occurs". (D) THE STREAM IS THEOREM U'S
  STREAM: writing x_r + 1 = 2^d m_r (m_r odd), the block exits at
  x_{e(r)} = 3^d m_r − 1, g = v_2(3^d m_r − 1), and
  m_{r'}·2^{d'+g} = 3^d·m_r + (2^g − 1) — THEOREM U (L379,
  quantifier-free per hop) with v = g; the hop is AUTONOMOUS ((d, m)
  fixes (g, d', m')) and d' >= 1 always. (E) THE EXACT H1 DEMAND: a
  run point of depth a in a block is pd iff 5a >= Q_r; the minimum pd
  depth in a pd-anchor block is ceil(Q_r/5) when Q_r > 0; and H1 (the
  tower horn in its TENDING form — for every V, eventually every pd
  time is deeper than V) holds IFF Q_r -> infinity along pd anchors —
  equivalently: for every V there is R such that every pd anchor
  r >= R admits a later anchor rho with 3a_rho − 2(rho − e(r)) > V.
  (F) PD-ANCHOR RECURRENCE: for every index k there is a pd anchor
  rho >= k — pd anchors recur beyond every index; no hypothesis on
  the orbit beyond positivity is consumed (neither H1 nor
  divergence). FENCES, CARRIED VERBATIM. (1) INITIAL SEGMENT: the block tiling
  starts at the FIRST anchor; an even seed's opening even segment
  belongs to no block and can contain depth-zero pd times; every
  eventual quantifier above is read past the first anchor (legitimate
  exactly because H1 is an eventual statement); any argument needing
  the initial segment handles it separately. (2) QUANTIFIER
  DISCIPLINE: every display is the eventually-always TENDING form,
  matching the repaired horn the shell pins — a rate statement
  against merely-unbounded depths would overlap L528's H2 and
  register false progress (the do-not-weaken warning is
  load-bearing). (3) This claim BOUNDS NOTHING: it is an exact
  reformulation, equivalent direction, and leaves L527 exactly as
  open as it found it. (4) Freshness is NOT claimed: the anchor
  stream can freeze a mantissa (L378's zero law covers consecutive
  DEEP points only; witnesses 3 -> 1 and 23 -> 5); the priced
  replacement is the cofactor law gcd(m, m') | 2^g − 1 (L428's
  cofactor_divides_carry lead; the general window form is inside
  L381's proof). [map: T]

[cut]

| L577 | [anchor clearance reduction](../../../../../../L577_anchor_clearance_reduction/_index.md) | g1_tower | proved | 1 |  |
