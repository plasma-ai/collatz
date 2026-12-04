# Source-price evidence helpers

Literal prefix, exact lattice, rational optimization and certificate replay implementations.

The entry point in the parent evidence folder runs every helper in the stated
order. Obligations use an explicit exception through `need`, so optimization
cannot disable them. `main.py` records each completed module with the shared
Checker harness. Helper-generated tables are disposable output.
