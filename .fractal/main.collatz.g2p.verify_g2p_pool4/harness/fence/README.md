# post_floor_counting_fence — independent audit harness

This harness uses only the Python standard library. Every mathematical
comparison is performed with `int` or `fractions.Fraction`; it uses no binary
floating point, tolerance, numerical logarithm, or capped bracket routine.

From the repository root, run the bounded normal pass:

```sh
python3 .fractal/main.collatz.g2p.verify_g2p_pool4/harness/fence/independent_fence.py \
  --frozen-root .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen \
  --periods 240 \
  --survivor-depth 18 \
  --max-run 12 \
  --mutation none
```

The normal audit prints `FENCE_DISJOINT_AUDIT_PASS` and
`EXPECTED_FINDINGS=3`. “Pass” means the audit reproduced the surviving exact
claims and detected the three statement/evidence defects below; it does not
mean that the frozen lead passed.

## Structural disjointness

The frozen `word_fence.py` constructs the parity schedule forward one bit at a
time and scans the resulting prefix. The frozen `cocycle_collapse.py` obtains
cylinder representatives by incremental two-candidate lifting and samples
actual forward \(T_+\) and \(T_-\) orbits.

This harness instead:

1. evaluates the periodic witness from its one-period transfer factor
   \(3^7/2^{11}\), enumerating by `(period, within-period offset)`;
2. solves every cylinder in one inverse affine congruence
   \(x\equiv-c_N3^{-O_N}\pmod {2^N}\), and evaluates states from
   \(2^kx_k=3^{O_k}x_0+c_k\), never a forward orbit loop;
3. maximizes the fixed-length \(\{P,Q\}\) occupancy independently in each
   dyadic bin by dynamic programming, then checks the maximizing code directly;
4. enumerates the early-square survivor tree with integer bit masks and XOR,
   rather than string-slice comparison; and
5. checks cocycle signs by solving their modular congruences symbolically over
   a grid of \((g,s)\), with one inverse-affine chain only for the telescoping
   identity.

These routes do not share the author legs’ forward-schedule, incremental-lift,
or sampled-seed bug classes.

## Findings exposed

1. **The frozen evidence negates its own advertised witness.** Every committed
   `out/*.json` has `"countermodel_exists": false`, and a direct driver rerun
   prints `NO_COUNTERMODEL_IN_THIS_FAMILY`. The aggregate `main.py` never reads
   that Boolean and nevertheless prints `POST_FLOOR_COUNTING_FENCE_PASS`.
   The underlying word theorem survives: the driver’s separate cutoff
   `max_visits_per_dyadic_block <= 4` is not required by bounded occupancy.
   The defect is in the reproducibility/coverage claim.
2. **The displayed family-wide cap \(V_j\le47\) at \(N=600\) is false.** The
   exact 24-macroletter code
   `PPPPPQQQPPPPPPPPPPPPPPPP` has \(V_3=48\). Dynamic programming proves 48 is
   the maximum over all \(2^{24}\) codes. This does not destroy bounded
   occupancy; it refutes the stated numerical certificate.
3. **“Kills every witness code with unbounded repetitions” contradicts the
   page’s own survivor.** The same page defines
   \(c=\text{start}\cdot P^3QP^4QP^5Q\cdots\), hence \(c\) has unbounded
   consecutive \(P\)-runs, and then says its entire repetition inventory is
   law-affordable. The finite-prefix leg confirms the literal run inventory;
   unboundedness follows directly from the displayed definition.

The finite early-square table reproduces 27, 389, and 1,507 survivors at code
depths 12, 16, and 18. It is finite evidence only: it does not prove the page’s
unqualified “full entropy rate” assertion for the law-affordable set.

## Mutation teeth

Each command below is the normal command with only the last mutation value
changed. Each must exit nonzero at the named site:

- `bad_period_threshold`: claim that the first growing family member is \(m=2\);
- `bad_residue`: shift the \(x\equiv2^d-1\pmod {2^{d+1}}\) residue;
- `flip_plus_sign`: reverse the \(+1\) cocycle sign;
- `flip_twin_sign`: erase the twin sign reversal;
- `raise_floor`: strengthen the correction-product floor from \(1/(2P)\) to
  \(2/P\);
- `erase_cap48_code`: replace the occupancy maximizer by the all-\(P\) code;
- `erase_unbounded_survivor`: replace the increasing \(P\)-run tail by bounded
  runs;
- `shift_crossover`: move the \(S=64\) abandonment index from 4 to 5;
- `ignore_author_self_negation`: suppress the false Boolean emitted by every
  author JSON artifact.

For example:

```sh
python3 .fractal/main.collatz.g2p.verify_g2p_pool4/harness/fence/independent_fence.py \
  --frozen-root .fractal/main.collatz.g2p.verify_g2p_pool4/tmp/frozen \
  --periods 240 --survivor-depth 12 --max-run 8 \
  --mutation erase_cap48_code
```

The card SHA-256 is also bound in the normal leg, so changing the frozen
statement byte is a separate failing input.
