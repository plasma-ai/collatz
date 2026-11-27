---
name: theory/models_computation/pair_trace/L7000_quarter_horizon_reference_decay/_proof
desc: "A high-height passage estimate followed by fixed-height killing controls every allowed revealed height."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/models_computation/pair_trace/L7000_quarter_horizon_reference_decay/_proof

***

All probabilities below refer to independent fair choices of the two
rational affine branches, killed below the original threshold m. They
are not probabilities for the actual integer continuation.

Write

```text
R_q(s)=(1+q^s)/2^(s+1),  s>0.
```

If a reference path from y survives l steps, with a odd choices, every
intermediate height is at least m and hence its terminal height is at
most y*(3+1/m)^a/2^l. Consequently, for every s>0,

```text
p_l(y,m) <= (y/m)^s * R_(3+1/m)(s)^l,       y>=m.       (1)
```

Indeed survival implies 1<=(y/m)^s*(3+1/m)^(s*a)/2^(s*l);
summing this majorant over all 2^l fair words gives (1). For m>=3,
3+1/m<4, and

```text
R_q(0)=1,  (d/ds)log R_q(s)|_(s=0)=(log q)/2-log 2<0.
```

Thus (1) gives exponential decay from each bounded height. Applying it
directly at the smallest threshold and an exponentially growing height
would not give the needed quarter-horizon margin. We separate the
high-height passage from the bounded-height tail.

Fix K=max(64,2N), q=193/64, and q_0=3+1/(N+1)<4. There exists s>0
such that R_q(s)<1 and

```text
eta=(3/2)^(s/4)*R_q(s)^(8/11)<1.                       (2)
```

To see this, the logarithmic derivative of eta at zero is
log(3/2)/4+(8/11)*(log q/2-log 2). It is negative exactly when

```text
3^11 * 193^16 < 2^139,
```

an exact integer inequality. Continuity gives (2) for sufficiently small
positive s. Also choose v>0 with b=R_(q_0)(v)<1.

For any y>=m, n>=r>=0, expose a fair path from y until its first height
at most K, including time zero. If it has not reached that set by r,
all heights through r exceed K. Each odd relative multiplier is at
most (3+1/K)/2<=q/2, so the same word majorant gives

```text
Pr(no height <=K through r) <= (y/K)^s*R_q(s)^r.         (3)
```

If the first entry occurs at some d<=r, either the path is already
killed, or its height belongs to [m,K]. Conditional on this prefix,
the remaining survival probability is at most p_(n-r)(K,m): p is
nondecreasing in height and nonincreasing in its time horizon. The
independence of the remaining fair choices justifies this conditional
comparison. Summing the disjoint first-entry events gives

```text
p_n(y,m) <= (y/K)^s*R_q(s)^r + p_(n-r)(K,m)
         <= (y/K)^s*R_q(s)^r + (K/(N+1))^v*b^(n-r).     (4)
```

This also covers y<=K by entry at time zero; (3) then bounds an empty
event. The last inequality uses (1), m>=N+1, and the fact that R_q(v)
increases with q. A path killed on entry contributes zero, so no
boundary mass is omitted.

For the actual shortcut map, at either parity,

```text
T(x)+1 <= (3/2)*(x+1).
```

Thus every allowed revealed height satisfies
y=x_(t+j)(m)<=(x_t(m)+1)*(3/2)^j, regardless of its parity history.
Set n=L-j and r=floor(8L/11). Since j<=floor(L/4),

```text
n-r >= L/44,  r>=8L/11-1.
```

Substituting in (4), using R_q(s)<1, yields the explicit bound

```text
p_(L-j)(x_(t+j)(m),m)
 <= R_q(s)^(-1)*((x_t(m)+1)/K)^s*eta^L
       +(K/(N+1))^v*b^(L/44)                          (5)
```

whenever the start is retained at its cut. Killed starts contribute
zero. Summing (5) over at most N original starts proves the statement,
for example with

```text
rho_N=max(eta,b^(1/44)),
C_(N,t)=1+R_q(s)^(-1)*sum_(m in I_N,tau_m>t)((x_t(m)+1)/K)^s
             +N*(K/(N+1))^v.
```

No actual parity cancellation or unknown integer stopping-time bound
was used. The original weight 1/N divides both sides by N.

The headroom behind this construction is the strict inequality
3^5<2^8: a quarter horizon of maximal multiplicative growth leaves
negative average logarithmic growth in the remaining fair reference.
The high threshold absorbs the additive term, and the last fraction of
the horizon supplies killing from bounded height. This observation is
not an assertion that the quarter cutoff is optimal.
