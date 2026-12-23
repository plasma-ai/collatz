---
name: theory/g2_divergence/L14433_first_contact_after_repeated_110/evidence
desc: |
  Sum the inverse charges at 76 odd returns for all odd
  sources below 1024. Check the entropy inequalities and
  both paths through the first equal-date meeting.
tags: []
sources: []
created: 2026-12-23T03:07:03Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14433_first_contact_after_repeated_110/evidence

[[theory/g2_divergence/L14433_first_contact_after_repeated_110/_index|..]]

[[theory/g2_divergence/L14433_first_contact_after_repeated_110/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14433_first_contact_after_repeated_110/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L14433_first_contact_after_repeated_110/evidence/main.py --quick
~~~

Allow a few seconds in the repository environment. The program
uses the shared shortcut and odd-return maps, integers and exact
fractions. It needs no data files.

For each odd $y$ from 1 through 1023 compute its 76th odd
successor $V$ and the total number $a'$ of shortcut steps.
Sum $9^{76}/4^{a'+h}$ over the levels (4) of the
[[theory/g2_divergence/L14433_first_contact_after_repeated_110/_proof|crossing argument]].
The sum plus $24565/(512\cdot1024)$ is below $468541/10^7$.
Both modes also check the four-level coefficient, the two
integer comparisons for $\rho=6309/10000$ and the growth
inequality at $k=36$.

For $2\le k\le36$ take $M=\max(180,60k)$. Solve both
congruences and take the first and last members of the
progression in the octave. For each of these 70 starts
check the bits of $d$ through $p$ steps, the two sites at
$p$ and $p+5$, and their equality at $p+6$. Quick mode
keeps $k=2,36$, giving four starts. Both modes also test
the binary example $d=5947$, $k=2$ outside the ternary class.

Both runs report seven passing checks. The computations do
not search for all smaller visitors. The tail estimate, the
passage to unrestricted time and the resulting fraction of
the sample require the mathematical argument.
