---
name: research/models_computation/moving_scale_hubs/branching_repair
title: "Short incoming forks and the complete future mask"
desc: "A tree-minimum counterfamily, a constructive finite-depth lower floor, and the precise joint upper estimate left open."
created: 2026-10-26T23:07:00Z
updated: 2026-10-26T23:07:00Z
---

# Short incoming forks and the complete future mask

[[research/models_computation/moving_scale_hubs/_index|Moving-scale hub sketch]]

The target remains boundedness of every positive integer Collatz orbit. The
incoming-depth obstacle has a separate sufficient replacement: a constructive
subset of the boxed predecessor floor has logarithmically short odd paths.
Counting only its genuine first-meeting forks still supplies a contradiction
to a subcritical upper bound. The joint upper bound with the complete future
exit mask is open. No solution or strictly weaker keystone is claimed.

## Why a tree minimum does not supply the upper estimate

The [[theory/models_computation/moving_scale_hubs/L5423_largest_hub_distance/_index|largest-group reduction]]
is valid, with its logarithm retained:

\[
Z(A)\le\frac{\log_2(2A)+1}{4}G(A)^2.
\]

The attempted bound of a group by a fixed power of its height ratio is false.
[[theory/models_computation/moving_scale_hubs/L5425_tree_minimum_group_bound/_index|Complete narrow components]]
have arbitrarily many actual selected entrances while every odd vertex of the
entire group stays above \(H/16\), where \(H=2A\). Their source parts lie
on one spine, so they have no genuine branch pairs. This refutes the proposed
tree-minimum premise, not the masked distance criterion.

A logarithmic-loss variant, for example
\(g_a\mu_a\le C A\log A\), is not refuted by that construction. Its
constant-one version passes the 48 complete graph cases and eight generated
spines in the retained tests; it has no asymptotic proof. Nor can arbitrary
narrow components be replaced by one spine: a retained complete component at
\(H=2^{230}\) has all vertices above \(H/16\), 25 supported sources,
22 occupied branch vertices and 506 ordered branch pairs. Its full graph,
not only a favorable subfamily, is replayed from a finished root congruence.

The [[theory/models_computation/moving_scale_hubs/L5427_branch_only_distance/_index|all-arm branching distance]]
therefore remains a genuine alternative. It separates the exact ancestry term
from \(Z\), keeps every branch arm length and one common complete exit, and
retains the three-cone lower bound. Its upper estimate is open. Nothing about
the finite-arm statistic below is an upper estimate for this all-arm quantity.

## A lower floor constructed with the needed depth

The [[theory/models_computation/moving_scale_hubs/L5428_short_fertile_boxed_floor/_index|constructive subset theorem]]
re-runs the retained class-vector induction on odd fertile leaves only. Its
minimum recursion shift is \(1/32\). Thus the floor contains at least
\(c(X/b)^{41/64}\) distinct fertile odd predecessors of each fertile odd
\(b\), entirely below \(X\), with at most
\(1+\lceil32\log_2X\rceil\) odd edges to \(b\).

The selected-source code costs at most five further odd edges and a fixed
multiplicity \(B_0=9330\). It no longer needs the logarithmic compression
loss for arbitrary integer inputs. At adjacent heights, the three fixed
inverse cones of one \(w\) therefore give an actual supported population
of order \(A^{41/64}\) with short paths, rather than merely a total count
whose depths are unknown.

This uses the author-recorded boxed certificate at its retained standing.
The published fixed-root exponent \(0.84\) has a root-dependent threshold
and a claims-checked, proof-not-verified interface; it is not substituted for
the boxed construction. No unrefereed linear floor is used.

## The replacement consumer and its exact gap

Let \(K(A)=32\log_2A+7\). Sum
\(\omega(v)=2^{-\lfloor\log_2v\rfloor}\) over ordered pairs of actual
unit endpoints whose first common odd vertex is \(v\), with two nonempty
arms of at most \(K(A)\) odd edges and the same complete upper exit.
Call the result \(W(A)\). The
[[theory/models_computation/moving_scale_hubs/L5429_finite_arm_fork_criterion/_index|finite-arm theorem]]
proves its exact local recurrence and, for one fixed hypothetical unbounded
orbit, the adjacent lower bound

\[
W(A)+W(2A)\ge c_w A^{41/32},\qquad c_w>0.
\]

The [[theory/models_computation/moving_scale_hubs/L5430_joint_masked_fork_bound/_index|missing upper estimate]]
is

\[
W(A)=\sum_{v<2A,\ v\ {
m odd}}\omega(v)f_{2A}(v)
                   B_{32\log_2 A+7}(v)=O(A^{163/128}).
\]

Here \(B_K\) counts actual first-hit prefixes through different incoming
children and \(f_{2A}\) is their root's complete exit indicator. This is
a deterministic joint estimate. The finite cutoff eliminates the need for
an incoming-length remainder in this consumer; it does not replace the
complete future mask by a finite clock. An eventual estimate would imply
boundedness and \(M(m)=O(m^{292})\), with no logarithmic exponent slack.
Neither conclusion is an input to the missing estimate.

For every fixed finite set of meeting roots, vanishing normalized adjacent
fork mass is equivalent to boundedness: bounded roots eventually have zero
mask, whereas an unbounded fixed root supplies the lower bound. No converse
to the stronger uniform global power bound is proved. Equivalence of a
different criterion is not an obstruction to attempting this one.

## A tested repair for the remaining joint estimate

Partition odd roots by dyadic shell and residue modulo \(3^d\). In a cell
write \(n\) for its size, \(m\) for the number of exiting roots,
\(b=\sum B_K\), and \(z=\sum f B_K\). A tempting negative-covariance
supplier \(nz\le mb\) is
[[theory/models_computation/moving_scale_hubs/L5431_phase_escape_covariance/_index|false in exact graphs]],
already at \(A=128\), with \((n,m,b,z)=(16,4,4,4)\). Refining to
moduli 3, 9 and 27 still gives explicit counterexamples.

The exact retained repair is

\[
W\le P_d+D_d^+,
\quad P_d=\sum_C\omega_C\frac{m_Cb_C}{n_C},
\quad D_d^+=\sum_C\omega_C
             \max\!\left(0,z_C-\frac{m_Cb_C}{n_C}\right).
\]

Both terms need a subcritical joint bound. Their first tests use 144 complete
decompositions, four residue depths at twelve heights on three maps, with
independent agreement against direct masked fork sums. Those tests reject
the sign shortcut and retain the positive remainder. They do not establish
an asymptotic bound for either term. Refining to singleton cells makes
\(P_d=W\), so refinement by itself is not progress.

The next concrete attack is a common-root residue recursion for the actual
fork population, with a bound on positive discrepancy that does not assume
independent children or future exits. The test must reproduce the cells at
47, 55, 137 and 191, and must kill the three cones above the bounded root 1.
An upper estimate for unmasked words is false: those bounded cones already
force order \(A^{41/32}\) in the unmasked statistic. The all-arm local
formula remains a separate fallback with its accumulated lengths intact.

## Other first tests and their limitations

The retained inverse-word distribution uses \(E(x)=2x\) and
\(O(x)=(2x-1)/3\). A word with odd positions \(j_1<\cdots<j_o\) imposes
the single root residue
\(\sum_{i=0}^{o-1}3^i2^{-j_{i+1}}\pmod{3^o}\). At \(e=o=12\),
2,704,156 words occupy 296,924 classes modulo 531,441; the largest atom is
83. The exact total and small-word brute force agree. A uniform mean law
over all classes is already impossible because roots divisible by 3 have
zero mass, and the regime \(e=0\) has one atom. A conditioned estimate
for fertile roots with a specified word regime, height constraints, and
the complete future mask is a different open question. Words are not starts.

Complete cross-height tests at \(A=64,128,256,512\) find no selected
ternary groups surviving to the \(A^2\) upper scale; the all-annular odd
\(5x+1\) control retains respectively 1, 4, 7 and 14 labels. Separate
return-time traces for that control remain explicitly unresolved if they
hit the 256-bit or 200000-step cap. No trace is treated as divergent.
All shortcut starts through 65536 resolve and obey
\(M(m)^{93}<m^{256}\) for \(m\ge2\); this is a finite record diagnostic.
It provides no eventual record premise or density-rate supplier.

For a finite return-time filter, the adjacent-height dependence matters.
Let \(F\) be finite, nonnegative and nondecreasing, and retain exit labels
whose first return below 5 takes more than \(F(A)\) steps. A root with
maximum exceeding
\(Y_A=\max(4A,8,5\cdot2^{F(2A)})\) retains both relevant exit labels:
any label returning sooner has preceding values at most the displayed
bound and subsequent maximum at most 8. Combined with the original
logarithmic three-cone floor and a filtered upper power \(p-\delta\),
this gives \(M(m)\le Y_A\) for
\(m\le c A^{\delta/(p+1)}/(\log A)^{2/(p+1)}\). The filter itself
does not supply that upper power. Requiring labels never to reach 1 removes
the known basin but makes the criterion equivalent to boundedness under
cycle exclusion; it supplies no new counting inequality.

The finite graph identities allow \(3x-1\) cycles. The selected returning
population for \(5x+1\) is empty, so its nonvacuous controls use all annular
odd sources. Literal \(3x+1\) inverse arithmetic and the boxed exponent
are the separating mathematical inputs. Every count is of distinct ordinary
integers with resolved finite graph labels; merged words, revisits, density,
and 2-adic models cannot substitute for it.

The [[research/models_computation/moving_scale_hubs/evidence/_index|evidence page]]
states all finite domains and the rerunnable entry point. All new results
retain author-recorded standing.
