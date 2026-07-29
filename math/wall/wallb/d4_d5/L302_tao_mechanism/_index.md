---
name: wall/wallb/d4_d5/L302_tao_mechanism
desc: |
  STALE VERIFICATION — the statement's terminal residue clause
  consumes refuted-as-stated L249; this row is not itself refuted.
  L302 (Tao-2019 mechanism classification): the strongest known
  measure-relaxed decrease has its mechanism reconstructed as
  M1-M5 and classified sigma-blind at mechanism level; the family
  leg inverts the drift fuel at q = 5. Source fence on-row: the
  classification binds to the reconstruction, not the paper.
  Map: Syracuse aggregation of shortcut T_{q,c}.
tags: []
sources: []
id: L302
statement: |
  Map convention: the shortcut map T_{q,c}(n) = n/2 for n even,
  (q n + c)/2 for n odd, q odd, c = +-1; Syracuse aggregation on odd
  n: Syr_{q,c}(n) = (q n + c)/2^a(n) with a(n) = v_2(q n + c) -- one
  Syracuse step is one odd step plus its full even run. Committed
  instance (q, c) = (3, +1), twin (3, -1); L_q = log2 q.

  SOURCE FENCE (part of the claim surface). The external theorem is
  [std] arXiv:1909.03562 (T. Tao, "Almost all orbits of the Collatz
  map attain almost bounded values", Forum Math. Pi 10 (2022)),
  cited from memory and not re-read for this page. What this claim
  classifies is the mechanism RECONSTRUCTION M1-M5 below, which is
  self-contained and auditable without the paper; if the
  reconstruction misstates the paper, the classification binds to
  the reconstruction. A line-by-line audit of the published argument
  is NOT claimed.

  Statement classified: for any f with f(N) -> infinity,
  Col_min(N) <= f(N) for almost all N in LOGARITHMIC density -- the
  strongest known measure-relaxed decrease for the 3x+1 map, with a
  VALUE-DEFINED exceptional set (orbit-value statistics, not parity
  words).

  Reconstruction (the object classified). M1 (aggregation): as
  above. M2 (nu2 law): over odd n in (0, 2^(A+2)), the counts of
  a(n) = i are EXACTLY 2^(A+1-i) for i = 1..A -- the geometric law
  is an exact census fact at every finite level, and the six tables
  for (q, c) in {3, 5, 9} x {+-1} are IDENTICAL (machine, level
  A = 18); underlying identity: a(n) = i iff n lies in ONE odd
  residue class mod 2^(i+1). M3 (drift): E[a] = 2 exactly under
  M2's law, so E[log2(Syr(n)/n)] = L_q - 2; the fuel is the
  NEGATIVE drift L_3 - 2 < 0. M4 (propagation): the offsets of
  iterated Syracuse maps equidistribute mod 3^k well enough to
  propagate the drift along a first-passage argument below a
  slowly-shrinking barrier; consumed here as a BLACK BOX at
  mechanism level with DECLARED INPUTS: nu2 statistics, value
  magnitudes, 3-adic offsets. M5 (conjugation input):
  q(-n) + 1 = -(q n - 1) as integers, so v_2(q n - 1) =
  v_2(q(-n) + 1) -- the twin's nu2 data IS the original's under
  x -> -x.

  Two-leg verdict. FAMILY LEG (q in {5, 9}): PASSES at mechanism
  level -- sign(L_q - 2) = sign(q - 4) by integer power comparison
  (witness 5 > 2^2), so at q = 5 the drift fuel INVERTS and the
  first-passage direction reverses; the mechanism does not
  transport. Honest phrasing, load-bearing: this is mechanism-fuel
  inversion; the 5x+1 analog STATEMENT is expected-false, NOT
  disproven. SIGMA LEG (twin 3x-1): the reconstruction transports
  VERBATIM -- M2's law is (q, c)-independent (exact census
  equality), M3 reads only the multiplier, M5 is the conjugation
  identity, and M4's declared inputs carry no sign(c) reader --
  SIGMA-BLIND at mechanism level, PROVEN FOR THE RECONSTRUCTION.
  The drift port sign(q - 4) is a MULTIPLIER port (family content),
  never a sign port.

  What is NOT decided (the honest residue). Whether the full
  argument's exceptional-set STRUCTURE -- the value-defined
  barriers, the f(N)-threshold sets, the fine 3-adic offset
  statistics -- admits a sigma-variant refinement is not answered by
  mechanism-level blindness: M4's offset statistics live mod 3^k,
  and mod-3 value data coupled to nu-parity is exactly where a sigma
  reader could live. A sigma-variant refinement, if one exists, must
  read order-coupled value data not present in this reconstruction:
  size refinements transport by the same magnitude arguments, and
  residue-alphabet refinements collapse to word data plus an initial
  label (the general affine collapse, L249).
status: proved
standing: stale
tier: 0
depends_on:
  - L204
created: 2026-07-24T03:20:00Z
updated: 2026-07-24T03:22:11Z
---

# wall/wallb/d4_d5/L302_tao_mechanism

[[wall/wallb/d4_d5/_index|..]]

[[wall/wallb/d4_d5/L302_tao_mechanism/_proof|_proof]]: Proof of L302: the
one-odd-class identity behind the exact geometric nu2 law and its (q, c)-free
census counts, the E[a] = 2 partial-sum identity giving drift L_q - 2, the
conjugation identity, the black-box reading of the propagation core, and the
two-leg classification -- fuel inversion at q = 5 on the family leg,
twin-identical declared inputs on the sigma leg.

[[wall/wallb/d4_d5/L302_tao_mechanism/doors/_index|doors/]]: Doors of L302: the
open sigma-variant-refinement question -- whether the full argument's
exceptional-set structure (value barriers, f(N)-thresholds, fine 3-adic offset
statistics) admits a refinement that distinguishes the twin, which
mechanism-level blindness does not decide.

[[wall/wallb/d4_d5/L302_tao_mechanism/evidence/_index|evidence/]]: Machine
evidence for L302: the one-odd-class identity behind the nu2 law by enumeration
for all six (q, c), the exact geometric census at level 18 with all six tables
identical, the conjugation identity at q in {3, 5, 9}, the drift-port signs by
integer power comparison, and the exact E[a] = 2 partial-sum identity.

***

**Significance.** The external benchmark of the measure-relaxed
decrease program: the strongest known theorem of the door's shape --
decrease demanded almost everywhere rather than everywhere -- placed
on the program's own axes. The bar frame it is measured against is
the exclusion ledger
([[wall/wallb/d4_d5/L204_exclusion_ledger/_index|L204]]): door 4
asks whether a measure statement can carry sign-of-c content, and
this claim answers for the strongest available mechanism -- it
cannot, at mechanism level, because every ingredient it reads is
twin-identical. That makes Tao-2019 (mechanism) an instance of the
program's recurring pattern: the drift discriminator
sign(L_q - 2) = sign(q - 4) is a multiplier port shared with the
Terras instrument
([[wall/wallb/d4_d5/L205_terras_instrument/_index|L205]]) and with
gf1's margin arithmetic (L174/L180) -- three instruments, one port,
no sign content. The residue it leaves open -- whether the
exceptional-set structure itself could host a sigma reader -- is
precisely the question the door's terminal row
([[wall/wallb/d4_d5/L249_affine_collapse/_index|L249]], the general
affine collapse) closes.

**Conventions.** "Density" for the classified statement is
logarithmic, as the statement itself demands; everywhere else
density facts are exact census facts at finite level, and every
machine-checked quantity is decided in integer or Fraction
arithmetic (display decimals never enter a verdict). The
reconstruction fixes level A = 18 as the committed census level; the
one-odd-class identity behind the nu2 law makes the census counts a
theorem for every level, so A = 18 is a committed instance, not a
boundary of validity.

**Scope and what is NOT claimed.** The source fence is part of the claim: the
classification binds to the reconstruction M1-M5, not to the published text, and
no line-by-line audit of the paper is claimed
([[library/collatz/analytic/tao_2019_almost_all_orbits.pdf|the analytic shelf
holds the Tao 2019 primary text, the binding source for retiring this fence]] --
reference-only; nothing from the paper is consumed today, and the card's map
convention differs from the corpus's). The family leg proves fuel inversion at
q = 5, not falsity of the 5x+1 analog statement. Mechanism-level sigma-blindness
does not decide whether the full argument's exceptional-set structure admits a
sigma-variant refinement -- that residue is stated in the claim and held open at
the
[[wall/wallb/d4_d5/L302_tao_mechanism/doors/sigma_variant_refinement/_index|sigma_variant_refinement]]
door. M4 is consumed as a black box: nothing here re-proves or audits the
Fourier/first-passage core, and the classification reads only its declared
inputs.

**How to verify.** [_proof.md](_proof.md) derives the reconstruction's
exact facts (the one-odd-class identity and the census counts, the
E[a] = 2 identity, the conjugation identity, the drift-port signs)
and assembles the two-leg verdict from them.
[evidence/main.py](evidence/main.py) checks every machine fact:
the one-odd-class identity by enumeration for all six (q, c), the
level-18 census with all six tables identical, the conjugation
identity at q in {3, 5, 9}, the drift-port signs by integer power
comparison, and the exact partial-sum identity behind E[a] = 2.

**Area frame.** [[wall/_index|The wall chapter's external benchmark
placed on the program's own axes: the strongest known measure-relaxed
decrease is reconstructed and classified sigma-blind at mechanism
level — its drift fuel inverts at q = 5 through the shared multiplier
port — with the source fence kept loud and the one open residue
routed into the exceptional-set structure, not the mechanism]].

**Standing.** **STALE VERIFICATION — not refuted.** Its frozen statement's
final consequence sentence says that residue-alphabet refinements collapse
by L249, and the body uses that result to close the exceptional-set residue.
L249 was refuted as stated, so this load-bearing prose dependency invalidates
the whole-row verification even though the M1–M5 reconstruction fragments
remain separately supported. The statement remains author-recorded at status
`proved`, tier 0, but its verification chain is invalidated and the row may
not be cited until it is independently re-verified or its dependency chain
is re-established.  Stale does not assert that the proposition is false.

The repair's shape is fixed by reconciliation audit; the repoint is not
landed. What the residue closure and the M4 interface consume is the
finite-depth affine-collapse package: the depth-`i` affine identity with
its sign-linear window constant `C_i` (linear in `c`, hence negating
under the twin) and the label transport that carries residue alphabets
across it. The `depends_on` entry
[[wall/wallb/d4_d5/L204_exclusion_ledger/_index|L204]] is decorative — no
proof site on this row consumes its false compound-member price, so this
row does not inherit that defect. The successor filing that carries the
package, [[wall/wallb/d4_d5/L560_affine_collapse_repair/_index|L560]], is
refuted as stated on its clause (iv) bijection-identity sub-clause, not
on the finite-depth clause this row needs — and a refuted row cannot
supply a repoint. The corrected successor,
[[wall/wallb/d4_d5/L571_affine_collapse_repair/_index|L571]], carries the
package with that one clause narrowed and stands author-recorded at
tier 0, unverified; the repoint is deliberately not applied to this row
until L571 has survived independent whole-statement verification, and a
fresh whole-row verification of this row must then be graded before
`standing: stale` lifts. Terminal until the corrected supply chain is
verified whole: the cards and ledger state the truth, and the remaining
chain is named.

**Source-fence pricing.** An abstract-level literature check corroborated
the reconstruction against the paper's stated theorem and mechanism; the
source fence survives that corroboration because a line-by-line audit
remains un-claimed.

## Roadmap

- [ ] Re-establish the invalidated dependency chain before any new
  citation or verification claim. The reconciled supply is the
  finite-depth affine-collapse package; its first successor filing
  (L560) is refuted as stated, and the corrected successor
  [[wall/wallb/d4_d5/L571_affine_collapse_repair/_index|L571]] is
  filed at tier 0. Remaining: L571 survives independent whole-statement
  verification, the repoint is applied, and a fresh whole-row
  verification is graded — only then does `standing: stale` lift.
- [x] Proved: the reconstruction M1-M5 with its exact facts (the
  one-odd-class identity, the level-18 census with all six tables
  identical, E[a] = 2, the conjugation identity) and the two-leg
  verdict -- fuel inversion at q = 5, sigma-blindness at mechanism
  level for the reconstruction.
- [x] Evidence green: every machine fact re-checked in integer or
  Fraction arithmetic; the census counts a theorem at every level
  via the one-odd-class identity.
- [x] Source fence carried on-row: the classification binds to the
  reconstruction, not the published text; corroborated at abstract
  level by prior verification without claiming a line-by-line
  audit.
- [ ]
  [[wall/wallb/d4_d5/L302_tao_mechanism/doors/sigma_variant_refinement/_index|sigma_variant_refinement]]
  open: whether the full argument's exceptional-set structure (value barriers,
  f(N)-thresholds, fine 3-adic offset statistics) admits a sigma-variant
  refinement -- undecided by mechanism-level blindness.
- [ ] Tier 0: author-recorded on this tree; the prior dual-verifier
  provenance is recorded but confers no tier here.

**Next:**

1. Push the sigma-variant question where the door points: a
   candidate must read order-coupled value data outside the
   cylinder + v_2 + |n| grammar and survive the affine collapse
   (L249); constructing one or proving none exists closes the door.
2. A line-by-line audit of the published argument would bind the
   classification to the paper and retire the source fence -- not
   claimed today, deliberately.
3. Independent fresh-context verification on this tree to re-earn
   the tier.
