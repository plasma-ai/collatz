---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/critical_regularity
desc: |
  Critical carry regularity does not yet supply PF-H2-minus. Complete
  complex estimates give a universal nonzero critical scaling limit;
  normalizing preserves it. The full cone controls even carry degree,
  but its majorant fails near two, and low-digit continuation loses
  the source. Exact terminating controls delimit these failures.
tags: []
sources: []
created: 2026-10-21T21:48:11Z
updated: 2026-10-21T21:48:11Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/critical_regularity

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/critical_regularity/analytic_details|analytic_details]]: Complete two-cut carry identities, complex convergence, a universal
critical scaling limit on one source, and the exact loss of low binary
digits in the normal-family repair. Full-H2 exclusion remains open.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/critical_regularity/evidence/_index|evidence/]]: Exact controls for two-cut carry identities, full-pd terminating
completions, the rational low-digit limit and high odd carries at
bounded-depth qualified cuts. No asymptotic or residual theorem is
certified by finite enumeration.

***

The attempted theorem is that the full H2 future cone forces
liminf_(r up to 2)(2-r)K(r)=0 on every fixed positive source satisfying
Div, NT and (F), contradicting its positive carry residue. The deciding
test is whether two qualified cuts supply additional analytic control
beyond the complete finite identity, with the source and future tail
retained. The tested compactness and continuation mechanisms do not
supply this control. The full exclusion remains open.

**Standing.** Author-recorded work of Plasma AI, with exact finite
checks and no independent verification. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/_index|parent page defines PF-H2-minus and its qualified bridge to L528]].
That bridge uses
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683 for Div implying (F)]]
at tier 0 and
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325(e) for fixed-base NT]]
at tier 1. Their statements and the relevant bridge proofs were read;
no independent re-verification is claimed. No weaker sufficient slack
for the full residual is known. The calculations below assume Div+(F)
explicitly and do not import other research premises.

## The result of the analytic test

All definitions and proofs are in [analytic_details.md](analytic_details.md).
For x_t=T^t(n), y_t=x_t+1, let P_t be the binary polynomial of y_t,
epsilon_t=x_t mod 2, and O_N=sum_(t<N) epsilon_t. Let C_t count every
carry in normalizing (1+z)^epsilon_t P_t+(1-epsilon_t). Set

\[
 R_N(z)=(1+z)^{O_N}/z^N,\quad E_N=P_N/R_N,\quad
 K_N(z)=\sum_{t<N}\frac{z^t C_t(z)}{(1+z)^{O_{t+1}}}.
\]

The exact ledger is E_N=P_0+B_N-(2-z)K_N, where B_N keeps every even
insertion. Its two-cut version is the same identity subtracted at the
cuts. It uses no pd information. Under Div+(F) the infinite series
converge locally uniformly on the component containing (1,2) of

\[
 \{z:1<|z|<2,\ \log|1+z|>(\log_2|z|)\log3\}.
\]

On that domain (2-z)K=P_0+B, and the real critical limit is L>0,
where L=lim y_N/R_N(2). This supplies complex convergence, with a
geometric majorant on compact subsets. It supplies no neighborhood of 2.

More precisely, put q=O_N and kappa=(log_2 3-2/3)/2. On every fixed
compact set of complex u,

\[
 E_N(2-u/q)\longrightarrow Le^{-\kappa u},\qquad
 \frac{K_N(2-u/q)}q\longrightarrow
       L\frac{1-e^{-\kappa u}}u.                           \tag{1}
\]

The removable value of the second limit at zero is L*kappa. These
limits hold along every cofinal cut sequence, including all qualified
cuts of the fixed source. For a_j<b_j with a_j tending to infinity
and O_(a_j)/O_(b_j) tending to theta, the corresponding interval limit
is L*(exp(-kappa*theta*u)-exp(-kappa*u))/u. This keeps both moving
endpoints and their full absolute-cut factors.

The tail cannot be discarded. For real r<2,

\[
 (2-r)(K(r)-K_N(r))=B(r)-B_N(r)+E_N(r).                     \tag{2}
\]

At r=2-u/O_N with u>0 fixed, this tends to L exp(-kappa*u).
The apparent smallness of a finite carry prefix near 2 leaves a
nonzero future payment. At a shifted cut a, the critical residue is
R_a(2)L, or L/L_a after dividing by y_a; the latter tends to 1.
All constants and tails refer to one fixed source.

## Candidate proof map and post-mortems

| Candidate | Held links, all new ones author-recorded | Deciding inference and outcome |
| --- | --- | --- |
| Additional equation from two actual pd cuts | Complete source, terminal, insertion and carry identity on a complex neighborhood of 2 | Algebraically redundant after clearing denominators. Retry only with a genuinely new arithmetic relation. |
| Montel/Vitali through 2 | Holomorphy and convergence below 2; primary theorem hypotheses checked | Local boundedness on a neighborhood containing 2 fails under Div+(F), as (1) shows. Interior convergence cannot be promoted to boundary convergence. |
| Remove the exponential factor | P_y(z)/y^(Log z/log 2) is a normal family near 2, uniformly over all positive y | The removed factor is exactly exp(-O_N*phi(z)); restoring it restores (1). Compactness retains value L, not zero. This repair succeeds as analysis and fails as an exclusion. |
| Use the full cone directly on carry positions | At a qualified cut a, every even C_(a+s) has degree at most V+floor(2(s+1)/3) | Its direct critical majorant has positive exponential rate; odd upper carries remain. Every fixed bottom strip already has zero residue without H2. The missing estimate concerns upper positions escaping all fixed strips. |
| Use integral positive Taylor coefficients | K(u/(1-u)) has nonnegative integer coefficients and radius exactly 2/3 | Pólya--Carlson requires radius one. Rescaling to radius one cannot preserve integral coefficients, even after removing a finite prefix. The positive radial blow-up is compatible with integer coefficients; no meromorphic continuation of the carry series has been proved. |
| Retain the low digits and continue their limit | Binary polynomials are normal on the unit disk; diagonal limits preserve the entire pd cone | No common continuation to 2 is controlled. Actual terminating full-pd sources approach the rational low-digit germ of -8/11 while their leading mantissas can approach any nondyadic mantissa. Continuation and passage to the limit cannot be exchanged. |

The normal-family repair changes the failed inference, and the low-digit
repair changes which H2 information survives. Neither advances the
exclusion link. A stronger normality assertion that merely contradicts
(1) would rename the missing exclusion; it is not a supplying theorem.
The direct all-future cone estimate is explicitly attempted, with its
insufficient exponent printed in the detailed account.

The actual controls have prefix (1110)^M, at least 2M full-pd height
records at V=3, and a literal power-of-two terminal value. They are
terminating orbits, so they refute only the specified H2-only bounds
uniform in the source. They do not refute a source-dependent theorem
under the residual conjunction. In particular their final cycle violates
Div, NT and (F). The rational 2-adic limit is not a positive residual
orbit either. No cofinal sample is treated as positive-density or
equidistributed.

## Remaining question and disposition

The next discriminating question is whether the **same fixed source**
and the whole pd cone can control the part of
sum_t z^t C_t(z)/(1+z)^O_(t+1) above a cut-dependent binary height
J(a) tending to infinity, with an estimate uniform as qualified a
recedes and with (2)'s terminal tail still present. The specific failed
estimate is the full-cone even-carry majorant in analytic_details.md
(19); it grows near 2 and says nothing about the odd upper carries.
An improvement must use a relation between low digits and those upper
carries. The normal-family bound and the continued low-digit germ do
not supply one.

This is an exact missing arithmetic estimate, not a new easier proof
sketch or a claim that all analytic mechanisms are impossible. No
credible supplier for it is constructed here. The supported choice is
to stop these compactness/continuation repairs; reopen them only with
such an additional relation on the fixed orbit. Retain (1)--(2) as
tests for any proposed replacement, since they force its critical
source and terminal costs.

## Evidence and source scope

The [local evidence](evidence/_index.md) checks complete two-cut
identities coefficientwise and at exact rational parameters, full-future
qualification on terminating controls, all even carry trains, the
unbounded upper-carry witness and the rational low-digit limit fixtures.
The universal complex limits and the dense-mantissa construction are
proved in prose, not certified by a finite census.

The analytic theorem read is Lebl's Montel theorem with its proof and
the stated Vitali formulation, version 1.9, pages 154--155. The
Bell--Lagarias Pólya--Carlson statement was checked on file page 6 of
arXiv:1408.6884v1, solely to test its hypotheses and the rational
alternative. Their inverse-orbit natural-boundary results are not
premises for this forward carry series. The detailed account records
these source interfaces and the exact bounds used.

## Mechanisms not in this map

- **Arithmetic transport of upper carry ancestry, outside complex
  compactness.** Attempt a theorem that recurring bounded-depth full-pd
  windows force a positive integer carry obligation on one fixed source,
  with all multiplication and terminal costs paid. First test a literal
  upper carry against the complete input/output relation and ask whether
  its proposed obligation survives the depth-three terminal family and
  the positive tail (2). Deferred because no integer obligation distinct
  from the real discounted ledger is constructed; an ancestry label alone
  is not a payment.

- **Priced integral-row selection, a proposed transfer from the
  G1/G2 selection mechanisms.** Attempt a primitive integral certificate
  with nonzero integer evaluation and total error below one on one common
  cofinal actual-source pd family. First test one row with coefficient
  content, restored source prefix, all height costs and the terminal
  tail kept together. Deferred because no such row is an input here and
  separate cofinal families cannot be composed without a common-cut
  theorem. This is a proposed transfer, not a consumed result or an
  automatic next construction.
