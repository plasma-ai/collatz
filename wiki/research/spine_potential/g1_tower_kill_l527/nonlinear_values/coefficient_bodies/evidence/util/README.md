# Exact coefficient-body arithmetic

Rational kernel, polygon, all-root, correction-product and signed-control helpers used by the owning evidence entry point.

These modules are called by the [owning entry point](../_index.md). They reconstruct full integer kernels and rational quotient bodies; outputs are disposable, and every mathematical check raises on failure even when Python optimization is enabled. The generators state their finite parameter domains in code and in the [test account](../../finite_tests.md).
