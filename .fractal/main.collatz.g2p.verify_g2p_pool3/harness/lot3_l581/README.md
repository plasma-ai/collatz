# Lot 3 — L581 independent harness

Every verifier decision uses Python integers and `fractions.Fraction`; no
claim value is converted to floating point. Each leg first binds the exact
frozen Git blobs at
`bfee10d38d829b5326df0e757213070aea9bde8d`. Run these bounded commands from
the repository root:

```sh
PYTHON=.fractal/main.collatz.g2p.verify_g2p_pool3/tmp/venv_l581/bin/python \
  sh .fractal/main.collatz.g2p.verify_g2p_pool3/harness/lot3_l581/rerun_author.sh .

.fractal/main.collatz.g2p.verify_g2p_pool3/tmp/venv_l581/bin/python \
  .fractal/main.collatz.g2p.verify_g2p_pool3/harness/lot3_l581/leg_a_word_cylinders.py \
  --root . --length 15 --max-words 32768 --max-width 2

.fractal/main.collatz.g2p.verify_g2p_pool3/tmp/venv_l581/bin/python \
  .fractal/main.collatz.g2p.verify_g2p_pool3/harness/lot3_l581/leg_b_interfaces.py \
  --root . --seeds 27,703,871,6171,77031 \
  --max-steps 5000 --max-odd-points 80 --root-denominator 1000000000

.fractal/main.collatz.g2p.verify_g2p_pool3/tmp/venv_l581/bin/python \
  .fractal/main.collatz.g2p.verify_g2p_pool3/harness/lot3_l581/leg_c_mechanical.py \
  --root . --horizon 16384 --identity-samples 256
```

The venv is node-local, uses Python 3.13.12, and has no third-party packages
(`pip freeze` is empty). `rerun_author.sh` is only the baseline; it re-extracts
and runs the two author legs and is not an independent reproduction.

Structural disjointness:

- **Leg A** constructs every length-15 parity cylinder by composing the whole
  affine word map and solving one modular inverse modulo \(2^{15}\), while the
  author advances a candidate orbit and lifts one bit at a time. It enumerates
  32,768 words in Gray-code order (eight times the author's 4,096 words) and
  sweeps \(W=0,1,2\), rather than only \(W=0,1\). It checks the corrected
  \(S\ge\nu/3\), strictness when \(\nu>0\), the crossing lemma, both case-1
  endpoint mechanisms, and prints the actual \(\nu=0,S=0\) counterexample to
  the proof's unqualified strict inequality. Removing the \(W+1\) allowance is
  its named mutation and prints a failing word.
- **Leg B** computes the odd-clock multiplier from parity counts and,
  independently, from the telescoping value product on genuine finite
  shortcut-orbit prefixes. It checks the L326 argmax inequality after ninth
  powering against a certified rational *lower* enclosure of \(e^{1/3}\).
  The author merely checks the equality inside its word enumeration and does
  not audit L326's constant/hypothesis seam. An off-by-one clock is the named
  failing mutation.
- **Leg C** generates \(e(n)\) by an incremental exact two-versus-three power
  race, not the author's floating guess plus precomputed powers. It analyzes
  both the card's unshifted word and the author's undisclosed shift to the
  first `11`, with exact record masses through 16,384 letters. Including
  \(A(0)\) in the ordinary record inventory is the named failing input: the
  unshifted schedule has no later all-time record. The alternate
  positive-time inventory does fire on the bounded horizon, and the README
  deliberately does not promote that finite observation to an infinite
  assertion.

All scripts print their failing input or mutation. Leg A's
\(\nu=0,S=0\) witness and Leg C's unshifted record-inventory witness are
refutation carriers; a green run means those defects were reproduced and the
surviving core checks also passed.

