# Exact cyclic transport helpers

Exact local implementation of shared-value affine coordinates, dominance searches, residue tries and retained failure witnesses.

The owning evidence entry point runs these helpers. `exact.py` reconstructs
literal rows and affine weights; `search.py` performs the finite cone
queries; `checks.py` checks certificates, controls and supplier tests;
`structural.py` checks the relation and recurrence failures. None consumes
cached success output, and every obligation remains active under `-O`.
