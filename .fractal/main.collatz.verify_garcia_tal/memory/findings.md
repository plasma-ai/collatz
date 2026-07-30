---
name: findings
desc: ...
tags: []
sources: []
created: 2026-07-30T02:02:04Z
updated: 2026-07-30T02:02:04Z
---

# findings

29.1

Artifact root for every relative path below:
`/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_garcia_tal/.fractal/main.collatz.verify_garcia_tal/`.

## Rung 1

### Independent statement

Write \(M\) for the paper's fixed multiplier (to avoid confusing it with a
counted integer). Fix

\[
d\geq 2,\qquad M>d,\qquad (M,d)=1,\qquad M<d^{d/(d-1)},
\]

a complete system \(R_d\) of nonzero representatives modulo \(d\), and the
Hasse map

\[
H(x)=
\begin{cases}
x/d,&d\mid x,\\
(Mx-\phi(Mx))/d,&d\nmid x,
\end{cases}
\]

where \(\phi\) selects the representative in \(R_d\). This is the setup on
paper pp. 245--247
(`frozen/garcia_tal_dossier/source_numbered.txt`, lines 13--27 and 80--85).
On \(\mathbb N^*\), put
\[
u\sim v\quad\Longleftrightarrow\quad
(\exists r\in\mathbb N)\ H^r(u)=H^r(v),
\]
and let \(P\) be any complete set of representatives for
\(\mathbb N^*/{\sim}\) (paper p. 249, lines 179--185).

**Garcia--Tal Theorem 1, in my notation.** Every such transversal \(P\) has
Banach density zero. More quantitatively, Proposition 1 supplies
\(\delta _1,\delta _2\in(0,1)\) and
\[
N(k)=\lfloor\log_d k\rfloor,\qquad
g(k)=\#\{1\leq n\leq k:H^{N(k)}(n)\geq n k^{-\delta _1}\},
\qquad g(k)=O(k^{\delta _2}),
\]
and the proof obtains, for **every** \(a,k\in\mathbb N^*\),
\[
\tag{GT(6)}
\#\bigl(P\cap\{a,a+1,\ldots,a+k-1\}\bigr)
\leq
2(\lfloor\log_d k\rfloor+1)
\bigl(k^{1-\delta _1}+g(k)\bigr).
\]
Proposition 1 and the definition of \(g\) are on paper p. 248, lines
132--137; Theorem 1 and (6) are on p. 249, lines 179--193. The displayed
inequality is also visually legible on the supplied `page-5.png`.

The quantifiers and constants are therefore:

- \(\delta_1,\delta_2\) depend on the fixed \(M,d\), as the paper explicitly
  writes. The constant hidden in \(g(k)=O(k^{\delta_2})\) is not given and is
  not claimed uniform while the Hasse system varies; once the system is fixed,
  it is independent of \(a,k,P\), and of any orbit subsequently embedded in
  \(P\).
- Inequality GT(6) is uniform in both window position \(a\) and positive
  length \(k\), and it applies to every complete transversal \(P\). There is
  no large-\(k\) restriction in (6) itself. Replacing \(g(k)\) by a power bound
  uses the asymptotic \(O\)-statement and therefore has a finite small-\(k\)
  threshold.
- The object explicitly counted by GT(6) is a set of **integer seeds** in a
  window—namely, one representative from each synchronized equivalence
  class—not visits along a fixed orbit.

The phrase “for every infinite Collatz orbit” is **not** in Theorem 1. It is
the following Corollary 1: if an \(H\)-orbit \(O(n)\) is infinite, its distinct
points are pairwise \(\sim\)-inequivalent (otherwise the orbit is eventually
periodic), so one may choose a transversal \(P\) with \(O(n)\subseteq P\).
This is stated and proved on paper p. 249, lines 194--200. Consequently the
same quantitative GT(6), not merely its Banach-density limit, does bound
\(\#(O(n)\cap[a,a+k))\): choose that \(P\) and use set inclusion. Thus the
scout's wording compresses Theorem 1, its proof bound (6), and Corollary 1;
it is not the literal theorem statement, but the quantitative orbit
consequence is valid.

### Clock convention

For \(d=2\), \(M=3\), \(R_2=\{0,-1\}\), the paper itself identifies \(H\) with
its Collatz function \(T\) (p. 245, lines 25--27), and the defining formula
gives
\[
T(x)=x/2\quad(x\ {\rm even}),\qquad
T(x)=(3x+1)/2\quad(x\ {\rm odd}).
\]
This is the shortcut clock, neither the full clock whose odd step is
\(3x+1\) nor the odd-to-odd Syracuse clock. The paper has no \(v_j\)
variable. If \(x_j\) is odd and
\(v_j=v_2(3x_j+1)\), its next odd point is reached after \(v_j\) paper-\(T\)
steps: one odd shortcut step and \(v_j-1\) even halvings. Those multiplicities
are encoded as runs of divisible states; the paper's
\(\ell(n,k)=\#\{0\leq s<k:d\mid H^s(n)\}\) counts the divisible steps
(p. 247, lines 108--112). GT(6) counts orbit *values as a set*, not these
clock-step multiplicities.

**RUNG-1 VERDICT: holds.** The literal theorem is a seed-transversal census,
not an orbit theorem, but Corollary 1 plus the arbitrariness of \(P\) transports
the exact uniform window bound to every infinite orbit.

## Rung 2

### (i) Quantifier transport

GT(6) does not directly count a fixed trajectory. The needed transport is,
however, valid and uses more than Banach density zero:

1. If \(O(n)\) is an infinite *set* of values and \(u=H^i(n)\),
   \(v=H^j(n)\) are distinct with \(i<j\), then
   \(H^r(u)=H^r(v)\) for some common \(r\) would give
   \(H^{i+r}(n)=H^{j+r}(n)\). Determinism would make the tail periodic, hence
   \(O(n)\) finite, a contradiction.
2. Thus distinct orbit points occupy distinct synchronized equivalence
   classes (5). Select those orbit points as the representatives of their
   classes and arbitrary representatives of the remaining classes. This
   produces a complete \(P\) with \(O(n)\subseteq P\).
3. GT(6) applies to this \(P\) for every \(a,k\), so
   \[
   \#(O(n)\cap[a,a+k))\leq
   2(\lfloor\log_2k\rfloor+1)(k^{1-\delta_1}+g(k)).
   \]

This is exactly the paper's Corollary 1 argument (paper p. 249,
`source_numbered.txt` lines 194--200), but retaining the quantitative
inequality from lines 190--193 rather than throwing it away after taking the
Banach-density limit. The counted set really does contain all values of the
one fixed orbit; this is not an inference from an almost-all seed census.

### (ii) Uniformity

The same \(\delta_1,\delta_2,g\), and the same implied constant in
\(g(k)=O(k^{\delta_2})\), work for every \(a,k,P\) after the Hasse map is
fixed. Neither the orbit's seed, its minimum, its initial height, nor the
window index enters GT(6). Choosing a different \(P\) for a different orbit
does not change the bound. If \(g(k)\leq C_0 k^{\delta_2}\) only for
\(k\geq k_0\), the finitely many dyadic blocks with \(2^j<k_0\) are paid
separately; \(k_0,C_0\) are map-level, not orbit-level.

For the dossier's internal classical proof, the explicit uniform statement is
\[
\delta_1=\frac1{20},\quad \delta_2=\frac{199}{200},\quad
g(k)\leq3k^{199/200}\quad(k\geq2^{29}).
\]
The strength of this proof is audited under Rung 4; B1 uses it conditionally
as stated and also records the generic reason any
\(0<\delta_1,\delta_2<1\) suffices.

### (iii) Injectivity and clock multiplicity

A divergent positive \(T\)-orbit is not eventually periodic, hence every
shortcut-clock value is distinct (the same elementary argument is also the
tier-1 L325(a) statement). Therefore
\[
\sum_{t\geq0}\frac1{T^t(n)}
=\sum_{y\in O(n)}\frac1y.
\]
The paper counts the set on the right. If \(x_p\) is an odd point and
\(v_p=v_2(3x_p+1)\), then the transition to \(x_{p+1}\) occupies \(v_p\)
shortcut steps, but its intermediate even values are distinct additional
members of \(O(n)\). Each odd point itself occurs once. Thus convergence of
the full paper-orbit sum is stronger than convergence of the odd-point
subseries; no uncounted visit multiplicity is being discarded.

### (iv) Independent summation

For \(B_j=[2^j,2^{j+1})\), substitute \(a=k=2^j\) into GT(6). For all
sufficiently large \(j\),
\[
\begin{aligned}
\sum_{y\in O(n)\cap B_j}\frac1y
&\leq 2^{-j}\#(O(n)\cap B_j)\\
&\leq2(j+1)\left(2^{-\delta_1j}
 C_0\,2^{-(1-\delta_2)j}\right).
\end{aligned}
\]
Both series converge because \(\delta_1>0\) and \(1-\delta_2>0\).
The omitted blocks are a finite family; more explicitly, distinctness gives
at most \(2^j\) orbit values in \(B_j\), hence contribution at most \(1\) per
block.

Keeper leg B1 independently instantiates the explicit dossier constants. It
uses the exact rational majorants
\[
2^{-j/20}\leq(39/40)^j,\qquad
2^{-j/200}\leq(399/400)^j,
\]
certified by \(2\cdot39^{20}\geq40^{20}\) and
\(2\cdot399^{200}\geq400^{200}\). It pays \(29\) for blocks \(0\leq j<29\)
and evaluates the remaining linear-geometric tails exactly. Its printed
verdict and reconstruction check are in
`memory/harness/b1_bound_summation/output.txt`; no asymptotic hand-off remains.

**RUNG-2 VERDICT: holds.** The historic seed-census-to-orbit failure does not
occur: the paper explicitly embeds an infinite orbit into a collision-free
transversal, GT(6) is uniform in window location, and the power-saving series
is summable with all early blocks paid.

## Rung 3

### The \(z_1=0\) boundary

In Fundamental Lemma 3, put
\(\beta=2^{\lfloor\log_2 k\rfloor}\), so \(1\leq\beta\leq k\).
The printed instruction asks for \(z_1\in\mathbb N^*\) satisfying
\[
z_1\beta<x\leq(z_1+1)\beta
\]
(paper p. 248, `source_numbered.txt` lines 153--161). Such a positive
\(z_1\) does not exist when \(1\leq x\leq\beta\). The unique universal
choice is
\[
z_1=\left\lfloor\frac{x-1}{\beta}\right\rfloor\in\mathbb N,
\]
which is \(0\) precisely on that boundary range.

This repair preserves the two-translate cover. For
\(y=x+t\), \(0\leq t<k\), set \(a=y-z_1\beta\). Then
\[
1\leq a\leq \beta+k-1.
\]
If \(a\leq k\), the first residual is in \([1,k]\). If \(a>k\), then,
using \(\beta\leq k\),
\[
1\leq a-\beta\leq k-1,
\]
so the second residual is in \([1,k]\). This proves exactly the assertion
used on lines 160--166, including \(x=1\), \(x=\beta\), and \(k=1\).
When the chosen translate is \(z=0\), Proposition 2 already gives
\(H^N(s_1)=H^N(s_2)\); no positive-shift hypothesis from Lemma 1 is needed.
Thus this is a real boundary typo and the dossier's \(z_1=0\) repair is
correct, not a mathematical gap. Replacing the floor by a ceiling would
destroy \(\beta\leq k\), so it is not an alternative repair.

### Shortcut versus odd clock

The paper and L325 use the identical shortcut map
\[
T(x)=\begin{cases}(3x+1)/2,&x\ {\rm odd},\\x/2,&x\ {\rm even}.
\end{cases}
\]
For an odd value \(x_p\), write \(v_p=v_2(3x_p+1)\). The next odd value is
\[
x_{p+1}=\frac{3x_p+1}{2^{v_p}},
\]
and it occurs after exactly \(v_p\) shortcut steps: the first performs the
odd branch's one division and the remaining \(v_p-1\) halve even values.
Hence the L325 odd-point sequence is literally a subsequence of the paper's
shortcut orbit, not a different dynamical system.

GT plus the Rung-2 bridge proves the stronger statement
\[
\sum_{y\in O_T(n)}\frac1y<\infty
\]
for every infinite shortcut orbit. A divergent positive \(T\)-orbit is
infinite and injective by tier-1 L325(a), so selecting its odd values gives
verbatim
\[
\sum_{p\geq0}\frac1{x_p}<\infty,
\]
which is FLOOR as pinned in L393 lines 17--24. Alternatively, tier-1 L325(c)
licenses the equivalent odd-block occupancy condition; its hypotheses
(pairwise-distinct odd points) are supplied by divergence. No full-clock
\(3x+1\) values, no \(v_p\)-weighted visit sum, and no almost-all seed
statement is substituted.

**RUNG-3 VERDICT: holds.** The source has a genuine \(z_1\in\mathbb N^*\)
boundary typo, correctly repaired by allowing zero; the map and odd-clock
seam close exactly, and the conclusion is L393's FLOOR verbatim (indeed via a
stronger full-shortcut-orbit reciprocal sum).

## Rung 4

### Author rerun

The frozen program was copied to
`tmp/harness/rung4_author_rerun/audit.py`; nothing under `frozen/` was
executed or modified. The bounded command was

```text
python audit.py --max-n 700 --max-depth 12 --max-shift 14 \
  --max-k 128 --max-x 512 --census-power 18
```

under the local Python 3.13.12 venv. Its substantive output through
`OVERALL PASS` matches frozen `audit_output.txt` byte-for-byte:

- 136,500 affine-shift checks;
- 4,096 parity words at depth 12;
- 4,227,072 floor-translation cover checks;
- ceiling mutation witness \((k,\beta,x,y,a,b)=(3,4,2,4,4,0)\);
- every census row \(N=4,\ldots,18\), including \(g(2^{18})=63{,}007\);
- periodic mutation \((27,62,69,2)\);
- both exponent certificates.

`tmp/harness/rung4_author_rerun/substantive_diff.txt` has zero bytes.
Only nonmathematical timing lines differ.

### What Heppner is used for

The paper's Proposition 1 requires constants
\(\delta_1,\delta_2\in(0,1)\) such that, with
\[
N=\lfloor\log_2k\rfloor,\qquad
g(k)=\#\{1\leq n\leq k:T^N(n)\geq n k^{-\delta_1}\},
\]
one has \(g(k)=O(k^{\delta_2})\) (paper p. 248,
`source_numbered.txt` lines 132--137). Proposition 2, Lemma 3, and GT(6)
use exactly this all-\(k\) asymptotic strength, not the finite census rows.

The dossier discharges it as follows, and each step was re-derived.
For a length-\(N\) parity word with \(q\) odd steps,
\[
2^N T^N(n)=3^q n+c,\qquad 0\leq c\leq3^N-2^N.
\]
Both identities follow by induction: an odd step sends
\((q,c)\) to \((q+1,3c+2^t)\), while an even step leaves both unchanged
apart from time; the all-odd recurrence gives the upper envelope.

Set \(\delta_1=1/20\). There are at most \(k^{4/5}\) inputs
\(n\leq k^{4/5}\). For \(n>k^{4/5}\), \(k\geq2^{29}\), and
\(T^N(n)\geq nk^{-1/20}\), the carry term obeys
\[
\frac c{2^N}<\left(\frac32\right)^N
\leq k^{7/10}
\leq\frac12k^{3/4}
<\frac12nk^{-1/20}.
\]
Here \(3^{10}<2^{17}\) gives
\(\log_2(3/2)<7/10\), and \(k^{1/20}\geq2\) already from
\(k\geq2^{20}\). The main term therefore gives
\[
3^q>\frac14k^{19/20}.
\]
If \(q<11N/20\), then \(3^5<2^8\) yields
\[
3^q<2^{22N/25},
\]
whereas \(k\geq2^N\) gives
\[
\frac14k^{19/20}\geq2^{19N/20-2}.
\]
The latter exponent exceeds the former for \(N\geq29\), exactly because
\(7N>200\). Hence every large-\(n\) exception has \(q\geq11N/20\).

For every \(N\), parity words and residues modulo \(2^N\) are bijective.
One all-depth proof is: the parity word determines \(q,c\), and two inputs
with that word satisfy
\(2^N\mid3^q(n-n')\), hence \(n\equiv n'\pmod{2^N}\); conversely, equal
residues retain equal parity after each branch and descend to equal residues
modulo \(2^{N-1},2^{N-2},\ldots\). There are \(2^N\) objects on both sides.
Since \(2^N\leq k<2^{N+1}\), a residue occurs at most twice in
\(\{1,\ldots,k\}\).

The exact Chernoff estimate is
\[
2^{-N}\sum_{q\geq11N/20}\binom Nq\leq e^{-N/200}.
\]
Besides checking the dossier's standard
\(\cosh u\leq e^{u^2/2}\) derivation (Markov at \(u=1/5\)), keeper B2 gives
a disjoint exact certificate: for \(y=11/9\), the normalized tail is at most
\(r^N\), where
\[
r^{20}=A:=\frac{10^{20}}{9^9\,11^{11}}.
\]
A rational Taylor upper bracket verifies
\(A e^{1/10}\leq1\), hence \(r\leq e^{-1/200}\), for every \(N\).
An exact binomial sweep for \(29\leq N\leq200\) checks the root-free
inequality \((\mathrm{tail}/2^N)^{20}\leq A^N\), but the preceding analytic
certificate—not the finite sweep—carries the universal quantifier.

Thus the large-\(n\) exceptions number at most
\[
2^{N+1}e^{-N/200}\leq2k^{199/200}.
\]
The dossier's conversion is valid: \(k<2^{N+1}\) and
\((N+1)\log2<N\) for \(N\geq29\), so
\(e^{-N/200}\leq k^{-1/200}\), while \(2^N\leq k\).
Adding the small-\(n\) family gives
\[
g(k)\leq k^{4/5}+2k^{199/200}\leq3k^{199/200}
\qquad(k\geq2^{29}).
\]
This is Proposition 1 at its full used strength with
\((\delta_1,\delta_2)=(1/20,199/200)\). Finite depths \(4\)--\(18\) in the
author harness are checks only; no finite-to-infinite extrapolation is used.

### Structurally disjoint reproduction

Keeper D1 is `memory/harness/d1_reverse_lift/check.py`. The author's parity
leg sweeps residues forward and constructs the affine \((q,c)\) carrier.
D1 instead starts from parity prefixes and recursively lifts each prefix to
the two candidate residue classes, testing only the next shortcut parity; it
never computes a carry. It independently obtains one word and residue at
depth \(0\), then \(2^N\) of each through depth 12.

The author's translation leg explicitly loops over all \((k,x,y)\). D1 proves
the residual bounds algebraically from \(\beta\leq k<2\beta\), and obtains the
represented check count by the closed formula
\[
512\sum_{k=1}^{128}k=4{,}227{,}072,
\]
without enumerating a triple. Its printed output ends
`D1 VERDICT: author parity and translation counts reproduced disjointly`;
the mutated lift multiplier \(2\) fails immediately. These enumeration
directions do not share the author's affine-carry or triple-loop bug classes.

**RUNG-4 VERDICT: holds.** The author rerun matches, the replacement proves
the cited exceptional census uniformly at every required depth, and B2 plus
D1 independently certify the load-bearing constants and finite carriers.

## Rung 5

### Exact Archimedean consumption site

The escape from L393(c)'s disjunctive finite-word fence occurs before the
dyadic summation, in the exceptional drop census:
\[
g(k)=\#\{1\leq n\leq k:T^{\lfloor\log_2k\rfloor}(n)
\geq nk^{-1/20}\}.
\]
This compares a finite parity prefix with the **Archimedean magnitude of its
integer representative** \(n\) and with the interval scale \(k\). In the
explicit proof, the load-bearing line is the split
\[
n\leq k^{4/5}\quad\hbox{versus}\quad n>k^{4/5}
\]
and, on the second side, domination of the positive affine carry by
\[
\frac c{2^N}<\frac12nk^{-1/20}
\]
(`AUDIT.md` lines 98--122). A parity word alone supplies \(q,c\), but cannot
decide that inequality without the actual seed's ordered size. The paper then
uses a second Archimedean structure in Lemma 3: actual integer translates of
the ordered interval \([x,x+k)\) by multiples of
\(2^{\lfloor\log_2k\rfloor}\) (`source_numbered.txt` lines 153--178).
Finally, the bridge partitions actual positive integer values into
\([2^j,2^{j+1})\). These are exact consumption sites, not a generic appeal to
“arithmetic.”

### \(3n-1\) twin

Take \(R_2=\{0,1\}\) instead of \(\{0,-1\}\) in the paper. Its Hasse map is
\[
T_-(n)=n/2\quad(2\mid n),\qquad T_-(n)=(3n-1)/2\quad(2\nmid n),
\]
and all Garcia--Tal hypotheses still hold. The signed affine identity is
\[
2^NT_\pm^N(n)=3^qn\pm c,\qquad0\leq c\leq3^N-2^N.
\]
For the minus sign, an exceptional non-drop immediately implies
\[
\frac{3^qn}{2^N}\geq nk^{-1/20},
\]
because the carry is subtracted. Thus the same \(q\geq11N/20\) and binomial
tail argument works without even paying the plus-case small-\(n\) family:
\[
g_-(k)\leq2k^{199/200}\qquad(k\geq2^{29}).
\]
The paper plus the same bridge therefore proves that every infinite
\(3n-1\) shortcut orbit has convergent full-orbit, hence odd-point,
reciprocal sum. Exact harness `memory/harness/r5_twin/check.py` verifies the
signed carrier and census through depth 18; its all-depth conclusion is the
displayed inequality, not extrapolation. The printed final line is
`R5 TWIN VERDICT: the arithmetic sparsity theorem is sign-twin safe`.

This does not contradict L393(c)'s expressly layer-limited
\(+1\)-exclusivity. At odd time the two ledgers have opposite signs:
\[
y_{p+1}-y_p=\frac{1}{3R_p}\quad(+1),\qquad
y_{p+1}-y_p=-\frac{1}{3R_p}\quad(-1).
\]
Hence the minus ledger has the automatic positive budget
\(\sum_{q<p}1/R_q=3(x_0-y_p)<3x_0\), whereas the plus ledger banks an
increasing surplus. That is the deficit-ledger sign distinction asserted in
L393(c). Garcia--Tal's Archimedean window census is a different layer and
only forces sparsity of an infinite twin orbit; it neither asserts that such
an orbit exists nor proves orbit convergence.

**RUNG-5 VERDICT: holds.** The exact seed-size consumption site is the
exceptional drop/carry comparison (with integer interval translation behind
it), and the fully worked \(3n-1\) twin gives a compatible sparsity theorem,
not a false sign-blind convergence statement.

## Rung 6

The pure final implication
\[
\#(O\cap[2^j,2^{j+1}))=O((j+1)2^{\alpha j}),\quad\alpha<1
\quad\Longrightarrow\quad
\sum_{y\in O}1/y<\infty
\]
is intentionally model-agnostic. The premise is not.

Garcia--Tal's GT(6) is proved only for \(P\subset\mathbb N^*\) under the
arithmetic Hasse map. If one enlarges the state space to the L34 form
\(\mathbb N^*\sqcup G\), the abstract ghost points have no residue modulo
\(2^N\), no addition \(g+r2^N\), and their size map need not intertwine the
Hasse formula. Although an aperiodic ghost ray can be placed into an abstract
transversal of synchronized orbit classes, Lemmas 1--3 and the exceptional
seed census do **not** give GT(6) for that enlarged transversal. Applying the
paper only to its genuine-integer component says nothing about \(G\).

The specific L34 geometric ghost is also a consistency check rather than a
counterexample: its sizes grow at least geometrically, so its reciprocal sum
already converges. A hypothetical slow divergent ghost with, for example,
sizes comparable to \(i\) would have a divergent harmonic reciprocal sum, but
then its dyadic occupancy is of order \(2^j\), violating the power-saving
premise. The dossier cannot be run verbatim on it at the theorem-to-orbit
step.

**RUNG-6 VERDICT: holds.** The bridge is not class-transportable: its
load-bearing occupancy premise is an actual-integer theorem produced by
residue, translation, and seed-size arithmetic absent from sign-blind ghost
extensions.

## Manifest check

Run from
`/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_garcia_tal/.fractal/main.collatz.verify_garcia_tal/frozen/garcia_tal_dossier/`
with `shasum -c MANIFEST.sha256`, before any dossier content was read:

```text
audit_output.txt: OK
AUDIT.md: OK
audit.py: OK
FORMULATION.md: OK
heppner_fetch_headers.txt: OK
official.pdf: OK
page-4.png: OK
page-5.png: OK
source_compare.txt: OK
source_info.txt: OK
source_numbered.txt: OK
source.pdf: OK
source.txt: OK
```

All 13 manifested files passed. The exact PLAN spelling
`shasum -a 256 -c MANIFEST.sha256` was also rerun after the mathematical
work; `tmp/execute/manifest_sha256_rerun.txt` is byte-identical to the block
above (`manifest_diff.txt` has zero bytes).

## Reading order

The manifest check preceded every dossier-content read. The independent
Garcia--Tal restatement above was derived from `official.pdf`, an independent
`pdftotext -layout` extraction at
`tmp/pdf_independent/official_layout.txt`, the supplied
`source_numbered.txt`, and visual inspection of `page-4.png` and `page-5.png`.
It was written before opening `AUDIT.md`, `FORMULATION.md`, `audit.py`, or
`audit_output.txt`. Those files remained unopened through this write.

## Ledger reads

At `2026-07-30T01:32:26Z`, the sanctioned command
`git show main.collatz:math/lemmas.md` was filtered only for the needed rows
and saved as `tmp/execute/live_ledger_rows.txt`:

- L34: `status=proved`, `tier=1`.
- L325: `status=proved`, `tier=1`. Its statement licenses pairwise
  distinctness on divergent orbits and the five-way equivalence including
  odd-point reciprocal summability \(\Longleftrightarrow\) dyadic occupancy.
- L393: `status=proved`, **`tier=0`**. Its definition of FLOOR is exactly
  “every divergent positive \(T\)-orbit has
  \(\sum_j1/x_j<\infty\)” over successive odd values. Thus L325 supports the
  convention/equivalence bridge at tier 1, but “hence kill(DIV) and kill(FD)”
  consumes L393(a)'s factorization only at tier 0. The later report must give
  the contract's dual reading rather than silently promoting L393.

The statement pages were freshly extracted—not read from a worktree—with
`git archive 71976067e392dbeda874cf4c175938d8bd125ee7` into
`tmp/execute/pin71976067_fresh/`. The relevant pinned files are
`math/g2_divergence/L393_exact_factorization/_index.md` and
`math/g2_divergence/div/L325_divclose_equivalence_package/_index.md`, with
their `_proof.md` companions.

## Dossier discrepancies

The seed description says the dossier contains `SUMMARY.md`, but the frozen
directory and `MANIFEST.sha256` contain no such file. The 13-file manifest is
internally complete and passed; this is a seed-description discrepancy, not a
custody failure. `pdfinfo` reports six pages, Creator
`TeX output 2006.07.12:0935`, Producer `dvipdfm 0.13.2c`, even though the
journal issue is Acta Arith. XC.3 (1999). This metadata is consistent with a
later publisher-generated PDF but does not by itself authenticate provenance;
the mathematical source was read directly.

`source_compare.txt` ends `byte_identical=0`, which is the raw success status
of the likely `cmp` command, not a Boolean false: the manifest gives the same
SHA-256 for `official.pdf` and `source.pdf`, and an independent `cmp -s`
printed exit status \(0\). The PDFs are byte-identical; the label is merely
easy to misread.

## Harness index

- **B1 keeper candidate:** `memory/harness/b1_bound_summation/check.py`.
  Rerun: `python3 .fractal/main.collatz.verify_garcia_tal/memory/harness/b1_bound_summation/check.py --start-j 29 --partial-end 400`.
  Frozen printed output:
  `memory/harness/b1_bound_summation/output.txt`.
  It uses exact integers/Fractions. `--delta2-num 200` is the exercised
  failing input (captured in `negative_control.txt`); `--start-j 28` is also
  rejected. Boundary \(j=0\) is printed.

- **B2 keeper candidate:** `memory/harness/b2_chernoff/check.py`.
  Rerun: `python3 .fractal/main.collatz.verify_garcia_tal/memory/harness/b2_chernoff/check.py --min-depth 29 --max-depth 200`.
  Frozen output: `memory/harness/b2_chernoff/output.txt`; the
  `--threshold-num 10` failure is captured in `negative_control.txt`.
  Exact integers/Fractions carry every check; the all-depth result is analytic.

- **D1 keeper candidate (structurally disjoint):**
  `memory/harness/d1_reverse_lift/check.py`.
  Rerun: `python3 .fractal/main.collatz.verify_garcia_tal/memory/harness/d1_reverse_lift/check.py --max-depth 12 --max-k 128 --max-x 512`.
  Frozen output: `memory/harness/d1_reverse_lift/output.txt`; the
  `--branch-shift-multiplier 2` failure is captured in
  `negative_control.txt`. Its word-first lifting and symbolic count are
  disjoint from the author's residue-first affine sweep and triple enumeration.

- **Author rerun (scratch, not the disjoint leg):**
  `tmp/harness/rung4_author_rerun/rerun_output.txt`, with the bounded command
  recorded under Rung 4; substantive diff is empty.

- **R5 twin keeper candidate:** `memory/harness/r5_twin/check.py`.
  Rerun: `python3 .fractal/main.collatz.verify_garcia_tal/memory/harness/r5_twin/check.py --sign -1 --max-n 300 --max-depth 12 --census-power 18`.
  Frozen output: `memory/harness/r5_twin/output.txt`; invalid `--sign 0`
  is the exercised failure input in `negative_control.txt`. Boundary \(n=1\)
  is printed.

## Checklist pre-hits

No canonical failure has yet been found. The following exact named high-risk
modes were attacked:

- **"almost all" quietly upgraded to "all"** and **exceptional sets dropped
  from density arguments**: not hit. The orbit bound comes from embedding each
  fixed infinite orbit into a collision-free transversal; \(g(k)\) remains
  explicit throughout.
- **probabilistic or averaging heuristics presented as proofs**: not hit.
  Chernoff is used as an exact deterministic word-count bound, with an
  all-depth rational certificate.
- **Uniformity over an infinite family asserted from finitely many instances**:
  not hit. The affine/carry and parity claims have inductions for arbitrary
  \(N\), and the tail bound is analytic for arbitrary \(N\); depths 12 and 18
  are explicitly only checks.
- **finite verification (~2^71) cited as more than base-case coverage**: not
  hit for the same reason.
- **Reproducibility notes are claims**: attacked and survived. The substantive
  frozen author output reproduced exactly, and D1 used different primitives.
- **A harness leg with no failing input is decoration**: B1, B2, and D1 each
  state and exercise a failing input; all three also print the relevant
  smallest/empty-family boundary.

## Inbox arrivals

None. Passive metadata listing printed an empty JSON array; no inbox body was
opened. The subscription table also printed an empty JSON array. Both passive
checks were repeated at EXECUTE close with the same empty results; the seal
remained intact throughout.
