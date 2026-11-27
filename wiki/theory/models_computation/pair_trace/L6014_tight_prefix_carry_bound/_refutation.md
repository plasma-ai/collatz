---
name: theory/models_computation/pair_trace/L6014_tight_prefix_carry_bound/_refutation
desc: "Complete finite positive-source pools certify tight prefixes with normalized carry above the proposed thresholds."
tags: []
sources: []
created: 2026-10-26T17:00:00Z
updated: 2026-10-26T17:00:00Z
---

# theory/models_computation/pair_trace/L6014_tight_prefix_carry_bound/_refutation

***

For \(n=183067\), the first coefficient contraction is at time 92.
The endpoint at time 91 is

\[
 x_{91}=348278,\qquad
 A_{91}=\frac{4710128697246244834921603689}
               {2475880078570760549798248448}.
\]

The normalized excess, also its maximum before contraction, is

\[
 R_{91}=\frac{25431785689039568041150438381}
               {4710128697246244834921603689}>5.
\]

Nevertheless \(\kappa(x_t)=A_t\) for every \(0\leq t<92\).
The [evidence program](evidence/main.py) establishes this last,
all-length assertion as follows.

1. Recompute the entire backbone to its first coefficient contraction.
2. Any improving attainer has positive source
   \(y<x_t/A_t\), by positive affine carry. The maximum such
   ceiling over the tested backbone is \(183067+R_{91}<183073\).
   Thus every possible improving attainer lies in \(1,\ldots,183072\).
3. L6008 makes every attaining head noncontracting. For each of those
   sources, compute every endpoint up to its first coefficient
   contraction. All finish; the largest stopping time is 135.
   A longer head cannot attain, even if its clock later recovers.
4. Compare its clock at every hit of a target endpoint with that
   endpoint's \(A_t\), by integer cross multiplication. None exceeds
   \(A_t\). The backbone head supplies equality.

The 4096-step guard in the program raises an error on an unfinished
source; it is not an inverse-depth truncation. The full check completes
well inside that guard. The parity word and exact target data are
retained as inputs in [the witness file](evidence/assets/witnesses.json)
and are recomputed, not accepted as a cached success.

## A separate threshold-three failure

The same argument for \(n=19567\equiv1\pmod6\) gives \(S(n)=43\)
and tightness at all \(t<43\), while

\[
 x_{42}=33932,\quad
 A_{42}=\frac{7625597484987}{4398046511104},\quad
 R_{42}=\frac{24448226040299}{7625597484987}>3.
\]

Here the complete candidate pool is \(1,\ldots,19570\), and its
largest first coefficient contraction is 105. This refutes the
stronger proposed bound of three on tight prefixes in residue one
modulo six.

For 183067 the first excess above three is at time 45, and the first
excess above five is at time 80. For 19567 the first excess above
three is at time 42. These witnesses defeat the displayed
finite-prefix forcing repairs. They do not refute a statement
restricted to infinite NE trajectories, a threshold of five
restricted to sources congruent to three modulo six, or an
unrestricted source-conditioned join construction.
