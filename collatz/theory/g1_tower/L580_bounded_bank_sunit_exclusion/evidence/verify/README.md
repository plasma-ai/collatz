---
name: theory/g1_tower/L580_bounded_bank_sunit_exclusion/evidence/verify/README
title: L580 independent attack harness
desc: |
  Run sheet for the independent L580 attack harness: recreating the
  frozen pre-repair root for the citation-carriage leg, the exact
  rerun command, structural disjointness (backwards THEOREM U word
  generation, rescaled projective recovery), the mathematical
  Evertse-1984 audit, and the per-leg failing inputs.
tags: []
sources: []
created: 2026-07-29T23:41:42Z
updated: 2026-09-05T00:54:50Z
---

# L580 independent attack harness

***

The citation-carriage leg audits the frozen pre-repair artifact the
independent verification pass adjudicated. Recreate that frozen root
first, from the repository root:

```sh
mkdir -p /tmp/L580_frozen_root
git archive a5e5451d0d6605183beb2ce10b43ca6afa5ae0de | tar -x -C /tmp/L580_frozen_root
```

Exact rerun from the repository root:

```sh
python3 collatz/theory/g1_tower/L580_bounded_bank_sunit_exclusion/evidence/verify/main.py \
  --d-max 3 \
  --g-max 3 \
  --endpoint-m-max 63 \
  --source-m-cap 1000000 \
  --bridge-w-max 3 \
  --saturation-hops 6 \
  --frozen-root /tmp/L580_frozen_root \
  --output /tmp/L580_verify_results.json
```

The run writes its summary to the `--output` path given on the command
line; no run output is committed, and a cached summary warrants nothing.

All search bounds are explicit. Every mathematical comparison uses Python
integers or `Fraction`; no floating-point arithmetic decides a check.

## Structural disjointness

The frozen author driver advances raw shortcut-\(T\) orbits and harvests
whatever windows occur. This harness generates exponent words in the opposite
direction: choose an endpoint \((d_W,m_W)\), choose preceding depths and gaps,
and solve THEOREM U *backwards* for each preceding mantissa, retaining exactly
the positive odd integral chains. The bridge is then checked from those
algebraically generated words.

The author checks projective recovery by cross-multiplying its original terms.
This harness first rescales a term tuple, then recovers exponents from
`Fraction` ratios and prime valuations. It also normalizes every projective
tuple and searches for a collision between distinct words. The routes therefore
do not share the author's orbit-harvesting, transition, or recovery-accumulator
bug classes.

The primary-source audit is mathematical rather than computational: Evertse
1984, Theorem 1 applies with \(K=\mathbb Q\), \(S\) containing infinity and
the primes dividing \(6m_0m_W\), fixed coordinate count \(2W+2\), and
\((c,d)=(1,0)\); nondegeneracy is exactly the no-proper-subsum condition.
The harness checks the finite place support and both nondegeneracy mechanisms
on every generated word.

## Failing inputs

- reverse the positive Mersenne carry on the first generated hop;
- drop the hypotheses \(d,d'\ge1\): the tuple
  \(1+2-2-1=0\) has a vanishing proper subsum;
- drop \(d_{i+1}\) from \(A_{i+1}=A_i+g_i+d_{i+1}\): the first
  two-hop word loses the strict valuation ladder;
- swap two labeled projective coordinates: the first two-hop word no longer
  recovers its exponent word;
- omit endpoint primes from \(S\): the first generated tuple having an
  endpoint prime outside \(\{2,3\}\) fails the place-support check;
- replace \(v_2(x+1)\) by \(v_2(x-1)\): saturation seed \(2^{32}-1\)
  fails at its first anchor;
- for the citation-carriage leg, a frozen Evertse-1984 file together with its
  matching 64-hex SHA-256 in `_proof.md` would make the recorded
  missing-carrier finding fail.

The saturation battery contains \(2^N-1,2^N-3,2^N-5\) for
\(N\in\{32,64,128,256\}\).
