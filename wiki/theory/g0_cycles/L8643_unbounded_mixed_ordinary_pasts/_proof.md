---
name: theory/g0_cycles/L8643_unbounded_mixed_ordinary_pasts/_proof
desc: "Ordinary finite ancestry can have unbounded mixed debt decrease while retaining the same forward first-one interface."
created: 2026-10-29T15:50:00Z
updated: 2026-10-29T15:50:00Z
---

# theory/g0_cycles/L8643_unbounded_mixed_ordinary_pasts/_proof

***

## A mixed past with one original parameter

Retain the ordinary phase convention of
[[theory/g0_cycles/L8641_closed_source_phase_admission/_index|L8641]].
Let $Q=2^{24m+3}$ and $L=(3Q-143)/17$. Invert $3N$ left twos and
$N$ right copies of $R_1=122$. The fixed points of these two maps are
one and $23/5$. Their exact carry is

$$d_N=e-N,\qquad
L_N=\frac{23}{5}-\frac Q{2^N}
 +\left(\frac{32}{27}\right)^N\frac{2(50Q-553)}{85}.$$

The left phase is $T$ when $N$ is odd and $B$ otherwise; the right phase
is $B$. The compulsory phase compatibility is

$$v_3(50Q-553)\ge3N+r_N,\qquad
r_N=\begin{cases}1&N\text{ odd},\\2&N\text{ even}.\end{cases}$$

To see necessity and sufficiency for these finite congruences, note that
the two oldest values must equal one modulo $3^{r_N}$, and
$23/5-1=18/5$ vanishes modulo that power. The displayed carry then
gives exactly this condition; the stronger residue on one side is
chosen using the free oldest left residue. Integrality of the oldest
carry implies integrality of every intervening carry by the same
power-of-three divisibility. Debt is kept positive by increasing $m$.

As $v_3(2^{24}-1)=2$, exponentiation by $2^{24}$ maps the parameter
classes bijectively onto the units equal to one modulo 9. The required
value of $Q$ is 8 modulo 9. There is therefore one class of $m$ modulo
$3^{3N+r_N-2}$, beginning with 2 modulo 9,425 modulo 729 and 2612 modulo 6561
for $N=1,2,3$. Each class meets $m=70\pmod{128}$.

## Ordinary simultaneous lifts

At $m=70\pmod{128}$ write $m=2n$, $n=3+32b_0$, with $b_0$ odd.
The surviving actual interface of
[[theory/g0_cycles/L8639_next_paired_interface_half_classes/_index|L8639]]
has $t=1,j=3$ and one odd residue class of $v$ modulo 128, with
negative entrance $X=1+128v$, $Y=QX-(2Q+103)/17$.

The complete prescribed past, including the crossing two, expresses
each oldest value as $(2^A X-\rho)/3^\ell$, or its right analogue.
Its ordinary phase residues are linear congruences on $v$ modulo powers
of three, with unit coefficients. The condition above makes the two
congruences compatible. Their common class meets the L8639 class
modulo 128. Choose one such $v$ and then a sufficiently large positive
translate in the common progression. Both oldest values become positive
ordinary odd integers. Every intermediate inverse is integral, and the
exact odd endpoint conditions make every forward division native.
The same $m,v$ supplies the two literal future words and the entire past.
This constructs arbitrary finite mixed debt decrease $N$, not a closed
ordinary source. It refutes only a constant bound over such finite paths.

## Explicit coexistence witness

Take $m=326,e=7827,n=163,v=211545$. Four rows precede the crossing seed;
the words from the oldest pair to the negative entrance are21222 and 22222,
with oldest phases $(T,O_1)$ and debt $e+1$. The same pair has future
words2221122 and $2(1122)^{4m}22221122$, at cut times7 and 5225, with
right division price7. They are asynchronous cuts. The seed's complete
inverse component has48 states,47 edges, maximum depth10 and debts
$e-1$ through $e+1$, with no zero boundary. This last fact excludes that
seed from the required source ancestry, not from its stated finite lifts.

The evidence replays three further joint lifts and the exact mixed
predecessors with their retained parameters through finite levels. A separate calibration
has $m=(3^{2r}-1)/8$, $e=3^{2r+1}$ and $v_3(70(2^e+1))=2r+2$.
Common inverse zero-kick rows2211 supply $2r+2$ native ordinary past
rows without changing debt. These pure histories and the mixed construction
show why duration and debt decrease must be distinguished. Both still
leave the full source conductors unpaid.
