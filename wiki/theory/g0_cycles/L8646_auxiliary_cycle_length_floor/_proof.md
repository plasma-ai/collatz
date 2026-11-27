---
name: theory/g0_cycles/L8646_auxiliary_cycle_length_floor/_proof
desc: "A guarded complete minimum census and exact logarithm intervals bound compatible nonpure paired 3N-17 cycles."
created: 2026-10-29T15:50:00Z
updated: 2026-10-29T15:50:00Z
---

# theory/g0_cycles/L8646_auxiliary_cycle_length_floor/_proof

***

## Complete minimum census

Every positive ordinary auxiliary cycle has an odd minimum. Values1,3,5
leave positivity immediately. For each odd $s$ from 7 through 20000000000,
the retained program iterates the native $3N-17$ map until it returns to
$s$, drops below $s$, or, for $s<65$, enters the explicitly checked
cycle through 65. It fails on an unsigned 128 multiplication overflow or
an exhausted 20000-step guard. A drop below $s$ proves that $s$ cannot be
the cycle minimum. Entering the known65 cycle supplies the other stopping
certificate, not a silent cap.

The completed census gives precisely:

| minimum | word |
|---|---|
| 17 | 1 |
| 65 | 1113 |
| 73 | 1122 |
| 85 | 12 |
| 289 | 1112114 |

Only1122 is a paired cycle; it is pure. The three certified entrances
to 65 are33,41,49. No start is incomplete. The maximum path length is 295;
the largest undivided numerator is 124835472342140890876, within the
guarded arithmetic range. These are outcomes of rerunnable computation,
not cached inputs. Therefore every value of a nonpure paired cycle is
at least $B=20000000001$.

## Exact logarithmic window

Multiplying the native equations gives

$$0<K\log_2 3-A\le-K\log_2\left(1-\frac{17}{3B}\right).$$

The compatible count conditions from
[[theory/g0_cycles/L8638_auxiliary_minus_seventeen_cycle_obligation/_index|L8638]]
are $K\equiv0\pmod4$, $A-K$ even, and
$\delta=2A-3K\equiv0\pmod{16}$ with $\delta\ge48$.
They are consumed at their author-recorded standing.

The replay encloses $\log2=2\operatorname{atanh}(1/3)$ and
$\log3=2\operatorname{atanh}(1/2)$ using 80 terms. For $0<x<1$,
the omitted tail is at most
$2x^{161}/(161(1-x^2))$. With $t=17/(3B)$ it encloses
$-\log(1-t)$ between $t+t^2/2$ and
$t+t^2/2+t^3/(3(1-t))$. All operations are rational.

For $K\le222404$ the window width is less than one, so only
$A=\lfloor K\log_2 3\rfloor$ can occur. The two enclosures give
the same floor at every tested $K$. The full scan through this endpoint
tests 6943 congruence-admissible candidates and excludes every $K<222404$;
the first allowed pair is $(222404,352502)$.

Writing the certified lower bound on $\log_2 3$ as $\alpha_-$ and
the upper width per step as $\beta_+$, the same rational inequalities give

$$222404(\alpha_--\beta_+-1)/2>65048,$$

$$222404\bigl(2(\alpha_--\beta_+)-3\bigr)>37776.$$

The block count is integral and the defect is a multiple of 16, proving
the stated floors 65049 and 37792 for every later length too.
The permitted count pair does not construct an auxiliary cycle, and
the window remains an open all-length obligation of the uniform cone.
