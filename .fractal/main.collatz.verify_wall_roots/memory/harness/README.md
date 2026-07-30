---
name: harness/README
desc: |
  Runnable frozen-pin author reruns and independent exact-arithmetic attacks
  for the L195/L196/L200 verification docket.
created: 2026-07-29T11:38:41Z
updated: 2026-07-29T11:38:41Z
---

# harness/README

All repository inputs come from commit
`5a653c701af5d55cf8c7e46b001febf8b2d43c72`.  The keeper candidates are
`verify_l195.py`, `verify_l196.py`, and `verify_l200.py`; the root may
graduate them into the claims' `evidence/verify/` trees when grading.  The
verifier does not write there.

## Reconstruct the frozen input

From the repository root:

```sh
node_dir=.fractal/main.collatz.verify_wall_roots
mkdir -p "$node_dir/tmp/pin_tree"
git archive 5a653c701af5d55cf8c7e46b001febf8b2d43c72 \
  math/wall/wallb/d2_d3/L195_instrument_crosscheck \
  math/wall/wallb/d2_d3/L196_four_family_farkas \
  math/wall/wallb/d2_d3/L200_beyond_horizon \
  math/g0_cycles/L167_marf_no_decrease_certificate/evidence \
  tools | tar -xf - -C "$node_dir/tmp/pin_tree"
python3 -m venv --system-site-packages "$node_dir/tmp/verify_venv"
```

The recorded run used Python 3.13.12, `plasma-wiki==1.2.0`, and
`typer==0.27.0`, as pinned in `requirements.txt`.  The harness itself needs
only the Python standard library; the two packages are needed because importing
the frozen author module imports the pinned shared `tools/` package.

## Author-evidence reruns

Run from the repository root:

```sh
node_dir="$PWD/.fractal/main.collatz.verify_wall_roots"
pin_tree="$node_dir/tmp/pin_tree"
python="$node_dir/tmp/verify_venv/bin/python"
cd "$pin_tree"
PYTHONPATH="$pin_tree/tools" gtimeout 60s "$python" \
  math/wall/wallb/d2_d3/L195_instrument_crosscheck/evidence/main.py --quick
PYTHONPATH="$pin_tree/tools" gtimeout 60s "$python" \
  math/wall/wallb/d2_d3/L196_four_family_farkas/evidence/main.py --quick
PYTHONPATH="$pin_tree/tools" gtimeout 60s "$python" \
  math/wall/wallb/d2_d3/L200_beyond_horizon/evidence/main.py --quick
```

Frozen printed outputs are `output/author_L195.txt`,
`output/author_L196.txt`, and `output/author_L200.txt`.  They state,
respectively, 12, 17, and 6 passing checks and include the process exit code.

## Independent L195 legs

Run from the repository root:

```sh
node_dir="$PWD/.fractal/main.collatz.verify_wall_roots"
gtimeout 120s "$node_dir/tmp/verify_venv/bin/python" \
  "$node_dir/memory/harness/verify_l195.py" --leg all
```

Each leg can instead be selected with `--leg a`, `b`, `c`, or `d`.
Frozen printed outputs are `output/l195_leg_a.txt` through
`output/l195_leg_d.txt`, with the combined run in
`output/l195_leg_all.txt`.

- **Leg A, disjoint reproduction.** The author and canonical evaluators build
  forward orbit lists.  This leg never iterates `T`; it composes the affine
  identity \(2^i x_i=A_i x_0+c_i\), extracts each parity from the divisible
  numerator, and obtains the endpoint by exact integer division.  It also uses
  repeated division for \(\nu_2\), not either author's bit primitive, and a new
  integer-only corpus.  Thus the route has a different algorithmic primitive,
  enumeration, and input generation; a shared forward-step/list bug cannot
  survive.  It fails if any `(o,D,h0,h1)`, remainder, divisibility, or endpoint
  identity differs.  An `o+1` negative control demonstrates that the comparator
  rejects a wrong field.
- **Leg B, schedule boundary attack.** A monotone big-integer binary search
  independently computes s1 at ordinary, exact-power, and 333-bit boundaries.
  It fails on any disagreement with the two defining inequalities.  It also
  checks the named nonintegral s2/s2a input
  `(x,c,a)=(3,1/3,5)`, which would cease to be a finding if the statement or
  implementation acquired an explicit integral-domain guard.
- **Leg C, float and cap audit.** An AST walk finds the exact float constant
  and `Random.random` call in the frozen source; it also re-proves the two
  integer enclosure witnesses and forces the certified-comparison cap.  It
  fails if the float witness disappears/moves or if cap exhaustion returns
  rather than raises.
- **Leg D, skip classification.** It reproduces the author's
  `Random.random() < 0.5` choice with the equivalent integer comparison on the
  two underlying MT19937 words, so the verifier creates no float.  It fails
  unless the exact 29/16/13 skip split and the explicit clean witness
  `(attempt,x0,k,m,first_hit,x_k)=(18,392,37,4,20,2)` recur.

Every claim-bearing comparison in the keeper uses Python integers or
`fractions.Fraction`; floats decide nothing.  Every search is finite on the
command line (`gtimeout`) and internally bounded by explicit case lists.

## Independent L196 leg

Run from the repository root:

```sh
node_dir="$PWD/.fractal/main.collatz.verify_wall_roots"
gtimeout 120s "$node_dir/tmp/verify_venv/bin/python" \
  "$node_dir/memory/harness/verify_l196.py" \
  --max-t 12000 --cases-per-rate 4
```

Frozen printed output is `output/l196_backward.txt`.

The author derives the four family words in the forward direction and its
machine grid iterates the shortcut map.  This leg uses a different enumeration
direction: it computes each schedule by exact bisection, starts from a
closed-form endpoint, and applies the inverse branch named by each claimed
letter in reverse order.  It never implements forward \(T\).  It checks 96
family rows at the adversarial rates
\(1/1000,1/3,1/2,5/7,2/3,999/1000\), including exact floor-period
subsequences at both endpoints of the interval, all five \(D\) fields,
endpoint residues for \(m=0,2,4\), decreasing ANCHOR correction bounds, and
both formal Farkas cancellations.  Changing one ANCHOR letter is an executed
negative control.  The leg fails if any bounded floor-period block is absent,
an inverse branch misses the claimed start, a response/residue/slope differs,
or a cancellation is inexact.  The finite rate set is an attack, not the
uniform proof; `report.md` supplies the arbitrary-\(p/q\) floor-period
derivation.

## Independent L200 leg

Run from the repository root:

```sh
node_dir="$PWD/.fractal/main.collatz.verify_wall_roots"
gtimeout 120s "$node_dir/tmp/verify_venv/bin/python" \
  "$node_dir/memory/harness/verify_l200.py" \
  --min-t 5 --max-t 201 --max-w 32
```

Frozen printed output is `output/l200_counterexample.txt`.

The author exhibit iterates \(T\), while the proof invokes the L199
bijection.  This leg uses neither route: it composes the affine numerator
identity \(2^i x_i=A_i x_0+C_i\) and obtains each parity from divisibility.
It reproduces the three-member exhibit's first divergence at position 31,
then checks a consequence-sentence counterexample at every scale
\(5\le t\le201\).  For odd \(t\), it uses \(x_t=2^t,k_t=2t\); for even
\(t\), \(x_t=3\cdot2^{t-1},k_t=2t+1\).  Both end at 2 and have exact
responses \((1-t,0,0,0,0)\) and \((2-t,0,0,0,0)\).  The class
\(x\equiv x_t\pmod {2^{k_t+4}}\) pins the word, endpoint modulo 16,
all response fields, and all claimed gamma residues, while meeting its scale
block only at \(x_t\).  It additionally checks 3168 cases of the genuinely
two-parameter family
\[
z_w=(2^{2w}-1)/3,\qquad x_{t,w}=2^t z_w
\]
for odd \(t\) and \(1\le w\le32\): its scale is \(s=t+2w-2\), its own
schedule is \(k=2s\), it ends at 2, and its response is
\(o=(t+2w-1)/2\) and \(D=(1-t,0,0,0,0)\).  The leg fails if the
exhibit changes, any schedule,
word, endpoint, response, or lift law fails, or a class has a second member
in its block.  Corrupting the exhibit's coincidental position-30 letter is an
executed negative control.

`verify_l200_singletons.py` is the earlier word-only special case on odd
scales.  It remains runnable, but `verify_l200.py` is the keeper proposed for
adoption because it covers every scale and forces the full response and gamma
data.

Every claim-bearing value in the L196/L200 keepers is a Python integer or
`fractions.Fraction`; no floating-point operation occurs.  Their searches are
bounded both by the displayed `gtimeout` and required command-line bounds.

## check_isolation.sh

Run the isolation-forensics keeper candidate from the worktree root:

```sh
gtimeout 30s \
  .fractal/main.collatz.verify_wall_roots/memory/harness/check_isolation.sh
```

The current frozen printed output is
`output/check_isolation_current.txt`.  It prints PASS for
the four BLIND checks, `BASE MOVED` from
`5a653c701af5d55cf8c7e46b001febf8b2d43c72` to
`9e550734dcb0d1d9aa94bb739a4c13b4c3c5d2ba`, the per-commit cause probes,
commissioning directive `C74AF749`'s outward-integration adjudication, and
`HARNESS VERDICT: PASS`.  The status check requires porcelain to be empty
outside this node seed, whose own report and harness writes necessarily remain
visible during EXECUTE, and separately requires `MERGE_HEAD` to be absent.

The script exits 1 exactly when an executable BLIND check fails: out-of-node
dirt or `MERGE_HEAD`, a merge commit in `main.collatz..HEAD`, an unresolved
freeze pin, or a nonempty subscription table.  If `fractal` is unavailable,
the subscription check prints SKIPPED rather than failing.  Base movement is
reported with cause probes but is deliberately non-failing because its
adjudication belongs to the commissioning parent.  The script uses POSIX shell
and Git, plus the optional local `fractal` query; it uses neither network nor
floating-point arithmetic.

## Preliminary L200 singleton-class leg

This preliminary odd-scale construction is preserved for comparison:

```sh
node_dir="$PWD/.fractal/main.collatz.verify_wall_roots"
gtimeout 120s "$node_dir/tmp/verify_venv/bin/python" \
  "$node_dir/memory/harness/verify_l200_singletons.py"
```

The frozen output is `output/l200_singletons.txt`.  This word-only leg uses
modulus \(2^{k_t}\); the adopted candidate above strengthens it to
\(2^{k_t+4}\), which forces the endpoint and every response/gamma field rather
than only the word.  It fails if any odd \(t\in[5,201]\) violates the analytic
word, endpoint, base response, scale-singleton property, or full-word
agreement of three sampled lifts.
