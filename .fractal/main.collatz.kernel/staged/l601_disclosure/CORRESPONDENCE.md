139.2

# Statement and implementation correspondence

Outcome at ATTACK: **Candidate proof** only. These are staged scratch bytes;
they have not received CONVERGE/RESOLVE/REVIEW's independent audits and do not
warrant any tier promotion.

## Leg A — additive statement fingerprint

`lean/Audit/Main.lean` retains the old statement rendering and digest code
unchanged. For each live claim id `id`, it additionally computes

```lean
Meta.deltaExpand stmtValue (fun n => claimIdOf? n == some id)
```

and hashes the resulting expression after the same `Meta.ppExpr`, pinned
pretty-printer options, and width used by the legacy field. The predicate is
exactly the claim's own `Collatz.L<id>` namespace recognizer. `deltaExpand`
recurses through eligible definitions; it leaves constants outside that
namespace opaque. The emitted key is `statement.sha256Unfolded`; no existing
key is renamed or removed.

The final manifest has 29 claims (unchanged) and 150 modules (the prior 149
plus the new L601 sibling module). For every claim, all pre-existing claim and
statement fields are byte-equal to the tracked manifest. The only per-claim
schema addition is `sha256Unfolded`; the declaration list, dependencies,
axioms, pp options, and width are unchanged.

Executed regressions cover three distinct properties:

1. L2's named `positiveCycleBracket` body was weakened from `<` to `≤` in a
   scratch clone kept buildable by correspondingly adapting the proof. The
   legacy L2 digest remained
   `5309d7e8f1b42e281915aa0d25f06f517ee58986f058b9ea8a226e7e731199bb`,
   while the unfolded digest moved from
   `a89844267d76607b28c8ad357011c0f0134929001d38a32d39358153aeb537a9`
   to
   `5e12091477513779e5d4f932bbedad84cc8376328e635d85eda9c9cc51f61b7b`.
2. A scratch `statement → part → leaf` probe changed only the second-level
   `leaf` body (`True` to `True ∧ True`). The legacy digest stayed fixed and
   the unfolded digest moved, demonstrating recursive rather than one-level
   expansion.
3. A separate scratch probe changed a leaf outside the claim namespace. Both
   legacy and unfolded digests stayed fixed, demonstrating the namespace
   fence.

## Leg B — L601 continuum materiality

The new sibling module
`lean/Collatz/G1Tower/L601_TapeInfinitudeForm/VacuityFamily.lean` is in
`Collatz.L601`. It imports `Proof.lean`; only `Fidelity.lean` imports the new
module. `Statement.lean` and `Proof.lean` do not import it, so it is not on the
statement/proof dependency path and creates no new claim surface.

For a parameter stream `b : Word`, put

\[
A_0=68,\qquad A_{m+1}=4A_m,\qquad z_m(b)=A_m+\operatorname{bit}(b,m),
\]

and let `vacuityWord b` be false exactly at the sites `z_m(b)` and true
elsewhere.

The named kernel carriers correspond to the disclosure as follows.

- `vacuityWord_injective`: equality of output streams identifies every
  selected zero; exponential anchor separation forces equal indices, and the
  adjacent-site choice then recovers each bit of `b`. This is the requested
  injection from Cantor space into the witness stratum.
- `vacuityWord_not_wordIsPd`: for an arbitrary position `p`, set
  `q=A_p+2`, `j=q-p`, use `z_p` as an upper witness for the depth at `p`, and
  use the exact next-zero depth `z_{p+1}-q` at `q`. Writing the two parameter
  bits as `e,f∈{0,1}`, the strict margin is

  \[
  3(z_{p+1}-q)-\bigl(3(z_p-p)+2(q-p)\bigr)
    =4A_p+3f-3e+5p-10\ge259>0.
  \]

  Thus the defining pd inequality fails at the displayed `j` for every `p`.
- `vacuityWord_wordH1`: the literal implication-form H1 predicate follows
  vacuously, uniformly with threshold zero.
- `vacuityWord_divStar`: every selected zero has residue 0 or 1 modulo 17,
  so a periodic comparison word supplies at least `15 * (N / 17)` ones before
  `N`. Hence

  \[
  \operatorname{pValue}(N)
  \ge \frac{(3^{15}/2^{17})^{\lfloor N/17\rfloor}}{2^{16}}
  \longrightarrow +\infty,
  \]

  because `3^15/2^17>1`; `divScale ≥ pValue` completes DIV*.
- `vacuityWord_materiality` packages injection, pd-freeness, H1, and DIV*.

`Statement.lean` and `Fidelity.lean` now both disclose the same
continuum-sized pd-free DIV*–H1 stratum and name the durable sibling source.
The ephemeral phrase “fidelity report” is absent. The executable path-map
check establishes that `Statement.lean` differs from the steward pin only in
its opening convention comment; its declaration-bearing suffix is identical,
and `Proof.lean` and `Minimal.lean` are byte-identical to that pin.

## Sign-site scope

The iteration's lens is inapplicable: neither leg asserts a new transfer or
kill. The family uses L601's already-pinned positive carry algebra only through
the existing inequality `divScale ≥ pValue`; it does not alter or re-price the
`+ bit w N * 2^N` sign-site.
