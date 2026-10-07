---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/succinct_witness_form
desc: |
  Closed (refuted): dead by shape; once an exact polynomial-time L568
  window/floor family is pinned, a violating offset is NP-verifiable
  without walking and its count is #P, while the bound is emptiness of
  that counterexample language. Primary brick: the shape barrier on the
  L566 compass lead -- the typing is shape-determined and transfers
  nothing. Secondary bricks: the live MISSING object pins no
  family/floor predicate, and the proposed maximal-run counting
  collapse is false at D = 5, 13, 7153.
tags: []
sources: []
research_state: closed
review_status: unreviewed
created: 2026-07-30T03:48:00Z
updated: 2026-10-07T20:48:59Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/succinct_witness_form

[[research/g2_divergence/coset_minimum_reduction_l568/leads/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/succinct_witness_form/evidence/_index|evidence/]]: Exact obstruction-confirming probe for the succinct-witness
costume at D = 5, 13, 7153: no-walk/walk agreement at every
offset and cyclic window, witness-count correctness, run-closer
census correctness, and refutation of the proposed equality
between those two distinct counts.  Exit 0 confirms every check.

***

**Status: dead.**  The complexity costume is exact only as a conditional
statement schema and opens no quantitative instrument; the
[[research/g2_divergence/carry_four_gap_reduction_l566/leads/complexity_transfer_ledger/shape_barrier|shape barrier]]
proves the deadness is structural, not an accident of this floor or encoding.

**The schema.**  Fix an explicitly encoded, polynomial-time predicate
\(\mathcal P\) for L568 window instances
\(x=(D,b,s,\ell,F;\text{provenance})\), with \(D\) odd,
\(s,\ell<D\), and the provenance pinning
\(D=|2^A-3^K|\), the sign/index anchor
\(b\in\{\pm3^\beta D_{\rm prev}^{-1}\langle2\rangle\}\), the
wall-relevant window, and its proposed floor.  Define
\[
 R(x,j)\iff 0\le j<\ell\quad\hbox{and}\quad
 \langle b2^{-(s+j)}\rangle_D<F.
\]
Then \(R\) is polynomial-time decidable by modular inversion and
square-and-multiply, with \(O(\log D)\)-bit witness \(j\);
\(V_{\mathcal P}=\{x:\mathcal P(x)\land\exists j\,R(x,j)\}\) lies in NP and
its witness count lies in #P.  The windowed-minimum fragment for
\(\mathcal P\) is equivalent, in both directions, to
\(V_{\mathcal P}=\varnothing\).

**Implication direction and yield.**  Conditional equivalence to the pinned
finite-window fragment.  The complexity memberships \(V\in\mathrm{NP}\) and
\(\#V\in\#\mathrm P\) are strictly weaker: they hold whether or not the bound
is true.  The emptiness assertion is a \(\Pi^0_1\)-shaped mathematical
sentence about one fixed NP language, not a decision problem “in coNP.”
The borrow-machine orbit identity and visitation equivalence are already
carried by
[[research/g2_divergence/coset_minimum_reduction_l568/leads/division_automaton_quiet_window/_index|division_automaton_quiet_window]];
the dlog relocation is already carried by
[[research/g2_divergence/coset_minimum_reduction_l568/leads/dlog_avoidance_count/_index|dlog_avoidance_count]].
The only new positive increment is the no-walk verifier and its complexity
typing.

**The shape obstruction (primary brick).**  The equivalence is an instance of
the \(\Pi_1\) normal form: every \(\Pi_1\) sentence with a coNP matrix — of
any subject matter — is equivalent to emptiness of an NP language by the same
one-line construction, and the construction and its correctness proof never
read the fragment.  The typing is therefore universal, truth-value blind, and
transfer-free, and hardness of the counterexample language is *polarized*: it
would refute the fragment, never prove it.  The theorem, the executable kill
(the same typing erected over unrelated true and false \(\Pi_1\) sentences and
at floors straddling the coset minimum), and the two surviving slots with
what each requires are filed on the
[[research/g2_divergence/carry_four_gap_reduction_l566/leads/complexity_transfer_ledger/shape_barrier|shape barrier]]
page of the compass lead.

**Encoding obstruction.**  Binary exponents \(A,K\) alone do not make
construction of \(2^A,3^K\) polynomial in input length.  A sound core encoding
must include \(D\) and section data explicitly and pad the exponents (for
example unary \(A,K\)); that repairs the S-unit and anchor checks.  It does not
repair the live-fragment bridge: L568's scope-fence door says the
full-period-to-windowed passage is unwritten, and L568 leaves the windowed bound
its missing object (it does not assert that any windowed minimum grows), naming
no fixed floor function.  “Recursively generated” does not itself supply a
polynomial-time recognizable promise.  Quantifying over arbitrary S-unit
windows/floors would be a stronger and generally false substitute.

**Counting obstruction.**  Accepted witnesses count every section state below
the floor.  L568's maximal-run census instead counts the run-closing **odd**
states \(y\) with \(2y<D\).  At the half-section floor the exact probe gives
\[
\begin{array}{c|rrrr}
 (D,\text{coset})&(5,+)&(13,+)&(7153,+)&(7153,-)\\
 \hline
 \#\text{small states}&2&6&862&843\\
 \#\text{maximal zero-runs}&1&3&421&421.
\end{array}
\]
Thus the proposed extra census equality is false, and the gap has a reason:
the unique borrow-predecessor of \(y\) is \(2y\) when \(2y<D\) (else
\(2y-D\)), and \(e\mapsto e/2\) is a bijection from the even states onto the
states below \(D/2\) — so the half-floor witness count is the number of even
states while the run census counts odd states below \(D/2\); their difference
is the number of even states below \(D/2\) (1, 3, 441, 422 on the toy cases).
The corrected small-representative count is exactly the dlog_avoidance_count
lead's count and creates no new bridge.

**Lens and sign-site.**  Completion pair
\(\mathbb R\times\mathbb Z_2\), through L568's zero-run dictionary.  The \(+1\)
enters through \(D=|2^A-3^K|\) and the odd section update's \(+D\); the verifier
reads the sign-dependent least positive section representative, not the
quotient rotation.  At \(D=7153\) the plus/negated half-section counts are
862/843, so the predicate sees the split.  The NP proof itself is nevertheless
identical at both signs and supplies no sign-specific repulsion.

**Kill tests.**  Covariance fires against treating complexity membership as
sign leverage; the creature test is inapplicable to the tautological bridge
but blocks calling it a divergence instrument; rename-of-live-lane fires on
the visitation and dlog components, leaving only verifier engineering.

**Brick and reopening.**  Brick, primary: dead by shape — the typing is
shape-determined and transfer-free, so no repair of the promise, floor, or
encoding reopens this approach.  Bricks, secondary: the live window/floor promise
is unpinned, and the proposed run-census bridge is false.  Reopening is only
by leaving the instance-side emptiness slot entirely: either the
search/totality typing with its named requirement met (a polynomial
total-stopping-time bound — TFNP membership asserts convergence AND that
bound), or the proof-side slot with its three obligations (a named family
containing the fragment, a certificate class sound over it whose soundness
reads the \(+D\) sign-site, and class-level completeness for that class over
that family).  Pinning \(\mathcal P\) and a floor law repairs the encoding gap
but does not reopen; restating emptiness or reclassifying the counterexample
verifier does not reopen.
