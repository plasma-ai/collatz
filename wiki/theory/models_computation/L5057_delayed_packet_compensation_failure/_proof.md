---
name: theory/models_computation/L5057_delayed_packet_compensation_failure/_proof
desc: Complete probe enumeration on two exact integer families proves unbounded policy delays and the two compensation failures.
tags: []
sources: []
created: 2026-10-26T09:13:12Z
updated: 2026-10-26T09:13:12Z
---

# theory/models_computation/L5057_delayed_packet_compensation_failure/_proof

***

## Policy and exact guards

The state is $x=S^t(n)$ and its incoming branch, if $t>0$. Write
$o,U,P$ for the forward branches $(3x+1)/2$, $3x/4$, $(x-2)/4$.
At each state use the following probes, accepting a value only if it is
strictly below the original $n$:

- F: accept $x$ itself if $t>0$ and $x<n$.
- V: try the predecessor $(2x-1)/3$ if $x\equiv2\pmod3$ and the
  incoming branch was not $o$.
- R: at an odd case-A $x$, try $(x-1)/2$ using the reflection path.
- B: if $x>0$, $3\mid x$, and the incoming branch was not $U$, put
  $k=v_3(x)$, $u=x/3^k$, $r=v_3(4^ku+1)$ and try $U^kV^r(x)$.

If F does not accept, choose the smallest accepting endpoint of the
other probes. If none accepts, increment $t$. No unsuccessful side
probe changes the forward state. Each probe has a finite guarded path;
the B endpoint is $2^r(4^ku+1)/3^r-1$. The incoming-branch restrictions
exclude immediate inverse retracing, without asserting termination.

## Repeated growth packet

For $q$ and $n$ in the first family, put

$$x_j=9^j8^{r-j}q-3\quad(0\leq j\leq r).$$

For $j<r$, $x_j\equiv5\pmod8$. It has a one-step odd run, with peak
divisible by 4, followed by the forward $U$ branch. Thus
$S^2(x_j)=(9x_j+3)/8=x_{j+1}$. Every prefix vertex is at least $n$.
At the initial state $n\equiv3\pmod9$, the only B probe is the
increasing step $U$. There is no V or R probe. At later $x_j$, B
retraces the incoming $U$ and is excluded; V is unavailable because
$3\mid x_j$. At the intervening peaks, V retraces $o$, R is unavailable
by parity, and B is unavailable by residue. This exhausts the probes
and proves no output before $2r$.

The first subsequent odd start is $x_r\equiv1\pmod8$, hence case A.
Its reflection endpoint $m$ satisfies

$$m=\frac{9^r q-4}{2},\qquad
m-n=\frac{(9^r-2\cdot8^r)q+2}{2},$$

$$\Psi(m)-\Psi(n)=\frac{(9^r-3\cdot8^r)q+4}{2}.$$

The first difference is negative for $1\leq r\leq5$ and positive
thereafter; the second is negative through $r=9$ and positive thereafter.
This follows directly at the two boundary pairs and from monotonicity
of $(9/8)^r$, using $q\geq12$. All starts have
$\Psi(n)/n<38/25$, yet their policy delays and successive peak records
are unbounded. This excludes a bound depending only on an upper bound
for that ratio; it does not exclude arbitrary functions of its exact
rational value.

The packet map $Q(x)=(9x+3)/8$ fixes $-3$. The full integer extension
of $S$ has the cycle $-3,-4$; reflection $x\mapsto-1-x$ sends it to
the native minus-map return cycle $2,3$, in the basin of 5. The positive
families shadow a finite prefix of that cycle for arbitrarily long times.
They are actual integers, not limiting points used as orbit substitutes.

## Pricing a whole packet and delaying its arrival

Whenever the indicated $Q$ step consumes three powers of 2 from $x+3$,
one has $\Xi(Q(x))=\Xi(x)$. For the first family
$\Xi(n)=9^r q$, so this potential prices the entire repeated packet.
Both $\Psi$ and $\Xi$ dominate the index and have finite sublevel sets.

For the second family, CRT gives $q$ with the displayed congruences.
They imply $y\equiv207\pmod{243}$, so $u\equiv23\pmod{27}$ and
$n=(64u-5)/9$ is positive and integral. Since $u$ is odd,

$$v_2(n+1)=2,\qquad v_3(n)=0,\qquad v_2(n+3)=1.$$

The exact forward stem is

$$n\longmapsto\frac{32u-1}{3}\longmapsto16u
\longmapsto12u\longmapsto9u=y.$$

It has word $ooUU$ and every vertex is at least $n$. Its odd run is
case B. At $n$ the other probes are absent by residue; at the next two
vertices V retraces $o$; at $12u$ and $9u$ the B probe retraces $U$.
The remaining probes are absent by parity or residue. The following
$r$ packets have exactly the same exclusions as above. Hence there is
no accepted probe before $4+2r$.

At the original start $\Xi(n)=n+3<\Psi(n)=16u+1$, whereas
$\Xi(y)=9^r q$. Substituting $u=(8^r q-3)/9$ gives

$$\frac{\Xi(y)}{\Rho(n)}
=\frac{9^r q}{(16/9)8^r q-13/3}
>\frac9{16}\left(\frac98\right)^r.$$

This proves unbounded growth of the repaired rank before any successful
probe, with the three stated initial valuations fixed. It does not
exclude every rank using packet information, nor any search that uses
additional inverse paths.
