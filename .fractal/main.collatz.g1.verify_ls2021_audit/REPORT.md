# LS-2021 Theorem 1 adversarial audit

## Verdict

GAP-AT-REAL-TO-2-ADIC-APERIODICITY

Displays (15) and (16) have a correct common algebraic core: the rational
prefix sums are compatible modulo increasing powers of \(2\), and their
\(2\)-adic limit is \(\Phi(v)\). The proof then treats this \(2\)-adic limit as
an expansion of the *real* limit of the same prefix sums. That transfer does
not follow. Real convergence, real irrationality, or an even denominator of
the real limit supplies no information about whether the independently
obtained \(2\)-adic limit is eventually periodic. The missing transfer is used
explicitly in the proof of Theorem 1 and implicitly in the rational-odd case
of Lemma 24. Consequently the high-density case in Theorem 1 is not excluded
by the printed argument.

The exact computations below do **not** refute either displayed identity and
do **not** give a counterexample to Theorem 1. They isolate a missing theorem:
one special to the paper's \(\Phi\)-prefix sums would have to connect their real
limit to the rationality of their \(2\)-adic limit. No such theorem is stated
or proved.

## Fetch record

- Primary: arXiv:2101.12747, current and sole version **v1**, submitted
  29 January 2021 at 18:58:24 UTC.
- Title as printed: *The 3x+1 Periodicity Conjeture in \(\mathbb{R}\)*.
- Authors: Josefina López and Peter Stoll.
- Subject: Number Theory (math.NT).
- PDF URL fetched: `https://arxiv.org/pdf/2101.12747v1`.
- PDF size and type printed by the fetch run: 3,711,557 bytes; “PDF document,
  version 1.4”.
- PDF SHA-256:
  `e4c5bccec262d8fdb001d7970dee56c347c03d789796c165e79a18dc2d584b9a`.
- TeX source archive SHA-256:
  `1673312b4911aac9cbe2908bb8bdb13fa7a6000770139a38983064ec2df56771`.
- Unpacked `The3xinR.tex` SHA-256:
  `6a60a8e640c3864986756e1d6196f1ee6bf5d7e7f95fd7889f887f462794cf49`.

Commands actually used, with bounded network waits:

```text
curl --fail --location --silent --show-error --max-time 60 https://arxiv.org/abs/2101.12747 -o .fractal/main.collatz.g1.verify_ls2021_audit/tmp/abs.html
curl --fail --location --silent --show-error --max-time 120 https://arxiv.org/pdf/2101.12747v1 -o .fractal/main.collatz.g1.verify_ls2021_audit/tmp/ls2021-v1.pdf
curl --fail --location --silent --show-error --max-time 120 https://arxiv.org/e-print/2101.12747v1 -o .fractal/main.collatz.g1.verify_ls2021_audit/tmp/ls2021-v1.src
```

The complete printed transcript is
`.fractal/main.collatz.g1.verify_ls2021_audit/tmp/fetch_record.txt`. The source
archive contained 19 safe relative members (one TeX file and 18 EPS figures),
with no absolute or parent-traversal path. The statement and equation-number
audit used the unpacked TeX and was checked against `pdftotext -layout` output
from the fetched PDF.

## Theorem 1, verbatim

The following is transcribed from
`.fractal/main.collatz.g1.verify_ls2021_audit/tmp/source-v1/The3xinR.tex`, lines
218–224, and checked against PDF page 6:

> If the trajectory of some \(\zeta\in\mathbb{Q}_{odd}\) is divergent (that is,
> if the orbit is an infinite set), then it holds that
> \[
> \underline{\lim}\; \bigg(\frac{h}{\ell}\bigg)=\frac{\ln(2)}{\ln(3)},
> \]
> where \(h\) is the number of \(1\)'s in the first \(\ell\) digits of the
> parity vector \(v\) of \(\zeta\).

Paper conventions needed to read the statement:

- \(\mathbb Q_{odd}\) is the ring of reduced rational numbers with odd
  denominator, identified with the rational \(2\)-adic integers in
  \(\mathbb Z_2\).
- \(T(x)=x/2\) for even \(x\), and \(T(x)=(3x+1)/2\) for odd \(x\).
- The trajectory is \((T^k(x))_{k\geq0}\); the orbit is its set of values; the
  paper calls the trajectory divergent exactly when that set is infinite.
- The parity vector is \(v_k=T^k(\zeta)\bmod 2\), and
  \(h=h(\ell)=\sum_{k=0}^{\ell-1}v_k\). Thus the underlined limit in the
  theorem is a lower limit as \(\ell\to\infty\).

## The (15)/(16) bridge, step by step

Let \(v=v_0v_1\cdots\), let \(u^{(\ell)}=v_0\cdots v_{\ell-1}\), let
\(h(\ell)\) count the ones in this prefix, and let
\(d_0<d_1<\cdots\) be the positions of the ones. Put

\[
q_\ell:=\Phi_{\mathbb R}(u^{(\ell)})
=-\sum_{i=0}^{h(\ell)-1}\frac{2^{d_i}}{3^{i+1}}
=-\frac{\varphi(u^{(\ell)})}{3^{h(\ell)}}\in\mathbb Q_{odd}.
\]

### B1 — prefix compatibility: derived

For \(m\geq\ell\), every new one position in \(q_m-q_\ell\) is at least
\(\ell\). Its denominator is odd. Therefore

\[
q_m-q_\ell\in 2^\ell\mathbb Z_2,
\qquad q_m\equiv q_\ell\pmod {2^\ell}.
\]

Hence the residue represented by \(q_{\ell+1}\bmod 2^{\ell+1}\) reduces to
\(q_\ell\bmod2^\ell\). The diagonal residue sequence is compatible for every
binary word \(v\), without any assumption about real convergence.

### B2 — identification of the compatible system: derived

The \(2\)-adic Bernstein series defining \(\Phi(v)\) has the same first
\(h(\ell)\) terms as \(q_\ell\), and its tail is in
\(2^\ell\mathbb Z_2\). Thus

\[
\Phi(v)\equiv q_\ell\pmod {2^\ell}\quad(\ell\geq1).
\]

This proves the algebraic content of (15),

\[
(q_\ell\bmod2^\ell)_{\ell\geq1}=\Phi(v),
\]

when the real limit exists. It also proves (16), the identical equality when
the real series diverges. The real convergence split is irrelevant to this
congruence proof.

### B3 — identification with the real limit: gap

Suppose now that \(q_\ell\to r\) in \(\mathbb R\). The paper calls the
compatible residue system the inverse limit of \(r=\Phi_{\mathbb R}(v)\).
What B1–B2 actually construct is the \(2\)-adic limit of the *moving rational
approximants* \(q_\ell\). To identify it with a rational real value
\(r\in\mathbb Q_{odd}\), one would additionally need

\[
v_2(q_\ell-r)\longrightarrow+\infty.
\]

Real convergence gives only \(|q_\ell-r|_\infty\to0\); it gives no such
valuation. If \(r\) is irrational, its real value has no canonical image in
\(\mathbb Q_2\) to which this valuation comparison could be applied.

### B4 — the inference immediately following (15): gap

The paper infers that an irrational real limit makes the \(2\)-adic inverse
limit aperiodic. B1–B2 do not imply this. A sequence in \(\mathbb Q_{odd}\)
may converge to an irrational in \(\mathbb R\) and to a rational element in
\(\mathbb Z_2\). Rationality and eventual periodicity belong to the
\(2\)-adic limit \(\Phi(v)\), not to the unrelated real limit \(r\).

### B5 — display (16): derived, but it does not repair B3–B4

When the real series diverges, (16) still follows from B1–B2. It confirms that
the diagonal residue construction never required a real limit. Consequently
it cannot justify treating that construction as an expansion of a real limit
when one happens to exist.

### B6 — the inference after (16): gap

The paper next excludes a real limit in
\(\mathbb Q\setminus\mathbb Q_{odd}\) on the ground that such a number has no
\(2\)-adic-integer expansion. This again conflates the real limit with the
separate \(2\)-adic limit of its approximants. The exact family

\[
a_n=\frac{2^n}{2^{n+1}-1}\in\mathbb Q_{odd}
\]

satisfies

\[
a_n-\frac12=\frac1{2(2^{n+1}-1)}\to0\quad\text{in }\mathbb R,
\qquad v_2(a_n)=n\to\infty,
\]

so it converges to \(1/2\notin\mathbb Q_{odd}\) in \(\mathbb R\) and to \(0\)
in \(\mathbb Q_2\). Moreover

\[
b_n=\frac{2^n+1}{2^{n+1}+1}
\]

has the same real limit \(1/2\) but converges \(2\)-adically to \(1\). Thus the
diagonal inverse limit is not a function of the real limit at all.

There is an equally explicit irrational-real-limit shape: if \(d_n\) is the
largest odd integer below \(2^n/\sqrt2\), then
\(c_n=2^n/d_n\in\mathbb Q_{odd}\), \(c_n\to\sqrt2\) in \(\mathbb R\), while
\(v_2(c_n)=n\), so \(c_n\to0\) in \(\mathbb Q_2\). These examples refute only
the general completion-transfer reason. They are not asserted to have the
special \(\Phi\)-prefix form.

### B7 — use in Theorem 1: gap is load-bearing

In the high-density branch, Lemmas 23 and 26 are invoked to produce a real
limit and an accumulating real pseudo-orbit. The proof then cites (15) and
(16) to conclude that the \(2\)-adic \(\Phi(v)\) is aperiodic. That is exactly
B4. Under Theorem 1's hypothesis, \(\Phi(v)\) is the original
\(\zeta\in\mathbb Q_{odd}\); excluding its rationality is the desired
contradiction, not something supplied by the two displays. The proof therefore
does not eliminate
\(\underline{\lim}\,h(\ell)/\ell>\ln2/\ln3\).

### Named two-completion failure modes

| Failure mode | Finding |
|---|---|
| Archimedean information used at a \(2\)-adic place | **Fails.** Real irrationality and real denominator parity are used to classify the rationality/eventual periodicity of the independently obtained \(2\)-adic limit. No transfer theorem is supplied. |
| Height or absolute-value normalization silently changed | The numerical height \(h(\ell)\) remains the prefix one-count in (15) and (16), and no product height is introduced. The hidden change is instead the object being reduced: a moving sequence \(q_\ell\) is renamed as an inverse limit of its fixed real limit. |
| Valuation inequality quantified over the wrong index set | The proved valuation is correctly uniform: \(v_2(q_m-q_\ell)\geq\ell\) for every \(m\geq\ell\). The needed statement is different, \(v_2(q_\ell-r)\to\infty\); it is neither stated nor derived. Thus no \(\forall/\exists\) swap occurs inside the displays, but the theorem consumes a valuation about an unproved comparison. |

## The remaining chain

The dependency order below was checked from the paper's statements and proofs.
Only steps relevant to Theorem 1 were followed; later results, numerical plots,
the \(3\)-adic development, and the many examples after the theorem chain were
not audited.

1. **Aperiodicity of \(v\) from the hypothesis — derived.** If the parity word
   of \(\zeta\) were eventually periodic, two of its shifts would agree;
   conjugacy would then give two equal iterates, contradicting the infinite
   orbit hypothesis.

2. **Monks–Yazinski Theorem 2.7(b) — statement checked in the primary.** For
   a divergent \(x\in\mathbb Q_{odd}\), it gives
   \(\ln2/\ln3\leq\underline{\lim}\,h(\ell)/\ell\). This soundly rules out
   the strict-less-than branch used near the end of the proof. Their Lemma
   4.1 is the finite-shift invariance of this lower density. Their Lemma 3.2,
   also cited by LS-2021, applies to the *actual* \(T\)-orbit of a rational
   number.

3. **Prefix decomposition and the \(01\mapsto10\) identity (paper Lemmas 9 and
   21) — derived.** Splitting the Bernstein series at a prefix gives
   \(\Phi(ur)=\Phi(u)+(2^\ell/3^h)\Phi(r)\). Direct subtraction gives the
   positive increment stated for replacing \(01\) by \(10\). No completion
   transfer occurs here.

4. **Lifting lemma (paper Lemma 22) — proof skimmed.** Prefix-height
   domination is represented by rhombi, each a local \(01\mapsto10\) swap.
   This is the combinatorial comparison used in Lemma 23. Its printed proof is
   geometric rather than a formal convergence argument, but the conclusion of
   Lemma 23 can be obtained independently as in the next item.

5. **Existence of the real limit (paper Lemma 23) — conclusion independently
   re-derived; printed proof has a local false equality.** Choose
   \(c\) strictly between \(\ln2/\ln3\) and the lower density. For the
   position \(d_i\) of the \(i\)-th one, eventually
   \((i+1)/(d_i+1)\geq c\). Hence
   \(d_i\leq(i+1)/c-1\), and the tail is dominated by a geometric series with
   ratio \(2^{1/c}/3<1\). Thus \(\Phi_{\mathbb R}(v)\) exists. Comparing
   with \(1^\infty\) gives a value below \(-1\) for an aperiodic \(v\).

   In the printed lifting proof, minimality of \(L\) actually gives
   \(h_v(L-1)\leq\lfloor(L-1)\alpha\rfloor\), whereas the paper asserts it
   equals \(\lceil(L-1)\alpha\rceil\). The exact witness in the machine
   section has \(L=4\) and gives \(2\ne3\). Replacing the displayed height by
   the actual height of \(u\) appears to repair the intended tail comparison;
   this local defect is not needed for the main verdict because the lemma's
   conclusion has the direct derivation above.

6. **Distinctness (paper Lemma 24) — two branches derive; the
   \(\mathbb Q_{odd}\) branch consumes the missing bridge.** Equality of two
   pseudo-iterates forces the real limit to be rational. An even denominator
   gains a factor \(2\) at every instructed step, so that branch cannot repeat.
   For an odd denominator, however, the proof asserts that the instruction word
   \(v\) is the parity vector of the real rational value. This requires the
   unproved equality between that real rational and the \(2\)-adic
   \(\Phi(v)\). Being in \(\mathbb Q_{odd}\) merely makes parity defined; it
   does not make an arbitrary word its parity vector.

7. **Sturmian suffix bound (paper Lemma 25) — medium-depth check supports the
   bound, with a repairable ordering issue.** A suffix has prefix height
   \(\lceil(k\alpha+\delta)\rceil\), \(-1<\delta<0\), which lies between
   \(\lfloor k\alpha\rfloor\) and \(\lceil k\alpha\rceil\). This yields the
   claimed lower and upper mechanical-word bounds. Lemma 25 cites Lemma 37
   for \(\Phi_{\mathbb R}(0c_\alpha)=3\Phi_{\mathbb R}(1c_\alpha)+1\), while
   Lemma 37's limit proof uses Lemma 25's bound. The equality itself is
   derived directly at the end of Lemma 37 by shifting the one positions, so
   moving that algebraic identity before Lemma 25 breaks the presentation
   cycle.

8. **Accumulation (paper Lemma 26) — conditional at the rational-odd case.**
   Finite shifts preserve lower density; after each suffix's threshold, the
   Sturmian comparison puts selected values in one common compact real
   interval. To make this a bounded *infinite* set, the proof invokes Lemma
   24. Its rational-odd branch is unsupported as noted above. Thus Lemma 26
   does not independently exclude the very case later targeted with the
   rational-orbit no-accumulation theorem.

9. **Final case split — incomplete.** The strict-less-than case is excluded by
   Monks–Yazinski. The strict-greater-than case depends on B7 and the
   rational-odd branch of Lemma 24, both instances of the same missing
   completion transfer. Equality is therefore not the only remaining case on
   the printed chain.

The external PDFs actually consulted are preserved under
`.fractal/main.collatz.g1.verify_ls2021_audit/tmp/external/`; their fetch
hashes and commands are in
`.fractal/main.collatz.g1.verify_ls2021_audit/tmp/external/fetch_record.txt`.

## Machine checks

All three scripts use only Python's standard library and exact integers or
`fractions.Fraction`. Each output begins by naming an input mutation or
predicate that makes the leg fail.

### Displays (15)/(16) and Example 2

Rerun:

```text
python3 .fractal/main.collatz.g1.verify_ls2021_audit/tmp/bridge_identities.py
```

Printed output:

```text
paper Example 2: all 12 printed fractions and residues match exactly
convergent-case hypotheses: alpha=sqrt(2)/2 is irrational; alpha>2/3>ln(2)/ln(3) (18>16 and 9>8); geometric majorant ratio sqrt(8)/3<1 (8<9); word=111011011101101110110110
display (15) finite compatibility: prefixes=1..24 exact_phi_identity=True compatible_residues=True last_residue=9993383
divergent-case hypothesis: alpha=sqrt(2)-1 is irrational and alpha<1/2<ln(2)/ln(3); word=101010010100101010010100
display (16) finite compatibility: prefixes=1..24 exact_phi_identity=True compatible_residues=True last_residue=12344513
RESULT: displayed congruence identities pass all tested exact cases
```

The complete table, including every one of the paper's first 12 fractions and
residues, is
`.fractal/main.collatz.g1.verify_ls2021_audit/tmp/bridge_identities.out`.
Changing any expected Example-2 value, breaking the \(\varphi\) identity, or
breaking residue compatibility triggers an assertion.

### Completion-transfer counterexample shapes

Rerun:

```text
python3 .fractal/main.collatz.g1.verify_ls2021_audit/tmp/completion_transfer_counterexample.py
```

Selected printed output:

```text
n=12 q_n=4096/8191 q_n-1/2=1/16382 v2(q_n)=12
exact conclusion: q_n -> 1/2 in R because the displayed positive error tends to 0; q_n -> 0 in Q_2 because v2(q_n)=n -> infinity
n=12 r_n=4097/8193 r_n-1/2=1/16386 v2(r_n-1)=12
exact conclusion: r_n -> 1/2 in R, while r_n -> 1 in Q_2; therefore a diagonal inverse limit is not a function of the real limit
n=16 d_n=46339 q_n=65536/46339 q_n^2-2=361454/2147302921 bound=1/512 v2(q_n)=16
exact conclusion: 0 < q_n^2-2 < 128/2^n, so positive q_n -> sqrt(2) in R; v2(q_n)=n, so q_n -> 0 in Q_2
RESULT: real rationality/irrationality of one completion does not determine rationality or periodicity of the other completion
```

An even denominator, an incorrect valuation, or failure of an exact vanishing
error bound makes this leg fail. Again, these are counterexamples to the
printed *general reason*, not to the theorem and not claimed to be
\(\Phi\)-prefix sequences.

### Lemma 23 boundary assertion

Rerun:

```text
python3 .fractal/main.collatz.g1.verify_ls2021_audit/tmp/lemma23_index_check.py
```

Printed output:

```text
witness: v has zeroes at one-based positions 1,16,32,64,...
infinite-tail certificate: for 4<=ell<16 there is one zero; for 2^k<=ell<2^(k+1), k>=4, there are k-2<=2^(k-2)<=ell/4 zeroes; hence density>=3/4>sqrt(2)/2 (9>8)
alpha=sqrt(2)/2; minimal eventual-above index L=4
height(v[0:3])=2; ceil((L-1)alpha)=3; equality=False
v_(L-1)=1; s_(L-1)=0
RESULT: the bit claims v_(L-1)=1 and s_(L-1)=0 hold, but the same-height assertion in the printed proof of Lemma 23 fails
```

Changing the witness so \(L\ne4\), or making the asserted height equality
true, fails the leg.

## Independence

The execute recheck is printed in
`.fractal/main.collatz.g1.verify_ls2021_audit/tmp/independence_recheck.txt`.
Its relevant output was:

```text
## main.collatz.g1.verify_ls2021_audit
?? .fractal/main.collatz.g1.verify_ls2021_audit/
NO_MERGE_COMMITS
942c71ba0bba76c8b8c66156763e52cb53ced318
PIN_RESOLVES 942c71ba0bba76c8b8c66156763e52cb53ced318
sub_id,node,target,channel,created_at
0 unread (0 total; --all shows everything)
```

- The only untracked surface was this commissioned node seed, present before
  the audit and designated for the node's first commit; no other project path,
  merge state, or conflict marker was present.
- There is no merge commit between the commissioning parent and this branch.
- The merge-base remained the first-iteration value
  `942c71ba0bba76c8b8c66156763e52cb53ced318`.
- The pin resolved, and `git archive` over it printed committed tree entries;
  no working tree was substituted for that read.
- Two automatically created subscriptions had been removed before any feed was
  read. The recheck printed an empty subscription table.
- Inbox metadata showed zero messages throughout. No message body was opened.
- The execute did not read the G1 theta proofs, did not re-read the context-only
  literature page spent at PLAN, did not merge, and did not subscribe to any
  channel.

## What this report is not

- It is not a counterexample to Theorem 1. It is a concrete proof gap at the
  named load-bearing inference.
- It does not adjudicate results outside the dependency chain above, the
  \(3\)-adic sections, later examples, figures, or numerical plots.
- It creates no corpus row, changes no corpus surface, and supplies no paper
  result for corpus consumption.
- The verdict is child-authored and provisional. Grading belongs to the
  commissioning front.
