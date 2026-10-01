---
name: research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/market_proofs
title: Proofs and derivations behind the market
desc: |
  The four worthlessness proofs instantiated on the immunity
  carriers, the abc size/radical split, the Bugeaud-Laurent
  specialization, and the ESS uniform-count candidate proof with
  its normalization, nondegeneracy, and recovery lemmas.
tags: []
sources: []
created: 2026-07-30T05:25:41Z
updated: 2026-07-30T05:25:41Z
---

# Proofs and derivations behind the market

***

Every new statement here is Tier 0.  The strongest new mathematical claim is
labeled **Candidate proof**.  Published theorems are quoted in
`source_notes.md`; corpus claims are cited at their live tiers and not
re-proved.

## 1. The Archimedean rows are uniformly worthless

**Claim (L315 proposed market ladder; WORTHLESS-WITH-PROOF).**  Neither an
improved irrationality measure for \(\log_2 3\) nor a Baker-grade lower bound
for

\[
\Lambda=E\log2-k\log3
\]

can, when used only with the positive-cycle product identity over
\(\mathbb R\) and a lower floor on the cycle entries, exclude all
nontrivial cycles uniformly in \(k\).

**Proof.**  L5 (proved, tier 0) says more precisely that for every floor
\(B\ge1\), infinitely many integer pairs \((E,k)\), with
\(\Lambda>0\), admit real \(x_1=\cdots=x_k\ge B\) satisfying the exact cycle
product identity.  Those same integer pairs obey every true lower bound on
\(|\Lambda|\) or \(|2^E3^{-k}-1|\), no matter how sharp.  Hence the real
constraint system plus any such true bound remains consistent infinitely
often.  A contradiction must additionally consume integrality/divisibility,
orbit realizability, or the positions in \(\rho\), exactly the alternatives
in L5.  The \(+1\) lives in the additive \(\rho\)-channel (L146 P3, tier 0);
the delivered Archimedean inequality never sees it. ∎

This verdict is scoped.  Simons--de Weger's published argument combines
transcendence bounds with finite-\(m\) estimates and computation to exclude
nontrivial \(m\)-cycles for \(m\le75\) — the held source's figure
(`source_notes.md`), cited as that source's actual result, not as the
current published frontier.  That result is real.  What is proved worthless
is the proposed *uniform window-only* route.

## 2. The two abc channels

Assume the standard abc statement in the following explicit form: for every
\(\epsilon>0\), there exists \(K_\epsilon>0\) such that coprime positive
integers \(a+b=c\) satisfy

\[
c\le K_\epsilon\operatorname{rad}(abc)^{1+\epsilon}.
\tag{ABC}
\]

Put

\[
D=2^E-3^k>0.
\]

The three integers \(3^k,D,2^E\) are pairwise coprime: \(D\) is odd,
\(\gcd(D,3)=\gcd(2^E,3)=1\), and
\(\gcd(D,2)=1\).  Applying (ABC) to \(3^k+D=2^E\) gives

\[
2^E\le K_\epsilon(6\operatorname{rad}D)^{1+\epsilon},
\]

and therefore

\[
\boxed{\operatorname{rad}D\ge
{1\over6}\left({2^E\over K_\epsilon}\right)^{1/(1+\epsilon)}}.
\tag{1}
\]

Since \(\operatorname{rad}D\le D\), one also gets

\[
\boxed{D\ge
{1\over6}\left({2^E\over K_\epsilon}\right)^{1/(1+\epsilon)}}.
\tag{2}
\]

Moreover \(D<2^E\), so the exact conductor-structure fragment may be
displayed as the squarefull-excess bound

\[
{D\over\operatorname{rad}D}
<6K_\epsilon^{1/(1+\epsilon)}
 2^{E\epsilon/(1+\epsilon)}.
\tag{1a}
\]

**Size verdict (L315 proposed market ladder;
WORTHLESS-WITH-PROOF).**  If one discards the radical content and retains
only (2), the result is a true Archimedean lower bound for
\(|2^E-3^k|\).  It therefore falls exactly under the L5 argument in §1.
It contains no position of \(\rho\) and no additive sign datum.

**Radical verdict (L315 proposed market ladder; LIVE CARRIER).**  Formulas
(1) and (1a) do not factor through the real relaxation: they constrain the
factorization and squarefull excess of the actual integer conductor.  Thus
L5 does not kill them.
It can in principle feed the divisor projections and order/index calculations
on L568's `dlog_avoidance_count` ladder.  It still proves no Collatz
fragment by itself: a large radical neither identifies a usable divisor nor
controls \(\operatorname{ord}_p(2)\), the subgroup index, or the positions of
the exceptional discrete logs.  Those are the explicit ABC-RAD obligations
in `bridge_obligations.md`.  Raw (1) is twin-blind; the final bridge must
consume \(+1\) in the anchored carry windows.

## 3. Exact \(2\)-adic two-log fit and its obstruction

Consider an internal zero run in the \(2\)-adic expansion of \(3^{-d}\):
bits \(j,\ldots,j+r-1\) are zero and the bracketing bits \(j-1\) and
\(j+r\) are one.  Let \(m\) be the low-\(j\)-bit prefix.  Then

\[
2^{j-1}\le m<2^j,\qquad
v_2(3^d m-1)=j+r.
\tag{3}
\]

The valuation equality follows because
\(3^{-d}-m\) is divisible by \(2^{j+r}\), but not by \(2^{j+r+1}\).

If \(m\ne3^t\), Bugeaud--Laurent Theorem 3, specialized exactly as audited
in `source_notes.md`, gives

\[
j+r\le {48\over(\log2)^4}
\max\!\left\{
\log\!\left({d\over\log m}+{1\over\log3}\right)
 +\log\log2+0.4,\;10\log2,\;10
\right\}^{2}\log3\log m.
\tag{4}
\]

If \(m=3^t\), LTE gives the exact replacement

\[
v_2(3^{d+t}-1)=
\begin{cases}
1,&d+t\ \text{odd},\\
2+v_2(d+t),&d+t\ \text{even}.
\end{cases}
\tag{5}
\]

Equations (3)--(5) are a theorem-level, effective, per-prefix zero-run cap.
They do **not** yield the requested offset-uniform polylogarithmic bound in
\(d\).  For an internal run, (3) forces
\((j-1)\log2\le\log m<j\log2\).  Thus the right side of (4) carries a
factor comparable to \(j\); subtracting \(j\) leaves a permitted run length
linear in \(j\), even before the squared logarithmic factor grows.  No
elimination of the moving prefix height occurs.

The exact driver `padic_two_log_fit.py`:

- reproduces the tracked \(64\)-bit scan through \(d=10^6\), including all
  dyadic-bin maxima;
- reproduces the deep \(d=5\), bits 74--80 witness;
- computes every logarithm in (4) with rational interval arithmetic;
- certifies matching lower/upper floors for the final real bound.

At the \(64\)-bit maximum \((d,j,r,m)=(308414,9,26,265)\), the theorem caps
the total valuation at 152935, hence the run at 152926; the first excluded
run length is 152927.  At the deep witness
\((5,74,7,9950006745799417075771)\), the total cap is 1157122, the run cap
1157048, and the first excluded run length 1157049.  These are the exact
crossover values at the two recorded scales.

**Verdict (L568 `gap_cost_dlog_law` sharpening; LIVE CARRIER).**  The
published specialization supplies a valid effective cap at the exact additive
sign-site, so it is not killed by L5 and is not classified as a
window-only input.  Its first probe is quantitatively inert and structurally
offset-dependent: the missing bridge is not “a two-log bound” but a new
PREFIX-HEIGHT theorem eliminating or controlling the moving prefix height.
The sign-site is the \(-1\) in \(3^dm-1\), equivalently the \(-1\) in the
positive Mersenne carry \(2^g-1\); the abstract theorem receives Collatz
orientation through that identification.

Exact rerun:

```sh
python3 \
  collatz/research/g2_divergence/coset_minimum_reduction_l568/leads/gap_cost_dlog_law/evidence/padic_two_log_fit.py \
  --root "$PWD" \
  --output-dir /tmp/l568-padic-two-log-fit
```

## 4. A quantitative strengthening of L580

**Candidate proof (L580 ladder; Tier 0).**  Let

\[
B_W=\exp\!\left(
  (6(2W+1))^{3(2W+1)}(2W+2)
\right).
\tag{6}
\]

For all integers \(M,K\ge1\), on any divergent positive shortcut-\(T\) orbit, the
number of ordered anchor pairs separated by \(1\le W\le K\) consecutive
anchor hops and having both endpoint mantissas at most \(M\) is at most

\[
\boxed{
\left\lceil {M\over2}\right\rceil^2
\sum_{W=1}^{K} B_W.}
\tag{7}
\]

For adjacent hops alone the per-ordered-endpoint bound is

\[
B_1=\exp(4\cdot18^9).
\tag{8}
\]

**Proof.**  Fix \(W\) and odd endpoint mantissas \(m_0,m_W\).  L580
(proved, tier 0) supplies the expanded nondegenerate \(2W+2\)-term identity

\[
m_W2^{A_W}+\sum_{i<W}2^{A_i}3^{D_{i+1}}
-m_03^{D_0}-\sum_{i<W}2^{A_i+g_i}3^{D_{i+1}}=0.
\tag{9}
\]

Divide (9) by the nonzero term \(m_03^{D_0}\) and move it to the right.
This gives an ESS equation

\[
a_1x_1+\cdots+a_nx_n=1,\qquad n=2W+1,
\tag{10}
\]

with the \(2W+1\) coordinates explicitly

\[
\begin{aligned}
x_*&=2^{A_W}3^{-D_0},\\
x_{i,+}&=2^{A_i}3^{D_{i+1}-D_0},\\
x_{i,-}&=2^{A_i+g_i}3^{D_{i+1}-D_0}
 \qquad(0\le i<W),
\end{aligned}
\]

and fixed coefficients \(m_W/m_0,1/m_0,-1/m_0\), respectively.  As the
exponent vector

\[
(d_0,\ldots,d_W,g_0,\ldots,g_{W-1})
\]

ranges, the resulting tuple \(x\in(\mathbb Q^\times)^n\) lies in a
multiplicative subgroup generated by at most \(2W+1\) exponent directions.
Its rank is therefore \(r\le2W+1\).  Dividing by a nonzero term preserves
nondegeneracy: a vanishing subsum in (10) would be a proper vanishing
subsum of (9), excluded by L580's parity/strict-valuation proof.

ESS Theorem 1.1 now bounds the number of normalized tuples by

\[
\exp((6n)^{3n}(r+1))
\le \exp((6(2W+1))^{3(2W+1)}(2W+2))=B_W.
\]

L580's term-ratio recovery recovers the entire exponent word from the
normalized tuple: \(x_{i,-}/x_{i,+}=2^{g_i}\),
\(x_{i+1,+}/x_{i,-}=(2/3)^{d_{i+1}}\),
\(x_{0,+}=3^{-d_0}\), and
\(x_*/x_{W-1,-}=2^{d_W}\).  Thus no two exponent words have been
identified by the normalization.  A fixed word and \(m_0\) fix the source anchor
\(2^{d_0}m_0-1\); on a divergent orbit L29(i), already consumed by L580,
prevents a second visit.  There are exactly \(\lceil M/2\rceil\) positive
odd choices for each endpoint mantissa.  Summing the per-endpoint bound
over those ordered pairs and \(1\le W\le K\) proves (7).  At \(W=1\),
\(n=r=3\), giving (8). ∎

**Audit boundaries.**

- The claim counts solutions; it does not bound their heights.  It therefore
  supplies no explicit last occurrence, exponent cutoff, or source-anchor
  cutoff.
- It is uniform in the endpoint coefficients because ESS is uniform in its
  \(a_i\), but (7) still fixes \(M\) and \(K\).
- No intermediate mantissa enters (9), exactly as in L580.
- The \(+1\) is used: it becomes the positive Mersenne carry \(2^g-1\),
  whose two signed terms and strict \(2\)-adic ladder are what make (9)
  nondegenerate.  This is not a sign-blind \(S\)-unit count.

Thus this is a genuine quantitative fragment, but not the moving-threshold
bridge.  The missing legs are named in `bridge_obligations.md`.

The exact auxiliary probe checks the normalized equation and every recovery
ratio on 149720 harvested bridge windows, widths \(1\) through \(5\), and
rejects, on every window, an implementation mutation that corrupts the gap
word (\(g_0\mapsto g_0+1\)) and rebuilds the coordinates through the same
construction — provably caught, since the corrupted left side equals
\(2-1/(m_03^{d_0})\ne1\).  It does not test the published ESS theorem:

```sh
python3 \
  collatz/research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/evidence/ess_bridge_probe.py \
  --output-dir /tmp/l315-ess-bridge-check
```

## 5. Published effective \(\times2,\times3\) rigidity has the wrong sign

**Claim (existing L568 `modulus_averaged_repulsion` obstruction;
WORTHLESS-WITH-PROOF).**  BLMV's effective density theorem cannot supply
the lower orbit-minimum bound required by L568.

**Proof.**  Theorem 1.10 makes the *two-parameter* set

\[
\{2^k3^\ell m/N:0<k,\ell<3\log N\}
\]

quantitatively dense in \(\mathbb R/\mathbb Z\).  Density gives points near
zero, hence an upper bound on a joint-orbit minimum/covering radius.  L568
requires a lower bound on the least positive representative in a
*prescribed one-parameter* \(\langle2\rangle\)-coset at each wall-relevant
conductor and anchored window.  Adding the \(3^\ell\) coordinate enlarges
the orbit, and changing “there is a close point” to “there is no close
point” reverses the inequality.  Neither implication is valid.  The
prime-power lemmas likewise prove fill-in/equidistribution, not repulsion.
Thus the published mechanism is the upper-bound calibration already
recorded by `effective_density_calibration`, while its use as a repulsion
engine stays dead under `modulus_averaged_repulsion`. ∎

The exact reopen condition is a genuinely new pointwise lower-minimum
theorem for the prescribed rung family, with an escape from the existing
counting/Fourier fence and with the anchored carry sign-site explicit.
Calling such a hypothetical theorem “effective rigidity” does not make it a
consequence of BLMV.
