---
name: theory/g2_divergence/L548_pointwise_strata_floor_repair
desc: |
  L548 (repaired pointwise-strata floor package): signed periodic
  tails and block tails obey exact min-representative floors with
  the any-alphabet exception classified as precisely the realized
  cycles; on the plus map, expanding-tail transport removes that
  exception and yields the DIV run-fraction fence; on the f=1
  no-11 stratum the pointwise kernel is exactly a coset-segment
  minimum at power-of-three ladder conductors. Map: signed odd
  Syracuse maps, with K-TAIL/DIV/F1 specialized to 3n+1.
tags: []
sources: []
id: L548
statement: |
  Fix a sign sigma in {+1,-1}.  On positive odd integers use the
  signed odd Syracuse map
      S_sigma(x)=(3x+sigma)/2^{v_2(3x+sigma)}.
  A word w=(a_1,...,a_tau), with every a_i>=1, is followed exactly
  when these are the successive valuations.  Put
      A_w=sum_i a_i,
      c_w^sigma=sigma sum_{i=1}^tau 3^{tau-i}2^{A_{i-1}},
      Phi_w^sigma(x)=(3^tau x+c_w^sigma)/2^{A_w},
      gamma_w^sigma=c_w^sigma 2^{-A_w} in Z_3.
  Congruences involving gamma use its reduction modulo the displayed
  power of 3, and rep_M(z) is the least positive representative of
  a unit z modulo M.

  (NPT, SIGNED AND ANY-ALPHABET.)  Let P be a nonempty period of
  length p, let D_P=2^{A_P}-3^p, and let
  x_P^*=c_P^sigma/D_P.  If w has suffix P^m and a positive integer y
  satisfies y == gamma_w^sigma (mod 3^{pm}), then exactly one of the
  following alternatives applies:
    (E) y=x_P^* is a positive integer; or
    (F) y is not x_P^* and
        y >= (3^{pm}-|c_P^sigma|)/|D_P|.
  The right side may be nonpositive, in which case (F) is vacuous.
  Moreover x_P^* is a positive integer if and only if P is the exact
  exponent word of a realized positive S_sigma-cycle.  This
  equivalence holds for both signs and every exponent alphabet.

  (FINITE CENSUS, SEPARATED FROM THE CLASSIFICATION.)  Exhausting all
  odd candidate cycle minima below 2,000,000 gives, for sigma=+1,
  only the cycle (1), and for sigma=-1 exactly (1), (5,7), and
  (17,25,37,55,41,61,91).  Restricting the cycle words to the
  alphabet {1,2} therefore gives values {1} for sigma=+1 and
  {1,5,7} for sigma=-1.  The last displayed minus-cycle has word
  (1,1,1,2,1,1,4), so it is admitted by (E) under the theorem's
  wider-alphabet scope rather than being erased by the finite
  {1,2} census.

  (BTF, SIGNED AND ANY-ALPHABET.)  Suppose a suffix is decomposed in
  time order as Q=R_1...R_s, where R_i=P_i^{m_i}.  Put
      N_k=sum_{i>=k}|P_i|m_i,
      F_k=sum_{i>k}A_{P_i}m_i,
      W_k=(Phi_{R_s}^sigma o ... o Phi_{R_{k+1}}^sigma)(x_{P_k}^*),
      V_k=|D_{P_k}|2^{F_k}, and U_k=V_k W_k.
  Then U_k is an integer.  For every positive integer
  y == gamma_w^sigma (mod 3^{N_k}),
      V_k y == U_k (mod 3^{N_k});
  hence, if V_k y is not U_k,
      y >= (3^{N_k}-|U_k|)/V_k.
  If y is an actual follower's end value, equality holds exactly
  when the actual value entering the k-th run is x_{P_k}^*; in that
  case (E) says that the run rides a realized cycle.  The quantities
  V_k,U_k do not depend on m_k: repetition of the pivot run is free
  except in the modulus 3^{N_k}.

  (K-TAIL, PLUS MAP, EXPANDING HYPOTHESIS LOAD-BEARING.)  Now set
  sigma=+1.  Let P have length ell, budget alpha, and carry c_P, and
  assume P is EXPANDING:
      v=3^ell-2^alpha>0.
  Let an actual positive-integer follower have word q P^k u, where u
  has length t, budget A_u, and carry c_u.  If x_mid is the actual
  value after P^k and before u, y is the end value, and
  Lambda=ell k+t, then
      W=v2^{A_u}y+3^t c_P-vc_u
       =3^t(vx_mid+c_P)
  is a positive multiple of 3^Lambda.  Consequently
      y >= (3^Lambda-3^t c_P+v c_u)/(v2^{A_u}).
  In particular the congruence exception cannot occur below an
  expanding run.  The contracting period P=(2) is outside this
  clause: y=1 follows (2)^m and realizes NPT alternative (E) at
  every m.

  (COROLLARY DIV.)  Let x_0 lie on a divergent positive plus-map
  orbit, let its n-letter prefix w_n=qP^ku be as above, and write
  A_q for q's budget and x_n for the end value.  Put
      Q_w=c_w+2^{A_w}-3^n,
      epsilon_w=log_2(1+Q_w/(3^n(x_0+1)))
                +log_2(1+1/x_0),
      r_k=-log_2(1-c_P3^{-ell k}).
  Whenever 3^{ell k}>c_P,
      A_q+alpha k
      <= log_2 x_0+(log_2 3)|q|+log_2 v+epsilon_w+r_k.             (DIV)
  If every prefix is drift-subcritical at a fixed c_0, meaning
  A_i<=i log_2 3+c_0, then epsilon_w=O(log n); explicitly
  epsilon_w<=log_2(1+n2^{c_0-1})+1 for arbitrary alphabets, and the
  sharper log_2(1+n2^{c_0-2})+1 holds on {1,2}-words.  Under this
  same uniform subcriticality hypothesis, for any fixed expanding P,
  along any sequence of suffix decompositions w_n=q_nP^{k_n} with
  u empty and n tending to infinity,
      limsup ell k_n/n <= (log_2 3-1)/log_2 3.
  If alpha>=3ell/2, the right side improves to
      [(2/3)(log_2 3-1)]/[1+(2/3)(log_2 3-1)].

  (F1 IDENTITY WELD, PLUS MAP.)  Put G=(1,2), F=(2), and
  w=G^{k_1}FG^{k_2}, where k_1>=1, g=k_1+k_2,
  tau=2g+1, and A_w=3g+2.  If m(w)=rep_{3^tau}(gamma_w), then
      gamma_w+5 == 3^{2k_2+1}2^{-(3k_2+1)} (mod 3^tau),
      m(w)+5=3^{2k_2+1}M,
      M=rep_{3^{2k_1}}(2^{-(3k_2+1)}),
  and
      tau log_2 3-log_2(m(w)+5)
      =2k_1 log_2 3-log_2 M.
  The points M=rep_{3^{2k_1}}(2^{-1}8^{-k_2}) lie in the coset
  4<8> modulo 3^{2k_1}.  Hence for every finite index segment I,
      min_{k_2 in I}(m(G^{k_1}FG^{k_2})+5)/3^{2k_2+1}
      =min_{k_2 in I} rep_{3^{2k_1}}(2^{-1}8^{-k_2}).
  Thus on the f=1 stratum the pointwise end-class object is, as an
  identity and not an analogy, the corresponding coset-segment
  minimum at the power-of-three ladder conductor 3^{2k_1}.

  FENCES.  The general exception classification is a theorem; the
  2,000,000 census is only its explicitly bounded finite
  specialization.  K-TAIL and DIV require an expanding plus-map
  period.  F1 identifies an object only on f=1 and supplies no lower
  bound for its coset-segment minimum.  Nothing here closes the
  aperiodic pointwise kernel.  The source row's independent
  g=49152 falsify-tail computation is deliberately not asserted by
  this re-mint.
status: proved
tier: 0
depends_on: []
created: 2026-07-26T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/L548_pointwise_strata_floor_repair

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L548_pointwise_strata_floor_repair/_proof|_proof]]: Proof of L548: the signed affine fold and suffix pin, NPT and the
realized-cycle exception theorem, BTF, expanding K-TAIL transport,
the DIV run-fraction fence, and the F1 coset-segment identity.

[[theory/g2_divergence/L548_pointwise_strata_floor_repair/evidence/_index|evidence/]]: Fresh exact-arithmetic checks for L548: signed NPT/BTF floors,
fixed-point exceptions and bounded cycle census, expanding K-TAIL
transport, DIV bookkeeping, and the f=1 coset identity.

***

**Significance.** The periodic-tail and block-tail pieces of the 3-adic
pointwise kernel now have standalone floors rather than source-registry names.
The load-bearing wording repairs are inside the proposition: the
any-alphabet exception is every realized cycle, not an unbounded reading of a
finite \(\{1,2\}\) census, and K-TAIL explicitly quantifies only over
expanding periods.  The F1 formula identifies the \(f=1\) pointwise
end-class object exactly with a coset-segment minimum at its own
power-of-three ladder conductor \(3^{2k_1}\).  It does not identify that
object with a coset minimum at an S-unit conductor: for \(k_1\ge1\),
\(3^{2k_1}\) is never of the form \(|2^A-3^K|\) (a \(K\ge1\) match would
force \(3\mid2^A\); a \(K=0\) match gives \(2^A=1+9^{k_1}\equiv2\pmod 8\),
forcing \(A=1\)), and \(\langle8\rangle\) has index 3 in
\(\langle2\rangle\).  No weld to an S-unit coset family is asserted here.

**F1 and the coset-segment floor.**  Specializing
[[theory/g2_divergence/L561_coset_segment_dichotomy/_index|L561]] to \(n=2k_1\)
makes its \(M_n(k)\) the same object as F1's minimand
\(\operatorname{rep}_{3^{2k_1}}(2^{-1}8^{-k_2})\) — the same expression, not an
analogous one.  L561 then settles the complete-period case outright: the
minimum over a full period of \(k_2\) is the constant \(4\), attained uniquely
at \(k_2\equiv-1\pmod{2\cdot3^{2k_1-2}}\), independently of the conductor.  So
a conductor-growing lower bound for the F1 end-class object **cannot be a
complete-period statement**, and the finite index segments \(I\) that F1
displays are the only place such a bound could live.  This corroborates the
gap F1 already declares — F1 "identifies an object only on \(f=1\) and
supplies no lower bound for its coset-segment minimum" — and closes no door:
L561 gives no bound, in either direction, on any proper segment.  L548's
standing is unchanged by this citation.

**Sign-site.** NPT and BTF are sign-blind after replacing the carry correction
by its absolute value; the sign enters their pinch entirely through the
exception set.  For the plus map an expanding period has
\(v=3^\ell-2^\alpha>0\) and \(c_P>0\), so
\(v x_{\rm mid}+c_P\) is strictly positive and K-TAIL's divisible quantity
cannot vanish.  The \(+1\) is exactly what makes every carry term in \(c_P\)
positive.  On the minus map the carry changes sign and the exception is
inhabited, for example by the \((5,7)\) and 17-cycle families.  An argument
omitting this positivity would be sign-blind and would falsely include the
contracting plus-map word \((2)^m\) at \(y=1\).

**Wall placement.**  The exception-structure placement of the sign is the
shape two wall strata independently ruled a sign-consuming statement must
take.  The door-4 measure instrument's disposition —
[[theory/wall/wallb/d4_d5/L205_terras_instrument/_index|L205 proves its
word-defined exceptional budgets carry no sign content, so a sign-consuming
measure statement must put sign-variant content into the exceptional-set
structure itself]] — is what NPT and BTF realize: the floors are sign-blind
after the absolute-value carry repair, and every sign-variant fact lives in
the realized-cycle exception inventory that the bounded census splits by
sign (\(\{1\}\) on plus against \((1)\), \((5,7)\), \((17,\dots,91)\) on
minus).  That inventory joins word and value, exactly the coupled read
[[theory/wall/wallk/L273_anchored_census_transport/_index|L273's blindness
corollary leaves open to sign-variance — uncoupled census reads transport
to the mirror map with equal soundness and prove no sign-variant orbit
statement]], so this row keeps the census stratum's discipline by declaring
its coupled read rather than surviving transport.  Navigation only: neither
wall row is consumed by the proof, and this row's standing is unchanged by
the placement.

**Standing and provenance.** Proved by the self-contained argument in
`_proof.md`, with fresh finite evidence under `evidence/`.  Author-recorded
(tier 0): that proof and `evidence/main.py`, a fresh implementation of all
finite checks, are the warrant on this page.  The independent fresh-context
adversarial pass described below left in this tree only its adopted harness
and the commissioning filing's disposition note under `evidence/verify/`;
the reviewer's report and a grade by a separate grader are retained nowhere,
so the pass confers no tier.  At a9fa24a6a the card read tier 1 on that
description alone.  The proposition repairs and re-authors a source-registry
row whose prior audit is not carried into this corpus: that row's warrant
lives OUTSIDE the tree, and this filing does not spend it.  The proof below
derives the quantified algebra from the displayed map convention.

**Scope decisions.** The repaired pointwise package carries NPT, the
both-sign any-alphabet exception theorem, the scoped finite census, BTF,
expanding K-TAIL, DIV, and F1.  It deliberately does not carry the source
row's separate \(g=49152\) falsify-tail closure: no fresh 49,152-point
recomputation was performed for this filing, and that computation is not
needed by NPT, BTF, K-TAIL, DIV, or F1.  The omission is explicit rather than a silent
loss.  F1 remains restricted to one defect block; the aperiodic diagonal and
the coset-minimum lower bound remain open.

**The described review.**  The commissioning manager graded the
contract-complete report of an isolated fresh-context verifier against the
entire NPT/BTF/K-TAIL/DIV/F1 row frozen at subject revision
`ad19553d879e3e6fa09c922a75dd2da959ef9a69`, a revision outside this
repository's history whose reviewed pages are preserved under
`evidence/assets/frozen_subject_ad19553d/`.  The verifier was charged to
refute the signed and any-alphabet quantifiers, exception classification,
finite-census boundary, expanding-period scope, conductor fence, and every
consequence sentence.  Its strongest attack exhibited a failure of the
neighboring unrepaired signed-floor formula and then swept the pinned
absolute-value repair by disjoint end-first pullback, independent cycle
census, pivot-multiplicity variation, exact integer DIV/F1 checks, and
eight convicting mutants; the pinned row survived.  The dependency audit
found no consumed premises, so that grade was applied before L557's, whose
sole consumed premise is this row's Corollary DIV.  The commissioner's
verdict was **refutation-failed / contract met**.  What the tree retains of
this pass is the adopted independent harness, with its `--falsify` mutation
mode, and the disposition note beside it at
[[theory/g2_divergence/L548_pointwise_strata_floor_repair/evidence/verify/_index|evidence/verify]];
the verifier's report is not retained, and the grade is the commissioning
filing's own rather than a separate fresh-context grader's, so the record
the tier law counts is absent and the row stands author-recorded.

## Roadmap

- [x] The two dropped scope qualifiers are restored in the statement.
- [x] The signed floors, exception theorem, transport, DIV fence, and F1
  identity have a self-contained proof and fresh finite evidence.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report of an
  independent fresh-context refutation review naming its subject revision,
  paths and verdict, graded by a separate grader. The review described above
  under **The described review**, which the whole row survived at subject
  revision ad19553d, left only its adopted harness and the disposition note
  under `evidence/verify/`.

**Next:**

1. Attack the earliest unsupported implication in the proof, especially BTF's
   equality interpretation and DIV's order of asymptotic quantifiers.
2. A weld to an S-unit-conductor coset family would need a
   conductor-transport step from \(3^{2k_1}\) or an index-3 descent from
   \(\langle8\rangle\) to \(\langle2\rangle\); neither exists in this
   corpus, so no consumer discharge rides this identity as it stands.
3. Composition along the chain (L343 → L533 → L534, L547,
   this row → L557): killer design on the CARRY face should couple to the
   realized-cycle exception inventory — where the sign already lives on
   this proved row (tier 0; at a9fa24a6a it read tier 1) — rather than
   re-attempt the word-defined budgets the wall has priced dead (the
   wall-placement paragraph above carries both edges).
