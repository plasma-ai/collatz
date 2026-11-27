---
name: theory/models_computation/sparse_transport/L5191_low_center_terminal_mergers/_proof
title: "L5191: A terminal merger after a low-center exit \u2014 proof"
desc: "A literal fifteen-letter terminal family gives a smaller-companion certificate beyond a previously closed return chart."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# L5191: A terminal merger after a low-center exit — proof

***

For $Y=499+65536u$, put $X=3Y+2$ and
$U=\mathrm{OOEOOOEEEEEEOEO}$,
$V=\mathrm{OOEEOEOOEEOOOEE}$.
The base paths from 1499 and 499 are literal and meet at 101.
Changing $Y$ by $2^{16}u$ preserves all 15 letters and the odd
endpoint. U has seven odd letters and carry 31255; V has eight
and carry 35629. Thus

$$
T_U(3Y+2)=\frac{3^7(3Y+2)+31255}{2^{15}}
 =\frac{3^8Y+35629}{2^{15}}=T_V(Y)=101+13122u.
$$

After two common odd steps, the lower value is
$1124+147456u$, so its shifted value $Z=Y+8$ is
$1132+147456u$, of exact binary valuation two. This terminal path
leaves the $k\ge7$ closed-return representation before it merges.

In L5181's original half-rank construction, the final pair is
$X=3Z-22$, $Y=Z-8$. The residue $Z\equiv507\pmod {65536}$
is exactly the displayed terminal condition. Count maximal even runs
in both complete words: including the original entry and the new
terminal, the quotient clocks are
$q_X=6t+3$, $q_Y=4t+5+h$.
Since no final common odd run intervenes, $h\le t-1$, and
$g\le q_X+q_Y\le11t+7$. The original companion remains
$R/2-1$, of rank $R/2$.
For $t\le3$, $g\le40$ and $9^g(R/2)^8\le8^gR^8$.

L5182 bounds the number of guarded blocks independently of which
admitted terminal is attached. The new clock bound is four larger
than its terminal bound. Its repeated-block conclusion therefore
becomes $g<2\ln R+26$, and its changing-block conclusion becomes
$g<22528\ln R+33843$. The unchanged rank ratio supplies the
hypothesis of L5167. This does not supply the terminal guard for
an arbitrary source.

A concrete original is $H=5495309091137945599$, with
$R=5495309091137945600$ and original companion
$2747654545568972799$. It has $j=15$,
$Z_0=802120758921233170432$, executes one legal $C_{19}$,
and exits at $Z_1=868247868469865808379\equiv507\pmod {65536}$.
The complete merger clocks are 60/59, the quotient clocks are 9/9,
and the exact correction norm is 18. Every source rank up to the
merger is at least $R$. Its matched chart passes $d=-5,e=11/32$
at clocks 50/54 and still merges before own descent. Thus a deep
chart excursion alone does not obstruct this terminal mechanism.

The evidence constructs 47 guarded originals, including single
$k=7,\ldots,40$, repeated $C_{19}$ lengths two through eight, and
specified mixed odd runs. Four $C_{19}$ blocks give exact norm 48
and fail the particular eighth-power payment; the repeated-block
logarithmic bound above still applies. The exact source constructor
and three separate witnesses at $k=13,19,100$ are retained.


## Verification scope

This is an author-recorded proof. The linked evidence checks exact
finite identities and witnesses; no independent review, all-source
coverage or global positive occupation bound is asserted.
