---
name: theory/wall/foundations/L586_recorded_transport_pair_form
desc: |
  Pair-form classification of the full D1-D3 recorded transport interface on
  all of Z: realized shift-tail itinerary classes plus one sharp global sign
  bit, with no further component-separating coordinate at fixed sign, the
  cyclic classification as the eventually-periodic sub-case.
tags: []
sources: []
id: L586
statement: |
  Let c in {+1,-1} and let T_c act on Z by T_c(n)=n/2 for even n and
  T_c(n)=(3n+c)/2 for odd n. The marked recorded D1-D3 transport interface
  on all of Z has as its recorded data the component partition and
  transported functional-graph edges, the affine-germ multiplier decoration
  modulo vertex translations, the positive-ray mark, and the orientation c
  of the range-shift generator, while the order-adjacency generator
  tau_{0(2),1(2)} is not transported. Let I_c be the set of realized
  shift-tail classes of parity itineraries. Then this marked interface is
  determined, up to the canonical shift ambiguity on each class, by the pair
  (I_c,c). More precisely: (i) realized tail classes biject with the
  components of T_c on Z, and each class determines its component
  numerically (choose any realized representative; its realizing integer is
  unique and the backward closure of that integer's forward orbit is the
  component); the cycle-bearing components are exactly those whose class is
  eventually periodic, the primitive period is then the component's
  primitive cyclic word, and that word is recoverable from its affine
  inventory (E, k, rho_w) by 2-adic valuation peeling; (ii) every component
  is contained in Z_{>0}, contained in Z_{<0}, or equal to {0}, so its
  positive-ray mark is a single bit determined by its class -- equal to
  c sign(2^E - 3^k) on an eventually periodic class with primitive period of
  length E and k>=1 odd letters, false on the all-even class, whose only
  realized point is 0, and equal to the sign of the realizing integers on an
  aperiodic class; (iii) every isomorphism invariant factoring through the
  marked interface is a function of (I_c,c); (iv) the bit is sharp and not
  deletable, since negation canonically identifies the twins' unmarked
  component structures on the whole line but I(interface)=c factors through
  the recorded range-shift orientation and takes opposite values; (v) at
  interpreted fixed c the bit is constant, so every interface-factoring
  invariant is a function of the realized-tail-class partition, and every
  twin-asymmetric read enters through that one global bit, which separates
  no two components and does not change the unmarked realized-class
  inventory. Scope: data computed outside the interface and not determined
  by it lies outside the quantifier in (iii); the determination in (ii) on
  aperiodic classes is information-theoretic and supplies no formula; no
  statement is made about which tail classes are realized.
status: proved
tier: 0
depends_on:
  - L30
created: 2026-07-29T00:00:00Z
updated: 2026-10-31T21:28:12Z
---

# theory/wall/foundations/L586_recorded_transport_pair_form

[[theory/wall/foundations/_index|..]]

[[theory/wall/foundations/L586_recorded_transport_pair_form/_proof|_proof]]: Proof that the marked recorded-transport interface of T_c on all of Z is
classified by its realized tail-class inventory together with the one
global sign bit, with the cyclic classification as the eventually-periodic
sub-case, including sharpness and scope fences.

[[theory/wall/foundations/L586_recorded_transport_pair_form/evidence/_index|evidence/]]: Two exact legs for L586: bounded twin census with word reconstruction,
transported-edge, mark-law, and germ-coboundary checks on the cyclic
locus; sign-purity, itinerary-injectivity, component/tail-class
equivalence, and mark-law checks on the whole line.

[[theory/wall/foundations/L586_recorded_transport_pair_form/verification_record|verification_record]]: Adopted candidate verification record for the five component lemmas, the
explicit boundary between those verdicts and the repaired assembly, the
charged full-statement pass, and the commissioning parent's non-author
countersign, which is not a grade under the tier law and warrants no tier.

***

The theorem classifies the entire recorded transport interface of \(T_c\) on
\(\mathbb Z\) — cycle-bearing and acyclic components alike — by the realized
tail-class inventory together with the one global sign bit, and proves the
bit sharp: retaining it is forced, since it is itself a factoring invariant
while the twins' unmarked structures agree.  At interpreted fixed sign the
bit is constant, so the interface supplies no component-separating
coordinate beyond the itinerary data.  The theorem makes no assertion about
data computed genuinely outside the interface, says nothing about which tail
classes are realized, and in particular does not by itself formalize the
commissioning door's word “non-tautologically” and does not wall that door;
the aperiodic-class mark is determined by the class with no formula
supplied, so an effective instrument may still gain from being handed it.

**Dependency roles.**
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30(ii) supplies
the parity-itinerary homeomorphism]] on \(\mathbb Z_2\), restricted
set-theoretically in Lemma 3, while the self-contained \(\nu_2\) route makes
the claim independent of L30.  Three claims are context, not consumed:
[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16's
negation-transfer dictionary is the residue-level counterpart of the integer
conjugacy \(NT_cN=T_{-c}\) that Lemma 3 and clause (iv) verify directly]],
and [[theory/wall/sign_datum/L146_additive_sign_datum/_index|L146(P3)]] and
[[theory/wall/sign_datum/L147_sign_consumption_witnesses/_index|L147(c)]] are
the positive-integer, charter-form instances of the orbit-affine identity and
the cycle mark law that the cyclic engine derives on all of \(\mathbb Z\).

The proof is [_proof.md](_proof.md).  Its exact finite evidence is:

```sh
python wiki/theory/wall/foundations/L586_recorded_transport_pair_form/evidence/main.py
```

The driver runs two legs.  The cyclic leg enumerates both twins over a
stated bounded seed inventory, checks the mark law on every found cycle,
reconstructs every parity word through a stated depth from \((E,k,\rho)\),
checks the transported-edge identities, and mutation-tests the germ
coboundary.  The full-interface leg checks sign purity forward and on both
backward branches, the residue-to-parity bijection through a stated depth,
itinerary periodicity from cycle entry, the equivalence of same-component,
orbit-merge, and shift-tail-equivalence on all bounded pairs, the mark law
per component, and a five-mutation battery.  These computations corroborate
the symbolic proof; they do not extrapolate their finite bounds.

The independent verifier's integer-orbit leg for the five cyclic component
claims is preserved under `evidence/verify/`, and the grading record is held
on `verification_record.md`.  The whole full-interface statement was
charged to its own fresh-context reviewer, whose report
`evidence/verify/report.md` returns refutation-failed on clauses (i)-(v)
and on the whole statement; the card's statement is byte-identical to the
whole statement that full-statement review of 2026-07-30 examined.  No
retained record grades that report under the tier law, so the claim is
author-recorded at tier 0.  The only grading act on it is the
commissioning manager's adoption of its verdicts on
`verification_record.md`, and the commissioning chain authored the claim,
so that act is void as a grade.  A non-author higher in the commissioning
chain countersigned it in its own working context, after re-running the
legs, re-checking the isolation record and spot-checking clause (ii); that
countersign was not a grade by a separately spawned fresh-context grader
given only its assignment, it took the report-contract check from the
author's grading act, and it warrants no tier.  The reviewer's read set
also went beyond its subject: it read the whole card, with its then tier,
standing and roadmap, and the prior-pass `verification_record.md` and
`evidence/verify/`, which hold the component verdicts, and no grader has
ruled on that exposure.  The countersign record and the full-card fidelity
walk executed at the row edit are held on `verification_record.md`.  The
component report of 2026-07-29 under `evidence/verify/` examined the draft
clauses, not this statement. The D1-D3
orbit-partition door that both reviews read as definitional context has
since gained a note that Mori's Lemma 4.2.2 as printed does not give that
every reducing subspace is a sum of orbit-class spans; the statement and
proof do not use that direction (the proof rests on its own Lemma 4 and
takes the D1-to-D3 enrichment only as the itinerary data it transports), so
the standing is unchanged.

**Dependency standing.** The whole-statement report's dependency check
(`evidence/verify/report.md`, part (e)) read the rows of L16, L30, L146 and
L147 at tier 1 with no stale mark at verdict filing, and read L146 and L147
as vocabulary whose needed formulas the proof derives directly.  The card's
dependency list, its Dependency roles paragraph and the proof's citation
sentences for L16, L146 and L147 (in the cyclic engine and in its
Dependencies and standing list) differ from the text that review examined,
which declared those three as consumed premises; the difference changes no
statement and no proof step.  L30, the one consumed premise, reads tier 1
on the refutation review filed under its `evidence/verify/`.

## Roadmap

- [x] Retain the sharp global sign bit and prove pair-form classification on
  the cyclic locus.
- [x] Remove the cycle-bearing scope fence (full-interface pair form on all
  of \(\mathbb Z\)).
- [x] Replace the absent scratch-only checks with committed runnable primary
  evidence.
- [x] Charge the whole full-interface statement to an independent verifier.
- [ ] Tier 1 needs one of two records: a grade of the full-statement report
  `evidence/verify/report.md` by a separately spawned fresh-context grader,
  distinct from the author and the reviewer and given only the grading
  assignment, that checks the whole report contract and rules on the
  reviewer's read of the card's standing and the prior-pass verdicts; or a
  new blind whole-statement review under the current extraction cut.
- [ ] The stronger non-tautology/walling inference is not this claim's
  obligation: the commissioning door records that its bar's clause (1)(iii)
  is not adjudicable as an extensional condition, and the remaining call
  there is that door's own.

**Next**

1. Decide whether a genuinely external class construction avoids pair
   factorization; interface-fed constructions are closed by this claim.
