# L581-ladder leads — independent audit harness

This harness audits `diagonal_exposure_wall` and
`anchored_cost_sign_separation` from frozen commit
`97dee8c3ceefca73a2079e4a4250a6d240d02449`. It uses only Python integers
and the standard library: no floating point, tolerance, external package, or
capped bracket routine occurs in a verdict path.

From the repository root, first extract the frozen bytes into node scratch:

```sh
mkdir -p .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/execute/frozen
git archive 97dee8c3ceefca73a2079e4a4250a6d240d02449 |
  tar -xf - -C .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/execute/frozen
```

Create the standard-library-only environment with any repository-supported
Python (3.11 through 3.14):

```sh
python3 -m venv \
  .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/venv_53_4
.fractal/main.collatz.g2p.verify_g2p_pool4/tmp/venv_53_4/bin/python \
  -m pip freeze
```

The second command must print nothing: this harness has no third-party
dependency to pin.

Then run the bounded normal pass:

```sh
.fractal/main.collatz.g2p.verify_g2p_pool4/tmp/venv_53_4/bin/python \
  .fractal/main.collatz.g2p.verify_g2p_pool4/harness/l581_leads/independent_leads.py \
  --frozen-root .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/execute/frozen \
  --steps 48 --pinned-max-seed 4001 \
  --disjoint-min-seed 4003 --disjoint-max-seed 8001 \
  --group-max-depth 12 --exposure-depth 13 --mutation none
```

It must print `EXPECTED_FINDINGS=5` and
`L581_LEADS_DISJOINT_AUDIT_PASS`. “Pass” means the harness reproduced the
surviving exact arithmetic and detected all five frozen statement/evidence
defects; it does not mean the lead pages passed.

## Structural disjointness

The author legs apply \(T_+\) or \(T_-\) forward to each seed, then use
constant-memory reduction modulo 8 for the group certificate. This harness
never calls either forward map. It generates every state from the closed
affine numerator

\[
2^k x_k=3^{O_k}n+\operatorname{sign}\,c_k,
\]

exhausts parity cylinders directly for the exposure identity, and fully
enumerates \(\langle3\rangle\) modulo \(2^d\). It also records every
zero-cost mirror cell rather than the author leg’s six-row witness prefix.
Thus the finite census and group legs do not share the author’s forward-map
or mod-8-certificate bug classes.

## Findings exposed

1. `diagonal_exposure_wall` never defines \(e_N\) or
   \(\Delta^+[a,b)\) on its durable page; it identifies the latter only as
   a coordinate of a “retired” design. Under the natural formula used in
   evidence, the core identity survives.
2. Statement A alone does not imply the BW-FRESH bounded-multiplicity
   consequence. For \(n=1\), every interval \([0,b)\), \(b\ge1\), contains
   the sole exposed bit, so arbitrarily many positive intervals map to the
   same one-point anchor set unless the missing family restriction is added.
3. The ACSS card quantifies over every \(n\) and every late \(a\) on both
   lanes, but the mirror fixes \(1\). There
   \(d_a=v_2(x_a-1)=v_2(0)=+\infty\), so the finite-word and
   modulo-\(2^{d_a}\) formulas are not defined; the author census skips this
   orbit. A finite-depth exception is missing.
4. The ACSS table’s unqualified “total budget: unbounded” does not follow
   from the per-deep-cell floor. The \(1\leftrightarrow2\) orbit has no
   \(d\ge3\) cell and deep-run budget zero; an infinite deep-cell inventory
   is a missing hypothesis.
5. A sign-blind lemma can be a component of a plus-only proof when conjoined
   with a sign-sensitive lemma. The page’s categorical “can never be a
   component of any KILL” ruling therefore overstates the valid claim that a
   sign-blind lemma cannot distinguish the lanes by itself.

## Mutation teeth

Each value below replaces `none` in the normal command and must exit nonzero
at the named site.

DEW teeth:

- `flip_exposure`: reverse the cylinder exposure identity;
- `weaken_depth`: extend the \(Z^+\) floor to \(d=2\);
- `ignore_bw_fresh_gap`: suppress the interval-family counterexample;
- `pretend_exposure_defined`: pretend the missing durable definition exists.

ACSS teeth:

- `flip_lane_target`: reverse the \(+u/-u\) lane target;
- `truncate_zero_coverage`: check only the first six mirror zero cells;
- `ignore_mirror_fixed_point_gap`: suppress the mirror fixed-point domain
  defect;
- `ignore_z_budget_gap`: suppress the bounded-orbit budget counterexample;
- `accept_never_component`: accept the categorical sign-blind ruling.

For example:

```sh
.fractal/main.collatz.g2p.verify_g2p_pool4/tmp/venv_53_4/bin/python \
  .fractal/main.collatz.g2p.verify_g2p_pool4/harness/l581_leads/independent_leads.py \
  --frozen-root .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/execute/frozen \
  --steps 48 --pinned-max-seed 4001 \
  --disjoint-min-seed 4003 --disjoint-max-seed 8001 \
  --group-max-depth 12 --exposure-depth 13 \
  --mutation truncate_zero_coverage
```

Changing any of the four frozen page/source bytes is a separate failing input:
their SHA-256 digests are bound by the normal leg.
