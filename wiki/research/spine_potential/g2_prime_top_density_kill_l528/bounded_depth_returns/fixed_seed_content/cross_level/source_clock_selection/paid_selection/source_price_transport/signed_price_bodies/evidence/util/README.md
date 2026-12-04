# Exact arithmetic implementation

Literal prefixes, finite rational programs, complete local normalization and integer return-image checks.

These modules are called by the enclosing `main.py`. Their checks stay
active under optimized Python. They have no network or machine-local
input dependencies; the main entry point declares their finite scope.
