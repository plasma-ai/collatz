# Phase and fork reconstruction helpers

Deterministic integer and polynomial workers invoked by the complete evidence entry point, with explicit optimization-safe obligations.

These workers are invoked by [the complete entry point](../main.py),
which resolves all corpus paths and supplies disposable output paths.
Their exact source/cut constants and bounded enumerations are the
retained inputs. Every mathematical guard uses the shared explicit
checker rather than a removable Python assertion.
