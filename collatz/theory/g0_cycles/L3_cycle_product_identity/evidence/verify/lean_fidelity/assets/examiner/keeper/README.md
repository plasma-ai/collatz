# Independent L3 fidelity checks

These checks concern the frozen prose/definition correspondence. They do not
import or verify `Collatz.L3.claim`, its author proof, or its axiom closure.
The six exact subject inputs are retained in `subject/`; the script checks their
commissioned byte lengths and SHA-256 hashes. `FidelityChecks.lean` begins with
the exact frozen `FORMAL_SURFACE.lean`, followed by this examiner's checks.

From any location, with Python 3 and its standard library:

```sh
python /path/to/keeper/check.py
```

The script finds its default inputs relative to itself. It normally takes less
than one second. A failed obligation raises and exits nonzero. There is no
cached-output input and no floating-point arithmetic.

For the Lean leg, use the isolated repository's pinned Lean project with its
preinstalled generic cache, or an ordinary clone with the same toolchain and
nine dependency revisions. From that clone's `lean/` directory:

```sh
lake env lean /path/to/keeper/FidelityChecks.lean
```

This is elaboration and kernel checking of one standalone file. It does not
need a Collatz module or an olean for Surface. No build, fetch or update is part
of this rerun. The toolchain is `leanprover/lean4:v4.32.0-rc1`; the exact package
revisions are listed in REPORT.md and the isolated clone's lake-manifest.json.
A missing cache is an environment limitation, not a passing result. The base
surface can separately be checked with `lake env lean Surface.lean` from that
project's `lean/` directory after comparing it to the retained subject surface.

The isolated source identity is commit
`baba5b5a57909ed2b4cba0b308158349af3b3eeb`, tree
`3727c5903f32f27abdf9aab4504dcba3b5d9c391`. Where this commit is available,
`git archive baba5b5a57909ed2b4cba0b308158349af3b3eeb subject` reconstructs the
six inputs. The retained exact copies make that history unnecessary after
filing or a history reset. Canonical origin is documented in
`subject/SUBJECT_ORIGIN.json`; the canonical checkout was not read.

## What the checks establish

`FidelityChecks.lean` checks exact branch equations for every integer, the
odd-position membership characterization, and the minimum's lower-bound
characterization for every positive closed traversal length. It also checks
zero-length exclusion, negative map values, positive repeated visits, an
unreduced rational equality, and the negative fixed and three-step cycles.
These are semantic bridges and exact witnesses, not a proof of the five-part
L3 statement. It prints the axiom closures of four substantive keeper lemmas;
these are keeper closures, not the closure of the absent claim theorem.

`check.py` uses branch equations `2b=a` and `2b=3a+1` to test the six explicitly
listed finite traversals, whereas the Lean map computes integer quotients.
It multiplies rational factors over a Python list of positions; the Lean
surface uses a filtered Finset. This is a second implementation of the finite
witness checks. The author's computational route was not supplied or read;
no independence from an unknown author algorithm is asserted or needed for
this single semantic examination.

The analytic certificates use, for rational x>1 and y=(x-1)/(x+1),

    ln x = 2 sum_{i>=0} y^(2i+1)/(2i+1),
    0 < ln x - 2 sum_{i=0}^{N-1} y^(2i+1)/(2i+1)
      <= 2 y^(2N+1)/((2N+1)(1-y^2)).

The identity follows by integrating the geometric expansion of
2/(1-y^2) from 0 to y. Bounding every omitted denominator below by 2N+1
bounds the positive tail by a geometric series. For 0<x<1, negate the
bounds for 1/x; x=1 is exact. N=40 is an exact input, not an unreported
precision choice. This proves the enclosures using rational arithmetic.
The script certifies ln(2)>2/3 and 3/2<ln(3)/ln(2)<8/5.

For continued fractions, an interval with both endpoints in the same integer
floor cell certifies that coefficient. Subtract that coefficient and invert
the resulting positive interval, reversing its endpoints. If the interval
straddles a floor boundary or zero, raise instead of claiming a certificate.
The numerator/denominator recurrence p=a*p_prev+p_prevprev,
q=a*q_prev+q_prevprev reconstructs the finite simple continued fraction.
The eight coefficients and convergents in witnesses.json are independently
checked by this route. They are finite checks, not a proof about all indices.

The positive primitive and rotated fixtures activate both window hypotheses;
the repeated positive fixture activates neither. Negative fixtures activate
neither: their ratios being convergents test a different, overstrong reading
of the sentence "do not transfer". No implication is claimed tested on an
antecedent that is false.

## Failing inputs and controls

The default run explicitly rejects zero-length, zero-valued, and nonclosed
candidate traversals. It distinguishes counting visits from deduplicating
values and checks rejection of an uncertain continued-fraction interval.
These controls are exact inputs in witnesses.json or the named fixed
uncertainty interval [1,2] in check.py.

To test the rejection surface, copy witnesses.json and change any asserted
cycle's k or minimum, a cycle vertex, expected product, or a continued-fraction
coefficient; run `python /path/to/keeper/check.py --inputs /path/to/changed.json`.
Each identified corruption is required to exit nonzero. A changed frozen input
also fails its identity check. The examination executed representative wrong
count and wrong-CF-coefficient mutations and observed nonzero exits.
For the Lean leg, changing the claimed value of `negative_odd_remainder` from
1 to -1 makes the lemma unprovable by its retained `decide`; the examination
also executed that mutation in private scratch and observed failure.

The positive output is only a convenience. Rerun the source; do not treat a
previous transcript or success string as evidence.
