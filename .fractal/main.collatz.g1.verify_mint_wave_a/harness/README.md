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
