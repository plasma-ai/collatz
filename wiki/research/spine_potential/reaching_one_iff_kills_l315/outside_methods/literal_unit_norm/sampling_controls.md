---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/sampling_controls
desc: |
  Natural pd families reach the second-bridge coupling at the prescribed
  ranks but retain a large primitive norm. A separate exact rank sweep
  jumps between saturation and two large signs after full content removal.
tags: []
sources: []
created: 2026-10-21T14:50:47Z
updated: 2026-10-21T14:50:47Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/sampling_controls

***

These author-recorded controls by Plasma AI test two proposed local
suppliers for the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/coupled_panels|coupled signed panel]].
The first asks whether reaching the second bridge at the long-pd-block
ranks supplies the missing small value. The second varies rank across
that boundary to seek a small value between opposite signs. Both fail
under their stated finite natural hypotheses. These failures leave a
whole-H1-conditioned estimate open.

## A useful exact phase calculation

Take three consecutive long runs, with bridges one zero and then
\(g\geq1\) zeros:
\[
1^D0\,1^E0^g\,1^F.
\tag{1}
\]
Write their actual initial cores as \(u,v,w\). Literal transport is
\[
3^D u+1=2^{E+1}v,\qquad
3^E v+(2^g-1)=2^{F+g}w.
\tag{2}
\]
Select reversed ranks \(p,q,r\), with \(r\geq2\), and disjoint increasing depth
intervals, and put \(A=D-p+1\), \(n=p+q+r\), and
\(k=F-A-E-1\). Suppose the even exit of the last run begins
with at least \(r\) zeros. This will hold in every completion below.
Then the exact coupled formula gives
\[
J=\frac{2^{E+1}}{2^n}
 \bigl(v-3^{F-E}w\,T\bigr),
\tag{3}
\]
where
\[
T=\begin{cases}
0,&k<0,\\
1,&0\leq k<g,\\
1-2^g,&k\geq g.
\end{cases}
\tag{4}
\]
To verify the boundary, the first inverse is \(P=1\), and all
middle inverse coefficients vanish. The old coupling is
\(3X^{E+1}H_2\), where
\(H_2=1+3X+\cdots+(3X)^{g-1}\). The last reciprocal, in the
sampled range, is \(1-3X\). Thus their product is
\(H_2(1-3X)=1-(3X)^g\). If the coupling starts within the
third block, its first \(k+1\) coefficients give (4). If it
starts before the block, the constant forcing combines the earlier
coefficients. Using \(r\geq2\), its evaluation together with
the remaining forcing is exactly
\(-\sum_{j<k}[X^j]H_2\,\rho^j+[X^k]H_2\,\rho^k\),
which gives the same (4). The constant forcing cannot be replaced
by an unweighted truncation when the coupling precedes the block.
The prefactor in (3) follows from the integer weights in the
coupled formula, or directly from (2). Disjointness ensures
\(E+1-n\geq0\) for the families used below.

## The first coupling occurs at the H1 block ranks

The precise local supplier under test asks for a bound
\(|J_{\rm prim}|/\ell_{\rm prim}\leq\varepsilon(m)\), with
\(\varepsilon(m)\to0\) as
\(m=\min(A,p,q,r)\to\infty\), on natural triples of
qualifying pd runs at their prescribed ranks that reach this first
coupling. Here \(\ell_{\rm prim}\) is the lower residue after
all content divisions. The following family refutes that implication,
even when the two canonical pd core ratios also tend to zero.
This is a finite-hypothesis supplier, not the full H1 implication.

For every integer \(b\geq1\), choose
\[
D=500b,\quad E=800b,\quad F=1280b+2,\quad g=4.
\tag{5}
\]
Apply the author-tier-0
[[theory/g1_tower/L829_finite_pd_profile_completion/_index|positive finite-profile completion]]
to (1). It appends
\(H=3(D+E+F)=7740b+6\) zeros and supplies one positive
natural seed, with a bound on its entire later future. It is not
an H1 assertion or a termination assertion.

The successive long-run score drops are \(100b+2\) and
\(160b+2\). All intervening points are even, and all later
long-run peaks are lower. The first two runs therefore have
exactly \(20b+1\) and \(32b+1\) initial pd points. Every
point of the third run is pd, by the completion's future bound.
In particular each run has more than one twenty-fifth of its
length in initial pd points. The prescribed ranks are
\[
p=20b,\qquad q=32b,\qquad r=\lceil(1280b+2)/25\rceil.
\tag{6}
\]
They satisfy the disjoint depth conditions. One may also use
\(p=20b+1\) with the same \(q,r\). In (4), these two choices
give \(k=0,1\), respectively, and hence \(T=1\). Thus
\[
J=2^{E+1-n}(v-3^{F-E}w)<0.
\tag{7}
\]
The original determinant, not a discarded correction, is being evaluated.

Here all original rows have odd gcd one. The first old row contains
a pure power-of-two multiple of \(v\), and a power-of-two-and-three
multiple of \((3^E v+1)/2\) at the first coupling. These two odd
parts are coprime since \(3\nmid v\). Every other old row has
entries with cores \(u,v\), which are coprime by the first equation
of (2). Middle rows contain \(v\) and \((3^E v+1)/2\), and
last rows contain \(w\) and \((3^F w+1)/2\). These pairs
likewise have gcd one away from two.

Every column has odd gcd one except possibly the column at depth
\(D\). Earlier columns contain both \(u,v\), middle columns
contain both \(v,(3^E v+1)/2\), and last columns contain both
\(w,(3^F w+1)/2\), up to powers of two and three as above.
At depth \(D\) the odd gcd is exactly
\[
a=\gcd(v,w)\mid15,\qquad a\in\{1,5\}.
\tag{8}
\]
The second equation of (2) proves divisibility by 15, and
\(3\nmid v\) removes three. Dividing row powers of two cannot
change these odd gcds. Thus (8) is the full odd row/column content,
not an omitted odd denominator.

Put \(3^F w-1=2^H z\), with \(z\geq1\). By (2),
\[
3^E(v-3^{F-E}w)
 =2^{F+4}w-16-2^H z.
\]
Since \(H>F+4\), this has exact binary valuation four.
Consequently the full primitive signed value is
\[
\boxed{\qquad J_{\rm prim}=\frac{v-3^{F-E}w}{16a}.\qquad}
\tag{9}
\]
The original panel is a ternary unit, so no ternary content remains.
Since \(3^F>2^{F+5}\) and \(3^F w>2^H\),
\[
|J_{\rm prim}|>
 \frac{2^{H-1}}{80\,3^E}
 >\frac{2^{H-8}}{3^E}>3^D.
\tag{10}
\]
The last comparison follows from \(3^{D+E}<2^{2(D+E)}\)
and \(H-8>2(D+E)\). The residue modulus is \(3^A\leq3^D\),
and any transported balanced-residue threshold is at most
\((3^A-1)/2\). The primitive value remains strictly above it.

This family has literal units, one common natural trajectory,
whole-future pd rows, all three prescribed long-block ranks, and
the first second-bridge coupling. Its depths and ranks are
unbounded. The consecutive-pd core ratios also tend to zero by the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/pd_jumps|canonical gap estimate]].
These finite properties do not give a strict primitive norm bound.
The seed depends on \(b\); no infinite natural H1 decoder is inferred.

**Post-mortem.** The newly active literal term really changes the
value, but it carries the later integer core. Restoring its weights
and the complete contents leaves (9), not a small error. The
first coupling is therefore insufficient under these local
hypotheses. Moving the old rank by one, while preserving pd,
only spends a binary factor and leaves (9) unchanged. The next
test is whether a rank crossing with both signs can do better.

## A rank crossing jumps over the small interval

For a separate family take
\[
D=100b,\quad E=160b,\quad F=260b,\quad g=1,
\qquad b\geq1,
\tag{11}
\]
and apply the same natural completion, now with \(H=1560b\).
The first two pd-prefix counts are exactly \(4b+1\); the entire
third run is pd. Hence all ranks in
\[
1\leq p\leq4b+1,\qquad 2\leq q\leq4b+1,\qquad
2\leq r\leq100b
\tag{12}
\]
give valid pd panels with disjoint increasing depths. This family
does not assert that the second run has more than \(E/25\) pd
points; its role is the stated rank-crossing test.

Here \(k=p-2\), so (3)--(4) give three phases:
\[
J=2^{E+1-n}
\begin{cases}
v,&p=1,\\
v-3^D w,&p=2,\\
v+3^D w,&p\geq3.
\end{cases}
\tag{13}
\]
For \(p=1\), the entire first row has odd gcd \(v\).
The remaining determinant is a power of two, so the full primitive
value is exactly one. Its transported lower threshold is also one.

For \(p\geq2\), every original row and column has odd gcd one.
The pairs in the previous content argument apply, and now
\(\gcd(v,w)=1\) by \(3^E v+1=2^{F+1}w\). Using
\(3^F w-1=2^H z\), the exact binary valuations are
\[
v_2(v-3^D w)=1,\qquad v_2(v+3^D w)=F+1.
\]
Thus the full primitive phases are
\[
\boxed{\qquad
1,\qquad K_-=(v-3^D w)/2,\qquad
K_+=(v+3^D w)/2^{F+1}.
\qquad}
\tag{14}
\]
Both \(|K_-|\) and \(K_+\) exceed \(3^D\). For the first,
\(3^F>2^{F+2}\) gives
\(|K_-|>2^{H-2}/3^E>3^D\). For the second,
\[
K_+>3^D w/2^{F+1}
 >2^{H-F-1}/3^E>3^D.
\]
These last comparisons follow from \(3^{D+E}<2^{2(D+E)}\),
\(H-2>2(D+E)\), and \(H-F-1>2(D+E)\).
The proof covers the full rank box (12), without a minimum census.

**Post-mortem.** Increasing \(p\) first changes a positive
primitive value one into a large negative value, then into a large
positive value. All later ranks in (12) spend binary content while
leaving the same \(K_+\). A discrete sign change gives no
intermediate-value argument for this integer. This rejects that
specific repair; it does not rule out other rank selections or
whole-tail signed cancellation.

## Consequence and exact evidence

First coupling and sign-crossing are two distinct local suppliers;
neither supplies the norm under the hypotheses just proved. The
coupled construction remains valid, including when the first two
convolutions are incomplete. Its fixed-anchor restriction shows
that cofinally later choices force such incomplete sampling.
The remaining estimate must control the actual signed forcing and
cores on the entire H1 tail. No such upper bound is established here.

The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/evidence/_index|exact evidence]]
reconstructs the retained natural seeds, every prescribed branch,
and the full-future pd warrants. It compares the polynomial formula
with original matrices, checks the boundary phases, all row and
column content, exact prime content, and the transported residues.
Additional small controls include two incomplete convolutions and
nonconstant first reciprocals. Written proofs carry the unbounded
statements. All conclusions remain at author standing.
