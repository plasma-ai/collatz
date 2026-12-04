---
name: theory/g1_tower/L3479_paid_common_factor_quotients/evidence
desc: Self-contained exact source reconstruction, saturated lattice transforms, quotient and coarea checks, and dual certificates for the finite class obstruction.
tags: []
sources: []
created: 2026-10-28T06:21:23Z
updated: 2026-12-04T04:00:12Z
---

# theory/g1_tower/L3479_paid_common_factor_quotients/evidence

[[theory/g1_tower/L3479_paid_common_factor_quotients/_index|..]]

[[theory/g1_tower/L3479_paid_common_factor_quotients/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root with `uv run --no-sync python`.
The default check reconstructs the zero tape and the tape
delta_k=1 iff k>=3n at n=2,4,6,10. Every allowed common multiplicity is
checked through n=6; n=10 checks s=2,5 and the evaluation congruence
with J=23141. Each finite case specifies its own fixed infinite tape;
the collection is not a cofinal assertion about one tape.

The checks reconstruct source coefficients and full prefixes exactly,
verify quotient weights, contacts, known content, and the first three
coefficient precision bounds, and compare exact Gram determinants with
the coarea bound at consecutive multiplicities. They verify the finite
dual inequalities and same-source repairs in
[[theory/g1_tower/L3479_paid_common_factor_quotients/_finite_classes|the class obstruction]].
The surplus polynomial identity and its rational lower bound are also
checked. The infinite tail bound and cofinal theorem require the written
proof; a finite calculation does not certify either.

HNF and LLL transformations are checked for exact identities and
unimodularity. Floating weights only guide reduction. Acceptance uses
integer or rational inequalities and remains active under Python -O.
The program regenerates its inputs from formulas and reads no scratch
files, cached bases or stored success output. `--quick` uses n=2,4 and
omits the order-ten obstruction; it does not cover the full finite claim.

The same entry point calls `util/short_lifts.py` for the
[[theory/g1_tower/L3479_paid_common_factor_quotients/_supported_lifts|supported-line failures and two-direction repair]].
This leg checks every consecutive support at n=4,6,8,10 and
s=0,floor(n/5), on the zero tape and flips at n/2 and 3n. It checks
independent evaluated lifts at n=10,s=0,2 and exact full-one-norm
minima outside a specified evaluated line at n=10,s=2. It also checks
geometric sources of the actual 3x+1, 3x-1 and 5x+1 cycles. Its quick
mode retains n=4 supported cases and the three geometric controls.
This leg takes about three minutes. Exact rational
enumeration must finish; reaching its node limit fails the check.

The `util/image_escape.py` leg reconstructs the
[[theory/g1_tower/L3479_paid_common_factor_quotients/_projected_lifts|projected metrics and integral phases]],
[[theory/g1_tower/L3479_paid_common_factor_quotients/_prefix_saturation|whole-prefix saturation]]
and [[theory/g1_tower/L3479_paid_common_factor_quotients/_projective_escape|full-content image escape]].
It covers all quotient levels from floor(n/5) through floor(n/2) at
n=4,6,8,10 on zero and central-flip tapes. At n=10,s=2 it compares the
last thirteen and fourteen supported columns, certifies the dual lower
bounds for both specified integral image fibers, and checks the exact
selected-multiple inequalities.

Saturation checks reconstruct the n=1 strict-containment witness, the
exact index at (n,s)=(4,0),(6,1), and all levels s=2,3,4,5 at n=10;
(4,1) also uses prefix-flip and alternating tapes. They check the entire
prefix, full Cramer three-divisibilities, the primitive prefix minor,
the normalized image rank modulo three, exact kernel saturation, and
finite norm bounds. The two n=10 projective tests retain the integral
image witness, rational least-norm identity, complete prefix, clearing
integer, full bank content, primitive precision, and return to every
original termwise coefficient weight.

The full entry point takes several minutes with Python integers and
python-flint rational matrices. `--quick` retains the n=1 witness,
the three n=4 saturation tests and n=4 projected layers, omitting the
order-ten projective, phase and support claims. Decimal logarithms are
descriptive only. The all-tape index theorem, infinite source precision
and conditional cofinal consumer require their written proofs; the
finite checks establish no uniform class-price estimate.

The `util/coarea_capture.py` and `util/bank_gcd.py` legs run in both full
and quick modes. They reconstruct the zero tape at n=4,t=0, certify
projected Gram identities, real coefficient bounds, the exact bank-line
gcd formula and a finite positive CRT bank absorbing the whole residual
index. They also check the rational coefficients in the cofinal volume
proof, six complete reset blocks and actual cyclic controls for three
maps. The CRT bank is not claimed to realize the infinite tape. The
[[theory/g1_tower/L3479_paid_common_factor_quotients/_coarea_capture|all-order volume argument]]
supplies the cofinal result; the finite checks do not supply escape.

`util/README.md` describes the files in `util/`.
