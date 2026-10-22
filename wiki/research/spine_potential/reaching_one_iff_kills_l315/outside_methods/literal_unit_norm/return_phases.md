---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/return_phases
desc: |
  Literal periodic returns give exact reciprocal phases through several
  breaks of their short recurrence. Natural pd completions retain a large
  primitive value across the stated pointed and two-block ranks, even on
  arbitrarily many consecutive pairs on one finite trajectory.
tags: []
sources: []
created: 2026-10-21T13:28:30Z
updated: 2026-10-21T13:28:30Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/return_phases

***

This author-recorded argument by Plasma AI tests the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/pointed_panels|literal signed rank recurrence]]
for the target that no positive natural seed satisfies H1. The proposed
local supplier uses many actual return zeros, exact reciprocal cancellation,
and a contracting consecutive-pd core pair to obtain a small primitive
panel. Enlarging the first block, crossing the first breaks of both short
reciprocals, and requiring several consecutive pairs are tested repairs.
The precise candidate is a uniform implication from these finite conditions
to a primitive panel smaller than its transported least-residue bound,
either at the H1 block ranks or at some ranks in (9). The families below
make every allowed primitive value exceed the entire modulus. They refute
that implication, including the stronger proposed convergence of the
normalized value to zero.

Every state and coefficient in the controls belongs to an actual positive
natural trajectory. Every asserted pd condition holds against its entire
future. No completion is asserted H1. The additional implication from the
whole H1 tail to a forced strict bound on the same integer remains open.

## Exact core substitution, before taking a norm

In the pointed-panel notation, let the old remaining odd depth be \(A\),
the next depth \(E\), the bridge length \(L\) and one-count \(O\),
and let \(H\) be its literal zero polynomial. Put \(\rho=2/3\),
\(\kappa=3^O H(\rho)\), and retain the complete fixed-horizon convolution
\(V_q\) from the linked page. Exact natural transport gives

\[
3^A u+H(\rho)=2^{L+E}3^{-O}v,\qquad
2^{q+1}3^O j_q
 =3^O-\kappa+
 v\left(2^{L+E}-3^{E+O}V_q\right).
\tag{1}
\]

The expression in parentheses is an integer: each convolution term is
\(b_j2^{k+j}3^{E+O-O(k)-j}\), where \(O(k)\leq O\) counts the
bridge ones before its zero at \(k\), and \(j<q\leq E-A\).
Thus (1) is an affine expression in the actual later core, with all
coefficient costs retained. Its left side has exact ternary valuation
\(O\). Dividing that factor recovers the original \(j_q\).
For a general bridge the cutoff in \(V_q\) cannot be dropped.
The family below has a proved complete-convolution margin.

## The literal return polynomial and all truncation phases

For \(k\geq1\), the bridge \(\mathcal B_k=(011)^k0\) has length
\(L_k=3k+1\), one-count \(O_k=2k\), and zero polynomial

\[
H_k(X)=\sum_{j=0}^k3^jX^{3j}
      =\frac{1-3^{k+1}X^{3(k+1)}}{1-3X^3}.
\tag{2}
\]

Every coefficient is the literal unit \(3^j\). Set
\[
M=3(k+1),\quad t=8/9,\quad \lambda=t^{k+1},\quad
H=H_k(\rho)=9(1-\lambda),\quad
P_p=[H_k^{-1}]_{<p}(\rho),\quad R_p=1-HP_p.
\]
The formal identity
\[
H_k^{-1}(X)=\frac{1-3X^3}{1-3^{k+1}X^M}
\tag{3}
\]
computes all coefficients. Write \(p=NM+s\), \(0\leq s<M\).
Then
\[
R_p=
\begin{cases}
\lambda^N,&s=0,\\
-(H-1)\lambda^N,&1\leq s\leq3,\\
\lambda^{N+1},&4\leq s<M,
\end{cases}
\qquad P_p=(1-R_p)/H.
\tag{4}
\]
Here \(p\geq1\), so the first case has \(N\geq1\).
Each complete coefficient pair at degrees \(aM,aM+3\) evaluates to
\((1-t)\lambda^a\); the middle case includes an unpaired
\(\lambda^N\). Finite geometric summation proves (4), and gives
\[
0<P_p<2,\qquad P_p\geq1/9\quad(p\geq4).
\tag{5}
\]
All evaluated denominators are odd. Since \(v_2(H-1)=3\), define
\[
\chi_M(p)=v_2(R_p)-p=
\begin{cases}
0,&s=0,\\
3-s,&1\leq s\leq3,\\
M-s,&4\leq s<M.
\end{cases}
\tag{6}
\]
Thus \(0\leq\chi_M(p)<M\).
The inverse is \(1-3X^3\) through degree \(M-1\). At degree \(M\)
it acquires \(3^{k+1}\), and at \(M+3\) the negative coefficient
\(-3^{k+2}\). Formula (4) includes these and later resets; it is
not a pre-return calculation.

## Natural controls with whole-future pd rows

For an integer \(b\geq1\), prescribe
\[
w_b=1^D\mathcal B_k1^E\mathcal B_{k'}1^F,\qquad
(D,E,F)=(300b,450b,675b),\quad
(k,k')=(4b-1,6b-1).
\tag{7}
\]
Apply the author-tier-0
[[theory/g1_tower/L829_finite_pd_profile_completion/_index|finite natural completion]]:
append three times the one-count zeros and take its specified least
positive natural residue. That argument certifies every future score
below the first appended zero, without assuming convergence.

The three long-run peak scores are
\[
900b,\qquad726b+4,\qquad465b+8.
\]
All short bridge runs have depth two and lower scores. Subtracting five
per odd step and comparing with the next long-run peak proves that the
first two runs have exactly
\[
P=\left\lfloor\frac{174b-4}{5}\right\rfloor+1\leq35b,\qquad
P'=\left\lfloor\frac{261b-4}{5}\right\rfloor+1>36b
\tag{8}
\]
initial pd points. Later peaks are lower; the last run and padded future
supply the end condition. Therefore all ranks
\[
4\leq p\leq P,\qquad4\leq q\leq36b
\tag{9}
\]
give actual pd rows in the first two runs. Their reversed depth blocks
are disjoint, since \(E-q+1>D\). The H1 construction's ranks
\(p=\lceil D/25\rceil=12b\) and \(q=\lceil E/25\rceil=18b\)
belong to (9). So do \(p=12b+1,q=18b+1\), the first reset
ranks, their following negative coefficients, and \(q=36b\).

For the canonical pointed selection, take the last pd point of the
first run, of depth \(A_*=D-P+1\), and the first \(q\) points of
the second. Its next pd point is precisely the second run's start:
\[
\delta=(174b-4)\bmod5,\qquad 3E=5A_*+2L_k-\delta.
\]
The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/pd_jumps|canonical core inequality]]
therefore applies. The ratio of the later core to the old core tends
to zero as \(b\) grows. This is the actual moving-anchor construction,
not merely two individually pd states.

## Same determinant, exact phases and complete content

Write \(z+1=2^E v\) at the second run, and \(f=3^E v-1\) at its
exit. The literal series there is
\[
F_f(X)=H_{k'}(X)+3^{k'+1}X^{L_{k'}+F}F_g(X),
\tag{10}
\]
where \(g\) is the third even exit.
Since \(L_{k'}+F=693b-2>q\), its reciprocal below degree \(q\)
is exactly that of \(H_{k'}\). Let \(Q_q\) denote its finite
evaluation, and \(J'_q\) the original one-run panel. Equations
(4)--(5) give
\[
J'_q=\frac{1+3^E vQ_q}{2^q}>
\frac{3^{E-2}v}{2^q}>0,\qquad
v_2(J'_q)=\chi_{18b}(q).
\tag{11}
\]

For the exact valuation, evaluate (10) in \(\mathbb Q_2\), where
\(F_f(\rho)=-3^E v\). After multiplication by \(Q_q\), the
numerator in (11) differs from \(R'_q=1-H_{k'}(\rho)Q_q\) by a
term of valuation at least \(693b-2\). But
\(v_2(R'_q)=q+\chi_{18b}(q)<q+18b\leq54b\), so the smaller
valuation cannot cancel. This uses one actual tail's finite units and
binary evaluation, not a real evaluation of its infinite reciprocal.

The first reciprocal has degree below \(p\), so
\(\deg(PH_k)\leq p-1+L_k-1\). The mixed cutoff
\(h=E-D+p-q\) exceeds that degree throughout (9).
The complete-convolution hypothesis of the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/mixed_runs|exact mixed-run formula]]
is thus proved, and the boundary correction vanishes. That formula
gives the SAME original integer panel:
\[
\boxed{\quad
J_{p+q}=\frac{R_p}{2^p}J'_q+
 2^{L_k+E-p-q}3^{-2k}vP_p.
\quad}
\tag{12}
\]
The terms are combined before ternary division. In the integer-cleared
version the full ternary factor is \(3^{2k+p-1}\), exactly as in
the mixed-run formula; the resulting \(J_{p+q}\) is a ternary unit.

For \(p\leq35b\), equations (4)--(5) imply
\[
|R_p|\geq(8/9)^{12b+1}>2^{-3b},\qquad0<P_p<2.
\tag{13}
\]
Use \((8/9)^5>1/2\) and \(12b+1\leq15b\) for the strict bound.
By (11) and (13), the endpoint term of (12), divided by the absolute
value of its first term, is less than
\[
\frac{2^{465b-1}}{3^{458b-4}}<\frac12.
\tag{14}
\]
Indeed \(3^{458b-4}>2^{687b-6}>2^{465b}\). Consequently
\[
\operatorname{sign}J_{p+q}=\operatorname{sign}R_p,\qquad
|J_{p+q}|>\frac{3^{450b-2}v}{2^{p+q+3b+1}}.
\tag{15}
\]
The binary content is exact:
\[
\boxed{\quad
v_2(J_{p+q})=\chi_{12b}(p)+\chi_{18b}(q)<30b.
\quad}
\tag{16}
\]
The first term of (12) has this valuation. The second has valuation
\(L_k+E-p-q\geq391b-2>30b\), because \(P_p\) is a binary unit.
It cannot change the smaller valuation.

There is no hidden odd row or column content in the original matrix for
\(p\geq4\). Put \(a=(e+2)/2\), where \(e=3^D u-1\) is the
first even exit. The literal pattern \(0110\) gives a second matrix entry
\(a_4=3(T^4(e)+1)\), three columns after its first postzero
entry, with
\[
8a_4=27a+12,\qquad3\nmid a.
\tag{17}
\]
The first row contains both entries, and the last column of the first
block contains them in two rows. Their odd gcd is one.
Every other old row and earlier old column contains \(a\) and a
product of powers of two and three with \(u\); their odd gcd is also
one, since \(2a=3^D u+1\). Each later row contains a pure multiple
of \(v\) in the first column and its diagonal \((f+2)/2\), coprime
to \(3v\). Each later column contains that diagonal and a pure
multiple of \(v\) in the first old row: the complete-convolution
margin puts that sample inside the second odd run. These comparisons
cover all rows and columns. Dividing binary row or column contents
cannot create an odd common divisor.

It follows that after full original row and column content and remaining
binary and ternary content, the absolute value is exactly
\[
\left|\frac{J_{p+q}}{
 2^{\chi_{12b}(p)+\chi_{18b}(q)}}\right|
 >\frac{3^{450b-2}}{2^{104b+1}}>3^{300b}=3^D.
\tag{18}
\]
For the last inequality use \(3^5>2^7\), which gives
\(3^{150b-2}>2^{210b-3}>2^{104b+1}\).
Its first depth is \(A=D-p+1\leq D\). The transported residue is
\(2^{-(p+q+\chi_{12b}(p)+\chi_{18b}(q))}\) modulo \(3^A\);
its least absolute representative is at most \((3^A-1)/2\).
Both the original and transported thresholds remain below the same
corresponding integer. Binary content has not been spent twice.

In particular, at \(p=12b,q=18b\) both reciprocal residuals
tend to zero, the number of literal returns tends to infinity, and
the canonical pointed core ratio tends to zero on this same orbit.
If \(\mathcal N\) is the primitive magnitude divided by its
transported least-residue bound, (18) gives \(\mathcal N>2\).
Consequently no bound
\[
\mathcal N\leq\varepsilon(|R_p|,|R'_q|,v/u_*,1/b),
\qquad\varepsilon(t_1,t_2,t_3,t_4)\longrightarrow0
\quad\text{as all }t_i\longrightarrow0,
\tag{18a}
\]
holds uniformly under just these finite natural conditions; here
\(u_*\) is the actual canonical last-pd core. This is the
quantitative local implication refuted, not an estimate using an
additional whole-H1 hypothesis.

## The pointed value also survives its odd contents

At the canonical last old pd point, (12) has \(p=1\),
\(P_1=1\), \(R_1=1-H<0\), and first depth \(A_*\).
Its convolution margin is stronger. The same comparison, with
\(|R_1|\geq8/9\), gives for \(4\leq q\leq36b\)
\[
j_q<0,\qquad
|j_q|>\frac{3^{450b-2}v}{2^{q+3}},\qquad
v_2(j_q)=2+\chi_{18b}(q)\leq18b+2.
\tag{19}
\]

Only the first row and first column can have odd content; the later
ones have the preceding coprime diagonal comparison. Let
\(c=9^k-8^k<3^{2k}\). Exact bridge transport gives
\[
2\,3^{2k}a=2^{L_k+E}v-8c.
\tag{20}
\]
Their odd contents divide \(\gcd(a,v)\), hence divide \(c\);
three divides no row content because \(j_q\) is a ternary unit.
Row division cannot increase any original column gcd. The total odd
content is therefore at most \(c^2<3^{4k}\).
After these divisions and full binary removal the magnitude exceeds
\[
\frac{3^{434b+2}}{2^{54b+5}}>3^{300b}>3^{A_*}.
\tag{21}
\]
If an odd factor \(g\) was removed, the transported residue also uses
\(g^{-1}\) modulo \(3^{A_*}\). Its least absolute representative is
still at most \((3^{A_*}-1)/2\). Neither this paid division nor the
contracting core ratio supplies a strict upper bound.

## Arbitrarily many coherent finite pairs

For any \(m\geq1\), take \(m+2\) long runs with
\[
D_i=75\,2^{m+1-i}3^i,\qquad0\leq i\leq m+1,
\]
and put \(\mathcal B_{D_i/75-1}\) between runs \(i,i+1\).
Complete this entire finite word by L829. Each triple \(0\leq i<m\)
is (7), with \(b=2^{m-1-i}3^i\). Each successive peak drop is
\(29D_i/50-4>0\). Relative to the start time of run \(i\),
every short bridge peak is at most \(4-2D_i\), whereas the
next long-run peak is \(121D_i/50+4\). This comparison also
applies when their absolute scores are negative. Later long-run peaks
and the padded future are lower than that next peak. Thus (8),
the canonical pair, and the stated pd rows
keep their full-future warrants at every one of these \(m\) triples.
Equations (18) and (21) hold on that ONE completed natural trajectory.

The number of coherent pairs and their depths can both be arbitrarily
large. The seed depends on the chosen finite word. No infinite natural
decoder or H1 example follows. Requiring any specified finite number of
consecutive instances of these local reciprocal conditions does not
repair the tested individual-panel supplier.

## Decisions and remaining link

The first attempted correlation uses a short reciprocal after many
genuine returns. The polynomial \(1-3X^3\) sees an unbounded number of
literal return zeros in (7), but the pointed value retains the cost
(21), with the canonical core contraction.
**Post-mortem:** the short reciprocal does not control its pairing with
the integer core.

The changed attempt enlarges the old block and crosses the first
reset boundaries in both reciprocals. Equations
(4), (12), and (16) cover the entire range (9). Signs change at the
stated phases, while the full primitive magnitude stays above \(3^D\).
**Post-mortem:** the endpoint is too small to cancel the actual signed
first term, and the geometric saving carries a paid binary valuation.
The first missing periodic coefficient and later resets do not repair
this supplier.

The further repair requires several consecutive pairs on one natural
orbit. The coherent completion supplies any finite number with the same
costs. **Post-mortem:** finite coherence alone gives no gain for these
individual panels. A joint determinant spanning more long runs is a
different test. The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/three_run_panels|three-run calculation]]
constructs that test when the oldest rows have not yet sampled the
second bridge, and retains all its endpoint and content costs.

The supported choice retains exact reciprocal phases as arithmetic data,
but rejects return counts, short inverses, their first resets, and
finitely many local repetitions as substitutes for the signed norm.
No whole-H1 upper-bound link moved. Beyond the three-run calculation,
the next open operation couples the old rows to a second sampled bridge,
or uses another whole-tail estimate that defeats these finite controls
without discarding their literal units. It must retain a proved H1
selection, full evaluated content, and the original auxiliary's
nonvanishing. A larger rank census does not establish that estimate.

The [[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/evidence/_index|exact evidence]]
checks actual natural completions, original matrices, reciprocal resets,
binary valuations, full content, and coherent pairs. The unbounded results
rest on the written proofs. All standing is author-recorded; no outside
theorem or independent tier is imported.
