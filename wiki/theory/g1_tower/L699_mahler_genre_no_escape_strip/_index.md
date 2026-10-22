---
name: theory/g1_tower/L699_mahler_genre_no_escape_strip
desc: |
  L699 (Mahler genre no-escape-strip): every nonrational integer
  solution H=P+cH(x^s), s>=2, has irrational 2-adic value at
  q=(2/3)^D.  The guaranteed lower bound for the one-point pinch
  ratio tends to 2>log2(3), so margin never obstructs this genre;
  the schedule-side entry condition is finite Mahler-grammar collapse.
  Author-recorded tier 0, with audit and scope fences explicit.
tags: []
sources: []
id: L699
statement: |
  THEOREM NT (MAHLER GENRE NO-ESCAPE-STRIP). Let integers `s>=2`,
  `c!=0`, and `D>=1` be fixed. Let `P in Z[x]` be nonzero with
  `P(0)=0`, and let `H in Z[[x]]` be the formal solution

      H(x)=P(x)+c H(x^s)
          =sum_{m>=0} c^m P(x^(s^m)).

  If `H` is not a rational function, then the 2-adic value
  `H(q)`, `q=(2/3)^D`, is irrational.

  More precisely, for every auxiliary degree `L>=0`, put
  `M=L+floor(deg(P)/s)`. There are integer polynomials `B,A`, not
  both zero, with `deg B<=L`, `deg A<=M`, and
  `omega=ord(BH-A)>=L+M+1`; nonrationality of `H` forces both
  `B!=0` and `BH-A!=0`. For `n>=1`, the common odd-denominator
  clearing exponent supplied by the degree ledger is

      E_n=s^(n-1)(Ls+deg P).

  Under rationality of `H(q)`, for every `n` with `D s^n>v_2(r)`,
  `r` the leading coefficient of `BH-A`, the resulting integer is
  nonzero and has 2-adic exponential coefficient `omega*s` and
  ordinary-height coefficient `(Ls+deg P)log_2(3)`; if moreover
  every coefficient `r_j` of `BH-A` with `j>omega` has
  `v_2(r_j)>=v_2(r)` (2-adic primitivity at the leading
  coefficient), the threshold is unnecessary and every `n>=1`
  qualifies. The guaranteed ratio obeys

      omega*s/(Ls+deg P)
        >= (2L+1+floor(deg(P)/s))*s/(Ls+deg P),

  whose right side tends to `2`. Since `2>log_2(3)`, a finite `L`
  gives a contradiction. Thus the genre
  has no margin analog of the theta genre's escape strip.

  INSTRUMENT-REACH COROLLARY AND EXACT ENTRY CONDITION. Whenever a
  parity schedule's zero-exponent/coefficient series closes, by exact
  schedule algebra and without computing a lift packet, under a finite
  integer grammar `H=P+cH(x^s)` satisfying the hypotheses above, the
  one-point Mahler pinch forces irrationality; no schedule inside this
  certified genre can escape for margin reasons. For this genre the
  sole schedule-side obstruction is COLLAPSE: whether its exponent and
  coefficient grammar supplies such a finite integer Mahler grammar.
  The collapse test reads the schedule grammar rather than the packet.

  SCOPE AND AUDIT FENCES. This is an instrument-reach statement, not a
  classification of all parity schedules. The tower word `w*` is NOT
  proved to collapse and is not covered; deciding its zero-exponent
  grammar is the concentrated open instance. Nonconstant gaps are not
  covered by the constant-coefficient collapse. The stated theorem is
  only for `q=2^D/3^D`; the possible extension to
  `q=2^alpha/3^beta` with `alpha!=beta` and its required power
  inequality is open here. The independent audit must prioritize the
  general-`L` Pade existence/nonvanishing step and the comparison of
  `n v_2(c)` with `n log_2|c|`; those steps are supplied by the proof
  but have not yet survived the staged fresh-context pass. No published
  Mahler-value theorem is consumed. The abstract sign-site is the
  inhomogeneous polynomial `P`: a Collatz application must trace the
  odd-branch `+1` into `P` and rebuild `P=0` when that `+1` is deleted.
  For the displayed formal solution this gives `H=0`, so the
  nonrationality and nonzero-remainder predicates fail; an application
  without that rebuild is outside the instrument-reach corollary.
  This is an author-recorded tier-0
  statement on its own chain and makes no novelty or priority assertion.
  [map: none consumed by NT; Collatz applications use the shortcut map T]
status: proved
tier: 0
depends_on: []
created: 2026-07-31T23:25:09Z
updated: 2026-10-22T05:04:45Z
---

# theory/g1_tower/L699_mahler_genre_no_escape_strip

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L699_mahler_genre_no_escape_strip/_proof|_proof]]: Proof of L699: Pade existence by dimension count, exact Mahler
denominator clearing, two-place integer bounds, and the limiting
ratio 2>log2(3).

[[theory/g1_tower/L699_mahler_genre_no_escape_strip/evidence/_index|evidence/]]: The filed NT driver: exact certificates, closing-degree grid,
Pade construction on four integer grammars, finite H_g support
checks, and a rebuilt rational-solution mutation.

***

## Significance

This row separates two questions at the digit-forcing door. Once a schedule
has an exact finite Mahler grammar of the displayed type, the two-completion
margin always closes; the remaining schedule-side question is whether the
grammar collapses at all. The doubled-pair family
[[theory/g1_tower/L696_doubling_ladder_mahler_class/_index|L696]] supplies a
positive instance. The concentrated tower word `w*` remains outside the
theorem until its exponent grammar is decided.

## How to verify

The proof is `_proof.md`. From this claim directory, run

```sh
python evidence/main.py evidence/output/report.json
```

The five finite checks support the algebra and the tested grammar cells;
the quantified theorem rests on the proof.

## Current standing

**Candidate proof awaiting adversarial audit**, author-recorded at tier 0 on
the digit-forcing door's own chain. No novelty or priority claim is made. In
particular, the general-`L` construction and place bookkeeping remain explicit
refutation targets rather than externally verified facts.

## Prior art

The recorded relations for the whole W/P1/K/NT package live here; the
statement fences above already decline novelty, and these notes are the
record those fences anticipate. Nothing below changes any standing.

- **Nearest published neighbor (adjacent technique, same shape; its
  Remark reaches this row's point).** Bugeaud and Yao, *Hankel determinants, Pade
  approximations, and irrationality exponents for p-adic numbers*, Ann.
  Mat. Pura Appl. 196 (2017) 929-946 (carded at
  [[../library/bugeaud_yao_2017_padic_irrationality_exponents/_index|the Bugeaud–Yao card]]) treats this theorem's grammar
  generalized -- integer-coefficient `f(z)=A(z)/B(z)+(C(z)/D(z))f(z^d)`,
  of which `H=P+cH(x^s)` is the constant-coefficient case -- evaluated
  p-adically through Pade pinches, with stronger conclusions
  (transcendence, irrationality exponent 2 when `rho=1`), stated in their
  Theorem 3.1 at points `b=p^w`. The Remark after its proof (p. 13 of the
  manuscript read) extends the transcendence conclusion, through
  [WX06, p. 464], to rational points `b=rp^w/s` with `p` dividing neither
  `r` nor `s`, `q=2^D/3^D` among them, and states an irrationality-exponent
  bound under `max{rp^w,s}<p^{2w}`, which at `q` reads `3^D<4^D`, the
  comparison behind this row's `2>log_2(3)` certificate; the paper calls
  that verification routine and does not display it. Their Theorem 4.6
  handles the inhomogeneous twisted Stern equation
  `T(z)=2-(1+z+z^2)T(z^2)`, of the (3.1) shape that also covers L697's
  `H_g`. The
  archimedean twin of the genre -- the same grammar at real points `1/b`
  with the same diagonal order-versus-degree ratio near 2 -- is Bugeaud,
  Han, Wen and Yao, *Hankel determinants, Pade approximations, and
  irrationality exponents*, Int. Math. Res. Not. 2016, no. 5, 1467-1496.

- **The archimedean analog of NT is classical (covers a different
  completion).** For an M-function `f` over a number field `k` and
  algebraic `alpha` with `0<|alpha|<1`, not a pole, `f(alpha)` is
  transcendental or lies in `k(alpha)`, with a decision algorithm:
  [[../library/nishioka_1996_lnm1631/_index|Nishioka, *Mahler Functions and Transcendence*, Springer LNM 1631 (1996)]];
  Philippon, J. Lond. Math. Soc. (2015); Adamczewski-Faverjon,
  as Theorem 6.3 of Adamczewski's survey *Mahler's method* (Doc. Math.,
  Mahler Selecta). The complex-value analog of THEOREM NT is fully
  subsumed by these. The statement here is fenced against that reading --
  the value is 2-adic and is never identified with a real sum -- so the
  classical theorems do not cover it; they bound its novelty envelope to
  the 2-adic completion at `q=2^D/3^D`, where the exact odd-denominator
  clearing, a displayed `2>log_2(3)` two-completion certificate (the
  Bugeaud-Yao Remark states the matching size condition without its
  verification), and the uniform pinch-ratio bound over the genre are not
  found in print.

- **Prior-art coverage of NT's value conclusion (resolved, conditional).**
  Wang Tian-qin and Xu Guang-shan, *p-adic transcendence measures for the
  values of functions satisfying algebraic functional equation of Mahler
  type*, Adv. Math. (China) 35 (2006) 463-475, the source Bugeaud-Yao cite
  ([WX06, p. 464]), is carded (library card
  `wang_xu_2006_padic_transcendence_measures_mahler`), as is Wang 2006
  (`wang_2006_padic_transcendence_mahler_values`). Read against NT: the equation
  `H(x) = P(x) + c H(x^s)` is `F(z, y, u) = y - P(z) - c u` in `K[z, y, u]` with
  `K = Q`, `d = s >= 2`, `m = deg_u F = 1` and `deg_y F = 1`, so WX06's
  conditions (2), `d^2 > m^2 max{d, deg_y F}` and `d > m deg_y F`, read
  `s^2 > s` and `s > 1`; `H` has integer coefficients, so it converges on the
  open 2-adic unit disc `U = {|z|_2 < 1}` with coefficients in `K`; the point
  `alpha = q = (2/3)^D` lies in `K ∩ U \ {0}` because `|q|_2 = 2^(-D)`; and
  `F(alpha^(s^k), H(alpha^(s^k)), u) = H(alpha^(s^k)) - P(alpha^(s^k)) - c u`
  has `u`-coefficient `-c != 0`, so it is never the zero polynomial. The one
  WX06 hypothesis NT does not assume is transcendence of `H` over `C_2(z)`; NT
  assumes only non-rationality. The bridge is the rational/transcendental
  dichotomy of Mahler functions,
  [[../library/nishioka_1996_lnm1631/theorem_5_1_7|Nishioka, LNM 1631 (1996), Theorem 5.1.7 (card unread)]],
  read here in two published forms:
  [[../library/bell_coons_rowland_2013_mahler_dichotomy/_index|Bell, Coons and Rowland (2013)]],
  Corollary 8, proves that an algebraic Mahler formal power series is
  rational, and
  [[../library/adamczewski_bell_smertnig_2023_height_gap/_index|Adamczewski, Bell and Smertnig (2023)]],
  p. 2537, records that Nishioka's theorem holds over any field of
  characteristic zero, hence over `C_2`. Homogenize: substituting `z -> z^s`
  in the equation and eliminating `P` gives
  `P(z^s) H(z) - (c P(z^s) + P(z)) H(z^s) + c P(z) H(z^(s^2)) = 0`, a linear
  Mahler equation whose end coefficients `P(z^s)` and `c P(z)` are nonzero
  polynomials in `Q[z]`, so `H` is a Mahler function in the theorem's sense;
  nothing about the values of these coefficients at `q` or along its orbit is
  needed. If `H` were algebraic over `C_2(z)`, the dichotomy over `C_2` would
  make it rational over `C_2(z)`: `B H = A` with `A, B in C_2[z]`, `B != 0`.
  Rationality then descends to `Q(z)`: decompose the finitely many
  coefficients of `A` and `B` in a `Q`-basis `e_1, ..., e_r` of their
  `Q`-span, `B = sum e_i B_i`, `A = sum e_i A_i` with `A_i, B_i in Q[z]`;
  since every coefficient of `B_i H` is rational, comparing coefficients of
  `e_i` gives `B_i H = A_i` for each `i`, and some `B_i` is nonzero, so
  `H in Q(z)`, contradicting NT's hypothesis. Hence a non-rational `H` is
  transcendental over `C_2(z)`. So under WX06, `H(q)` is transcendental in
  `C_2` (WX06 prints a transcendence measure, from which its card reads
  transcendence as an inference), and NT's value conclusion, the
  irrationality of `H(q)`, is a weak special case of a published theorem.
  Standing: this verdict rests on WX06's proof, which its card records as claims
  checked and proofs not verified, and on the dichotomy as read in the two cited
  published sources (claims checked, proofs not verified); it is not an
  exhaustive novelty audit of every quantitative consequence of WX06. L699's
  retained content is this particular constructive approximation certificate
  (the auxiliary-degree bound and the two-completion pinch), not supplied here
  by invoking the value theorem. No novelty language attaches to NT's value
  conclusion.

- **Misattribution guard.** Mahler, *Uber transzendente P-adische
  Zahlen*, Compositio Math. 2 (1935) 259-275 -- the obvious citation
  guess for a p-adic Mahler method -- is not one: it is the p-adic
  Gelfond method for `log alpha/log beta` at algebraic p-adic points near
  1, not a p-adic analog of Mahler's `f(z^n)` method, and covers
  nothing in this genre. Its Satz 1, a p-adic Liouville-type polynomial
  lower bound, is the classical ancestor of the two-completion pinch
  L697 instantiates.

- **Per component.** L697: instrument-level standard -- the p-adic
  q-series literature proves irrationality and exponents by the identical
  scheme (Pade-type approximations, exact denominator clearing, p-adic
  valuation against rational height; e.g. Matala-aho, J. Number Theory 45
  (1993) 215-227), though never for the operator `x -> x^s` at
  `q=2^D/3^D`; no exact statement match is located. L696: the package's
  strongest novel-so-far face -- in the Bernstein-Lagarias conjugacy
  frame (Canad. J. Math. 48 (1996)) the proved direction is
  eventually-periodic parity word implies rational seed, the converse is
  the open periodicity conjecture, and the nearest art, Lopez and Stoll,
  *The 3x+1 conjugacy map over a Sturmian word*, Integers 9 (2009) A13,
  141-162, computes suggestive examples without proof (Lagarias, *The
  3x+1 problem: an annotated bibliography II*, arXiv:math/0608208, entry
  67, records the question as open); no published proven instance of an
  explicit aperiodic parity word with irrational 2-adic seed is located.
  L698: `3^k`-versus-`2^(k+1)` growth-threshold comparisons on parity-run
  structure are ubiquitous in the cycle and stopping-time literature
  (Terras 1976; Steiner 1977; Simons-de Weger), and no statement matching
  PROPOSITION K's exact-deficit threshold is located -- the relation is
  shape-level only, and the row is bookkeeping, not a novelty asset.

- **Search scope.** These relations rest on general web search; arXiv
  full texts (the Int. Math. Res. Not. paper, the Bugeaud-Yao manuscript,
  Adamczewski's survey, Lagarias's annotated bibliography); the original
  Mahler 1935 text (NUMDAM); and sweeps of the p-adic Mahler-method,
  p-adic q-series, conjugacy/parity-vector, and Collatz
  functional-equation literatures -- the nearest art applying Mahler
  operators to Collatz is [[../library/berg_meinardus_1994_functional_equations/_index|Berg-Meinardus, *Functional equations
  connected with the Collatz problem*, Results Math. 25 (1994) (card
  claims checked)]], where the unknown
  is a generating function and no p-adic value statement appears; no
  Collatz/Mahler-value crossover is located anywhere swept. Not
  inspectable through those channels: zbMATH review pages, MathSciNet,
  and Nishioka LNM 1631 beyond its table of contents; both Wang texts
  are carded (see the coverage note above).

## Threshold sharpness (the sub-threshold witness)

The valuation sentence's threshold `Ds^n > v_2(r)` is necessary, not a
drafting convenience, witnessed exactly at the cell `s=2`, `P(x)=x`,
`c=-12`, `L=3`, `D=1`, `n=1`. There `B = -1 + 12x + 144x^3`,
`A = -x + 24x^2 - 144x^3` is a valid Pade datum (`ord(BH-A) = 7 = L+M+1`)
whose remainder has leading coefficient `r = 20736`, `v_2(r) = 8`, and
2-adic primitivity fails at `j = 8` (`v_2(R_8) = 6 < 8`), so neither the
threshold (`Ds = 2 <= 8`) nor the primitivity clause covers `n = 1` — and
the unscoped valuation formula is indeed false there: the exact value is
`v_2(R(q_1)) = 24` against the formula's `v_2(r) + omega Ds = 22` (the
leading term is not uniquely minimal — `v_2(r_8 q_1^8) = 22` ties it — and
the tied terms reinforce). At `n = 4` (`Ds^4 = 16 > 8`) the formula is
exact, `120 = 120`. The cell was found and confirmed on the door's own
chain by four independent implementations; `evidence/threshold_witness.py`
re-derives it from scratch (exact integer/Fraction arithmetic, exit 0 =
green, `RESULT: PASS (5/5 checks)`). Any future fidelity audit of the
statement's scoping should read this witness first: it is what forced the
quantification to its filed form.

## Roadmap

- [x] Statement, self-contained proof, and the filed deterministic evidence
  promoted from the door ladder.
- [ ] Independent fresh-context audit of the general auxiliary construction,
  `c`-bookkeeping, and statement fidelity.
- [ ] Decide the zero-exponent grammar of `w*`; this row supplies no answer.
  [[theory/g1_tower/L781_tower_mahler_linear_obstruction/_index|L781]],
  proved at reviewed tier 1, settles one class: the literal tower series
  `H_*`, with `-nu(w*)/2-1=H_*(2/3)`, satisfies no nonzero finite linear
  Mahler relation over `Q(x)` at any one integer base, and no finite
  common-base rational-affine system recovers its consecutive-block
  telescopes. Untested are identities that hold only after evaluation at
  `2/3`, nonlinear or non-rational recovery, substitutions outside the
  power-dilation class, noncommensurable multiple-base systems, and
  infinite-state or level-dependent rules; L781 gives no arithmetic
  conclusion about the seed. Its proof uses none of L696--L699, whose staged
  audit is still owed.

**Next:**

1. Run the staged verification pass in dependency order with L696--L698.
2. At the door, attack collapse for `w*`, not a nonexistent margin strip.
