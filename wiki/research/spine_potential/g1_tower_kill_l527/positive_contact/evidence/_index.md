---
name: research/spine_potential/g1_tower_kill_l527/positive_contact/evidence
desc: Exact checks of 38 complete integer contact kernels, 50 fibre witnesses, finite parameter inequalities, and signed and quinary controls.
created: 2026-10-27T01:05:27Z
updated: 2026-12-04T04:00:12Z
---

# research/spine_potential/g1_tower_kill_l527/positive_contact/evidence

[[research/spine_potential/g1_tower_kill_l527/positive_contact/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/positive_contact/evidence/main.py|main.py]]: ...

***

Run the complete check from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/positive_contact/evidence/main.py
```

The same check runs under `python -O`; every obligation uses `Checker`
and fails with nonzero exit. The dependencies are the repository's Python
environment and `python-flint`. Integer and rational arithmetic is exact;
the displayed logarithmic norm improvements are descriptive only. The
default covers all inputs, with no reduced mode. Expected runtime is a
few minutes on one core, under 2 GiB of memory. It writes no output files.
The retained replay completes 8,779 checks; an optimized-Python run took
about 151 seconds on one core. This is execution evidence, not an
independent mathematical review.

## Inputs and checked clauses

`assets/kernels.json` contains 38 arrays of complete coefficient rows,
ordered as $P,C_2,\ldots,C_r,B$, each block of width $n+1$.
Each fixture names the source family and $(n,N,r)$. The source itself is
generated deterministically from that definition, not read from a cached
success report. The full declared domain is:

| Degree | Degree bounds $n$ | Contact $N$ | Source families |
| --- | --- | --- | --- |
| $2$ | $8,16,24,40,64$ | $\lfloor14n/5\rfloor$ | ramp, three-phase, binary, nonword |
| $3,4,6$ | $12,24$ | $(r+1/2)n$ | ramp, binary, nonword |

The genuine word families have consecutive odd-run lengths $1+j$,
$1+\lfloor j/3\rfloor$, and $1+j+(\operatorname{popcount}(j)\bmod2)$,
respectively, with one even after each run. The coefficient at the
cumulative odd count is $2^j$, and terms at degrees at least $N$ are
omitted. The [[research/spine_potential/g1_tower_kill_l527/positive_contact/controls|nonword control]]
has its own exact definition and fixed congruence coordinate $Y=2$.

The basis candidates were obtained by unimodular Hermite normal form
(HNF), followed by lattice basis reduction after appending the $B$
coordinates. The checker rebuilds the residual matrix, recomputes a
unimodular HNF transformation, and compares the row HNFs of the resulting
full integer kernel and the retained basis. Thus saturation is checked,
not inferred from a rational rank. It verifies every contact equation,
evaluation, full gcd, valuation loss, root test and finite-realizer bound.

`assets/fibre_lifts.json` contains 50 complete integral sections, their
base-row indices, norm choices and positive odd clearing denominators.
They cover the three families ramp, binary and nonword at $r=2$ and
$n=16,24,64$, together with binary at $r=3,4,6$, $n=24$.
For genuine words all displayed nonzero images are included; for the
nonword source the first two are included. Each has both residual norm
choices. A floating linear program proposed the corrections, followed
by rounding in an integral zero-image basis with an odd denominator.
The checker does not run or trust that search: it verifies exact
contact, image $d(a,b)$, content $dg$, preserved dyadic gain, norm
improvement, and the evaluation lower bound from the retained section.

Finite parameter checks cover $n=8,16,32,64,128,256,512,1024$ and
$J=0,1,2,4,8,16$, with the quadratic choice and released degrees
$3,4,6$. They complement the all-parameter proof of
[[theory/g1_tower/L3589_projected_contact_sections/_index|L3589]].
Cycle checks use $N=8,16,32,64$ for the positive ternary and quinary
maps and $N=64$ for the signed cycle.

## Finite results and limitations

There are 202 displayed nonzero affine images; all their exact fibre
lower bounds are at least one. The directional test of
[[theory/g1_tower/L3588_positive_contact_root_consumer/_index|L3588]]
passes on 198. Of 69 genuine finite-word images, 65 pass with $G>1$.
The 133 nonword images supply no directional certificate with $G>1$.
All 50 lifts retain their primitive gains and improve their selected
norms; 25 weighted and 24 unweighted lifts pass the directional test.
Their norm improvements range from approximately $0.2014$ to $8.4607$
bits, while none passes the unit-radius test.

These are witness statements for the declared inputs. They prove no
global optimality, minimum over quotient directions, growing-order
estimate, cofinal gain, or infinite integer realization. The all-parameter
lemmas have separate written proofs and remain author-recorded. Passing
this program awards no independent verification tier.

`assets/README.md` describes the files in `assets/`.
