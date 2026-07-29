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
`5a653c701af5d55cf8c7e46b001febf8b2d43c72`.  The keeper candidate is
`verify_l195.py`; the root may graduate it into the claim's
`evidence/verify/` tree when grading.  The verifier does not write there.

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

## check_isolation.sh

Run the isolation-forensics keeper candidate from the worktree root:

```sh
gtimeout 30s \
  .fractal/main.collatz.verify_wall_roots/memory/harness/check_isolation.sh
```

The frozen printed output is
`output/check_isolation_7.2.txt`.  In the current state it prints PASS for
the four BLIND checks, `BASE MOVED` from
`5a653c701af5d55cf8c7e46b001febf8b2d43c72` to
`9e550734dcb0d1d9aa94bb739a4c13b4c3c5d2ba`, the per-commit cause probes,
and `HARNESS VERDICT: PASS`.  The status check requires porcelain to be empty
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

## L200 singleton-class attack candidate

This exact construction is preserved for the dependency-ordered continuation;
it is not yet a filed L200 verdict:

```sh
node_dir="$PWD/.fractal/main.collatz.verify_wall_roots"
gtimeout 120s "$node_dir/tmp/verify_venv/bin/python" \
  "$node_dir/memory/harness/verify_l200_singletons.py"
```

The frozen output is `output/l200_singletons.txt`. The author proceeds from a
fixed small modulus and shows two lifts separate after its bit budget. This leg
instead makes the modulus equal the full scheduled length and constructs a
sporadic singleton class at each scale—the beyond-budget possibility L199
explicitly retains. It fails if any odd \(t\in[5,201]\) violates the analytic
word, endpoint, response, scale-singleton property, or direct full-word
agreement of three further lifts.
