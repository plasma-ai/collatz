---
name: g1_tower/L699_mahler_genre_no_escape_strip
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
  has no margin analogue of the theta genre's escape strip.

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
updated: 2026-08-01T00:31:21Z
---

# g1_tower/L699_mahler_genre_no_escape_strip

[[g1_tower/_index|..]]

[[g1_tower/L699_mahler_genre_no_escape_strip/_proof|_proof]]: Proof of L699: Pade existence by dimension count, exact Mahler
denominator clearing, two-place integer bounds, and the limiting
ratio 2>log2(3).

[[g1_tower/L699_mahler_genre_no_escape_strip/evidence/_index|evidence/]]: The filed NT driver: exact certificates, closing-degree grid,
Pade construction on four integer grammars, finite H_g support
checks, and a rebuilt rational-solution mutation.

***

## Significance

This row separates two questions at the digit-forcing door. Once a schedule
has an exact finite Mahler grammar of the displayed type, the two-completion
margin always closes; the remaining schedule-side question is whether the
grammar collapses at all. The doubled-pair family
[[g1_tower/L696_doubling_ladder_mahler_class/_index|L696]] supplies a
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

**Next:**

1. Run the staged verification pass in dependency order with L696--L698.
2. At the door, attack collapse for `w*`, not a nonexistent margin strip.
