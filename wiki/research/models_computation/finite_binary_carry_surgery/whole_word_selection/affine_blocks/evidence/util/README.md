# Exact affine-block evidence helpers

Literal words, rational phase quotients, exact ideal arithmetic, source compilers, and checks that remain active under Python optimization.

These modules are internal to the adjacent evidence entry point.
`ring.py` and `words.py` supply exact word arithmetic;
`certificates.py` retains the finite census and fixed counterexamples;
`compiler.py`, `constructors.py`, `families.py`, `states.py` and
`repairs.py` reconstruct the source-dependent block tests. The
remaining modules retain the scalar, phase-support and seam checks.
`checks.py` uses explicit exceptions so no claimed condition disappears
under optimization. There are no network or success-cache inputs.
