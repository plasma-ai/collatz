---
name: theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence/verify/fixed_proof_review/review
title: L411 whole-statement fixed-proof examination
desc: "Complete independent L411 whole-statement review of 2026-10-21: refutation-failed."
created: 2026-10-22T05:30:41Z
updated: 2026-10-22T05:32:47Z
---

# L411 whole-statement fixed-proof examination

## Subject and verdict

**Verdict: refutation-failed.** The supplied proof survives the attacks below
on every mathematical clause of the frozen L411 statement. The universal
conclusions rest on the mathematical derivations, not on the finite checks.
The prescribed full-grid invocation has a reproducibility defect, resolved for
this examination by forwarding the author's explicit full-mode option. The
Halbeisen–Hungerbuhler / Knight comparison remains unpaid; this examination
does not warrant a literature-fidelity, equivalence, or novelty claim.

**Reviewer:** independent surveyor, configured model gpt-6-astra. The examination
began in a fresh context that had neither authored nor collaborated on this
subject. Its only mathematical inputs were the commissioned frozen extraction.
These are facts for the separately commissioned grader to assess. This report
awards no tier and does not grade its own independence.
The project mathematics and keeper artifacts are credited to Plasma AI;
reviewer attribution is by role and disclosed model.

**Subject date and scope:** the extraction was frozen on 2026-10-21; the
examination and dependency reading occurred on 2026-10-21 UTC. The subject is
the complete L411 statement, including its conventions, ENGINE at every
factorization, all admitted Christoffel slopes and positive exponents, both
offsets, and the rotation/integer-cycle consequence, together with the supplied
fixed proof. This is a new fixed-proof examination, not a second review cycle
or an audit of an earlier report.

The accompanying delivery package preserves the following exact texts. The
original paths identify the mathematical sources; the subject/ paths identify
the snapshots actually read. No original card or proof was extracted by this
reviewer.

| Snapshot in the delivery package | Original repository-relative subject |
| --- | --- |
| subject/statement.md | wiki/theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/_index.md, complete statement field |
| subject/proof.md | wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/positive_block_cones/_index.md, supplied proof-body extraction |
| subject/grid_scope.md | wiki/theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence/_index.md, supplied evidence scope |
| subject/cone_scope.md | wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/positive_block_cones/evidence/_index.md, supplied evidence scope |
| subject/grid.py | wiki/theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence/main.py, exact complete program |
| subject/cone.py | wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/positive_block_cones/evidence/main.py, exact complete program |
| subject/dependency_statement.md | wiki/theory/g0_cycles/L1_cycle_bijection/_index.md, complete statement field |
| subject/dependency_standing.txt | wiki/standing.md, frozen L1 row only |

The omission marker is uniformly [cut]. The commission states that the two
statement fields are complete and have no omitted external convention or scope
paragraph. The snapshots and the supplied packet remained unchanged.

The independent mathematical evidence is in this report. The executable
finite leg is independent_check.py, with no nonstandard dependencies or data
files. Its complete rerun is:

    python -I -S -O independent_check.py

Its precise finite domains, alternative primitive, negative controls, and
observed results are recorded below. The private handoff also retains the exact
author replay packet and invocation records; these are not an independent
mathematical warrant.

## (a) Self-contained restatement and conventions

Let \(c\in\{1,-1\}\). On integers, use the shortcut map
\[
 T_c(x)=
 \begin{cases}
 x/2,&x\text{ even},\\
 (3x+c)/2,&x\text{ odd}.
 \end{cases}
\]
The word is chronological: its first letter describes the branch taken first.
For a binary word \(w=w_0\cdots w_{N-1}\), let \(b=\sum_iw_i\) and
\[
 D(w)=2^N-3^b,\qquad
 S(w)=\sum_{i:w_i=1}2^i3^{\#\{j>i:w_j=1\}},\qquad
 \rho_c(w)=cS(w).
\]
A nonempty periodic word has \(D\ne0\). Its unique candidate initial value is
\(\rho_c(w)/D(w)\). Under the supplied convention it is an integer cycle word
exactly when \(D(w)\mid\rho_c(w)\); the actual branch/parity justification for
this criterion is included in derivation A below. Integer values are not
restricted to positive values in this statement. A periodic word need not have
minimal period.

A lower binary Christoffel word of slope \(p/q\) is
\[
 w_i=\left\lfloor\frac{(i+1)p}{p+q}\right\rfloor
       -\left\lfloor\frac{ip}{p+q}\right\rfloor,
 \quad 0\le i<p+q,
\]
with coprime nonnegative \(p,q\), not both zero. This is exactly the binary
domain of the formula: the word has \(p\) ones and \(q\) zeros. It includes
\(0/1\), the word 0, and \(1/0\), the word 1. In the proof's coordinates,
\(N=p+q,\ k=p\), so \(\gcd(N,k)=1\) and \(0\le k\le N\).

For every ordered pair \(u,v\) of these words with
\[
 |p_uq_v-p_vq_u|=1,\qquad D(u)D(v)>0,\qquad
 |D(u)D(v)|\ge2,
\]
for every \(m,n\in\mathbb Z_{\ge1}\), and for both offsets \(c\), L411 asserts
\[
 2\gcd\bigl(\rho_c(u^mv^n),D(u^mv^n)\bigr)
       \le |D(u^mv^n)|.
 \tag{L411}
\]
Consequently none of the rotations of such a word is an integer cycle word.
The gcd is taken nonnegative, so signs of its arguments do not matter.

The separate ENGINE assertion applies at every factorization \(w=ab\):
\[
 \gcd(\rho_c(w),D(w))\ \mid\
 X_c(a,b):=\rho_c(a)D(b)-\rho_c(b)D(a).
 \tag{ENGINE}
\]
It is not restricted to a factorization into the two Christoffel prototypes or
to the two-run boundary. Empty factors give \(D(\epsilon)=\rho_c(\epsilon)=0\)
and hence a zero splitting form. If ENGINE is also read for the empty full
word, it gives \(0\mid0\), true under integer divisibility. A periodic orbit
has positive period; the candidate quotient is not used for an empty orbit.
No empty-word interpretation changes the nonempty L411 conclusion.

### Clause-level findings

| Clause | Finding and coverage |
| --- | --- |
| Chronological affine formula and candidate start | Survives; derived for every nonempty binary word and both offsets in A. |
| Divisibility as integer-cycle criterion | Survives; integrality and the prescribed parity are both proved in A. No positive-integer restriction or C/T transport is inserted. |
| ENGINE at every split | Survives; A cancels only a power of 2. It covers all-zero words and empty factors as well. |
| Farey adjacency and both orientations | Survives; B derives the signed commutator and the exact relation between slope and length/ones coordinates. |
| Endpoint slopes | Survive; the floor comparison in B includes length-one words. Independent finite coverage includes both endpoints. |
| Every positive exponent | Survives; C uses positive integer composition weights and exact geometric sums with no exponent ceiling. |
| Same-sign and size hypotheses | Carried explicitly. Same sign is used in the absolute conductor sum; the product-size fence is not needed by the stronger supplied argument. |
| Both signs of the offset | Survive; changing the offset negates every numerator and candidate value, leaving the relevant gcds unchanged. |
| Gcd at most half the conductor magnitude | Survives; C gives the bound for all admitted pairs and exponents. |
| Every rotation excluded | Survives independently of the displayed inequality; A proves rotation invariance of the gcd, and C makes it a proper divisor. |

## (c) Three weakest-step rederivations

### A. Arbitrary splitting, rotation, and integer realization

Put \(A=2^{N(a)}\), \(P=3^{k(a)}\),
\(B=2^{N(b)}\), \(Q=3^{k(b)}\). Composing the specified
affine branches in chronological order gives
\[
 D(ab)=Q D(a)+A D(b),\qquad
 \rho_c(ab)=Q\rho_c(a)+A\rho_c(b).
 \tag{A1}
\]
The conductor identity follows directly by expanding \(AB-PQ\). The
numerator identity follows because a contribution from \(a\) is multiplied
by \(Q\), while each position in \(b\) is shifted by \(N(a)\).
These identities prove the affine formula by induction on word length,
without induction on an orbit's termination.

For a nonempty word \(D=2^N-3^b\) is odd and cannot be zero. Let
\(G=\gcd(D,\rho_c(ab))\). Subtracting two multiples in (A1) gives
\[
 D(a)\rho_c(ab)-\rho_c(a)D(ab)=-A X_c(a,b).
 \tag{A2}
\]
Thus \(G\mid A X_c(a,b)\). Since \(G\) is odd and \(A\) is a power of 2,
\(G\mid X_c(a,b)\). This proves ENGINE for every split. It never
inverts either factor's conductor, and it needs no invertibility of 3.
All-zero words therefore cause no exception. A zero splitting form is also
harmless: every integer divides zero.

There is a sign convention to keep straight. The proof writes
\[
 X=D(u)S(v)-S(u)D(v),
\]
so the statement's splitting form is \(X_c(u,v)=-cX\), not \(cX\).
That sign affects an exact commutator formula but not divisibility or its
smooth part.

Let \(w^{(j)}\) be the rotation beginning at \(w_j\), and put
\(r_j=\rho_c(w^{(j)})\). A direct separation of the first letter gives
\[
 2r_{j+1}=3^{w_j}r_j+c\,w_jD.                 \tag{A3}
\]
If the word contains a 1, then \(3\nmid D\); together with oddness of \(D\),
both multipliers 2 and 3 are units modulo \(D\). Equation (A3) therefore
preserves \(\gcd(D,r_j)\) under rotation. If the word has no 1, all \(r_j\)
are zero, and invariance holds directly. The proof's at-least-one-1 qualifier
before saying that \(D\) is prime to 6 is necessary and is present.

The integer-cycle convention also needs a parity check. Modulo 2, the
positional formula gives \(r_j\equiv w_j\pmod2\), because \(c\) and every
power of 3 are odd. If \(x_j=r_j/D\) is an integer, oddness of \(D\) gives
\(x_j\equiv w_j\pmod2\). Consequently (A3) becomes precisely the correct
integer branch of \(T_c\):
\[
 x_{j+1}=(3^{w_j}x_j+c\,w_j)/2.
\]
Starting from \(D\mid r_0\), this proves integrality, correct branch parity,
and closure through all \(N\) positions. Conversely an actual periodic orbit
satisfies the affine fixed-point equation \(D x_0=r_0\), so divisibility is
necessary. No claim about arbitrary prescribed integer itineraries, and no
C/T cycle-bijection theorem, is used.

### B. The Christoffel commutator, including the endpoints

Write \(A=N_u,\ a=k_u,\ B=N_v,\ b=k_v\), and first orient adjacency as
\(Ab-aB=1\). Put \(N=A+B,\ k=a+b\). The coordinate conversion is
\[
 N_uk_v-k_uN_v=q_up_v-p_uq_v,
\]
so the two allowed signs of the slope determinant are exactly the two
orientations under consideration.

For \(0\le t\le A\), the real prefix counts for the mediant slope and \(u\)
differ by
\[
 \frac{tk}{N}-\frac{ta}{A}=\frac{t}{AN}.
\]
This lies between zero and \(1/N<1/A\). Every nonintegral multiple of \(1/A\)
is at least \(1/A\) below the next integer, and an integral count increased
by less than one also keeps its floor. Hence the floors agree. For
\(t=A+s,\ 0\le s\le B\), the corresponding difference from
\(a+sb/B\) is
\[
 \frac{B-s}{BN},
\]
which gives the same conclusion. Thus \(uv\) is the mediant lower word.
Its length and ones count are coprime because \(Ak-aN=1\).

Compare instead with \(vu\). For \(0\le t\le B\), the difference from
\(tb/B\) is \(-t/(BN)\); for \(t=B+s\), the difference from
\(b+sa/A\) is \((s-A)/(AN)\). Coprimality of each prototype implies that
at an interior position its fractional prefix count is nonzero and at least
the reciprocal of its length. These small negative corrections cannot
cross an integer there. At the junction \(t=B\), however, the count \(b\)
is integral and is decreased by \(1/N\), so its floor decreases by one.
At the initial and final endpoints the difference is zero.

Therefore \(uv\) and \(vu\) have identical prefix counts except at \(B\).
They differ at precisely positions \(B-1,B\), as 01 in \(uv\) versus 10
in \(vu\). There are exactly \(a\) ones after the exchanged 1.
Earlier ones have the same total number of later ones in both words, so
their contributions to \(S\) do not change. It follows that
\[
 S(uv)-S(vu)=3^a(2^B-2^{B-1})=3^a2^{B-1}.
\]
By (A1) this difference is \(D(u)S(v)-S(u)D(v)\). Thus
\[
 X=3^{k_u}2^{N_v-1}\quad\text{if }N_uk_v-k_uN_v=1,
\]
and interchanging the prototypes gives
\[
 X=-3^{k_v}2^{N_u-1}\quad\text{if }N_uk_v-k_uN_v=-1.
 \tag{B1}
\]
Both are nonzero signed products of powers of 2 and 3.

No interior position exists when a prototype has length one, so the
interior-fraction argument omits nothing at either endpoint slope. The
identities apply to the words 0 and 1 without extending their parameter
range by a limit.

### C. Integer weights and all positive exponents

Repeated use of (A1), on the actual concatenation
\(w=B_1\cdots B_r\), gives
\[
 (D(w),S(w))=\sum_{j=1}^r
 2^{\sum_{h<j}N(B_h)}3^{\sum_{h>j}k(B_h)}
 (D(B_j),S(B_j)).                              \tag{C1}
\]
Every coefficient is a positive integer. If each block is either \(u\) or
\(v\), and each occurs, their aggregated coefficients \(C_u,C_v\) are
positive integers, and
\[
 D=D_uC_u+D_vC_v,\qquad S=S_uC_u+S_vC_v.
\]
The two minors are
\[
 D_uS-S_uD=XC_v,\qquad D_vS-S_vD=-XC_u.         \tag{C2}
\]
An adjacent pair cannot consist of two all-zero words; the complete mixed
word therefore contains a 1. Its gcd \(G=\gcd(D,S)\) is prime to 6.
By (B1), \(G\) is also prime to \(X\). Equation (C2) forces
\(G\mid C_u\) and \(G\mid C_v\). Write \(C_u=Gr,\ C_v=Gs\)
with positive integers \(r,s\).

Now the same-sign assumption is used, exactly once:
\[
 \frac{|D|}{G}=|D_u|r+|D_v|s
       \ge |D_u|+|D_v|\ge2.                   \tag{C3}
\]
This proves L411 for every actual mixed word over the two prototypes and
therefore for every \(u^mv^n\) with \(m,n\ge1\). There is no finite
inventory or bound on the exponents. The extra product-size hypothesis is
not consumed: the supplied argument also covers the same-sign adjacent pairs
with product magnitude one. This is a scope observation about the argument,
not an enlargement of the commissioned conclusion.

The more general two-column step used in the supplied proof is valid as
well. From (C2), \(G\mid X\gcd(C_u,C_v)\). Removing the powers of 2 and 3
from \(X\) is legal because \(G\) is prime to 6. If the remaining positive
integer is \(H\) and \(h=\gcd(C_u,C_v)\), then \(G\mid Hh\).
Together with \(|D|\ge(|D_u|+|D_v|)h\), this gives the displayed ratio
bound. No inverse of \(D_u,D_v\), or a nonunit part of \(X\) is taken.

For the supplied two-run specialization, let \(A=2^{N_u}\), \(P=3^{k_u}\).
The quotient
\[
 Q_u=\frac{A^m-P^m}{A-P}
     =\sum_{j=0}^{m-1}A^jP^{m-1-j}
\]
is a positive integer even when \(D_u=A-P<0\). Define \(Q_v\) similarly.
The exact weights are \(C_u=3^{nk_v}Q_u\) and
\(C_v=2^{mN_u}Q_v\). Cancelling only powers of 2 and 3 gives
\(G\mid Q_u,Q_v\). Therefore
\[
 |D|
 =3^{nk_v}|D_u|Q_u+2^{mN_u}|D_v|Q_v
 \ge (3^{nk_v}+2^{mN_u})G\ge3G.
 \tag{C4}
\]
This confirms the stronger two-run inequality actually displayed in the
fixed proof. It is not needed to replace L411's half-bound.

Finally \(\rho_{-1}=-S\), so all the gcd arguments hold for both offsets.
By (C3), \(G<|D|\); by A, every rotation has this same gcd and hence fails
the divisibility criterion for an integer cycle. This verifies the
consequence independently of any convention change to the unshortened map.

## (d) Attacks, exact witnesses, and outcomes

### Shared factors of unbounded size

The strongest algebraic attack targeted a possible loss of control when the
two repetition factors share a large divisor. Take the admitted endpoint
pair \(u=0,\ v=001\), with \(D_u=1,\ D_v=5\); the slopes are \(0/1,1/2\),
adjacent with the required same sign and product magnitude five.

For \(n\ge2\), put \(Q=(8^n-3^n)/5\). Its geometric-sum expression makes it
an odd positive integer, prime to 3, tending to infinity. There is a positive
\(m\) such that \(2^m\equiv1\pmod Q\): multiplication by 2 permutes the
finitely many invertible residues, or equivalently a repetition among its
powers can be cancelled. For this choice,
\[
 D=3^n(2^m-1)+5\cdot2^mQ,\qquad S=4\cdot2^mQ.
\]
Since \(D\) is odd, \(\gcd(D,4\cdot2^m)=1\), and \(Q\mid D\). Consequently
\[
 \gcd(D,S)=Q.
\]
Thus the actual gcd can be arbitrarily large inside the stated hypotheses.
Any shortcut replacing the weight argument with “the commutator is smooth,
so the whole gcd is one” would be false.

This attack does not defeat the supplied argument. Its same-sign identity
retains the exact relative size:
\[
 |D|/G=3^n(2^m-1)/Q+5\cdot2^m.
\]
Both terms are positive integers, and this is larger than the required two.
The cancellation can be large without making the candidate integral.

An exact retained instance is \(m=10,n=2\):
\[
 Q=11,\quad D=65527,\quad S=45056,\quad G=11,\quad |D|/G=5957.
\]
The aggregated weights are \(C_u=9207=11\cdot837\) and
\(C_v=11264=11\cdot1024\). At the grouped split \(0^{10}\mid(001)^2\),
the two factor conductors are 1023 and 55, both divisible by 11. Thus this
also attacks an illicit inverse of a factor conductor in ENGINE; A2 uses
only the unit \(2^{10}\) and remains valid. The independent cyclic-system
checker reproduces this instance and every rotation denominator for both
offsets.

### Boundary and convention attacks

- **An illicit factor of 3 cancellation.** For \(w=00\),
  \(D=3,\rho_c=0,G=3\). The conductor is not prime to 6. The frozen proof
  explicitly restricts that assertion to words containing a 1. ENGINE still
  holds here because every splitting form is zero, and A2 proves it without
  using a factor of 3. No missing all-zero exception remains.
- **Cancellation between opposite signs.** For \(u=01,v=1\),
  \(D_u=1,D_v=-1,S_u=2,S_v=1,X=3\). The actual word \(011\) has
  \(D=-1,S=10,G=1\) and coefficients \(C_u=3,C_v=4\). The absolute sum
  that would be seven becomes a difference of magnitude one. Its plus-offset
  cycle is \((-10,-5,-7)\); the minus-offset cycle is its negation.
  This refutes an unconditional same-sign-free version of the two-column
  argument. It is not a counterexample to L411: both the same-sign condition
  and the product-size condition fail.
- **A missing occurrence.** Keep the admitted pair \(0,001\), but take
  \(m=1,n=0\). The resulting word 0 has \(D=1,\rho_c=0,G=1\), and the
  half-bound fails. All pair hypotheses hold; the positive-exponent
  hypothesis does not. The actual proof retains both positive coefficients.
- **Rational instead of integral coefficients.** The column of word 10 is
  \((D,S)=(1,1)=\tfrac12(1,0)+\tfrac12(1,2)\), using prototypes 0 and 01.
  Both prototype conductors are positive and the determinant is smooth,
  but the target word is integral. This defeats a real-cone or
  rational-coefficient replacement of the integer-weight step. It does not
  defeat (C1), whose coefficients are actual positive integers. This control
  concerns the intermediate general two-column argument, not an admitted
  L411 pair with the product fence.
- **Endpoint and orientation errors.** The independent checker includes both
  endpoint words and both orders of every short adjacent pair. The exact
  commutator for \(u=0,v=001\) is \(+4\), whereas the plus-offset ENGINE
  form is \(-4\). Reversing the sign in the commutator control is detected.
  The valid endpoint words \(0\,001=0001\) and
  \(0111\,1=01111\) have respectively
  \((D,S,G)=(13,8,1)\) and \((-49,130,1)\); neither conductor sign was
  silently removed.
- **Periodic rational solutions mistaken for integer itineraries.** The
  simultaneous cyclic-system calculation checks actual branch equations,
  all rotation denominators, and parity at every integral solution. The
  symbolic mod-2 argument in A supplies the universal implication. Neither
  this attack nor the finite checks found an exceptional rotation.

The displayed many-type refinement extension is not required beyond the
one-hot coefficient pairs for actual \(u,v\) blocks. Its substitution into
(C1), with nonnegative integer refinement coefficients and both aggregate
weights positive, is algebraically consistent. No unrestricted extraction
theorem, classification of all integral words, mixed-return conjugacy theorem,
or global cycle-exclusion conclusion is warranted by this examination.
Those are not additional commissioned claims.

## Computation provenance and reproduction

All numerical checks used exact integer or rational arithmetic, one mathematical
process at a time, through the commissioned memory wrapper and priority.
The observed Python version was 3.14.6. Identity checks were made before
execution; every own interpreter used isolated mode with site initialization
disabled. The author launcher reconstructed only the manifest's frozen runtime
closure; those modules were not read as mathematical source.

### Author evidence: observed scope, not an independent warrant

All five initial author invocations exited zero. The exact invocation records,
stdout, stderr, Python version, elapsed times, and input identities are retained
in author_runs.json in the private handoff. The author programs and all
replay inputs are retained in author_packet/; readable copies of the two
programs are also in subject/.

| Invocation after the launcher/scratch arguments | Observed coverage |
| --- | --- |
| grid --quick | 4,176 signed cases; p at most 13, q at most 8, exponents at most 3 |
| grid, with no mode flag | The same 4,176 quick cases |
| grid --full | 20,480 signed cases; p at most 21, q at most 13, exponents at most 4 |
| cone --quick | 43 oriented floor pairs, 4,332 mixed-label cases, 608 two-run cases; 510 general-prototype cases, 216 strict consumers; 1,242 mixed-return rows |
| cone, with no mode flag | 159 oriented floor pairs, 17,442 mixed-label cases, 2,448 two-run cases; 11,214 general-prototype cases, 3,276 strict consumers; 1,242 mixed-return rows |

Each cone invocation reported all 14 named checks passing. These are the
program's counters, not counts of independent probabilistic observations.
The named extra controls in that program do not enlarge L411's theorem scope.

**Reproducibility finding:** the commission's instruction to omit the quick
flag for a full run is incorrect for grid. The exact grid program tests for
an explicit --full option; the unchanged launcher forwards it successfully.
No file was repaired. The no-flag run is not recorded as full coverage.
The preserved grid program itself announces its --full option. Its
quick-by-default behavior also differs from the default-full entry-point
convention in docs/evidence.md. This report does not certify that packaging
choice as compliant. The false coverage claim belongs to the no-flag
invocation, not to the L411 formula or its proof; no independent conclusion
rests on treating that run as full.
The discrepancy and its resolution were disclosed through the permitted
parent channel. The correct portable replay forms, from the delivery package
using a prepared Python, are:

    python -I -S author_packet/run_evidence.py --scratch runtime_replay grid --quick
    python -I -S author_packet/run_evidence.py --scratch runtime_replay grid --full
    python -I -S author_packet/run_evidence.py --scratch runtime_replay cone --quick
    python -I -S author_packet/run_evidence.py --scratch runtime_replay cone

The runtime_replay directory is generated scratch, not a retained witness.

Actual commissioned invocations additionally used nice -n 10 and the named
2 GiB wrapper; their complete arguments are in the private records. The
launcher command replaces the original repository-root examples preserved
inside the frozen scope/code.

The grid omits the endpoint slopes. The independent coverage calculation
reproduces its 232 quick and 640 full ordered eligible pairs, hence the
4,176 and 20,480 signed cases. Its quick cases contain 1,900 distinct words
and only 856 distinct rotation classes; both signs and many orderings test the
same gcd information. The product-size rejection branch is unused on both
of these finite grids. No statistical confidence or universal claim is
inferred from these repetitions.

### Independent finite leg

The author's numerator computations use a forward affine composition and a
direct positional sum. The independent leg instead constructs and exactly
eliminates the simultaneous cyclic system
\[
 2x_{i+1}-3^{w_i}x_i=cw_i,\qquad i\bmod N.
\]
Its coefficient determinant is
\((-1)^{N-1}D\); the sign follows by expanding the two nonzero permutation
terms (and the length-one equation is checked directly). The program obtains
the determinant from Gaussian elimination and the numerator from \(Dx_0\),
then checks the branch equations. It does not import author code, multiply
chronological affine matrices, or sum positional numerator terms.

For short Christoffel words, it enumerates all binary words and selects them
by the integer prefix inequalities
\[
 N\,\#\{\text{ones in first }t\}\le tk
 <N\bigl(\#\{\text{ones in first }t\}+1\bigr).
\]
For the larger grid's coverage counts, it solves
\(p_2=(p_1q_2-\delta)/q_1\), \(\delta=\pm1\), rather than searching a
Cartesian product of two slope lists. A residue-wrap construction supplies
words for its distinct-word and rotation counts.

These routes address concrete failure modes: chronological numerator-index
errors are not shared by the cyclic equations, and a missed adjacent-pair
enumeration boundary is tested by a different generation direction. They
still share the mathematical specification and are not separate review
cycles. Their agreement alone supplies no infinite-family proof.

The complete independent run under optimization exited zero and checked:

- all 510 nonempty binary words of length at most 8, both offsets: 1,020
  signed systems, 8,192 splits including empty factors, 7,172 rotations,
  and branch parity for the 60 integral systems encountered;
- all 46 ordered adjacent pairs among the lower words of length at most 6,
  including both determinant signs;
- 272 signed L411 cases for eligible such pairs and exponents 1 through 2,
  including 112 cases with an endpoint prototype and 96 with negative
  conductors;
- the additional shared-factor witness \(u=0,v=001,m=10,n=2\), both offsets;
- the two grid-coverage counts and the quick distinct-word/rotation counts.

Every independent obligation uses an explicit exception on failure, not a
bare assertion. The following commands exercised each principal check family
with a concrete failing input; each returned exit 1. A control that
unexpectedly passes instead returns a distinguishable exit 2.

    python -I -S -O independent_check.py --negative-control equations
    python -I -S -O independent_check.py --negative-control engine
    python -I -S -O independent_check.py --negative-control commutator
    python -I -S -O independent_check.py --negative-control bound
    python -I -S -O independent_check.py --negative-control census

| Control | Exact failure detected |
| --- | --- |
| equations | Changing the first cyclic value for 01 from 2 to 3 violates its first branch equation. |
| engine | At split 00001 / 01 of 0000101, the correct form is -42, divisible by G=7; changing subtraction to addition gives 74, not divisible by 7. |
| commutator | The reversed sign -4 fails the exact +4 commutator for 0,001. |
| bound | Word 011 has D=-1, rho=10, G=1, so the raw half-bound is false. It is deliberately outside L411's pair hypotheses. |
| census | Omitting q2=1 produces 172 eligible quick pairs and 3,096 signed cases, not 232 and 4,176. |

The exact final-program outputs, commands, and exit codes are retained in
independent_runs.json. These outputs document execution; rerunning the
keeper, not reading its success output, is the reproduction.

As a portability check, the independent keeper and both full author programs
were also run from a separate owned scratch working directory, using only
the retained delivery files. All three exited zero with the same coverage.
Their exact commands and outputs are in portable_replay_runs.json.

**Computational limits:** the independent cyclic-system domain is finite and
does not reproduce every numerator in the author's larger grids. It supplies
an alternative arithmetic attack, while the universal proof is A–C. The
optimization test applies to the independent keeper. The author's checks
were executed through the supplied launcher; its inner optimization flag was
not separately instrumented. The author source's local theorem guards use
explicit require calls or the frozen Checker interface rather than bare
assertions. No stronger optimization-coverage claim is made here.

## (e) Dependencies and the verdict-filing reading

**Consumed corpus rows: none.** This list was derived from the actual
statement and fixed proof, including the rotation and integer-cycle
consequence. Composition and floor identities are derived from definitions;
the integer-cycle bridge is established directly in A. Basic integer
divisibility and finite geometric sums supply no undeclared corpus lemma.

L1 is declared in the commission and its complete statement was read. It
asserts the positive-integer bijection between cycles of the unshortened
3x+1 map and its shortcut. The present proof uses neither that conversion
nor the transferred odd-element or cycle-length consequences. Its
declaration is therefore not a consumed premise of this fixed proof.
No omitted load-bearing row was found.

At verdict filing, on **2026-10-21 at 11:28:24 UTC**, the reviewer read only
the commissioned frozen L1 standing row. It records L1 as proved, tier 1,
with declaration Collatz.L1.claim, and contains no stale marker. The exact
row and reading are retained in subject/dependency_standing.txt and the
private dependency_reading.json.

This is explicitly a frozen-row reading, not a live-ledger inspection. No
live ledger or other standing row was accessed. Because L1 is not consumed,
its possible later standing changes do not change this proof assessment:
the same conclusion holds whether its current grade agrees with the frozen
row, is pending, or has been withdrawn. The contract's requirement on the
standing of consumed claims is vacuous here. This does not certify the live
standing of L1 or authorize reconciliation of the original card's metadata.

## Literature comparison and source fidelity

No outside source text was supplied or read. In particular, the actual text
and proof of Halbeisen–Hungerbuhler (1997), Lemma 9, the relevant Knight
statement/proof, and any UK-2 or Rhin source/version remain unread. No
secondary source-comparison result was supplied as a premise either.

The fixed proof **avoids an external mathematical import** for the L411
conclusion: it derives the needed affine and Christoffel identities and uses
elementary integer arithmetic. There is no UK-2/Rhin invocation, quantitative
logarithmic estimate, or unproved external inequality in the consumed route.
This is a reliance finding about these supplied bytes, not a statement about
what any unread source contains.

The declared Halbeisen–Hungerbuhler / Knight comparison is **left open, not
paid**. This examination cannot warrant that L411 matches, extends, differs
from, faithfully reconstructs, or is absent from those works. A
self-contained proof does not discharge that comparison, source fidelity,
or credit debt. The report's mathematical verdict carries none of those
unread literature conclusions.

## (b) Complete canonical checklist

The following gives a verdict on each general failure mode and each named
pattern in the complete verification contract, including its
Collatz-specific item. “Not applicable” identifies an absent method, not an
unexamined statement clause.

| Failure mode or named pattern | Finding |
| --- | --- |
| Almost all quietly upgraded to all | Not applicable: no density or almost-everywhere premise is used. A–C cover arbitrary admitted words and parameters. |
| Induction presupposing termination | Absent: composition induction is on the finite syntactic length of a given word, not on termination of an integer orbit. |
| Probabilistic or averaging heuristics as proof | Not applicable: all deductions are exact identities or integer inequalities. The finite counts receive no statistical interpretation. |
| Circular use of an equivalent statement | Absent: no cycle-exclusion assumption enters the identities, gcd calculation, or same-sign sum. |
| Exceptional sets dropped from density arguments | Not applicable: there is no density argument. Endpoint and all-zero cases are treated explicitly. |
| Finite verification used beyond base cases | Absent from the assessed warrant: both scope pages describe finite checks as corroboration. The unbounded argument is A–C. |
| Relaxed or averaged system substituted for actual objects | Absent: actual concatenation weights are retained as integers. The rational-refinement control shows why a relaxation would be invalid. |
| Model-class transport instead of entailment | Not applicable: no classification or extension of an axiom/certificate model is claimed. The map convention is checked directly. |
| Infinite-family uniformity from finite instances | Absent: C3 is valid for every finite actual concatenation using both prototypes. It has no hidden family-dependent constant or bounded inventory. |
| Extremal claims in their own units | No sharpness or attained-extremum claim belongs to L411. Its dimensionless ratio G/absolute D is bounded directly in C3; the stronger displayed two-run bound is checked in C4. |
| Consequence sentences are claim surfaces | Satisfied: the no-rotation/integer-cycle consequence is separately checked through gcd invariance and actual parity realization in A. |
| Carry hypotheses used by quantified arguments | Satisfied: binary chronology, primitive floor words, either determinant sign, same-sign nonzero conductors, both positive exponents, and both offsets are carried. Integer coefficient positivity is proved from the actual word. |
| Composition inherits unproved premises | No missing premise found. A1 and B1 are derived internally; L1 is not consumed. Unrestricted refinement extraction or mixed-return classification is not inserted as a premise. |
| Reproducibility notes are claims | A real operating invocation mismatch was found and retained: no-flag grid is quick. Explicit --full through the same launcher reproduced full coverage. The independent keeper and its negative controls were executed; optimization limitations are stated above. |
| Verifier quotations are claims | Not applicable to the blind subject: original standing and prior-review text were excluded and not read. This report makes no claim about such quotations; reconciliation belongs to the grader/integrator. |
| Verdict words spelled in full | Satisfied: the overall verdict is written in full, without an ambiguous abbreviation. No tier or self-grade is asserted. |
| Certified brackets fail loudly on exhaustion | Not applicable: no numerical enclosure, limiting approximation, or capped certification routine is used. Finite domains are explicit, and the independent arithmetic is exact. |
| A harness leg needs a failing input | Satisfied for every principal independent leg: equations, splitting, commutator, bound, and census each has the executed negative control above. An unexpected control pass is distinguished from the intended failure. |
| Cached summaries cannot replace rerunning | Satisfied: both author programs and the final independent keeper were executed. No repository gate or cached-success summary supports the mathematical verdict. |
| 2-adic conjugacy misuse | Not applicable: no 2-adic conjugacy or shift-system assertion is used. Integer realization is proved with the actual branch parity condition. |

The neighboring computation disciplines are also observed: repeated signs,
rotations, and grid words are correlated rather than independent samples, and
every reported finite domain is kept separate from the theorem's coverage.

## Independence, read coverage, and limitations

The mathematical subject was the preparer-supplied extraction only. All seven
initial mathematical files were read in full; the eighth, the frozen standing
row, was first read at verdict filing. Packet and operating identities were
checked against the accepted records before reading. The only accepted agent
configuration delta was the permitted project-trust stanza; the underlying
configuration matched the accepted identity. No deployed instruction or
mathematical input was changed.

The subscription table was empty at the preparation boundary. No subscription
was added, no sealed inbox or other node's channel was read, and no web search,
outside source, other worktree, original subject card, whole ledger, author
memory, prior review, commissioner workflow, or captured gate result was accessed.
No excluded exposure was observed. The two outbound parent notices concerned
only the full-grid invocation defect and its resolution; no reply was read.
The private isolation records retain their exact particulars.

Operating reading comprised root AGENTS as supplied by the harness; the whole
README; the Claims, Evidence, Tiers, Naming, and Collatz-specific sections of
docs/anatomy.md, with its opening and part of Research; all of
docs/verification.md and campaign/guides/verification.md; campaign/AGENTS.md;
the Reading section of campaign/guides/research.md; docs/evidence.md; and the
relevant comparison, obstruction, computation, faithful-recording, and affine
comparison sections of docs/approach_vetting.md. The memory and messaging skills,
applicable workflow guidance, own charter/steps/configuration, memory wrapper,
and launcher help were operating context. Package/environment records were
identity-checked without installation. The private continuation records the
exact reading depths.

Examples and links in operating pages were not followed or adopted as
additional mathematical premises. Runtime modules were permitted only for
execution of the supplied programs and were not inspected as mathematical
prose. Their exact bytes are preserved for replay; this preservation does not
make them new mathematical sources.

The report covers no later correction to the subject, no original standing
prose, no external source comparison, no Lean theorem or axiom audit, no
general Collatz cycle-exclusion result, and no unrestricted many-block
extraction. The only experimental results are the stated finite ones.
The entire L411 statement itself has been examined; no statement clause is
left to finite extrapolation or an unread mathematical premise.

## Retained package and adoption boundary

The portable report, subject snapshots, independent_check.py, execution
records, and exact author replay packet are retained together in the
accompanying delivery package. All verdict-bearing mathematics can be rebuilt
from the snapshots, A–C and the retained independent keeper using an ordinary
Python installation. No required witness exists only in disposable scratch.
The package README separates public mathematical content from private
identity and execution records.

The parent owns preservation in the subject's evidence/verify home, mechanical
path adjustments, any independent grade, literature follow-up, and card
reconciliation. No corpus edit, standing promotion, public commit, or
publication is performed by this examination.
