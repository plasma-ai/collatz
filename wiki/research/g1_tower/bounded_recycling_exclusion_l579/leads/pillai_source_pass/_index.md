---
name: research/g1_tower/bounded_recycling_exclusion_l579/leads/pillai_source_pass
desc: |
  Report of facts from the Pillai-line primary sources (Waldschmidt's
  survey, de Weger's CWI Tract 65, Bennett 2001, Scott–Styer) mapped
  onto the claim's assembly leg by leg: the LTE display is published
  technique (the orbit assembly is the novel part); the windowed
  exclusion keeps the constants crown while the Baker-era line
  exceeds its scope; the telescope has no published counterpart; the
  residual — correlated chains of Pillai equations — provably needs
  new mathematics.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-29T17:20:00Z
updated: 2026-10-07T22:28:59Z
---

# research/g1_tower/bounded_recycling_exclusion_l579/leads/pillai_source_pass

[[research/g1_tower/bounded_recycling_exclusion_l579/leads/_index|..]]

[[research/g1_tower/bounded_recycling_exclusion_l579/leads/pillai_source_pass/census_domain_adapters/_index|census_domain_adapters/]]: Exact value and exponent interfaces for de Weger's six-prime inequality
and ordered-prime signed equation, with reversible representations,
named hypothesis failures, and a bounded synthetic adapter check.

***

**Report of facts (tier-0; every transcription names its source, fetched
directly or via a named substitute — nothing recalled). Serves the
claim's literature standing and feeds the bounded-type hop ceiling route
on [[research/g1_tower/recycling_funnel_l427/routes/bounded_type_hop_ceiling/_index|L427's
ladder]].**

## The exact statements (sources named per item)

- **Pillai 1936/37** (via Waldschmidt, arXiv 0908.4031): for fixed
  coprime `a > b >= 1` and `|c| > c_0(a,b)`, at most one solution of
  `a^x − b^y = c` — INEFFECTIVE ("the proof does not give any explicit
  value for c_0"). Coefficient-free finiteness is Polya 1918.
- **Herschfeld 1935/36** (via the survey and Bennett's account):
  `2^x − 3^y = c` has at most one solution for `|c|` large; complete
  census for `|c| <= 10`; at most nine pairs for general `(a, b)` at
  large `c`.
- **Stroeker–Tijdeman 1982** (via the survey): `c_0(3,2) = 13` settled
  by linear-independence measures — for fixed `c > 13`, `|3^x − 2^y| = c`
  has at most one solution; extremal witnesses at `c = 1, 5, 13`.
- **Bennett 2001** (author PDF, pp. 1–6): `a^x − b^y = c` has AT MOST TWO
  solutions for any fixed nonzero `(a, b, c)`, `a, b >= 2` — sharp, with
  the known two-solution triples listed; explicit-Pillai clause
  `c >= b^{2a² log a}` forces uniqueness.
- **Scott–Styer 2011** (arXiv 1102.4834, pp. 1–4): the coefficient
  equation `±ra^x ± sb^y = c` has at most two solutions off an explicit
  `max(...) < 8·10^14` box; their Lemma 1 is the multiplicative-order/LTE
  separation WITH coefficients and the 2-adic `±1` correction carried
  explicitly (Scott–Styer 2006, Lemma 1).
- **Tijdeman 1973** (quoted verbatim at de Weger, CWI Tract 65, p. 102):
  for S-integers `x > y >= 3`, `x − y > y/(log y)^c` with `c` computable
  from `max(p_i)` only — a per-pair gap theorem with no two-solution
  hypothesis anywhere.
- **de Weger, CWI Tract 65.** The lead originally declared
  `read: §1.1, §2.4, ch. 5–6`; this is a historical reading declaration,
  not chapter-wide coverage established by the
  [[../library/de_weger_1989_algorithms_diophantine_equations/sunit_census_statement_interfaces|selected statement account]].
  That account records author reading of the specified statements,
  definitions and table headers, with proofs and censuses unverified.
  For positive coprime S-integer pairs over a fixed set of at least two
  primes satisfying `0 < x-y < y^δ`, `0 < δ < 1`, Thm 5.1 bounds the
  maximum prime exponent `X = max_p ord_p(xy) < C_2`. For exactly
  `{2,3,5,7,11,13}` and δ = 1/2, the readable opening of Thm 5.5's proof
  quotes `X < X_0 = 1.35·10^36`. The original example lies in missing
  printed pages 104–105; the literal `C_2 < X_0` display is not checked.
  Thm 5.5 source-reports exactly **605** ordered pairs with
  `0 < x − y < √y`, `gcd(x,y) = 1`, and positive six-prime integer
  values with nonnegative exponents (including the integer 1).
  Its signed coordinates are `e_p = ord_p(x/y)`; coprimality gives
  `|e_p| = ord_p(xy)` and `X = max_p |e_p|`.
  The source-reported reduced search box is componentwise
  `|e_p| <= (42,27,18,15,12,11)` in that prime order. This necessary
  search condition is distinct from the smaller presentation box
  `ord_p(xy) <= (19,12,8,7,5,5)`, containing **571** of the asserted
  solutions; Table III prints the remaining **34**, not all 605.
  Thm 6.1 concerns normalized positive, pairwise coprime S-integers
  `x+y=z` over a fixed set of at least three primes and bounds
  `m(xyz) <= C_8`, where `m` is the maximum prime
  exponent. Its quoted `C_8 < 5.60·10^27` example uses the **six-prime**
  set above; the `{2,3,5}` example instead quotes `C_8 < 3.98·10^17`.
  These numerical quotations are not recalculated bounds or censuses.
  Thm 6.2 concerns `x ± y = wz`, with `x=p_0^x_0`, `y=p_1^x_1`,
  `z=p^u`, and the ordered roles `(p,p_0,p_1)=(2,3,5),(3,2,5),(5,2,3)`.
  It requires `x_0,x_1,u >= 0`, signed integer `w`, `|w| <= 10^6`,
  and `p` not dividing `w`, including when `u=0`. Both equation signs
  are allowed; the sign before `y` is separate from the sign of `w`,
  and neither `x>y` nor `w>0` is imposed. The source reports totals
  **291/412/570** for `p=2/3/5`, respectively. Table I's asserted
  completeness covers only `u >= 3`; the `u <= 2` cases are included
  in those totals and have separate `(x_0,x_1)` bounds
  `(14,9)/(23,10)/(25,15)`, respectively. These are not tables for
  arbitrary `{2,3,5}`-integer triples. No quotient-by-symmetry count
  convention is inferred here. Missing Thm 5.2(a), the original `C_2`
  example, the printed `U/6*t` grouping in Thm 6.1, and imported
  constant definitions remain unresolved. The
  [[research/g1_tower/bounded_recycling_exclusion_l579/leads/pillai_source_pass/census_domain_adapters/_index|finite domain adapters]]
  check row hypotheses and reconstruction on declared synthetic inputs;
  they verify no source theorem, published census, or Collatz bridge. Engines
  with all constants: Matveev (restated in arXiv 1707.07229 §2 as a weakened
  multiplicative form of the real case of Matveev's Corollary 2.3, carded at
  [[../library/ddamulira_luca_rakotomalala_2017_matveev_carrier/theorem_2|Ddamulira–Luca–Rakotomalala (2017), Theorem 2]];
  the carrier's restatement is claims checked against the carrier only;
  Matveev's primary is claims checked on its card, printed page 1219),
  Yu 1987 (Lemma 2.6 with
  `C_1(2,2) = 768523`; the print is
  [[../library/yu_1989_linear_forms_padic_logarithms/theorem_1|Yu (1989), Theorem 1]],
  which keeps the Kummer condition; the tract's remark that a separate
  Yu [1989], cited "to appear", removes that condition "with more or
  less the same constants" concerns a work not held and is unchecked),
  Schinzel 1967 (Lemma 2.5), Waldschmidt 1980 (Lemma 2.4).
  Rhin 1987 is already in-corpus as L328 (tier 1) — no import needed.

## Mapped onto the assembly (facts a consumer needs)

- Leg (i) (the LTE sparsity display): the mechanism — subtract two
  instances, read a multiplicative order with the ±1 correction — is in
  print with coefficients (Scott–Styer Lemma 1; Bennett's gcd display),
  and in coefficient-free form with the exact constant `2·3^{y−1}`
  already in Herschfeld 1936 (Bull. AMS 42, 231–234, primary fetched:
  the separation displays `X − x ≥ 2·3^{y−1}`, `Y − y ≥ 2^{x−2}` via
  `2^{X−x} ≡ 1 (mod 3^y)`, `3^{Y−y} ≡ 1 (mod 2^x)`, beside the census
  `|d| ≤ 10` and the at-most-nine-solutions bound via Siegel 1929) —
  the earliest printed carrier of the technique.
  The display is a transcription of known technique; what two targeted
  searches found absent from the published record is the ORBIT ASSEMBLY
  (no published work pigeonholes THEOREM U hop types along an anchor
  stream, and published Collatz applications of this machinery are
  cycle-side only). A consumer of the claim's novelty flag should read
  it at that scope.
- Leg (iii) (the windowed pigeonhole): logically exceeded by the
  Baker-era per-solution line (Tijdeman/Ellison/Matveev bound every
  single solution, no window needed) — but nothing published beats its
  CONSTANTS on the bounded corner (`d*(1,9) <= 17` vs Mignotte-two-log
  `~10^3`, Rhin `~55` on 3-smooth-ratio types, Matveev `~7·10^12`
  general).
- Leg (iv): strictly weaker than what Tijdeman 1973 gives per hop (the
  bounded-type hop ceiling route carries the upgrade).
- Leg (vi) (the bank telescope with the log-in-count error): no
  published counterpart found; corpus-own.
- The fixed-RATIO near-neighbor (L381 COROLLARY R / L427(b) below the
  `q_217`/`κ = 57` fences) is confirmed distinct: the Pillai line is
  per-TYPE, fence-free, effective.

## The residual (where new mathematics is provably required)

Every fetched statement fixes its parameters in advance, and the
constants degrade with the type's height — a churning bank escapes every
fixed grid. Deeper: published solutions of distinct Pillai equations are
FREE pairs; on the anchor stream the next type is a FUNCTION of the
current hop's outcome — a correlated chain of S-unit equations driven by
the carry recursion, conditioned by the pd record. No fetched or cited
work treats correlated chains. Converting per-hop SIZE floors into bank
INCREMENT (churn) floors additionally needs the coprimality/cofactor
structure; summing per-hop deficits is the recorded L328 death and is not
a licensed shortcut.

## Numerically instantiable toys (specs, exact integers)

(A) Pure-3-power types die past `D = 55` from L328 alone; census
exhausted for `g <= 6, D <= 200`: exactly
`{(1,1,2,0), (2,3,4,0), (4,4,5,1)}` as `(D,g,k,τ)` rows — with the
correction that the `2^N − 1` skeleton DOES enter this family at
`N = 1, 2, 4` (`3^4 + 2^4 − 1 = 2^5·3`). (B) `{2,...,13}`-smooth banks:
ceiling `d <= 27` via Thm 5.5's census, independently re-derivable by
LLL with de Weger's own reduction ladder. (C) The Matveev per-hop
inequality with `B*(1,9) ≈ 6.8·10^12` displayed. (D) The Yu 2-adic
mirror: `d' + 2 < 6.1·10^13·max(ln m̃_3, 0.7)·(ln(1 + 1.5d)/12 + 1.39)`
on the `g ≡ 1` face; the `m̃_3 = 1` case is exact and elementary
(`v_2(3^{2s} − 1) = 3 + v_2(s)`).
