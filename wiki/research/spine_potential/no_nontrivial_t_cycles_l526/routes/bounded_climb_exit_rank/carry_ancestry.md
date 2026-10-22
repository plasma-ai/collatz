---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/carry_ancestry
desc: A moving prefix pays exact normalization carries and defines finite absorption packets; charging the radix budget only at those packets leaves a weaker positive non-exhaustion obligation.
tags: []
sources: []
created: 2026-10-21T14:43:00Z
updated: 2026-10-21T14:43:00Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/carry_ancestry

The target is the full bounded-climb assertion in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/_index|route
sketch]], with the original odd floor retained. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/canonical_tail|canonical
deadline]] is exact, but its positive lifetime barrier is open. This
construction pays the normalization carries along one persistent cut,
then charges the ordinal only when that cut has disappeared. It gives
a complete local payment and a conditional global rank. It proves
neither non-exhaustion nor the target. The arguments and checks are
author-recorded work of Plasma AI.

## Follow the initial digits through normalization

Use the finite words of
[[theory/g0_cycles/L869_finite_radix_path_reduction/_index|L869's exact
word representation]], author tier 0. Put $\beta=3/2$ and
$[d_{L-1}\cdots d_0]=\sum_i(d_i/2)\beta^i$. Every prefix of a
canonical integer word is itself a canonical integer word: deleting
its last digit applies $n\mapsto\lfloor2n/3\rfloor$.

Write the current word as $uv$, allowing an empty suffix, and put
$p=[u]>0$, $s=[v]$, and $\ell=|v|$. Thus

$$
n=\beta^\ell p+s.
\tag{1}
$$

At an actual odd step, append one to $v$. The prefix $p$ is unchanged,
$\ell$ increases by one, and $s$ becomes $(3s+1)/2$.

At an actual even step, use L869's halving table, read from the right.
Let $c\in\{0,1,2\}$ be the carry reaching the cut. The terminal carry
at the left of the complete word is zero. Telescoping the table
separately on the two sides gives

$$
p'={p-c\over2},\qquad
s'={s+c\beta^\ell\over2}.
\tag{2}
$$

These identities retain the boundary carry. The output prefix is a
nonnegative integer, so $p\geq c$ and $p-c$ is even. Leading zeros
may be removed from the prefix. If it vanishes, keep the suffix padded
to length $\ell$ when describing the cut.

For completeness, the table's local equation is
$a_i+3c_{i+1}=2b_i+2c_i$. On a word with incoming carry $c_0$ and
terminal carry $c_L$, it sums to
$[a]=2[b]+c_0-c_L\beta^L$. Applying it to the suffix with incoming
carry zero and terminal carry $c$, and to the prefix with incoming
carry $c$ and terminal carry zero, proves (2). No assumption that the
suffix is an integer is made.

Index the halving steps by $e=0,1,\ldots$. Odd steps do not change
the prefix, so after $E$ halvings

$$
p_0=2^E p_E+\sum_{e=0}^{E-1}2^e c_e.
\tag{3}
$$

Every nonzero-carry injection into this suffix is therefore paid from
an explicit integer budget. This pays for one cut throughout its later
evolution; it does not sum independent budgets over every suffix.

Let $h(p)=\lfloor\log_2p\rfloor+1$ for $p>0$, and $h(0)=0$.
Since $p'\leq p/2$, absorption, the first event $p_E=0$, occurs within
$h(p_0)$ halvings. Conversely, (3) and $c_e\leq2$ imply at absorption

$$
p_0\leq2^{E+1}-2,
\qquad
\lceil\log_2(p_0+2)\rceil-1\leq E\leq h(p_0).
\tag{4}
$$

In particular $E$ is either $h(p_0)-1$ or $h(p_0)$; for a Mersenne
prefix $p_0=2^h-1$ it is exactly $h$. The assertion is about the first
absorption, not the end of a longer selected block containing it.

If at most $M$ consecutive odd steps are allowed and $a$ have already
been used in the current climb, then, while $p>0$,

$$
\rho=(M+1)h(p)-a
\tag{5}
$$

strictly decreases at every literal step, until absorption or a cap
stop. An odd step lowers it by one. A halving lowers $h(p)$ by at
least one and resets $a$ to zero, giving a drop at least $M+1-a$.
Thus a cut initialized at $a=0$ is absorbed within
$(M+1)h(p_0)$ literal steps unless a stop intervenes. This is a finite
ancestry bound; it is not a bound on the future life of the trajectory.

## Absorption can create a larger integer

Initialize the cut at the end of the whole word for 31: $p_0=31$ and
$v$ empty. The actual positive trajectory is

$$
\begin{gathered}
31,47,71,107,161,242,121,182,91,137,206,103,\\
155,233,350,175,263,395,593,890,445.
\end{gathered}
\tag{6}
$$

Its word is $11111010110111011110$. Every value is at least the
original floor 31, and the complete next climb at every odd value is
at most five. The initial climb is already five, so no record resets.

| Halvings | Literal time | Value | Prefix | Carry | Paid sum in (3) |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 31 | 31 | none | 0 |
| 1 | 6 | 121 | 15 | 1 | 1 |
| 2 | 8 | 91 | 7 | 1 | 3 |
| 3 | 11 | 103 | 3 | 1 | 7 |
| 4 | 15 | 175 | 1 | 1 | 15 |
| 5 | 20 | 445 | 0 | 1 | 31 |

The absorbed suffix is `021202221201112`, of value 445. All initial
digits have disappeared, and all boundary carries have been paid,
but the resulting integer exceeds the original floor. Therefore
neither immediate descent nor a new climb record follows from
absorption. A rule that resets the natural prefix budget to the new
integer without another payment fails on (6). The bound for proper
integer suffixes does not apply after the prefix has vanished: the
suffix is now the whole integer.

A separately normalized smaller-word shadow also fails to preserve its order.
Start its value at 25 and follow the actual parity word from 27.
At the fourteenth step the actual value changes from 206 to 103.
Before halving, the shadow is $784727/4096$, with word
`122211120211`. Its terminal halving carry is one. Keeping the table's
output `211011210012` instead of rejecting that nonzero carry gives

$$
{784727\over8192}+{(3/2)^{12}\over2}
={164521\over1024}>103.
\tag{7}
$$

Every literal value of the actual prefix remains at least 27. This
refutes the proposed order-preserving repair of a smaller formal
shadow. It is not a failure of the canonical radix budget. Formula (2)
is the repair that keeps the actual prefix and charges the injection;
(6) shows exactly what remains unpaid after that repair.

**Post-mortem.** Fractional path credit cannot be restarted for free.
A persistent cut supplies its missing boundary terms, but its death
can produce a larger integer seed. The next construction must pay
that integer renewal. Initializing a fresh bank does not prove that
it descends below the original floor.

## Charge the radix budget only at absorption packets

The complete local payment suggests the following explicit coarsening
of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/greedy_radix_budget|greedy
radix algorithm]]. Keep the same original floor $n_0$, cap $M$,
height-selected maximal blocks, literal stop tests, and complete-climb
record $m$. L865 and L867, author tier 0, supply those finite blocks;
L867 retains its qualified L328 source dependency.

At initialization set $X=n_0+1$, $\alpha=\Phi_2(X)$, and put the
whole current word on the prefix side of a cut. Track that cut through
each selected block by (2). At its odd endpoint $z$:

- If a literal floor or cap stop occurred, stop there.
- If a new climb record occurred, reset $\alpha=\Phi_2(z+1)$ and
  start a new whole-word cut at $z$, as in the earlier algorithm.
- Otherwise, if $p>0$, retain $\alpha$ and continue the same cut.
- Otherwise the cut has been absorbed. Choose the greatest available
  $\Phi_b(z+1)<\alpha$, using the proved greedy rule. If none exists,
  report budget exhaustion. If it exists, use it as the new $\alpha$
  and initialize a whole-word cut at $z$.

An **absorption packet** ends at this first selected endpoint after
absorption. It is interrupted by a stop or new record. Each selected
block has at least one halving, so the positive prefix is at least
halved from one such endpoint to the next. A packet contains at most
$h(p_0)$ selected blocks. Its endpoint can follow the literal
absorption time, as the next example makes explicit.

With $\Omega=\omega^\omega$, the rank at selected endpoints is

$$
\mathcal R=\Omega(M-m)+\omega\alpha+h(p).
\tag{8}
$$

Here $\omega\alpha$ means ordinal multiplication with $\omega$ on
the left. While the cut survives, $\alpha$ is held and $h(p)$ strictly
decreases. At absorption, the strict drop of $\alpha$ pays any new
finite $h(p)$. At a record, the drop of $M-m$ pays the whole remaining
ordinal, which is less than $\Omega$. Thus every successful selected
transition strictly decreases (8).

Consequently **non-exhaustion of this algorithm on every surviving
positive trajectory would prove P2.3**, and L2's tier-1 odd-minimum
reduction would then give L526. The well-foundedness of (8) proves only
this implication. It does not show that the next greedy choice exists.

Absorption also occurs on the trivial cycle. A whole-word cut at 1 is
absorbed along $1\to2\to1$, so the
original-floor assumption $n_0\geq3$ is essential to the target.
Negative integers are outside the nonnegative finite-word domain.
The initialized positive $3n-1$ cycle in the canonical-tail control
also remains a test of any proposed sign-independent lifetime bound:
its odd branch does not append the digit one used in (1)--(3).

The new budget dominates the earlier per-selected-exit budget whenever
the latter is defined, with the same record schedule. Both initialize
and reset to the largest representation of the current endpoint. On
an uncharged block the new $\alpha$ is held, while the old one drops.
On a charged block the old final representation is available below
the new preceding ordinal, so greedy maximality makes the new one at
least as large. Induction proves the comparison. In particular, the
earlier non-exhaustion condition implies the new one; no converse is
proved. The comparison also inherits the earlier all-parameter payment
of the first L868 family word.

For (6), the selected endpoints are
$31\to121\to175\to167$. The first packet ends at 167, after literal
time 23, three steps after absorption at 445. The old prefixes at
those selected endpoints are $31,15,1,0$. The new algorithm holds
$\omega^5$ at 121 and 175, then takes
$\Phi_3(168)=\omega^4\cdot2+\omega\cdot2$ at 167 and starts a
new cut. The earlier algorithm has only $\Phi_4(168)$ there. This
is strict budget improvement on an actual initialized prefix, not a
proof of non-exhaustion on every prefix.

## The unpaid renewal and the failed cyclic deficit

The finite-tail barrier now concerns absorption-packet endpoints.
The first entry since a record reset to $\omega+r$ still has the
maximal remainder $r=(n-1)/2$, by greedy maximality. The exact
deadline formula from the canonical-tail argument applies with its
index counting charged packets. Once the ordinal becomes finite,
each charged packet must strictly reduce its integer endpoint relative
to the preceding charged packet unless a new record or stop intervenes.
Uncharged selected exits are paid by the persistent prefix. The
remaining assertion is that the full
initialized positive history cannot reach an unpaid packet.

There is also an exact lower bound on the work required to reach such
a failure. Put

$$
e_0=\lceil\log_2(n_0+2)\rceil-1,
\qquad \ell_0=|\operatorname{rep}(n_0)|.
$$

Every uninterrupted packet uses at least $e_0$ halvings by (4).
It uses at least $\ell_0$ odd steps as well: at first absorption the
whole value is represented by the suffix, whose padded length equals
the odd-step count since the cut was initialized. That value is at
least $n_0$. Canonical integer-word length is nondecreasing in the
integer, since its deletion map $n\mapsto\lfloor2n/3\rfloor$ is
nondecreasing. The canonical output length is therefore at least
$\ell_0$, and cannot exceed the padded suffix length.

The deadline requires at least $(n_0-1)/2$ charged packets after first
entry to reach $\omega$, one more to become finite, and at least one
more to exhaust. Thus a failure in the same record epoch requires at
least

$$
\frac{n_0+3}{2}\,(e_0+\ell_0)
\tag{9}
$$

literal steps after that entry, including its exhausting packet. This
is a necessary lower bound for a counterexample, not an upper bound
on trajectory life. It does not supply the missing non-exhaustion proof.

The carry ledger alone does not prove this assertion. To test a
cycle-specific finish, start a whole-word cut at $n$ and put
$\lambda_j=3^{K_j}/2^j$, where $K_j$ counts odd steps. On an odd step,
the normalized suffix $s/\lambda$ increases by
$1/(3\lambda_j)$. On a halving it increases by $2^e c_e$, since the
suffix length is $K_j$ and $e$ halvings have already occurred.
At absorption the second sum is exactly $n$ by (3). If absorption
occurs at literal time $t$, put $n_{\rm end}=T^t(n)$ and
$\lambda_{\rm end}=\lambda_t$. Then

$$
{n_{\rm end}\over\lambda_{\rm end}}
=n+\sum_{\substack{0\leq j<t\\T^j(n)\ {\rm odd}}}{1\over3\lambda_j}.
\tag{10}
$$

The same identity holds with $t$ the packet endpoint time after absorption.
Composing packets merely recovers the ordinary affine-word identity.
On a closed path it gives the positive cycle equation and
$\lambda_{\rm total}<1$, with no additional strict deficit. Pricing
the carries is real local accounting, but does not add a cyclic
inequality to that identity.

A second attempted finish initializes a whole-word cut at the initial
point and at every genuine climb-record reset. It proposes that, after
the first selected endpoint with that cut absorbed, a floor stop or
new record occurs before $m+1$ further ordinary selected exits, where
$m$ is the unchanged climb record. Such a finite-window hypothesis
would imply the target using (4) and the finite number of record
resets. No such bound is proved. The absorbed state still retains
the initial integer through the ordered carry data; disappearance of
the original digits is not
erasure of that data. An inference to a finite state space or a uniform
future lifetime therefore fails at that step. Finite positive tests
of a proposed window do not close it, and no window bound is a premise
of (8).

**Current standing and next test.** The exact single-cut payment,
finite packets, pointwise budget dominance and conditional consumer
are proved at author standing. The original canonical barrier and the
weaker packet barrier are both open. A retained failure of the latter
must include the original floor, every selected word and copy, all
literal values, the cut carries and absorption times, record resets,
and every charged greedy choice. A proof must supply a genuinely new
inequality for these integer renewals; (10), a fresh natural bank, and
an unproved finite-window assertion do not supply it. No whole-route
obstruction or unconditional cycle exclusion is claimed.

The [local evidence](evidence/main.py) reconstructs the exact witnesses,
checks the cut and budget identities on finite actual paths, and compares
the two initialized algorithms on stated finite controls. The all-input
claims in this page use the written proofs, not a passing screen.
