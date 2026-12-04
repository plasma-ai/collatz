---
name: research/spine_potential/reachable_pair_potential/refund_boundary
desc: "Paid record refunds, exact donor repayment, and the open coupled interval boundary for one original source."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T17:49:18Z
---

# research/spine_potential/reachable_pair_potential/refund_boundary

***

## Construction and remaining boundary

The original measure stays \(\mu_0(y)=y^{-2}\).
[[theory/models_computation/pair_trace/L7818_paid_record_refunds/_index|L7818 proves a source-preserving refund framework with exact Bellman payment]].
At each actual first-record endpoint \(z\), collect the marked incoming mass
\(A_z=\sum_{S(n)=z}\kappa_n^2W_n\), choose a certified sibling supplier
\(R_z\), and put

\[
W_z=1+\max(0,g_z^6A_z-R_z),\qquad
\lambda_z=\max(0,g_z^6-R_z/A_z),\quad g_z=\frac{2z-1}{2z}.
\]

The formula for \(\lambda_z\) is used only when \(A_z>0\); otherwise
there is only a new birth. Multiplying each incoming source's discount by
\(\lambda_z\) gives an exact marked realization. The kernel
\(f(x)=x^{-2}\sum  h_x(y)^2q_x(y)\) yields \(\Phi =f^{-1/4}\), with
finite initial charge and Bellman at every noncyclic input. Its coercivity
is exactly \(W_z/z^2\to0\), a target-equivalent limit.

[[theory/models_computation/pair_trace/L7819_refund_cap_obstructions/_index|Constant caps and two own-slack repairs retain a positive unaged comparison]].
[[theory/models_computation/pair_trace/L7820_guarded_refund_comparison/_index|The first unbounded guarded supplier does so as well: its rich residue class is shallow]].
Their common obstruction is an inherited old cohort whose compulsory odd
parent coefficient is \(9/4\). Counting large available payments elsewhere
does not pay that cohort.

[[theory/models_computation/pair_trace/L7821_deep_interval_refunds/_index|The complete interval supplier escapes that comparison through arbitrarily deep noncyclic resets]].
It uses every free sibling source in the actual interval
\([1,\max(128z,z^3)]\), with complete first-hit and physical-maximum guards,
and restores the omitted pure-dyadic tail exactly. Its error from the full
free supplier is at most \(1/z\). Positive inverse templates supply
arbitrarily old cohorts at actual power-of-two endpoints where the refund
resets all incoming mass. This construction passes its first tests and
remains a live same-frame route. The sources in the reset family change;
this does not prove the limit for a fixed source.

## Exact budget along one source

For one noncyclic record chain \(r_0=n,\ldots,r_J=z\), keep the complete
side arrival \(E_j=A_{r_j}-\kappa_{r_{j-1}}^2W_{r_{j-1}}\) and put
\(P_j=\prod_{i=1}^jg_{r_i}^6\kappa_{r_{i-1}}^2\). Then

\[
\frac{W_{r_j}}{P_j}
 =\max\left\{\frac1{P_j},
  \frac{W_{r_{j-1}}}{P_{j-1}}
    +\frac{g_{r_j}^6E_j+1-R_{r_j}}{P_j}\right\}.       \tag{SP}
\]

[[theory/models_computation/pair_trace/L7822_causal_donor_repayment/_index|L7822 matches every free donor below the terminal height to a later side-parent birth]].
Its repayment is at least the earlier charge in these coordinates.
Only original sources at or above the terminal height can remain
outstanding, with total normalized charge at most \(1/(z-1)\).
Consequently an actual finite noncyclic chain satisfies

\[
\frac{W_z}{z^2}\ge B^{-8}\frac{W_n}{n^2}-\frac1{z-1},
\qquad B=\exp\left(\frac{8}{3(1-2^{-1/40})}\right).
\]

This conditional lower bound does not refute coercivity: it exposes the
contradiction a proof would have to force on a hypothetical divergent
source. Treating the \(R\) terms as permanent negative drift while dropping
\(E\) is false accounting, not a source-conditioned estimate.

[[theory/models_computation/pair_trace/L7823_interval_refund_coercivity/_index|L7823 records the exact open limit and its one-source product test]].
For proportional allocation the missing assertion is that every original
source with infinitely many records either suffers a reset or has
\(\sum_j\min(1,R_{r_j}/(g_{r_j}^6A_{r_j}))=\infty\).
Neither changing-source resets nor a free-residue frequency guess proves it.

## A coupled interval extension

A record-free supplier is only part of the actual sibling mass.
The guarded source
\(1053\to1580\to790\to395\) has clock \(3/8\), past maximum 1580,
and positive discount. For the reconstructed \(Y=64z\) recurrence its
exact discount is

\[
\frac{9904631805343750107214141757}
 {28189422131324840312832000000}.
\]

It therefore supplies a nonfree term \((9/64)q\) at 395.
Its higher endpoint returns at \(S(1580)=1619\), on the same record chain
from 27. The finite test retains the source, both endpoints, the entire
physical path and the subsequent affine edge. A construction using this
term must couple the Bellman budgets at 395 and 1580/1619, because changing
the discounts changes the measured donor term itself.

[[theory/models_computation/pair_trace/L7826_coupled_paid_allocations/_index|The complete finite source polytope closes this endogenous dependency]]
without inserting a frozen donor term. Its noncyclic causal construction
and [[theory/models_computation/pair_trace/L7829_causal_escape_optimality/_index|complete escape optimum]]
retain every source's actual prior-record discount. The coupled discount
of 1053 differs from the displayed free-scheme measurement, as it must.
[[theory/models_computation/pair_trace/L7827_nonfree_refund_repayment/_index|The marked arrival through 1580 repays the later sibling and input liabilities]].
The still-open input is a uniform arithmetic estimate controlling one
original source as the physical boundary grows, precisely the zero limit
in L7830. Finite dependency closure alone does not give that estimate.

## Declared failures and scope

A bounded number of records before a rich \(R_*\) endpoint is false:
source \(2^m-1\) has the guarded odd records
\(z_j=3^j2^{m-j}-1\); for every \(j\ge 2\),
\(v_3(4z_j+1)=1\) and \(R_*(z_j)=265/192\). The source changes with \(m\),
so this is not an infinite divergent orbit.

A single valuation profile
\(Q_p(n)=(n+1)^p(3/2)^{(2-p)v_3(n+1)}\), \(0<p<2\), fails the proposed
inductive majorant. The complete record edge \(62\to71\) is word 011,
clock \(9/8\), with \(v_3(63)=v_3(72)=2\). At \(p=1\),

\[
\frac{81}{64}Q_1(62)-\frac13-Q_1(71)=\frac{13109}{768}>0.
\]

For \(z=2^{51+162t}\), \(n=(8z-10)/9\), the same word is the full
first-record guard, both valuations remain 2, and the inherited comparison
ratio tends to \((9/8)^{2-p}>1\). This defeats any fixed additive refund
in that induction. The \(R_*\) recurrence also has bounded supplier there
and \(g_z^6\to1\). It does not refute an actual bound \(W\le C Q_p\),
a stronger profile, or the full interval recurrence.

[[theory/models_computation/pair_trace/L7824_record_height_reductions/_index|L7824 retains the precise height consequences and their converse sufficient estimate]].
The full scalar estimate and its noncyclic-predecessor restriction remain
open. No strict logical separation from L529 is established. A difference
inequality based only on homogeneous residue averages has zero average
slack at squared exponent two, and all-odd coefficients grow; these facts
do not prohibit every residue-refined inhomogeneous source comparison.
First-descent induction also lacks an input at a minimal divergent source,
which would never descend. The quantitative stopping bound remains
unproved; no general method impossibility follows.

For a completion approximation at the next odd time \(t_k\),
\(r_k=L_{t_k}=p_k/3^k\), where \(p_k=2^{t_k}x_{t_k}\). Its next carry gives

\[
L-r_k\ge\frac{2^{t_k}}{3^{k+1}}
 \ge\frac13(3^k)^{-(1-\log_3 2)}.
\]

The error is at least one third of the allowed numerator mesh. Thus these
truncations do not give unusually close ordinary rational approximation.
The corresponding multiplier-five exponent is \(1-\log_5 2\); this
calculation alone separates neither multiplier nor sign. The exact
geometric and minus-cycle tests are retained, with formal rational
examples labeled as such.

A separate finite two-adic diagnostic reconstructs 32 length-2000 words
from the literal floating mechanical-word parameters in the evidence.
Their residues have 1994--2000 bits, and their depth-1000 truncations have
997--1000 bits. The actual generated finite words are checked by forward
parities; they are not claimed to be exact prefixes for the nominal
irrational slopes. The ordinary cycle word reconstructs 1 and the all-odd
word reconstructs \(-1\) modulo \(2^{2000}\). These finite tests prove
no irrationality or exclusion theorem. An additional arithmetic theorem
for a precisely defined structured class would be needed before using
such a class as a premise.

## Controls and integrality

The minus input boundary is \(16/27\), but \(g>1\) gives negative own
slack and destroys positive-carry source domination. Its ordinary cycles
remain, including \(5,7,10\) and the cycle from 17 with maximum 136.
The five input boundary is \(16/75\), its odd-parent coefficient \(25/4\),
and its squared diagonal \(3/2\); the cycle \(1,3,8,4,2\) remains.
The finite source-7 term already exceeds \(4/3\) at record 183 with value
\(9765625/2097152\). No five-map divergence is inferred.

For the strictly growing affine ray \(2x+1\), a free cap of one leaves
\(W_{2^{k+1}-1}=4^k\). Even its own-slack feedback has limiting
\(W_z/z^2=729/65536>0\). Strict loss alone remains insufficient.
The complete 386 singleton and inherited source 171 are retained.
Sources 19 and 56 stay distinct at endpoint 11, with clocks \(9/16,3/16\)
and physical maxima 44,56; their rectangle overlap \(1/48\) is not removed.
The pair 27/82 still has clock ratio three at 4616. These are statements
about actual positive integer sources, not a density or a word family.


## Coupled paid extension

[[theory/models_computation/pair_trace/L7826_coupled_paid_allocations/_index|The cap-64 finite source polytope includes endogenous nonfree donor discounts]].
[[theory/models_computation/pair_trace/L7827_nonfree_refund_repayment/_index|Grouped repayment retains their earlier maxima and repeated input charges]].
[[theory/models_computation/pair_trace/L7828_paid_escape_characterization/_index|Its tail-completed optimal escape charge has a target-equivalent zero-limit criterion]],
and [[theory/models_computation/pair_trace/L7829_causal_escape_optimality/_index|causal maximal refunds optimize the complete charge at noncyclic finite scope]].
The [[research/spine_potential/reachable_pair_potential/paid_escape|complete coupled sketch]] ends at the still-open arithmetic decay,
not at existence of a finite payment allocation. This is a separate supplier
from the cubic free recurrence in L7823, whose standing is unchanged.
