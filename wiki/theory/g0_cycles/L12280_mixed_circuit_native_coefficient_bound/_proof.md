---
name: theory/g0_cycles/L12280_mixed_circuit_native_coefficient_bound/_proof
desc: "Two shifted odd/even forms admit a complete finite native-coefficient search with two possible resonances."
tags: []
sources: []
created: 2026-10-29T11:29:26Z
updated: 2026-10-29T11:29:26Z
---

# theory/g0_cycles/L12280_mixed_circuit_native_coefficient_bound/_proof

***

For a rational number with denominator prime to $2\mu$, write
$\mathcal N(z)=|z|_\infty|z|_2|z|_\mu$ and define $\mathcal N(0)=0$.
Put $f=a+kb$ and $g=\mu a+kb$, so

\[
g-f=(\mu-1)a.
\]

If $r+h\ne u$, both two-valuations equal $\min(u,r+h)\le u$.
At least one of $f,g$ has $\mu$-valuation at most $v$, since their
difference has exactly that valuation. That nonzero member has native
part at most $2^u\mu^v\le L$.

If $r+h=u$ but $s+\ell$ is neither $v$ nor $v+1$, both
$\mu$-valuations are at most $v+1$. The same difference identity
makes at least one two-valuation at most $u+\eta$. Again that member
is nonzero and has native part at most $L$.

In either case strictness gives $|f|<L|D|$ or $|g|<L|D|$.
The triangle inequality then gives

\[
|kb|<\mu|a|+L|D|=T.
\]

The remaining case is precisely the two simultaneous resonances in the
statement. Thus enumerate all $2^h\mu^\ell<T/|b|$, add the at most
two resonant magnitudes, and test both signs. The choice $k=0$, when
desired, is checked separately. This is a complete decision, not a grid
cutoff. It uses the exact source values and is not a paid-height supplier.

For actual odd phases let $O=x_i-x_j\ne0$, and for actual even phases
let $E=y_p-y_q$. Their shortcut shifts satisfy

\[
F=O+kE,\qquad 2F^+=\mu O+kE,\qquad
2F^+-F=(\mu-1)O\ne0.
\]

The forcing cancels between the two odd rows, while both even rows halve.
Hence the two forms cannot vanish together. Native division by two leaves
the norm unchanged, so the coefficient bound applies to this actual pair.
Each form has raw coefficient cost $2+2|k|$ in its actual phase labels.
Literal denominator clearing changes the forcing and scales the forms by
$q$; the complete ordinary class becomes $qr+Q\mathbb Z$.

**Verification record.** Self-contained, author-recorded. Exact replay checks
70000 synthetic comparisons at multipliers three and five, including 2509
jointly strict choices, and complete coefficient decisions on explicitly
declared phase sets. Neither finite failure is a failure of all mixed forms.
