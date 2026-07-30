# L618 independent verifier

This harness audits claim L618 at frozen commit
`cc80536bce517002b68f5ef7319a0ccdbaa940da`. The independent mathematical legs
import no author code.

Run all real legs, including a fresh reproduction of the frozen author evidence:

```sh
python3 harness/L618/main.py --repo-root . \
  --out-dir /tmp/l618-independent
```

Run the same legs and demonstrate every planted negative control:

```sh
python3 harness/L618/main.py --repo-root . \
  --out-dir /tmp/l618-controls --controls
```

The main route is structurally disjoint from the author's route. It certifies
the continued-fraction digits through `a_14` by exact multiplicative Euclidean
descent on 2-3 monomials; evaluates `rho` by a balanced decomposition of the
literal Böhm–Sontacchi power sum rather than Horner iteration; generates every
`K_{r,j}` and every full S-unit expansion through `j=13` from recursive path
matchings; and computes all gcds with a local capped Stein algorithm. The author
uses sign alternation plus mediant crossing, left-to-right Horner evaluation,
the continuant recurrence at general depth, bitmask matchings only through depth
six, and `math.gcd`.

The harness checks all 91 pairs `0 <= r < j <= 13`, including the full
coefficient-one expansion (not only depths at most six), the sole nontrivial gcd
witness `(r,j,g)=(4,11,23)`, the W2S levels `{2,6,12,13}`, and the exact `j=14`
bit counts. It also exhibits the report-contract failure from committed bytes:
L618's proof consumes tier-0 L337(N2), while its statement consumes L372(iii)
but its `depends_on` list omits L372.

Controls corrupt `a_9`, the determinant sign and 2-power, the matching edge
weight, the monomial inventory in both directions, universal coprimality, the
`j=14` bit count, the W2S level set, and the author-report digest. Each prints
`CONTROL FLIPPED` only after the real predicate rejects the mutation.

All loops have fixed input bounds. Standard library only; typical runtime is
under three minutes, dominated by 91 exact Stein-gcd comparisons and the
16.8-million-bit `j=14` construction.
