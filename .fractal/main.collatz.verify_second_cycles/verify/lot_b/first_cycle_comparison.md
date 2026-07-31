# Lot B comparison with the preserved first cycle

The own attack list was frozen first at SHA-256
`dea242edb3f003cc43d0395340793a7de8ee03c518611e1acf4ccb5cd827b0f8`.
Only afterward were the frozen `evidence/verify/README.md`,
`lot_b_disjoint.py`, and `_index.md` opened.

## What the first cycle attacked

The first cycle used exact `Fraction` shortcut dynamics. It composed each word
as a scalar affine map, solved its fixed point, ran Brent cycle detection on
the `1110` witness, enumerated all nonzero pure blocks through length eight,
and constructed five prefixed words by inverse shortcut branches. Its negative
control changed the expected period. Thus it attacked the core affine formula,
the sign of divergent pure periods, the `-19/11` overlap witness, a finite
pure-period census, and selected eventual-periodic prefixes.

## What it did not attack

The preserved README asserts survival of the aperiodicity consequence, but the
leg never reads or binds any frozen page prose. In particular it does not test
the final owner-grade sentence saying that the record excludes eventually
periodic words from the **`TIF*` class**. It therefore misses the direct
contradiction between that sentence, the displayed theorem, and its own
`1110` witness. It also does not test whether the author evidence would turn
red when that consequence sentence changes, and it does not derive the
all-phase `P_N(1+S_N)` asymptotic with arbitrary prefixes. Those are Families A,
D, and B of the pre-disclosure list; Families A and D are wholly absent from
the first-cycle record.

Family C as initially planned (affine composition) overlaps the first cycle and
is disqualified as this cycle's reproduction leg. It is retained in the frozen
list as an honest record of the independently chosen attack, but will not be
used to claim disjointness.

## Redesigned second-cycle reproduction route

The keeper reproduction will solve the periodic/prefixed shortcut equations as
one global cyclic linear system over exact rationals. It will use row reduction
of equations

`2 x_(i+1) - 3^(bit_i) x_i = bit_i`, with `x_(L+p) = x_L`,

enumerating bit tuples lexicographically. It will not compute cylinder residues
or modular inverses (the author's route), and it will not compose affine maps,
invert branches, iterate rational orbits, or run cycle detection (the first
cycle's route). The independent bug class is a global linear-equation solve;
agreement with both earlier scalar/sequential routes is therefore meaningful.

The strongest attack remains the separate semantic-consequence family: bind
the exact frozen owner-grade sentence and refute it with exact `1110`
arithmetic. No first-cycle leg contains that family.
