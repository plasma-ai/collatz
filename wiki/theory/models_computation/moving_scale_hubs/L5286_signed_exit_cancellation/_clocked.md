---
name: theory/models_computation/moving_scale_hubs/L5286_signed_exit_cancellation/_clocked
title: "Clocked first-turn transport and its scoped obstructions"
desc: "A first-turn rewrite can have zero-clock loops; positive-clock transport repairs that loop but does not contract every signed packet or size potential."
created: 2026-10-27T18:55:49Z
updated: 2026-10-27T18:55:49Z
---

# Clocked first-turn transport and its scoped obstructions

These author-recorded lemmas refine the
[[theory/models_computation/moving_scale_hubs/L5286_signed_exit_cancellation/_coalescence|decreasing source rewrite]].
They do not prove its uniform closure. The
[[theory/models_computation/moving_scale_hubs/L5286_signed_exit_cancellation/_history|actual-path construction]]
retains the intermediate vertices that endpoint-only clock transport omits.

## The specified lift and its zero-clock loop

Let \(R\) be the decreasing dictionary: completed seeds through 32,
halving, a decreasing complete odd step, the two-halving switch, a smaller
direct odd predecessor, then the three affine templates of the coalescence
construction. For an unresolved odd root \(n\), follow its initial odd
run and all subsequent halvings to the next odd \(u\), then apply \(R\).
Call this lift \(F(n)\).

A comparison \(T^a(r)=T^b(s)\) has relative clock \(a-b\).
Composing comparisons adds clocks and takes the maximum joining height.
It preserves the entire later exit flag above that height. Apply the
operation to every coefficient of the whole signed packet; keep both signs
and pool only equal labels.

For plus, take

\[
m=7+23328t,\qquad n=16m-1=111+373248t,\qquad t\ge0.
\]

The dictionary leaves \(n\) unchanged: its complete odd step increases,
its switch has only one halving after the odd run, \(n\equiv0\pmod3\),
and the three template classes fail. Four odd steps followed by one halving
reach \(u=(81m-1)/2\), with peak \(Y=81m-1\). Since
\(m\equiv7\pmod{32}\), the endpoint's own switch also fails and
the normalizer follows

\[
u\longmapsto36m-1\longmapsto24m-1\longmapsto16m-1=n.
\]

The first move reverses a three-step template path and the next two reverse
single odd steps. Hence \(F(n)=n\) with clock \(5-3-1-1=0\),
and all joining paths stay below \(Y\). At \(t=0\) the actual path is
\(111\to167\to251\to377\to566\to283\); normalization merely
retraces it. Absorbing because this rewritten label repeats would be false.

For the entire plus packet at \(x=127\), the initial normalized vector is

\[
3\delta_{39}+2\delta_{43}+\delta_{75}+\delta_{111}
-\delta_{135}-\delta_{159}-\delta_{171}-\delta_{187}.
\]

One lift gives \(\delta_{111}-\delta_{43}-\delta_{303}-\delta_{39}\),
and a second leaves \(\delta_{111}\), fixed by every subsequent lift.
This refutes closure of this specified operator, not boundedness of 111.

## Positive-clock repair

Define \(U\) by making the same forward first turn, then performing the
decreasing normalizer only while the total clock remains strictly positive.
A completed bounded seed may always be absorbed. Every unabsorbed output
retains a finite common-future certificate and positive relative clock.

A closed finite chain of common-future comparisons with nonzero total clock
certifies a bounded component. Indeed, take the union of all their actual
meeting paths. If this finite connected functional graph were acyclic,
distance to its unique sink would telescope the clock sum to zero. Therefore
it contains an actual cycle, which the source vertices reach. Its largest
vertex bounds the completed component. The preceding zero-clock loop does
not meet this criterion.

The repair follows
\(111\to167\to251\to283\to159\to303\), then a completed seed
connection, with successive clocks 1, 1, 3, 4, 7 before absorption. For the
whole \(x=127\) packet, steps 2 through 5 leave respectively
\(\delta_{251},\delta_{283},\delta_{159},\delta_{303}\), followed
by zero at step 6. Thus strict positive-mass contraction at every step is
false, and every positive size moment increases at the 251 to 283 step.

## Arbitrarily long growing clock blocks

For each \(k\ge6\), choose the unique \(1\le m\le288\) satisfying

\[
m\equiv23\cdot3^{-k}\pmod{32},\qquad
m\equiv2^{-k}\pmod9.
\]

These are coprime congruences and give positive odd \(m\). Put
\(n=2^k m-1\), \(Y=3^k m-1\), \(u=Y/2\), and
\(r_j=3^j2^{k-j}m-1\). Then \(n\equiv0\pmod9\) and
\(R(n)=n\), while \(3^k m\equiv23\pmod{32}\). At every
intermediate odd root the peak is the same \(Y\equiv2\pmod4\), so
the switch cannot intervene. The endpoint \(u\equiv11\pmod{16}\)
has neither a decreasing complete odd step nor a two-halving switch, and
its \(8/9\) template gives \(4\cdot3^{k-2}m-1\). Smaller odd
predecessors then retrace the original odd run. The clock guard stops one
odd edge before returning to the input. Therefore

\[
U(r_j)=r_{j+1},\quad d=1\quad(0\le j<k-2),
\qquad U(r_{k-2})=u,\quad d=3.
\]

All joining heights are \(Y\). When \(k-j=2\), the guarded step
refuses the entire three-step inverse template, giving the final case.

Fix \(s>0\), \(D=2^d3^e\), and a fixed number \(K\) of moves.
Choose \(k\) large and \(j\ge e\) with
\(k-j-K\ge\max(d,2)\). Then \(r_j,r_{j+K}\equiv-1\pmod D\),
while \(r_{j+K}>r_j\). No positive residue weights can make
\(c_{r\bmod D}r^s\) strictly contract every such block. This rules
out that local potential, not a joint signed estimate or a potential using
additional history. The retained finite checks replay eight members of each
clock family and the complete \(x=127\) vectors; the all-parameter
statements follow from the displayed congruences and paths.

## What the height calculation leaves open

A first turn from \(n\) has height \(O((n+1)^\gamma)\), where
\(\gamma=\log_2 3\). Applying the decreasing dictionary at its endpoint
gives a joining bound \(O((n+1)^{\gamma^2})\) and output size
\(O((n+1)^\gamma)\). Iteration compounds these exponents. This is
neither a bound on later maxima nor a uniform subcubic ceiling.

Keeping endpoint classes and their clocks can expose new cancellations, but
positive endpoint clock alone does not prove completeness of that compressed
search: a recorded meeting path may contain a later vertex missing from its
endpoint list. Retaining every actual path vertex and always extending the
true sink repairs this issue, as proved in [_history.md](_history.md).
Even that complete search still needs the all-state arithmetic success
theorem, including its surviving positive units.
