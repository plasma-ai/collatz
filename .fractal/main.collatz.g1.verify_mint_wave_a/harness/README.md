# Independent verification harness

This directory preserves the verifier-written legs for the pinned five-row
docket. The filed L591--L593 legs use exact integers and
`fractions.Fraction` only for every decisive comparison. Decimal-looking
output is derived by integer scaling of certified rational intervals; no
binary floating-point value participates in a verdict. Every verifier-owned
capped search or enclosure raises if its cap is insufficient.

The runs of record use the node-local standard-library-only Python 3.13.12
environment at `tmp/venv_36_2/bin/python`; the `python3` spelling below may be
replaced verbatim by that interpreter.

Run from this node directory:

```sh
python3 harness/l591_source_constants.py
python3 harness/l591_source_constants.py --mutate height_factor2
python3 harness/l591_source_constants.py --mutate yu_uniform
python3 harness/l591_interface_stress.py
python3 harness/l591_interface_stress.py --mutate fake_cap10
```

The first and third commands must exit 0. The mutation commands must exit
nonzero.

## Structural disjointness

The author's pinned `evidence/main.py` obtains logarithm enclosures by the
forward atanh series and checks demanded valuations by forward enumeration of
rectangular `(b,m)` boxes. The verifier's source-constant leg instead inverts a
certified Taylor enclosure for `exp(x)` by rational bisection and recomposes
the source specializations backward from their branch conditions. Its
logarithm direction and analytic primitive therefore do not share the author's
atanh-series truncation or forward-evaluation bug classes.

The verifier's interface-stress leg does not scan exponents. It starts from a
target congruence and lifts an exponent one 2-adic bit at a time, then certifies
the resulting valuation with capped modular arithmetic. Thus it is also
disjoint from the author's forward `(b,m)` enumeration.

Both legs include the standing boundary family
`2^N - 1, 2^N - 3, 2^N - 5` for `N in {50,100,500}`.

## Inputs that make the legs fail

- `l591_source_constants.py --mutate height_factor2` replaces the safe
  `A_1 A_2 A_3 < 4H` absorption by the false factor-2 version. The first
  named failing boundary input is `2^50 - 1`.
- `l591_interface_stress.py --mutate fake_cap10` replaces the certified lower
  floor for the right side of (I.3) by the false cap 10. The backward lift at
  `m = 2^50 - 5` constructs an exponent with valuation greater than 10, so the
  leg goes red.

The printed green and deliberately red runs are preserved in `logs/`.

## L592 moving-threshold bridge-height law

The L592 leg uses only exact integers and `fractions.Fraction`:

```sh
python3 harness/l592_bridge_height.py --search-cap 12 --riemann-n 300000 --scale-bits 80
python3 harness/l592_bridge_height.py --mutate drop_carry --search-cap 12 --riemann-n 300000 --scale-bits 80
python3 harness/l592_bridge_height.py --mutate threshold_denominator --search-cap 12 --riemann-n 300000 --scale-bits 80
python3 harness/l592_bridge_height.py --mutate repair_km_note --search-cap 12 --riemann-n 300000 --scale-bits 80
python3 harness/l592_bridge_height.py --mutate repair_h0_cap --search-cap 12 --riemann-n 300000 --scale-bits 80
```

The first command must exit 0; all four mutation commands must exit nonzero.
The reverse search is the complete finite box
`1 <= d,g,d' <= search-cap` and raises on exhaustion. The Riemann certificate
uses the explicitly bounded `n` and fixed-point scale above. No binary
floating-point value participates in a verdict.

### L592 structural disjointness

The author's endpoint and recursion legs enumerate positive shortcut-`T`
orbits forward, discover anchors and consecutive-pd windows, and enclose
logarithms with a forward atanh series. This verifier instead prescribes each
terminal mantissa `m' = 2^N-offset`, solves the autonomous anchor-hop ledger
backwards for `(d,g,d',m)`, and only then reconstructs the hop. Its analytic
certificate obtains a strict lower bound for `ln 2` from a scaled
right-Riemann sum and proves the remaining logarithmic constants by integer
power comparisons. Thus neither its generation direction nor its logarithm
primitive shares the author's bug class.

The leg includes `2^N-1`, `2^N-3`, and `2^N-5` for
`N in {50,100,500}`. Under `--mutate drop_carry`, the first named failing
input is terminal mantissa `m' = 2^50-1`: the reconstructed ledger has
`d=1`, `g=2`, `d'=1` and actual carry `3`, whereas the mutation claims carry
zero. Under `--mutate threshold_denominator`, the first named failing input is
the exact normalized tuple `C=10^12`, `t=200C`, `H=27`; an integer lower bound
for the collision right side already exceeds the left side. The load-bearing
refutation is the proof's reproducibility sentence
`K_M(200 C_M)=3`: at the admitted input `M=3`, elementary rational bounds
certify `2^48 < 200 C_3+1 < 2^57`, hence the definition gives
`K_3(200 C_3)=2`. The `--mutate repair_km_note` run changes the claimed value
to 2, making that refutation leg fail at the named input `M=3,t=200C_3`.
The author's `H0_M` evidence helper also silently returns its search cap 400:
at the named input `Q=10^200 C`, the defining inequality still holds at
`H=401`. The exact normalized certificate is part of the default run;
`--mutate repair_h0_cap` simulates a loud cap check and therefore makes the
attack fail at that same named input.

The direct frozen-code reproduction of that cap defect is bounded by both
parameters on the command line:

```sh
python3 harness/l592_author_cap_probe.py \
  --author-dir tmp/audit/36.2_execute_frozen/math/g1_tower/L592_moving_threshold_bridge_height/evidence/height_recursion_law \
  --q-power 200 --cap 400
```

It exits 1 precisely when the frozen helper returns the cap although the
defining inequality remains true at `cap+1`. It is supplemental to, not a
substitute for, the structurally disjoint leg above.

## L593 first-attainer financing law

The L593 verifier uses exact integers only:

```sh
python3 harness/l593_financing.py --depth-cap 5 --gap-cap 4 --word-length 4 --hop-cap 400 --boundary-hops 16
python3 harness/l593_financing.py --mutate drop_clip --depth-cap 5 --gap-cap 4 --word-length 4 --hop-cap 400 --boundary-hops 16
python3 harness/l593_financing.py --mutate latest_attainer --depth-cap 5 --gap-cap 4 --word-length 4 --hop-cap 400 --boundary-hops 16
python3 harness/l593_financing.py --mutate ledger_5_to_4 --depth-cap 5 --gap-cap 4 --word-length 4 --hop-cap 400 --boundary-hops 16
python3 harness/l593_financing.py --mutate drop_q_guard --depth-cap 5 --gap-cap 4 --word-length 4 --hop-cap 400 --boundary-hops 16
python3 harness/l593_financing.py --mutate exclusive_tie --depth-cap 5 --gap-cap 4 --word-length 4 --hop-cap 400 --boundary-hops 16
python3 harness/l593_financing.py --mutate drop_boundary_carry --depth-cap 5 --gap-cap 4 --word-length 4 --hop-cap 400 --boundary-hops 16
```

The first run must exit 0 and all six mutation runs must exit nonzero. The
finite structural enumeration is the complete Cartesian box printed by the
program. The repair-seed direct streams raise rather than treating hop-cap
exhaustion as convergence.

### L593 structural disjointness

The author's probe iterates shortcut-\(T\) one time step at a time over a
dense interval of seeds, discovers anchors, and constructs suffix-max arrays.
The verifier instead exhausts abstract finite depth/gap words and finds each
future maximum by pairwise comparisons. Its actual-orbit check advances one
entire anchor block using the exact hop identity and one valuation, never
discovering anchors by single-step iteration. Thus both the generation
primitive and the record-search primitive are different.

The direct-block leg checks 16 hops from each
`2^N-1, 2^N-3, 2^N-5`, `N in {50,100,500}`. Named failing inputs are printed
by every mutation: a negative raw-margin word for `drop_clip`, a tied future
maximum for `latest_attainer`, a positive sub-stretch for `ledger_5_to_4`, a
zero-clearance word for `drop_q_guard`, and seed 27 at anchor time 18 for
`exclusive_tie`. The standing-family subleg itself is non-decorative:
`drop_boundary_carry` fails on the first hop from `2^50-1`.

The supplemental bounded frozen-code coverage attack is:

```sh
python3 harness/l593_author_blindspot.py \
  --author-file tmp/audit/36.2_execute_frozen/math/g1_tower/L593_first_attainer_financing_law/evidence/probe_cluster.py \
  --seed 259 --step-cap 10000 --tail-steps 16
```

It exits 1 when the frozen analyzer reports no failure although its
`Q > 0` guard leaves the first-attainer identity unchecked at a zero-clearance
role. This is a direct reproducibility-note audit, not the disjoint leg.

## L598 non-increasing-bank trio

The L598 verifier uses exact integers only:

```sh
tmp/venv_36_2/bin/python harness/l598_bank_trio.py
tmp/venv_36_2/bin/python harness/l598_bank_trio.py --mutate drop_carry
tmp/venv_36_2/bin/python harness/l598_bank_trio.py --mutate drop_frozen_constant
tmp/venv_36_2/bin/python harness/l598_bank_trio.py --mutate wrong_e4
tmp/venv_36_2/bin/python harness/l598_bank_trio.py --mutate weaken_ceiling
```

The first command must exit 0 and all four mutation commands must exit
nonzero. Every loop has a printed finite bound. In particular, landing-first
inversion proves the exhaustive bound `d' <= 632` for the author's stated
box, and the block-ledger run covers odd `m_0 <= 199`. No binary
floating-point value participates in a comparison.

### L598 structural disjointness

The author's two frozen-solution controls respectively scan `(m,d,g)` triples
and use multiplicative orders of 2 modulo `m`; its run controls enumerate
shortcut-\(T\) orbits forward; and its `E` routine uses doubling plus binary
search. The verifier instead generates `(d',g)` first, bisects the short
power-of-three interval forced by the frozen equation, and reconstructs `m`;
computes `E` by exact 133rd-root Newton descent; and verifies the run bound on
the abstract strict/frozen block ledger. These generation directions and
algorithmic primitives do not share the author's enumeration, orbit-census,
or binary-search bug classes.

The boundary subleg advances one complete anchor block at a time from
`2^N-1`, `2^N-3`, and `2^N-5` for `N in {50,100,500}`. It checks 72 hops.
It is non-decorative: `--mutate drop_carry` fails at
`N=50, offset=1, hop=0`, where the actual carry is 7.

Named failing inputs for the other mutations are:

- `drop_frozen_constant`: the genuine frozen hop `(m,d,g,d')=(1,1,1,1)`;
- `wrong_e4`: source `D=444`, where the exact Newton route gives
  `E(D)=6,627,434,399`, not `6,627,434,400`;
- `weaken_ceiling`: the sharp abstract source-constraint ledger
  `m_0=1`, depths
  `[6,627,434,399, 444, 127, 103, 99]`, four frozen hops. It shows that the
  physical hypothesis must remain strict: weakening
  `D_max < E^4(99)` to `D_max <= E^4(99)` would yield `N=4 > 3`.
  This is a boundary-sharpness input, not a claim that the abstract ledger is
  itself a realized orbit.

### L598 frozen-code cap attack

The author NBT-Q control exposes `--step-cap` but silently returns a partial
anchor stream at exhaustion. The preserved probe runs that code and counts the
truncated streams independently:

```sh
tmp/venv_36_2/bin/python harness/l598_author_cap_probe.py \
  --author-file tmp/pin_36_3/math/g1_tower/L598_nonincreasing_bank_trio/evidence/nbtq_control.py \
  --step-cap 100 --seed-max 100000
tmp/venv_36_2/bin/python harness/l598_author_cap_probe.py \
  --author-file tmp/pin_36_3/math/g1_tower/L598_nonincreasing_bank_trio/evidence/nbtq_control.py \
  --step-cap 500000 --seed-max 100000
```

The first command exits 1: 12,750 streams exhaust, the census totals change,
but the pinned control still prints `GREEN`. The second exits 0: no stream
exhausts at the documented default cap, and the printed headline totals are
reproduced. Thus the failing input is cap 100; the attack diagnoses a
fail-loud/coverage defect without contradicting the default-run counts.

The exact fourth E-iterate is a second unwatched author surface. This
temporary-copy probe changes only `E(444)` by one:

```sh
tmp/venv_36_2/bin/python harness/l598_author_coverage_probe.py \
  --author-file tmp/pin_36_3/math/g1_tower/L598_nonincreasing_bank_trio/evidence/nbtq_control.py \
  --seed-max 100000
```

It exits 1 because the author control reports the false value
`6,627,434,400` with `failure_count: 0` and `GREEN`; its Q2 failure predicate
checks only strict escalation. The failing input is source `D=444`. The
disjoint Newton-root leg above independently confirms that the statement's
actual value is `6,627,434,399`; this probe refutes evidence coverage, not the
number.

## L597 saturated flat family

The L597 verifier uses exact integers only and bounds every family on the
command line:

```sh
tmp/venv_36_2/bin/python harness/l597_flat_family.py \
  --d-max 500 --coset-D-max 500 --boundary-N 50 100 500
tmp/venv_36_2/bin/python harness/l597_flat_family.py \
  --d-max 500 --coset-D-max 500 --boundary-N 50 100 500 \
  --mutate wrong_residue
tmp/venv_36_2/bin/python harness/l597_flat_family.py \
  --d-max 500 --coset-D-max 500 --boundary-N 50 100 500 \
  --mutate skip_parity
tmp/venv_36_2/bin/python harness/l597_flat_family.py \
  --d-max 500 --coset-D-max 500 --boundary-N 50 100 500 \
  --mutate cofactor_plus_two
tmp/venv_36_2/bin/python harness/l597_flat_family.py \
  --d-max 500 --coset-D-max 500 --boundary-N 50 100 500 \
  --mutate drop_carry
tmp/venv_36_2/bin/python harness/l597_flat_family.py \
  --d-max 500 --coset-D-max 500 --boundary-N 50 100 500 \
  --mutate deny_coset_force
```

The first command must exit 0 and all five mutations must exit 1. The green
run checks the displayed saturated construction for every `1 <= d <= 500`,
the separately parameterized fixed-coset family for every
`2 <= D <= 500`, and one whole anchor hop from each standing boundary seed
`2^N-1`, `2^N-3`, `2^N-5` for `N in {50,100,500}`.

### L597 structural disjointness

Both author drivers form `b` with Python's modular-inverse primitive and
replay shortcut `T` forward. This verifier obtains `b` from explicit
extended-Euclidean Bézout coefficients and starts at the claimed landing,
undoing every odd move by `(2y-1)/3`. Thus its inverse primitive and
enumeration direction are structurally disjoint. The separate wall attack
does not reuse the saturated construction at all.

That attack gives a literal counterfamily to the universal sentence in
`WHAT IT WALLS`. For each target depth `D`, solve the one congruence

```text
9t + 3 = 2^(D-1) (mod 2^D)
```

and put `d=1`, `m=24t+7`. Then the gap is exactly `g=2`, the next anchor has
depth exactly `D`, and `m = 1 (mod 3)`. The hop identity therefore gives
`gcd(m,m') | 3` while `3` does not divide `m`, so its novelty factor is
exactly `3`. It also has `m'<m`, hence full displayed payment 3. This is one
fixed source coset (`m=7 mod 24`) plus one finite adaptive landing-depth
coset at each `D`, with reset entry `3D-4` unbounded. It shows that the
existence of a disjoint saturated hop for each `d` cannot entail that *no*
finite adaptive-coset argument can force novelty above one. If a narrower
argument class was intended, neither that class nor a
transport/compatibility theorem is in L597's statement or proof.

Named failing inputs are:

- `wrong_residue`: `d=1,g=3`, where `5d+2g=11` is not divisible by 3;
- `skip_parity`: `d=1,g=2`, whose least inverse is the even value `b=2`;
- `cofactor_plus_two`: `d=1`, where using cofactor 5 destroys the hop
  identity and backward replay;
- `drop_carry`: standing seed `2^50-1`, whose first hop has actual carry 7;
- `deny_coset_force`: target depth `D=2`, where
  `(t,m,m')=(3,79,15)` has novelty 3, not 1.

The printed green and expected-red outputs are preserved as
`logs/L597_disjoint_green.txt` and `logs/L597_disjoint_red_*.txt`.
