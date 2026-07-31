# Disjoint reproduction harness

This harness is the verifier-owned, exact-arithmetic reproduction surface for
the pooled docket. Each lot has its own directory and rerun instructions.

Load-bearing arithmetic uses only Python unbounded integers and
`fractions.Fraction`. Decimal strings in console output are obtained by integer
division from certified rational intervals and are display-only. No binary
floating-point value participates in a verdict.

Every leg has a planted mutation that must make the leg fail. The lot runner
executes each clean leg and each mutation, requires clean exit `0`, requires
mutated exit nonzero, and prints both outputs. Thus a control that ceases to
flip makes the aggregate run fail.

See `lot1/README.md` and `lot2/README.md` for the filed lot commands.
