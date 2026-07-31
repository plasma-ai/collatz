# Pooled verification harness

Each lot has a self-contained runner. Every runner:

1. resolves the pinned commit from the current repository;
2. extracts only committed bytes with `git archive`;
3. runs the author evidence from that extraction;
4. runs an independent exact/high-precision attack; and
5. demonstrates planted controls that must return nonzero.

All persistent code is under this directory. Transient extractions and virtual
environments live under the node’s `tmp/`. Python dependencies are pinned in
`requirements.txt`; integer and `fractions.Fraction` calculations are used
where exact arithmetic is feasible.

